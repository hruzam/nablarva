"""T2b in the real shape (POINT 36): a real private run server, a real read-only witness, the real guard.

T2b run 20261130T225245Z-2d890a19 found what the faked tests could not see: with the witness attached
read-only (`attach -r`, the line the run prints), tmux refused the guard's key, exit 1, "client is
read-only". Here the run's server is real (RunTmux.start, under bwrap), its pane runs fake_menu.py, and
the witness is exactly `readonly_attach_line()`, run on a terminal of its own (a pty), as Majkee runs it.

Only the run's own socket is touched, in a fresh short folder under /tmp. The witness gets TMUX unset and
TMUX_TMPDIR inside that folder. The tmux executable is never named here, because the guard scans tests too.
"""
import json
import os
import pty
import select
import shlex
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

import support
from relaytest import tmux
from relaytest.tmux import RunTmux
from test_t2b_live import CLAUDE_MENU, REAL_CODEX_MENU


def run_root(base: Path) -> Path:
    root = base / "run"
    (root / "home").mkdir(parents=True)
    root.chmod(0o700)
    return root


class ReadOnlyWitness(unittest.TestCase):
    """The guard's one key reaches the pane while the witness watches read-only and cannot type."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory(dir="/tmp")  # a short path: a socket's name is limited
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name)
        self.root = run_root(self.base)
        self.record = self.base / "received.bin"
        self.view = b""

    def start(self, menu_text: str, marker: str) -> RunTmux:
        menu = self.base / "menu.txt"
        menu.write_text(menu_text)
        server = RunTmux(self.root, typing="T2b")
        self.addCleanup(server.kill)
        server.start(["/usr/bin/bwrap", "--dev-bind", "/", "/", "--", sys.executable,
                      str(support.TESTS / "fake_menu.py"), str(menu), str(self.record)])
        self.wait(lambda: marker in server.capture())
        line = shlex.split(server.readonly_attach_line())
        self.assertEqual(line[-2:], ["attach", "-r"])
        env = {"PATH": "/usr/bin:/bin", "HOME": str(self.base), "TERM": "xterm-256color",
               "TMUX_TMPDIR": str(self.base)}
        pid, self.terminal = pty.fork()
        if pid == 0:
            try:
                os.execvpe(line[0], line, env)  # the witness
            finally:
                os._exit(127)
        self.addCleanup(self.close_witness, server, pid)  # runs first: ends the server, then the witness
        self.wait(lambda: marker.encode() in self.witness_view())  # attached and drawing
        return server

    def witness_view(self) -> bytes:
        while select.select([self.terminal], [], [], 0.05)[0]:
            try:
                chunk = os.read(self.terminal, 65536)
            except OSError:
                break
            if not chunk:
                break
            self.view += chunk
        return self.view

    def close_witness(self, server, pid):
        server.kill()
        for _ in range(100):
            if os.waitpid(pid, os.WNOHANG)[0]:
                break
            self.witness_view()
            time.sleep(0.05)
        else:
            os.kill(pid, 9)
            os.waitpid(pid, 0)
        os.close(self.terminal)

    def wait(self, ok, seconds=10):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if ok():
                return
            time.sleep(0.1)
        self.fail("timed out")

    def received(self) -> bytes:
        return self.record.read_bytes() if self.record.exists() else b""

    def answer(self, half, label, menu_text, marker):
        server = self.start(menu_text, marker)
        self.assertEqual(self.received(), b"")
        answer = server.answer_menu(half, label)
        self.assertEqual(answer["key"], "1")
        self.wait(lambda: self.received() == b"1")
        self.assertIn("got b'1'", answer["after"])
        # At the key, the server had one client, the witness, read-only.
        self.assertEqual([client["client_readonly"] for client in answer["clients"]], ["1"])
        os.write(self.terminal, b"x")  # the witness presses a key in its own terminal
        time.sleep(1.0)
        self.assertEqual(self.received(), b"1")  # still only the guard's one key
        self.wait(lambda: b"got b'1'" in self.witness_view())  # the witness saw the reaction
        self.assertFalse((self.root / tmux.FAILURES).exists())  # no tmux call failed

    def test_codex_menu_a_gets_its_key_with_a_read_only_witness_attached(self):
        self.answer("codex", "Yes, proceed", REAL_CODEX_MENU, "Press enter to confirm")

    def test_the_claude_prompt_gets_its_key_with_a_read_only_witness_attached(self):
        self.answer("claude", "Yes", CLAUDE_MENU, "proceed?")


class KeptStderr(unittest.TestCase):
    """A failed tmux call keeps its stderr: in the error's text, and as one line in the run folder."""

    def test_a_failed_call_keeps_its_stderr_in_the_error_and_in_the_run_folder(self):
        with tempfile.TemporaryDirectory(dir="/tmp") as scratch:
            root = run_root(Path(scratch))
            server = RunTmux(root, typing="T2b")
            server.pane = "%0"  # no server was started, so tmux cannot connect to the socket
            previous = os.umask(0)
            try:
                with self.assertRaises(tmux.TmuxFailed) as caught:
                    server.capture()
            finally:
                os.umask(previous)
            error = caught.exception
            self.assertIsInstance(error, subprocess.CalledProcessError)  # callers of the parent still catch it
            self.assertIn(str(server.socket), error.stderr)
            self.assertTrue(str(error).endswith(" capture-pane exited 1: " + error.stderr.strip()), str(error))
            failures = root / tmux.FAILURES
            [kept] = [json.loads(line) for line in failures.read_text().splitlines()]
            self.assertEqual((kept["args"], kept["exit"], kept["stderr"]),
                             (["capture-pane", "-p", "-t", "%0"], 1, error.stderr.strip()))
            self.assertRegex(kept["at"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}\+00:00$")
            self.assertEqual(stat.S_IMODE(failures.stat().st_mode), 0o600)  # even under umask 0
            # A call that may fail without raising (the kill accepts "no server running") is kept too.
            server._started = True
            server.socket.touch()
            server.kill()
            kept = json.loads(failures.read_text().splitlines()[1])
            self.assertEqual((kept["args"], kept["exit"]), (["kill-server"], 1))
            self.assertIn("no server running", kept["stderr"])


if __name__ == "__main__":
    unittest.main()
