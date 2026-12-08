"""The kit's tests (kit/start-claude.sh, layout.sh, teardown.sh, statusline.sh) on a private tmux server.

SEATREC_TMUX_SOCKET points the kit at the test's own server (-S a socket in the temp dir); the server carries a
session named `sandbox` with windows `claude-sample` and `other`, so the kit's real checks run unchanged. The CLI is a
stand-in named claude on PATH. SEATREC_STATE_DIR and SEATREC_KIT_RUN point into the temp dir.
"""
import json
import os
import re
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import privtmux as pt  # noqa: E402
import test_seatrec as t1  # noqa: E402

w = t1.w


# The pane's process until its go-file says what to run: breaks the terminal as a CLI killed by a signal would
# (kit fix: start-claude.sh must run stty sane), then becomes start-claude.sh (exec) or runs it as a child.
LAUNCHER = """#!/bin/bash
stty -opost -isig
while [ ! -s "$1" ]; do sleep 0.02; done
read -r seat pane mode < "$1"
if [ "$mode" = child ]; then bash "$2" "$seat" "$pane"; echo "child-rc=$?"; exec sleep 600; fi
exec bash "$2" "$seat" "$pane"
"""

# A stand-in for the claude CLI. argv[0] becomes 'claude' (tmux reads pane_current_command from it); it notes what
# it was given and what it found at its start, then runs each line it is told, as Claude runs its status line and
# hooks (so every command it runs descends from it).
STANDIN = """#!/bin/bash
if [ "${1-}" = --version ]; then
  if [ -n "${STANDIN_VERSION_RC-}" ]; then echo "synthetic version failure"; exit "$STANDIN_VERSION_RC"; fi
  echo "0.0.0 (stand-in)"; exit 0
fi
if [ "${STANDIN_ARGV0-}" != claude ]; then export STANDIN_ARGV0=claude; exec -a claude /bin/bash "$0" "$@"; fi
printf '%s\\n' "$@" > "$STANDIN_DIR/args"
printf '%s' "${NO_COLOR-<unset>}" > "$STANDIN_DIR/no_color"
stty -a > "$STANDIN_DIR/stty" 2>&1
tmux -S "${TMUX%%,*}" display-message -p -t "$TMUX_PANE" '#{@seat_name} #{@seat_generation}' > "$STANDIN_DIR/seat_at_start"
echo $$ > "$STANDIN_DIR/pid"
while :; do
  IFS= read -r line < "$STANDIN_FIFO" || continue
  eval "$line"
done
"""


# The Codex sample's pane until its go-file, then a stand-in whose argv[0] is codex. The kit never starts it.
CODEX_LAUNCHER = """#!/bin/bash
while [ ! -e "$1" ]; do sleep 0.02; done
exec -a codex bash -c 'while :; do sleep 1; done'
"""


