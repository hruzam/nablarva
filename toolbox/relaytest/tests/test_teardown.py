"""POINT 03, Cartan-owned tests: only synthetic proc trees and mocked sockets."""
import contextlib
import errno
import importlib.util
import io
from pathlib import Path
import shutil
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock, patch

import support
from relaytest.cap import CapReached
from relaytest.processes import owned_processes, process_identity, remaining_processes
from relaytest.tmux import RunTmux
from relaytest.verdict import judge_teardown
from relaytest import live
from relaytest.sandbox import create_run


class ProcessOwnership(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.proc = Path(self.scratch.name)
        self.add_process(100, 1000, 1, [200], [100])
        self.add_process(200, 1001, 100, [201], [200])
        self.add_process(201, 1002, 200, [202], [201, 1])
        self.add_process(202, 1003, 201, [203], [202, 2])
        self.add_process(203, 1004, 202, [], [203, 3])
        self.server = process_identity(100, self.proc)

    def add_process(self, pid, start, ppid, children, namespace_pids):
        root = self.proc / str(pid)
        (root / "task" / str(pid)).mkdir(parents=True, exist_ok=True)
        fields = ["S", str(ppid), *(["0"] * 17), str(start)]
        (root / "stat").write_text(f"{pid} (run (name)) " + " ".join(fields))
        (root / "status").write_text("NSpid:\t" + "\t".join(map(str, namespace_pids)) + "\n")
        (root / "task" / str(pid) / "children").write_text(" ".join(map(str, children)))

    def remove_all(self):
        for pid in (100, 200, 201, 202, 203):
            shutil.rmtree(self.proc / str(pid))

    def test_follows_only_owned_descendants_and_records_namespace_init(self):
        # This unrelated entry has no readable process files; it is never visited.
        (self.proc / "999").mkdir()
        result = owned_processes(self.server, self.proc)
        self.assertTrue(result["scan_complete"], result)
        self.assertEqual({p["pid"] for p in result["processes"]}, {100, 200, 201, 202, 203})
        self.assertEqual([p["pid"] for p in result["namespace_inits"]], [201])

    def test_all_threads_children_are_included(self):
        thread = self.proc / "200/task/204"
        thread.mkdir()
        (thread / "children").write_text("205")
        self.add_process(205, 1005, 200, [], [205])
        result = owned_processes(self.server, self.proc)
        self.assertTrue(result["scan_complete"], result)
        self.assertIn(205, {p["pid"] for p in result["processes"]})

    def test_complete_inventory_then_exit_is_pass(self):
        inventory = owned_processes(self.server, self.proc)
        self.remove_all()
        result = remaining_processes(inventory, self.proc)
        self.assertEqual(judge_teardown(dict(result, socket_exists=False)), "pass")

    def test_recorded_leftover_is_fail(self):
        inventory = owned_processes(self.server, self.proc)
        result = remaining_processes(inventory, self.proc)
        self.assertEqual(judge_teardown(dict(result, socket_exists=False)), "fail")

    def test_reused_pid_is_not_a_run_process(self):
        inventory = owned_processes(self.server, self.proc)
        self.remove_all()
        self.add_process(200, 9000, 1, [], [200])
        result = remaining_processes(inventory, self.proc)
        self.assertEqual(result["processes"], [])
        self.assertTrue(result["scan_complete"])

    def test_missing_namespace_anchor_stays_unknown(self):
        (self.proc / "201/status").write_text("NSpid:\t201\n")
        inventory = owned_processes(self.server, self.proc)
        self.remove_all()
        result = remaining_processes(inventory, self.proc)
        self.assertEqual(judge_teardown(dict(result, socket_exists=False)), "unknown")

    def test_missing_server_is_unknown(self):
        self.assertFalse(owned_processes(None, self.proc)["scan_complete"])

    def test_changed_parent_is_not_traversed(self):
        self.add_process(200, 9000, 999, [777], [200])
        result = owned_processes(self.server, self.proc)
        self.assertFalse(result["scan_complete"])
        self.assertNotIn(200, {p["pid"] for p in result["processes"]})

    def test_incomplete_owned_inventory_never_becomes_pass(self):
        real_read = Path.read_text
        blocked = self.proc / "201/task/201/children"

        def read(path, *args, **kwargs):
            if path == blocked:
                raise PermissionError("opaque owned children")
            return real_read(path, *args, **kwargs)

        with patch.object(Path, "read_text", read):
            inventory = owned_processes(self.server, self.proc)
        self.assertFalse(inventory["scan_complete"])
        self.remove_all()
        result = remaining_processes(inventory, self.proc)
        self.assertEqual(judge_teardown(dict(result, socket_exists=False)), "unknown")

    def test_unreadable_recorded_identity_is_unknown_after_teardown(self):
        inventory = owned_processes(self.server, self.proc)
        self.remove_all()
        with patch("relaytest.processes.process_identity", side_effect=PermissionError):
            result = remaining_processes(inventory, self.proc)
        self.assertEqual(judge_teardown(dict(result, socket_exists=False)), "unknown")


class SocketRemoval(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.server = RunTmux(Path(scratch.name))
        self.server.socket = MagicMock(spec=Path)
        self.server.server_identity = {"pid": 100, "start": 1000}
        self.server._socket_identity = (10, 20)
        self.original = SimpleNamespace(st_dev=10, st_ino=20, st_mode=stat.S_IFSOCK | 0o600)
        self.server.socket.lstat.return_value = self.original
        self.client = MagicMock()
        self.client.connect.side_effect = ConnectionRefusedError(errno.ECONNREFUSED, "refused")
        self.factory = self.enterContext(patch("relaytest.tmux.unix_socket.socket", return_value=self.client))
        self.identity = self.enterContext(patch("relaytest.tmux.process_identity", return_value=None))
        self.enterContext(patch("relaytest.tmux.os.path.lexists", return_value=True))

    def test_removes_only_after_exit_refusal_and_matching_inode(self):
        result = self.server.remove_stale_socket()
        self.assertTrue(result["removed"])
        self.assertTrue(result["server_exited"])
        self.assertEqual(result["connection"], "ECONNREFUSED")
        self.assertEqual(self.server.socket.lstat.call_count, 2)
        self.server.socket.unlink.assert_called_once_with()
        self.client.close.assert_called_once_with()

    def test_live_server_is_not_probed_or_unlinked(self):
        self.identity.return_value = {"pid": 100, "start": 1000}
        self.assertFalse(self.server.remove_stale_socket()["removed"])
        self.factory.assert_not_called()
        self.server.socket.unlink.assert_not_called()

    def test_reused_server_pid_is_not_mistaken_for_original(self):
        self.identity.return_value = {"pid": 100, "start": 9000}
        self.assertTrue(self.server.remove_stale_socket()["removed"])

    def test_accepting_socket_is_left_untouched(self):
        self.client.connect.side_effect = None
        result = self.server.remove_stale_socket()
        self.assertEqual(result["connection"], "accepted")
        self.server.socket.unlink.assert_not_called()

    def test_replaced_inode_before_probe_is_rejected(self):
        self.server.socket.lstat.return_value = SimpleNamespace(st_dev=10, st_ino=99, st_mode=stat.S_IFSOCK)
        with self.assertRaisesRegex(RuntimeError, "replaced socket"):
            self.server.remove_stale_socket()
        self.factory.assert_not_called()
        self.server.socket.unlink.assert_not_called()

    def test_replaced_inode_after_probe_is_rejected(self):
        changed = SimpleNamespace(st_dev=10, st_ino=99, st_mode=stat.S_IFSOCK)
        self.server.socket.lstat.side_effect = [self.original, changed]
        with self.assertRaisesRegex(RuntimeError, "replaced socket"):
            self.server.remove_stale_socket()
        self.server.socket.unlink.assert_not_called()

    def test_non_socket_is_rejected(self):
        self.original.st_mode = stat.S_IFREG
        with self.assertRaisesRegex(RuntimeError, "replaced socket"):
            self.server.remove_stale_socket()
        self.server.socket.unlink.assert_not_called()

    def test_permission_error_is_not_treated_as_refusal(self):
        self.client.connect.side_effect = PermissionError(errno.EACCES, "denied")
        with self.assertRaises(PermissionError):
            self.server.remove_stale_socket()
        self.server.socket.unlink.assert_not_called()

    def test_unrecorded_server_is_not_assumed_dead(self):
        self.server.server_identity = None
        with self.assertRaisesRegex(RuntimeError, "cannot prove"):
            self.server.remove_stale_socket()
        self.server.socket.unlink.assert_not_called()


class CapMessage(unittest.TestCase):
    def test_full_cap_prints_one_line_without_traceback(self):
        spec = importlib.util.spec_from_file_location("relaytest_runner", support.TOOL_ROOT / "run.py")
        runner = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(runner)
        stderr = io.StringIO()
        with patch("sys.argv", ["run.py", "--live", "T0"]), \
                patch("relaytest.live.run_t0", side_effect=CapReached("daily live-run cap reached")), \
                contextlib.redirect_stderr(stderr):
            self.assertEqual(runner.main(), 1)
        self.assertEqual(stderr.getvalue(), "daily live-run cap reached\n")


class LiveTeardownOrdering(unittest.TestCase):
    def test_waits_for_recorded_process_exit_before_socket_cleanup(self):
        with tempfile.TemporaryDirectory() as scratch:
            runs = Path(scratch) / "runs"
            root = create_run(runs)
            events = []

            class FakeServer:
                socket = root / "tmux.sock"
                server_identity = {"pid": 100, "start": 1000}

                def __init__(self, given):
                    assert given == root

                def start(self, command):
                    assert "--unshare-pid" in command
                    (root / "home/probe.done").write_text("done\n")

                def capture(self):
                    return "synthetic screen"

                def kill(self):
                    events.append("kill")

                def remove_stale_socket(self):
                    events.append("remove")
                    return {"removed": True, "server_exited": True}

            inventory = {"processes": [FakeServer.server_identity], "namespace_inits": [],
                         "scan_complete": True, "errors": []}

            def remaining(given):
                assert given is inventory
                events.append("poll")
                processes = [FakeServer.server_identity] if events.count("poll") == 1 else []
                return {"processes": processes, "scan_complete": True, "errors": []}

            with patch.object(live, "create_run", return_value=root), \
                    patch.object(live, "RunTmux", FakeServer), \
                    patch.object(live, "cli_binaries", return_value={}), \
                    patch.object(live, "owned_processes", return_value=inventory), \
                    patch.object(live, "remaining_processes", side_effect=remaining), \
                    patch.object(live.socket, "socket") as socket_factory, patch.object(live.time, "sleep"):
                socket_factory.return_value.accept.return_value = (MagicMock(), None)
                result = live.run_t0(runs_root=runs)
            self.assertEqual(events, ["kill", "poll", "poll", "remove"])
            self.assertEqual(result["test"], "T0")
            self.assertEqual(result["facts"]["cleanup"], "pass")
            self.assertNotIn("error", result)


if __name__ == "__main__":
    unittest.main()
