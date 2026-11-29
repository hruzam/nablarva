"""POINT 05, Cartan: syscall contracts and command ordering, all calls mocked."""
import ctypes
import errno
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch

import support
from relaytest import landlock, sandbox


class ScopeSyscalls(unittest.TestCase):
    def test_abi_probe_is_null_zero_length_and_version_only(self):
        library = MagicMock()
        library.syscall.return_value = 7
        with patch.object(landlock, "_libc", return_value=library):
            self.assertEqual(landlock.abi_version(), 7)
        args = library.syscall.call_args.args
        self.assertEqual([x.value for x in args], [444, None, 0, 1])

    def test_verified_abi_prefix_has_only_the_two_scopes(self):
        self.assertEqual(ctypes.sizeof(landlock.Ruleset), 24)
        events = []
        library = MagicMock()

        def syscall(number, *args):
            if number.value == landlock.CREATE_RULESET:
                attributes = ctypes.cast(args[0], ctypes.POINTER(landlock.Ruleset)).contents
                self.assertEqual((attributes.handled_access_fs, attributes.handled_access_net,
                                  attributes.scoped), (0, 0, 3))
                events.append("create")
                return 55
            events.append("restrict")
            self.assertEqual(number.value, landlock.RESTRICT_SELF)
            return 0

        library.syscall.side_effect = syscall
        library.prctl.side_effect = lambda *args: events.append("no_new_privs") or 0
        with patch.object(landlock, "abi_version", return_value=7), \
                patch.object(landlock, "_libc", return_value=library), \
                patch.object(landlock.os, "close", side_effect=lambda fd: events.append("close")):
            self.assertTrue(landlock.enforce_scopes()["applied"])
        self.assertEqual(events, ["create", "no_new_privs", "restrict", "close"])

    def test_old_abi_never_executes_unscoped(self):
        with tempfile.TemporaryDirectory() as scratch:
            target = Path(scratch) / "scope.json"
            with patch.object(landlock, "abi_version", return_value=5), \
                    patch.object(landlock.os, "execvpe") as execute:
                with self.assertRaisesRegex(RuntimeError, "need 6"):
                    landlock.main(["exec", str(target), "--", "/bin/true"])
                execute.assert_not_called()
            self.assertFalse(target.exists())

    def test_failed_restriction_closes_fd_and_never_executes(self):
        library = MagicMock()
        library.syscall.side_effect = [55, -1]
        library.prctl.return_value = 0
        ctypes.set_errno(errno.EPERM)
        with patch.object(landlock, "abi_version", return_value=7), \
                patch.object(landlock, "_libc", return_value=library), \
                patch.object(landlock.os, "close") as close, \
                patch.object(landlock.os, "execvpe") as execute:
            with self.assertRaises(PermissionError):
                landlock.main(["exec", "/unused/scope.json", "--", "/bin/true"])
            close.assert_called_once_with(55)
            execute.assert_not_called()

    def test_exec_happens_only_after_evidence_and_enforcement(self):
        with tempfile.TemporaryDirectory() as scratch:
            target = Path(scratch) / "scope.json"
            with patch.object(landlock, "enforce_scopes", return_value={"applied": True}), \
                    patch.object(landlock.os, "execvpe") as execute:
                landlock.main(["exec", str(target), "--", "/bin/true"])
                self.assertIn('"applied": true', target.read_text())
                self.assertEqual(target.stat().st_mode & 0o777, 0o600)
                self.assertEqual(execute.call_args.args[:2], ("/bin/true", ["/bin/true"]))


class CanaryAndCommand(unittest.TestCase):
    def test_connection_is_measured_not_inferred_from_listing(self):
        with patch.object(landlock.socket, "socket") as factory:
            client = factory.return_value.__enter__.return_value
            client.connect.side_effect = PermissionError(errno.EPERM, "scoped")
            result = landlock.probe_canary("relaytest-fixture")
            self.assertFalse(result["reachable"])
            self.assertEqual(result["errno"], "EPERM")
            client.connect.assert_called_once_with("\0relaytest-fixture")

    def test_reachable_canary_is_recorded_honestly(self):
        with patch.object(landlock.socket, "socket"):
            self.assertTrue(landlock.probe_canary("relaytest-fixture")["reachable"])

    def test_non_canary_address_is_refused_before_connect(self):
        with patch.object(landlock.socket, "socket") as factory:
            with self.assertRaises(ValueError):
                landlock.probe_canary("unrelated-program")
            factory.assert_not_called()

    def test_scope_exec_is_inside_the_filesystem_sandbox(self):
        with tempfile.TemporaryDirectory() as scratch:
            command = sandbox.sandbox_command(Path(scratch), ["/bin/true"])
        boundary = command.index("--")
        subject = command[boundary + 1:]
        self.assertEqual(subject[:3], ["/usr/bin/python3", str(sandbox.SANDBOX_CODE / "landlock.py"), "exec"])
        self.assertEqual(subject[-2:], ["--", "/bin/true"])
        self.assertNotIn("--unshare-net", command)


if __name__ == "__main__":
    unittest.main()
