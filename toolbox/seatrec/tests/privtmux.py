"""Helpers for piece 2's tests: one private tmux server per test (-S a socket in the test's temp dir).

Not a test module (discovery loads test*.py only). Builds on piece 1's test Base, which removes TMUX, points
TMUX_TMPDIR and SEATREC_STATE_DIR into the temp dir, and so keeps every call away from the team's servers and the
real seat records. All names, ids and paths are synthetic.
"""
import errno
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import time

import test_seatrec as t1

HERE = Path(__file__).resolve().parent
TOOL_DIR = HERE.parent
KIT_DIR = TOOL_DIR / "kit"
RELAY = TOOL_DIR / "relay.py"
REAL_TMUX = shutil.which("tmux")


class Server(t1.Base):
    """A private server and the waiting helpers. Subclasses make their own sessions."""

    def setUp(self):
        super().setUp()
        self.socket = str(self.tmp / "s")
        self.env["SHELL"] = "/bin/sh"  # the server's default-shell: never the operator's interactive shell
        self.addCleanup(self.kill_server)
        self.n = 0

    def kill_server(self):
        subprocess.run(["tmux", "-S", self.socket, "kill-server"], env=self.env, capture_output=True)

    def tmux(self, *args, check=True):
        p = subprocess.run(["tmux", "-S", self.socket, *args], env=self.env, capture_output=True, text=True,
                           timeout=10)
        if check and p.returncode:
            raise AssertionError("tmux %s: %s" % (args, p.stderr))
        return p.stdout.rstrip("\n")

    def fmt(self, target, f):
        return self.tmux("display-message", "-p", "-t", target, f, check=False)

    def command(self, pane):
        return self.fmt(pane, "#{pane_current_command}")

    def alive(self, pane):
        return pane in self.tmux("list-panes", "-a", "-F", "#{pane_id}", check=False).split()

    def dead_status(self, pane):
        """None while the pane's process runs; its exit status once dead (the window has remain-on-exit on)."""
        d, s = (self.fmt(pane, "#{pane_dead}\t#{pane_dead_status}").split("\t") + [""])[:2]
        return int(s) if d == "1" and s != "" else None

    def capture(self, pane):
        return self.tmux("capture-pane", "-p", "-t", pane, check=False).split("\n")

    def wait(self, cond, what, timeout=15):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if cond():
                return
            time.sleep(0.03)
        self.fail("timed out waiting for " + what)

    def in_cli(self, fifo, line, timeout=20):
        """Run one shell line inside the stand-in CLI (so its children descend from the bound pane_pid)."""
        self.n += 1
        done = self.tmp / ("done.%d" % self.n)
        full = "%s; echo $? > %s" % (line, shlex.quote(str(done)))
        end = time.monotonic() + timeout
        while True:
            try:
                fd = os.open(fifo, os.O_WRONLY | os.O_NONBLOCK)
                break
            except OSError as e:
                if e.errno != errno.ENXIO or time.monotonic() > end:
                    raise
                time.sleep(0.01)
        os.write(fd, (full + "\n").encode())
        os.close(fd)
        self.wait(lambda: done.exists() and done.read_text().strip() != "", "a line in the CLI", timeout)
        return int(done.read_text())

    def env_cmd(self, extra=None, **more):
        """argv prefix `env K=V ...` carrying the test's private places into a pane (panes get the server's env)."""
        e = {"SEATREC_STATE_DIR": str(self.state), "TMUX_TMPDIR": str(self.tmp), "SHELL": "/bin/sh",
             "PATH": self.env.get("PATH", "")}
        e.update(extra or {}, **more)
        return ["env"] + ["%s=%s" % kv for kv in e.items()]

    def relay_cmd(self, seat, gen, interval=0.3, extra_env=None):
        return self.env_cmd(extra_env) + [sys.executable, str(RELAY), seat, "--expect-gen", str(gen),
                                          "--interval", str(interval)]
