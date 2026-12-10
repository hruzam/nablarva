"""pane-view.sh against a private tmux server of its own (never the default server, never a live pane).

Fixture: session `work` has two panes side by side, TARGET (watched) and NEIGHBOR. Session `other` runs OTHER.
Each prints a counter. The viewer runs under a pseudo-terminal, as a person would run it, and is stopped with
SIGINT (Ctrl-C). Output stays in memory; nothing is saved.
Run:  python3 -m unittest -v test_pane_view   (needs tmux, bash, zsh, base64)
"""
import os
import pty
import re
import select
import shutil
import signal
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIEW = HERE / "pane-view.sh"
COUNTER = "i=0; while :; do echo {tag}-$i; i=$((i+1)); sleep 0.2; done"
FAKE_SSH = """#!/bin/sh
# fake ssh for tests: record argv, then run the remote command the way sshd would, in a zsh login-like shell.
printf '%s\\n' "$@" > "{log}"
for last; do :; done
exec zsh -c "$last" < /dev/null
"""


class PaneView(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp(prefix="pv-", dir="/tmp"))
        self.sock = str(self.base / "s")
        self.env = {k: v for k, v in os.environ.items() if k not in ("TMUX", "TMUX_PANE")}
        self.env["TERM"] = "xterm-256color"
        self.tm("new-session", "-d", "-s", "work", "-x", "120", "-y", "20", "bash", "-c", COUNTER.format(tag="TARGET"))
        self.target = self.tm("display", "-p", "-t", "work:0.0", "#{pane_id}").strip()
        self.neighbor = self.tm("split-window", "-t", "work", "-h", "-P", "-F", "#{pane_id}",
                                "bash", "-c", COUNTER.format(tag="NEIGHBOR")).strip()
        self.tm("new-session", "-d", "-s", "other", "-x", "80", "-y", "20", "bash", "-c", COUNTER.format(tag="OTHER"))
        time.sleep(0.6)

    def tearDown(self):
        subprocess.run(["tmux", "-S", self.sock, "kill-server"], env=self.env, capture_output=True)
        shutil.rmtree(self.base, ignore_errors=True)

    def tm(self, *args):
        return subprocess.run(["tmux", "-S", self.sock, "-f", "/dev/null", *args], env=self.env,
                              capture_output=True, text=True, check=True).stdout

    def view(self, *args, seconds=1.5, keys=None, env=None, cwd=None):
        """Run the viewer under a pty; optionally type keys; stop with SIGINT. Return (rc, output, stopped_by_us)."""
        pid, fd = pty.fork()
        if pid == 0:
            if cwd:
                os.chdir(cwd)
            os.execve("/usr/bin/bash", ["bash", str(VIEW), *args], env or self.env)
        out, end, done = b"", time.time() + seconds, None
        typed = False
        while time.time() < end:
            if keys and not typed and time.time() > end - seconds / 2:
                os.write(fd, keys)
                typed = True
            r, _, _ = select.select([fd], [], [], 0.1)
            if r:
                try:
                    out += os.read(fd, 65536)
                except OSError:
                    time.sleep(0.05)      # the pty closes when the viewer exits; its status is collected below
            p, status = os.waitpid(pid, os.WNOHANG)
            if p:
                done = status
                break
        stopped = done is None
        if stopped:
            os.write(fd, b"\x03")                 # a real Ctrl-C: the pty sends SIGINT to the whole foreground group
            done = self.reap(pid, fd)
        try:
            while True:
                r, _, _ = select.select([fd], [], [], 0.1)
                if not r:
                    break
                out += os.read(fd, 65536)
        except OSError:
            pass
        os.close(fd)
        return os.waitstatus_to_exitcode(done), out.decode(errors="replace"), stopped

    def reap(self, pid, fd, limit=5.0):
        """Wait for the viewer to exit after Ctrl-C, draining its output; fail instead of hanging."""
        end = time.time() + limit
        while time.time() < end:
            p, status = os.waitpid(pid, os.WNOHANG)
            if p:
                return status
            r, _, _ = select.select([fd], [], [], 0.1)
            if r:
                try:
                    os.read(fd, 65536)
                except OSError:
                    pass
        os.killpg(pid, signal.SIGKILL)
        os.waitpid(pid, 0)
        self.fail("viewer did not stop on Ctrl-C")

    def counters(self, text, tag):
        return [int(n) for n in re.findall(tag + r"-(\d+)", text)]

    # --- acceptance -------------------------------------------------------------------------------------------

    def test_live_output_of_the_selected_pane_only(self):
        rc, out, stopped = self.view("--local", "-S", self.sock, "-i", "0.2", self.target, seconds=2.0)
        self.assertTrue(stopped, out)
        self.assertEqual(rc, 0)
        seen = self.counters(out, "TARGET")
        self.assertGreater(len(set(seen)), 1, "expected the frame to update while watching")
        self.assertGreater(max(seen), min(seen))
        self.assertNotIn("NEIGHBOR-", out)       # the other pane of the same window
        self.assertNotIn("OTHER-", out)          # another session on the same server
        self.assertIn(f"{self.target}", out)     # header names the pane

    def test_viewer_input_is_ignored(self):
        rc, out, stopped = self.view("--local", "-S", self.sock, "-i", "0.2", self.target, seconds=2.0,
                                     keys=b"echo HACK\r\x1b[Aq")
        self.assertTrue(stopped, "a typed q or Enter must not end or change anything; only Ctrl-C stops")
        self.assertEqual(rc, 0)
        for pane in (self.target, self.neighbor):
            self.assertNotIn("HACK", self.tm("capture-pane", "-p", "-t", pane))
        self.assertEqual(self.tm("list-clients").strip(), "", "the viewer must not attach a tmux client")

    def test_disconnect_then_reconnect_to_the_same_running_pane(self):
        rc1, out1, _ = self.view("--local", "-S", self.sock, "-i", "0.2", self.target, seconds=1.2)
        self.assertEqual(rc1, 0)
        last1 = max(self.counters(out1, "TARGET"))
        self.assertEqual(self.tm("display", "-p", "-t", self.target, "#{pane_id} #{pane_dead}").split(),
                         [self.target, "0"], "the watched pane keeps running after the viewer stops")
        time.sleep(0.6)
        rc2, out2, _ = self.view("--local", "-S", self.sock, "-i", "0.2", self.target, seconds=1.2)
        self.assertEqual(rc2, 0)
        self.assertGreater(min(self.counters(out2, "TARGET")), last1 - 20)   # same pane, same running counter
        self.assertGreater(max(self.counters(out2, "TARGET")), last1)        # and it moved on meanwhile

    def test_missing_server_fails_clearly(self):
        rc, out, stopped = self.view("--local", "-S", str(self.base / "nope"), self.target, seconds=3)
        self.assertFalse(stopped)
        self.assertEqual(rc, 5)
        self.assertIn("tmux lookup failed", out)
        self.assertRegex(out, r"no server running|error connecting")   # tmux's own message is shown

    def test_missing_pane_fails_clearly(self):
        rc, out, stopped = self.view("--local", "-S", self.sock, "%999", seconds=3)
        self.assertFalse(stopped)
        self.assertEqual(rc, 3)
        self.assertIn("pane %999 not found", out)

    def test_pane_that_dies_while_watched_ends_the_view(self):
        pid, fd = pty.fork()
        if pid == 0:
            os.execve("/usr/bin/bash", ["bash", str(VIEW), "--local", "-S", self.sock, "-i", "0.2", self.target],
                      self.env)
        time.sleep(0.8)
        self.tm("kill-pane", "-t", self.target)
        out, end = b"", time.time() + 3
        status = None
        while time.time() < end:
            r, _, _ = select.select([fd], [], [], 0.1)
            if r:
                try:
                    out += os.read(fd, 65536)
                except OSError:
                    pass
            p, st = os.waitpid(pid, os.WNOHANG)
            if p:
                status = st
                break
        if status is None:
            os.killpg(pid, signal.SIGKILL)
            os.waitpid(pid, 0)
            self.fail("viewer kept running after its pane died")
        os.close(fd)
        self.assertEqual(os.waitstatus_to_exitcode(status), 3)
        self.assertIn(b"is gone", out)

    # --- baseline: why a separate viewer exists ---------------------------------------------------------------

    def test_baseline_native_read_only_attach_ignores_input_but_shows_the_neighbor(self):
        """`tmux attach -f read-only,ignore-size` is the native baseline. It drops typed input, but it shows the
        whole session window, so a neighbouring pane leaks. This is the requirement pane-view meets."""
        pid, fd = pty.fork()
        if pid == 0:
            os.execve("/usr/bin/tmux", ["tmux", "-S", self.sock, "attach", "-t", "=work", "-f", "read-only,ignore-size"],
                      self.env)
        out, end = b"", time.time() + 1.5
        while time.time() < end:
            r, _, _ = select.select([fd], [], [], 0.1)
            if r:
                try:
                    out += os.read(fd, 65536)
                except OSError:
                    break
        os.write(fd, b"echo HACK\r")
        time.sleep(0.4)
        os.kill(pid, signal.SIGKILL)
        os.waitpid(pid, 0)
        os.close(fd)
        self.assertIn(b"TARGET-", out)
        self.assertIn(b"NEIGHBOR-", out)                                   # the leak
        self.assertNotIn("HACK", self.tm("capture-pane", "-p", "-t", self.target))   # input really is ignored

    # --- contract ---------------------------------------------------------------------------------------------

    def test_target_and_mode_are_explicit(self):
        for args in (["--local", "work"], ["--local", "work:0.0"], ["--local"],
                     [self.target], ["--local", "--host", "office", self.target],
                     ["--host", "-oProxyCommand=x", self.target], ["--local", "-S", "rel/sock", self.target]):
            with self.subTest(args=args):
                r = subprocess.run(["bash", str(VIEW), *args], env=self.env, capture_output=True, text=True,
                                   stdin=subprocess.DEVNULL)
                self.assertEqual(r.returncode, 2, r.stderr)
                self.assertIn("usage:", r.stderr)

    def test_writes_no_files(self):
        home, cwd = self.base / "home", self.base / "cwd"
        home.mkdir(); cwd.mkdir()
        env = dict(self.env, HOME=str(home))
        rc, out, _ = self.view("--local", "-S", self.sock, "-i", "0.2", self.target, seconds=1.0, env=env, cwd=cwd)
        self.assertEqual(rc, 0)
        self.assertEqual(list(home.iterdir()) + list(cwd.iterdir()), [])

    def test_remote_part_uses_only_read_verbs(self):
        text = VIEW.read_text()
        remote = text.split("<<'EOS'", 1)[1].split("\nEOS", 1)[0]
        verbs = set(re.findall(r"\$\(t (\S+)", remote))   # every call has the form $(t <verb> ...)
        self.assertEqual(verbs, {"display", "capture-pane"})
        self.assertEqual(len(re.findall(r"\bt [a-z-]+ ", remote)), len(re.findall(r"\$\(t [a-z-]+ ", remote)))
        self.assertEqual(len(re.findall(r"(?:^|[{;(|&]\s*|\$\()tmux\b", remote, re.M)), 1)   # tmux runs only inside t()
        for word in ("send-keys", "attach", "pipe-pane", "set-option", "resize", "kill"):
            self.assertNotIn(word, remote)

    def test_ssh_route_is_strict_and_runs_under_a_zsh_login_shell(self):
        bindir = self.base / "bin"; bindir.mkdir()
        log = self.base / "ssh.args"
        fake = bindir / "ssh"
        fake.write_text(FAKE_SSH.format(log=log)); fake.chmod(0o755)
        env = dict(self.env, PATH=f"{bindir}:{self.env['PATH']}")
        rc, out, stopped = self.view("--host", "office", "-S", self.sock, "-i", "0.2", self.target,
                                     seconds=1.5, env=env)
        self.assertTrue(stopped, out)
        self.assertEqual(rc, 0)
        self.assertGreater(len(set(self.counters(out, "TARGET"))), 1)
        self.assertNotIn("NEIGHBOR-", out)
        argv = log.read_text().splitlines()
        self.assertEqual(argv[:6], ["-n", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes"])
        self.assertEqual(argv[6], "office")
        self.assertEqual(len(argv), 8, argv)     # one remote command string, nothing else


if __name__ == "__main__":
    unittest.main()