@unittest.skipUnless(pt.REAL_TMUX, "tmux is not installed")
class Kit(pt.Server):

    def setUp(self):
        super().setUp()
        self.run_dir = self.tmp / "run"
        self.standin = self.tmp / "standin"
        self.standin.mkdir()
        self.fifo = self.tmp / "standin.fifo"
        os.mkfifo(self.fifo)
        bin_ = self.tmp / "bin"
        bin_.mkdir()
        (bin_ / "claude").write_text(STANDIN)
        (bin_ / "claude").chmod(0o755)
        (self.tmp / "launch.sh").write_text(LAUNCHER)
        self.path = "%s:%s" % (bin_, self.env.get("PATH", ""))
        self.kenv = dict(self.env, SEATREC_TMUX_SOCKET=self.socket, SEATREC_KIT_RUN=str(self.run_dir))
        self.panes = {}
        for name in ("claude-sample", "other"):
            self.make_window(name)

    def pane_env(self, **extra):
        e = dict(PATH=self.path, SEATREC_TMUX_SOCKET=self.socket, SEATREC_KIT_RUN=str(self.run_dir),
                 STANDIN_DIR=str(self.standin), STANDIN_FIFO=str(self.fifo), SEATREC_KIT_REFRESH="30",
                 NO_COLOR="1")  # as a server's inherited environment may carry it (run 1)
        e.update(extra)
        return e

    def make_window(self, name, kit_dir=None, bytecode_env=False, launcher=None, **extra):
        """A window of session sandbox whose pane runs a launcher until its go-file. bytecode_env drops
        PYTHONDONTWRITEBYTECODE from the pane, so only the kit's own -B can keep bytecode away."""
        go = self.tmp / ("go.%s.%d" % (name, len(self.panes) + int(time.monotonic() * 1000)))
        cmd = self.env_cmd(self.pane_env(**extra))
        if bytecode_env:
            cmd = ["env", "-u", "PYTHONDONTWRITEBYTECODE"] + cmd[1:]
        cmd += ["bash", str(launcher or self.tmp / "launch.sh"), str(go),
                str((kit_dir or pt.KIT_DIR) / "start-claude.sh")]
        if not Path(self.socket).exists():
            self.tmux("-f", "/dev/null", "new-session", "-d", "-x", "100", "-y", "20", "-s", "sandbox",
                      "-n", name, *cmd)
            pane = self.fmt("=sandbox:" + name, "#{pane_id}")
        else:
            pane = self.tmux("new-window", "-d", "-P", "-F", "#{pane_id}", "-t", "=sandbox:", "-n", name, *cmd)
        self.wait(lambda: self.command(pane) == "bash", "the launcher in " + name)
        self.panes[name] = (pane, go)
        return pane

    def kit(self, script, *args, env=None, kit_dir=None):
        return subprocess.run(["bash", str((kit_dir or pt.KIT_DIR) / script), *args], env=env or self.kenv,
                              capture_output=True, text=True, timeout=60)

    def codex_window(self, **kw):
        """Window codex-sample: a pane whose launcher, on its go-file, becomes a stand-in named codex."""
        launcher = self.tmp / "codex-launch.sh"
        launcher.write_text(CODEX_LAUNCHER)
        pane = self.make_window("codex-sample", launcher=launcher, **kw)
        return pane, self.panes["codex-sample"][1]

    def tell(self, line, timeout=10):
        """One line to the stand-in, without waiting for it (for a line that ends the CLI)."""
        end = time.monotonic() + timeout
        while True:
            try:
                fd = os.open(self.fifo, os.O_WRONLY | os.O_NONBLOCK)
                break
            except OSError:
                if time.monotonic() > end:
                    raise
                time.sleep(0.01)
        os.write(fd, (line + "\n").encode())
        os.close(fd)

    def relay_pane(self, pane):
        ids = self.tmux("list-panes", "-t", pane, "-F", "#{pane_id}").split()
        others = [i for i in ids if i != pane]
        self.assertEqual(len(others), 1, ids)
        return others[0]

    def go(self, window, seat, pane, mode=""):
        self.panes[window][1].write_text("%s %s %s\n" % (seat, pane, mode))

    def screen(self, pane):
        return "\n".join(self.capture(pane))

    def start(self, seat="alpha"):
        pane = self.panes["claude-sample"][0]
        self.go("claude-sample", seat, pane)
        self.wait(lambda: self.command(pane) == "claude", "the stand-in CLI")
        self.wait(lambda: (self.standin / "pid").exists(), "the stand-in's start notes")
        return pane

    def pane_opts(self, pane):
        return self.tmux("show-options", "-p", "-t", pane)

    def assert_refused_and_untouched(self, pane, text):
        self.wait(lambda: "REFUSED" in self.screen(pane), "the refusal")
        self.assertIn(text, self.screen(pane))
        self.assertFalse(self.state.exists() and any(self.state.iterdir()), "a seat record was written")
        self.assertEqual(self.pane_opts(pane), "")
        self.assertFalse((self.run_dir / "alpha.settings.json").exists())
        self.assertTrue(self.alive(pane))  # the pane is handed back to a shell, never closed

    # -- start-claude.sh

    def test_refuses_a_wrong_pane(self):
        pane = self.panes["claude-sample"][0]
        self.go("claude-sample", "alpha", "%99")
        self.assert_refused_and_untouched(pane, "this is pane %s, not %%99" % pane)
        events = self.receipt()
        self.assertEqual([e[3] for e in events], ["begin", "REFUSED"])  # the refusal is the last line
        self.assertIn("this is pane %s, not %%99" % pane, events[-1][4])
        self.wait(lambda: self.command(pane) == "sh", "the shell it hands the pane to")

    def test_refuses_a_wrong_window(self):
        pane = self.panes["other"][0]
        self.go("other", "alpha", pane)
        self.assert_refused_and_untouched(pane, "not window claude-sample of session sandbox")

    def test_refuses_when_not_the_panes_own_process(self):
        pane = self.panes["claude-sample"][0]
        self.go("claude-sample", "alpha", pane, "child")
        self.wait(lambda: "child-rc=1" in self.screen(pane), "the child's refusal")
        self.assertIn("not pane %s's own process" % pane, self.screen(pane))
        self.assertFalse(self.state.exists() and any(self.state.iterdir()))
        self.assertEqual(self.pane_opts(pane), "")

    def test_binds_before_the_cli_and_a_publication_through_the_wrapper_is_accepted(self):
        pane = self.start()
        pane_pid = int(self.fmt(pane, "#{pane_pid}"))
        # bound before the CLI started; the CLI is the pane's own process
        self.assertEqual((self.standin / "seat_at_start").read_text().strip(), "alpha 1")
        self.assertEqual(int((self.standin / "pid").read_text()), pane_pid)
        rt = self.part("alpha", "runtime")
        self.assertEqual((rt["generation"], rt["pane_pid"], rt["cli"]), (1, pane_pid, "claude"))
        # stty sane ran first: the launcher's -opost -isig are gone
        stty = (self.standin / "stty").read_text().split()
        self.assertIn("opost", stty)
        self.assertIn("isig", stty)
        # exec claude --settings <rendered> --model sonnet --effort low --permission-mode manual
        settings_path = self.run_dir / "alpha.settings.json"
        self.assertEqual((self.standin / "args").read_text().split("\n")[:-1],
                         ["--settings", str(settings_path), "--model", "sonnet", "--effort", "low",
                          "--permission-mode", "manual"])
        self.assertEqual(settings_path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.run_dir.stat().st_mode & 0o777, 0o700)
        s = json.loads(settings_path.read_text())
        sl = s["statusLine"]
        argv = shlex.split(sl["command"])
        self.assertEqual(argv[:2], ["env", "SEATREC_STATE_DIR=%s" % self.state])  # the start's state dir, written in
        argv = argv[2:]
        self.assertEqual(argv[0], "bash")
        self.assertEqual(Path(argv[1]), pt.KIT_DIR / "statusline.sh")
        self.assertEqual(sl["refreshInterval"], 30)
        self.assertEqual(argv[2], str(2 * sl["refreshInterval"]))  # declared --refresh = 2R, refreshInterval = R
        self.assertTrue(os.path.isabs(argv[3]) and os.access(argv[3], os.X_OK), argv)
        hooks = {}
        for event, want in (("UserPromptSubmit", "working"), ("Stop", "idle"), ("PermissionRequest", "waiting"),
                            ("PostToolUse", "working")):
            cmd = s["hooks"][event][0]["hooks"][0]["command"]
            hv = shlex.split(cmd)
            self.assertEqual(hv[:2], ["env", "SEATREC_STATE_DIR=%s" % self.state])
            hv = hv[2:]
            self.assertEqual(hv[1], "-B", cmd)  # no bytecode where the kit runs
            hv = hv[:1] + hv[2:]
            self.assertTrue(os.path.isabs(hv[0]) and os.path.isabs(hv[1]), cmd)
            self.assertEqual((Path(hv[1]), hv[2:]), (pt.TOOL_DIR / "seatrec_write.py", ["hook", want]))
            hooks[event] = cmd
        self.assertNotIn("@", json.dumps(s))
        template = (pt.KIT_DIR / "claude.settings.template.json").read_text()
        self.assertNotIn("/home/", template)
        self.assertNotIn(str(Path.home()), template)

        # the status line, as Claude runs it: the kit wrapper in the foreground, inside the CLI
        data, out = self.tmp / "status.json", self.tmp / "status.out"
        data.write_text(t1.status_json())
        self.assertEqual(self.in_cli(self.fifo, "%s < %s > %s" % (sl["command"], shlex.quote(str(data)),
                                                                     shlex.quote(str(out)))), 0)
        self.assertEqual(out.read_text(), "Synthetic Model · low · ctx 12% · 00000000\n")
        rt = self.part("alpha", "runtime")
        self.assertEqual(rt["producers"]["statusline"]["refresh"], 60)
        self.assertEqual(rt["fields"]["model"]["value"], "Synthetic Model")
        self.assertEqual(rt["fields"]["native_id"]["value"], t1.SID_A)
        self.assertEqual(rt["fields"]["pane"]["value"], pane)
        # a hook, the same way
        hook_in = self.tmp / "hook.json"
        hook_in.write_text(json.dumps({"session_id": t1.SID_A, "hook_event_name": "UserPromptSubmit"}))
        self.assertEqual(self.in_cli(self.fifo, "%s < %s" % (hooks["UserPromptSubmit"], shlex.quote(str(hook_in)))), 0)
        self.assertEqual(self.part("alpha", "runtime")["fields"]["state"]["value"], "working")
        p = self.cli("read", "alpha", "--expect-gen", "1", "--json")
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertTrue(json.loads(p.stdout)["process"]["live"])
        # no tee dir at the start: none in the settings, no tee file anywhere
        self.assertNotIn("SEATREC_TEE_DIR", settings_path.read_text())
        self.assertNotIn("tee.py", json.dumps(s["hooks"]))
        self.assertEqual(list(self.tmp.rglob("inputs.jsonl")), [])

    # -- layout.sh and teardown.sh

    def snapshot(self, pane):
        win = self.fmt(pane, "#{window_id}")
        return {"panes": self.tmux("list-panes", "-t", win, "-F", "#{pane_id} #{pane_width}x#{pane_height}"),
                "pane_opts": self.pane_opts(pane),
                "win_opts": self.tmux("show-options", "-w", "-t", win),
                "win_size": self.fmt(win, "#{window_width}x#{window_height}"),
                "windows": self.tmux("list-windows", "-a", "-F", "#{session_name} #{window_id} #{window_name}"),
                "sessions": self.tmux("list-sessions", "-F", "#{session_name}")}

    def test_layout_then_teardown_leaves_panes_and_options_as_before(self):
        pane = self.panes["claude-sample"][0]
        before = self.snapshot(pane)
        self.start()
        self.assertIn("@seat_name alpha", self.pane_opts(pane))
        p = self.kit("layout.sh", "alpha", pane)
        self.assertEqual(p.returncode, 0, p.stderr)
        win = self.fmt(pane, "#{window_id}")
        panes = self.tmux("list-panes", "-t", win, "-F", "#{pane_id} #{pane_height} #{pane_top}").splitlines()
        self.assertEqual(len(panes), 2)
        rp, height, top = panes[1].split()
        self.assertEqual(height, "3")
        self.assertGreater(int(top), 0)  # under the Claude pane
        self.assertIn("relay.py alpha --expect-gen 1", self.fmt(rp, "#{pane_start_command}"))
        self.assertEqual(self.fmt(win, "#{pane_id}"), pane)  # the CLI kept the focus
        self.wait(lambda: "alpha gen 1" in self.screen(rp), "the relay's render")
        made = (self.run_dir / "kit.made").read_text().splitlines()
        self.assertEqual([l.split("\t")[0] for l in made], ["bound", "seatopt", "seatopt", "winsize", "paneopt", "pane"])
        # a second layout for the same pane is refused
        p = self.kit("layout.sh", "alpha", pane)
        self.assertEqual(p.returncode, 1)
        self.assertIn("already on record", p.stderr)
        # an operator resizes the window during the run (resize-window sets window-size to manual)
        self.tmux("resize-window", "-t", win, "-x", "70", "-y", "16")
        self.assertIn("window-size manual", self.tmux("show-options", "-w", "-t", win))
        p = self.kit("teardown.sh")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("resized back to 100x20", p.stdout)
        self.assertEqual(self.snapshot(pane), before)
        self.assertFalse((self.run_dir / "kit.made").exists())
        self.assertEqual(len(list(self.run_dir.glob("kit.made.undone.*"))), 1)
        self.assertEqual(self.command(pane), "claude")  # teardown never touches the CLI itself

    def test_layout_refuses_without_the_cli_or_the_seat(self):
        pane = self.panes["claude-sample"][0]
        p = self.kit("layout.sh", "alpha", pane)
        self.assertEqual(p.returncode, 1)
        self.assertIn("not claude", p.stderr)
        self.start()
        p = self.kit("layout.sh", "beta", pane)
        self.assertEqual(p.returncode, 1)
        self.assertIn("carries @seat_name 'alpha', not 'beta'", p.stderr)
        p = self.kit("layout.sh", "alpha", self.panes["other"][0])
        self.assertEqual(p.returncode, 1)
        self.assertIn("not window claude-sample", p.stderr)
        self.assertFalse((self.run_dir / "kit.made").read_text().count("pane\t"))
        self.assertEqual(len(self.tmux("list-panes", "-t", pane, "-F", "#{pane_id}").split()), 1)

    RECEIPT_RE = re.compile(r"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z) (\S+) (\S+) pid=\d+ ([^:]+): (.*)$")

    def receipt(self):
        """The start receipt as (time, seat, pane, event, detail), checked for format and order."""
        lines = (self.run_dir / "start-receipt.log").read_text().splitlines()
        events = []
        for line in lines:
            m = self.RECEIPT_RE.match(line)
            self.assertIsNotNone(m, line)
            events.append(m.groups())
        times = [e[0] for e in events]
        self.assertEqual(times, sorted(times))
        return events

    def test_the_start_receipt_orders_checks_bind_exec(self):
        pane = self.start()
        events = self.receipt()
        self.assertEqual([e[3] for e in events], ["begin", "checks passed", "bind", "env", "cli", "version", "permission", "exec"])
        self.assertTrue(all(e[1:3] == ("alpha", pane) for e in events))
        self.assertIn("pane %s pid %s" % (pane, self.fmt(pane, "#{pane_pid}")), events[1][4])
        self.assertIn("R 30s, declared 60s", events[1][4])
        self.assertTrue(events[2][4].startswith("rc 0, generation 1: bound alpha generation 1 to pane %s" % pane))
        self.assertEqual(events[3][4], "NO_COLOR unset for the CLI (it was set to '1')")
        self.assertEqual((self.standin / "no_color").read_text(), "<unset>")  # the CLI did not inherit it
        self.assertEqual(events[4][4], str(self.tmp / "bin" / "claude"))  # the stand-in's absolute path
        self.assertEqual(events[5][4], "0.0.0 (stand-in)")
        self.assertEqual(events[7][4], "exec claude --settings %s --model sonnet --effort low --permission-mode manual"
                         % (self.run_dir / "alpha.settings.json"))
        self.assertEqual((self.run_dir / "start-receipt.log").stat().st_mode & 0o777, 0o600)
        # the receipt's bind line comes before the CLI ran: the stand-in found the pane already bound
        self.assertEqual((self.standin / "seat_at_start").read_text().strip(), "alpha 1")

    def test_a_failed_version_look_is_written_and_the_start_goes_on(self):
        self.tmux("kill-window", "-t", self.panes["claude-sample"][0])
        self.make_window("claude-sample", STANDIN_VERSION_RC="3")
        self.start()
        events = self.receipt()
        self.assertEqual([e[3] for e in events], ["begin", "checks passed", "bind", "env", "cli", "version", "permission", "exec"])
        self.assertEqual(events[5][4], "failed (rc 3): synthetic version failure")

    def test_the_tee_keeps_every_producer_input_whole_and_in_order(self):
        tee_dir = self.tmp / "tee"
        self.tmux("kill-window", "-t", self.panes["claude-sample"][0])
        self.make_window("claude-sample", SEATREC_TEE_DIR=str(tee_dir))
        self.start()
        s = json.loads((self.run_dir / "alpha.settings.json").read_text())
        sl = s["statusLine"]["command"]
        hook = s["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        hv = shlex.split(hook)
        self.assertEqual(hv[:3], ["env", "SEATREC_STATE_DIR=%s" % self.state, "SEATREC_TEE_DIR=%s" % tee_dir])
        self.assertEqual((hv[4], Path(hv[5]), hv[6:]), ("-B", pt.KIT_DIR / "tee.py", ["hook", "hook", "working"]))
        inputs = [("statusline", t1.status_json(model="First")),
                  ("hook", json.dumps({"session_id": t1.SID_A, "hook_event_name": "UserPromptSubmit"},
                                      indent=1) + "\n"),  # several lines and a final newline: kept byte for byte
                  ("statusline", t1.status_json(model="Second") + "\n\n")]
        for i, (kind, raw) in enumerate(inputs):
            f = self.tmp / ("in.%d" % i)
            f.write_bytes(raw.encode())
            cmd = sl if kind == "statusline" else hook
            # the CLI's own variable gone: the rendered command alone carries the tee dir
            self.assertEqual(self.in_cli(self.fifo, "unset SEATREC_TEE_DIR; %s < %s > /dev/null"
                                         % (cmd, shlex.quote(str(f)))), 0)
        self.assertEqual(tee_dir.stat().st_mode & 0o777, 0o700)
        tee_file = tee_dir / "inputs.jsonl"
        self.assertEqual(tee_file.stat().st_mode & 0o777, 0o600)
        rows = [json.loads(l) for l in tee_file.read_text().splitlines()]
        self.assertEqual([(r["producer"], r["raw"]) for r in rows], inputs)
        self.assertEqual([r["args"] for r in rows], [["statusline", "--refresh", "60"], ["hook", "working"],
                                                     ["statusline", "--refresh", "60"]])
        for r in rows:
            self.assertRegex(r["at"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z$")
        self.assertEqual([r["at"] for r in rows], sorted(r["at"] for r in rows))
        # the same bytes went on to the glue, accepted
        rt = self.part("alpha", "runtime")
        self.assertEqual(rt["fields"]["model"]["value"], "Second")
        self.assertEqual(rt["fields"]["state"]["source"], "hook:UserPromptSubmit")

    def test_restart_in_the_same_pane_exit_respawn_start_again(self):
        pane = self.panes["claude-sample"][0]
        before = self.snapshot(pane)
        self.start()
        old_pid = self.fmt(pane, "#{pane_pid}")
        p = self.kit("layout.sh", "alpha", pane)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("remain-on-exit on", self.pane_opts(pane))
        rp = self.relay_pane(pane)
        self.wait(lambda: "alpha gen 1" in self.screen(rp), "the relay's render")
        # respawn refuses a live pane, a seat not recorded for the pane, and a pane outside the window
        p = self.kit("respawn.sh", "alpha", pane)
        self.assertEqual(p.returncode, 1)
        self.assertIn("is not dead", p.stderr)
        p = self.kit("respawn.sh", "beta", pane)
        self.assertEqual(p.returncode, 1)
        self.assertIn("not the pane the run folder recorded for seat beta", p.stderr)
        p = self.kit("respawn.sh", "alpha", self.panes["other"][0])
        self.assertEqual(p.returncode, 1)
        self.assertIn("not window claude-sample", p.stderr)
        self.assertEqual(self.fmt(pane, "#{pane_pid}"), old_pid)
        # /exit: the CLI ends, the pane is kept dead, the relay sees it and exits by itself
        self.tell("exit 0")
        self.wait(lambda: self.fmt(pane, "#{pane_dead}") == "1", "the dead pane kept")
        self.wait(lambda: not self.alive(rp), "the relay to exit", timeout=20)
        # respawn: the same pane, a shell, a new pane_pid; nothing bound
        p = self.kit("respawn.sh", "alpha", pane)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.wait(lambda: self.command(pane) == "sh", "the shell back in the pane")
        self.assertEqual(self.fmt(pane, "#{pane_dead}"), "0")
        self.assertNotEqual(self.fmt(pane, "#{pane_pid}"), old_pid)
        self.assertEqual(self.part("alpha", "runtime")["generation"], 1)
        # the start, typed again in that shell: a new binding, generation 2
        typed = " ".join(shlex.quote(a) for a in self.env_cmd(self.pane_env()) +
                         ["bash", str(pt.KIT_DIR / "start-claude.sh"), "alpha", pane])
        self.tmux("send-keys", "-t", pane, "-l", "exec " + typed)
        self.tmux("send-keys", "-t", pane, "Enter")
        self.wait(lambda: (self.standin / "seat_at_start").read_text().strip() == "alpha 2", "the second start")
        self.assertEqual([e[3] for e in self.receipt()], ["begin", "checks passed", "bind", "env", "cli", "version", "permission", "exec"] * 2)
        self.assertIn("generation 2", self.receipt()[-6][4])
        self.assertEqual(self.command(pane), "claude")
        self.assertEqual(self.part("alpha", "runtime")["prev_generation"], 1)
        p = self.cli("read", "alpha", "--expect-gen", "1", "--json")
        self.assertEqual(p.returncode, 3)
        self.assertIn("rebound", [u["word"] for u in json.loads(p.stdout)["unknowns"]])
        p = self.cli("read", "alpha", "--expect-gen", "2", "--json")
        self.assertNotIn("rebound", [u["word"] for u in json.loads(p.stdout)["unknowns"]])
        # layout again, for generation 2; then teardown leaves everything as before the first start
        p = self.kit("layout.sh", "alpha", pane)
        self.assertEqual(p.returncode, 0, p.stderr)
        rp2 = self.relay_pane(pane)
        self.assertIn("--expect-gen 2", self.fmt(rp2, "#{pane_start_command}"))
        self.wait(lambda: "alpha gen 2" in self.screen(rp2), "the second relay's render")
        p = self.kit("teardown.sh")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.snapshot(pane), before)

    def test_the_state_dir_given_at_the_start_is_where_the_record_lands(self):
        run_state, home = self.tmp / "runstate", self.tmp / "home"
        home.mkdir()
        self.tmux("kill-window", "-t", self.panes["claude-sample"][0])
        pane = self.make_window("claude-sample", SEATREC_STATE_DIR=str(run_state), HOME=str(home))
        self.start()
        self.assertTrue((run_state / "alpha.runtime").exists())
        env_file = self.tmp / "cli.env"
        self.assertEqual(self.in_cli(self.fifo, 'printf %%s "$SEATREC_STATE_DIR" > %s' % shlex.quote(str(env_file))), 0)
        self.assertEqual(env_file.read_text(), str(run_state))  # the CLI's own environment carries it
        sl = json.loads((self.run_dir / "alpha.settings.json").read_text())["statusLine"]["command"]
        data = self.tmp / "status.json"
        data.write_text(t1.status_json())
        # with the CLI's variable gone, the rendered command still names the directory
        self.assertEqual(self.in_cli(self.fifo, "unset SEATREC_STATE_DIR; %s < %s > /dev/null"
                                     % (sl, shlex.quote(str(data)))), 0)
        rt = w.read_part(str(run_state / "alpha.runtime"))
        self.assertEqual(rt["fields"]["model"]["value"], "Synthetic Model")
        self.assertEqual(rt["fields"]["native_id"]["value"], t1.SID_A)
        self.assertFalse(self.state.exists())  # the test's and the server's own directory: untouched
        self.assertEqual(list(home.iterdir()), [])  # the default ~/.local/state: never made
        # layout passes it to the relay (the server's environment names another directory, holding nothing)
        env = dict(self.kenv, SEATREC_STATE_DIR=str(run_state))
        p = self.kit("layout.sh", "alpha", pane, env=env)
        self.assertEqual(p.returncode, 0, p.stderr)
        rp = self.relay_pane(pane)
        self.wait(lambda: "alpha gen 1" in self.screen(rp), "the relay reading the given directory")
        self.assertFalse(self.state.exists())
        self.assertEqual(self.kit("teardown.sh", env=env).returncode, 0)

    def test_bind_sh_binds_a_codex_seat_and_teardown_restores_its_options(self):
        pane, go = self.codex_window()
        before = self.pane_opts(pane)
        p = self.kit("bind.sh", "codex-sample", self.panes["claude-sample"][0], "--cli", "codex")
        self.assertEqual(p.returncode, 1)
        self.assertIn("not window codex-sample", p.stderr)
        self.assertFalse(self.state.exists() and any(self.state.iterdir()))
        # bound while its CLI is not running; teardown restores the pane's options
        p = self.kit("bind.sh", "codex-sample", pane, "--cli", "codex")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("@seat_name codex-sample", self.pane_opts(pane))
        self.assertIsNotNone(self.part("codex-sample", "owned"))
        self.assertIsNone(self.part("codex-sample", "runtime"))  # piece 1: a Codex seat is an owned part only
        last = self.receipt()[-1]
        self.assertEqual((last[1], last[2], last[3]), ("codex-sample", pane, "bind.sh"))
        self.assertTrue(last[4].startswith("rc 0, generation 1, cli codex, pane %s" % pane), last[4])
        self.assertEqual([l.split("\t")[0] for l in (self.run_dir / "kit.made").read_text().splitlines()],
                         ["bound", "seatopt", "seatopt"])
        p = self.kit("teardown.sh")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.pane_opts(pane), before)
        # bound, then its CLI started (as the operator types it), then teardown: the CLI keeps running
        p = self.kit("bind.sh", "codex-sample", pane, "--cli", "codex")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("generation 2", self.receipt()[-1][4])
        go.touch()
        self.wait(lambda: self.command(pane) == "codex", "the codex stand-in")
        p = self.kit("bind.sh", "codex-sample", pane, "--cli", "codex")
        self.assertEqual(p.returncode, 1)
        self.assertIn("already runs codex", p.stderr)
        self.assertEqual(self.receipt()[-1][3], "REFUSED")
        p = self.kit("teardown.sh")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.pane_opts(pane), before)
        self.assertEqual(self.command(pane), "codex")

    def test_a_kit_sequence_leaves_no_bytecode_and_private_files(self):
        """The kit run from a copy of the tool without __pycache__, with PYTHONDONTWRITEBYTECODE removed from the
        panes, the server and the kit's own environment: any __pycache__ in the copy is the kit's."""
        tool = self.tmp / "tool"
        shutil.copytree(pt.TOOL_DIR, tool, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "tests"))
        kit_dir = tool / "kit"
        self.tmux("set-environment", "-g", "-u", "PYTHONDONTWRITEBYTECODE", check=False)
        env = {k: v for k, v in self.kenv.items() if k != "PYTHONDONTWRITEBYTECODE"}
        tee_dir = self.run_dir / "tee"
        self.tmux("kill-window", "-t", self.panes["claude-sample"][0])
        pane = self.make_window("claude-sample", kit_dir=kit_dir, bytecode_env=True, SEATREC_TEE_DIR=str(tee_dir))
        self.start()
        s = json.loads((self.run_dir / "alpha.settings.json").read_text())
        self.assertIn(str(kit_dir), s["statusLine"]["command"])
        data = self.tmp / "status.json"
        data.write_text(t1.status_json())
        hook_in = self.tmp / "hook.json"
        hook_in.write_text(json.dumps({"session_id": t1.SID_A, "hook_event_name": "Stop"}))
        self.assertEqual(self.in_cli(self.fifo, "%s < %s > /dev/null" % (s["statusLine"]["command"], data)), 0)
        self.assertEqual(self.in_cli(self.fifo, "%s < %s" % (s["hooks"]["Stop"][0]["hooks"][0]["command"], hook_in)), 0)
        self.assertEqual(self.part("alpha", "runtime")["fields"]["state"]["value"], "idle")
        p = self.kit("layout.sh", "alpha", pane, env=env, kit_dir=kit_dir)
        self.assertEqual(p.returncode, 0, p.stderr)
        rp = self.relay_pane(pane)
        self.wait(lambda: "alpha gen 1" in self.screen(rp), "the relay's render")
        cpane, _ = self.codex_window(kit_dir=kit_dir, bytecode_env=True)
        p = self.kit("bind.sh", "codex-sample", cpane, "--cli", "codex", env=env, kit_dir=kit_dir)
        self.assertEqual(p.returncode, 0, p.stderr)
        p = self.kit("teardown.sh", env=env, kit_dir=kit_dir)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual([str(x) for x in tool.rglob("__pycache__")] + [str(x) for x in tool.rglob("*.pyc")], [])
        # every file the kit wrote in the run folder is 0600, every folder 0700
        files = [f for f in self.run_dir.rglob("*") if f.is_file()]
        self.assertGreaterEqual(len(files), 4)  # settings, receipt, kit.made.undone.*, tee inputs
        for f in files:
            self.assertEqual(f.stat().st_mode & 0o777, 0o600, f)
        for d in [self.run_dir] + [d for d in self.run_dir.rglob("*") if d.is_dir()]:
            self.assertEqual(d.stat().st_mode & 0o777, 0o700, d)

    def test_the_kit_never_acts_without_its_session(self):
        env = dict(self.kenv, SEATREC_TMUX_SOCKET=str(self.tmp / "nothing-here"))
        for script, args in (("layout.sh", ["alpha", "%0"]), ("teardown.sh", [])):
            p = subprocess.run(["bash", str(pt.KIT_DIR / script), *args], env=env, capture_output=True, text=True,
                               timeout=30)
            self.assertEqual(p.returncode, 1, p.stderr)
            self.assertIn("REFUSED", p.stderr)
        env["SEATREC_TMUX_SOCKET"] = str(self.tmp / "default")
        p = subprocess.run(["bash", str(pt.KIT_DIR / "layout.sh"), "alpha", "%0"], env=env, capture_output=True,
                           text=True, timeout=30)
        self.assertIn("never the default server", p.stderr)


if __name__ == "__main__":
    unittest.main()
