"""panewake's tests. Every tmux call goes to a private server (-S a socket in a temp dir).

TMUX is removed and TMUX_TMPDIR points into the temp dir, so even a call that forgot -S could only
find an empty socket folder there, never the team's default server.
"""
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "panewake.py"
FAKE = HERE / "fake_prompt.py"
sys.path.insert(0, str(HERE.parent))
import panewake  # noqa: E402

CODEX_ROW = "\x1b[1m›\x1b[22m \x1b[2mAsk Codex to do anything\x1b[22m"


class Pure(unittest.TestCase):
    """No tmux: parsing and the input-row rule."""

    def test_durations_and_clock(self):
        self.assertEqual([panewake.duration(t) for t in ("2h", "30m", "1h30m", "45s")], [7200, 1800, 5400, 45])
        for bad in ("", "2x", "h", "30", "-5m", "1d"):
            with self.assertRaises(ValueError, msg=bad):
                panewake.duration(bad)
        now = panewake.datetime(2026, 11, 30, 14, 40, tzinfo=panewake.timezone.utc)
        self.assertEqual(panewake.deadline_at("16:45", now).isoformat(), "2026-11-30T16:45:00+00:00")
        for bad in ("14:40", "09:00", "24:00", "4:45", "16.45"):
            with self.assertRaises(ValueError, msg=bad):
                panewake.deadline_at(bad, now)

    def test_the_line_is_one_plain_line(self):
        self.assertEqual(panewake.check_line("Majkee is back? check STATUS"), "Majkee is back? check STATUS")
        for bad in ("", "   ", "two\nlines", "enter\r", "esc\x1b[2J", "tab\tx", "x" * (panewake.MAX_LINE + 1)):
            with self.assertRaises(ValueError, msg=repr(bad)):
                panewake.check_line(bad)

    def test_an_empty_codex_row_with_its_dim_placeholder(self):
        rows = panewake.rows_of("transcript\n" + CODEX_ROW + "\n\n  ? for shortcuts")
        self.assertIsNone(panewake.input_row_problem(rows, 2, 1))

    def test_an_empty_claude_row_between_rules(self):
        rows = panewake.rows_of("─────\n❯ \n─────\n  footer")
        self.assertIsNone(panewake.input_row_problem(rows, 2, 1))

    def test_rows_that_may_not_take_a_line(self):
        cases = {
            "typed text": ("❯ hello", 7, 0),
            "typed text, caret moved to the start": ("❯ hello", 2, 0),
            "caret past the start": ("❯ ", 3, 0),
            "no prompt on the caret's row": ("  ❯ ", 2, 0),
            "a picture of a prompt elsewhere": ("❯ \nplain row", 2, 1),
            "truecolor 2 is not dim": ("❯ \x1b[38;2;10;20;30mtyped", 2, 0),
            "a draft on the row below": ("❯ \n  second line of a draft", 2, 0),
            "caret below the screen": ("❯ ", 2, 5),
        }
        for name, (screen, x, y) in cases.items():
            with self.subTest(name):
                self.assertIsNotNone(panewake.input_row_problem(panewake.rows_of(screen), x, y))

    def test_dim_carries_across_rows_as_tmux_writes_it(self):
        rows = panewake.rows_of("\x1b[2mdim start\n❯ placeholder\x1b[22m")
        self.assertIsNone(panewake.input_row_problem(rows, 2, 1))

    def test_a_finished_timer_is_never_tried_again(self):
        with tempfile.TemporaryDirectory() as directory:
            for status in panewake.DONE + ("delivering",):  # delivering: another sleeper's, or a crashed one's
                with self.subTest(status), mock.patch.object(panewake.Tmux, "run") as run:
                    store = panewake.Store(Path(directory), "abc123")
                    store.write({"id": "abc123", "status": status, "deadline_epoch": 0, "socket": "/nowhere",
                                 "pane": "%1", "line": "x", "max_tries": 3, "retry": 1, "tries": 1})
                    panewake._sleep_and_try(store)
                    run.assert_not_called()
                    self.assertEqual(store.read()["status"], status)

    def test_the_claim_takes_only_an_armed_timer(self):
        # Another sleeper claims the timer while this one looks: under the lock it must find "delivering" and leave.
        with tempfile.TemporaryDirectory() as directory:
            store = panewake.Store(Path(directory), "abc123")
            store.write({"id": "abc123", "status": "armed", "deadline_epoch": 0, "socket": "/nowhere", "pane": "%1",
                         "line": "x", "max_tries": 3, "retry": 1, "tries": 0})

            def other_sleeper_claims(tmux, state):
                store.update(status="delivering")
                return None  # the pane looked ready to this sleeper too

            with mock.patch.object(panewake, "look", side_effect=other_sleeper_claims), \
                    mock.patch.object(panewake, "deliver") as deliver:
                panewake._sleep_and_try(store)
            deliver.assert_not_called()
            self.assertEqual(store.read()["status"], "delivering")
            self.assertIn("not armed: this sleeper exits and sends nothing", store.log_path.read_text())

    def test_the_read_back_needs_exactly_the_line_sent(self):
        line = "[timer abc123] wake up"
        fine = {"one row": ("❯ [timer abc123] wake up\n─────", 0),
                "a wrap inside a word": ("❯ [timer abc123] wa\n  ke up\n─────", 1),
                "a wrap at a space": ("❯ [timer abc123] wake\n  up\n─────", 1),
                "a dim suggestion after it": ("❯ [timer abc123] wake up\x1b[2m and more\x1b[22m\n─────", 0)}
        wrong = {"text typed after it": ("❯ [timer abc123] wake up and more\n─────", 0),
                 "text typed before it": ("❯ x[timer abc123] wake up\n─────", 0),
                 "text on the row below": ("❯ [timer abc123] wake up\n  hello\n─────", 0),
                 "a wrapped row with more": ("❯ [timer abc123] wake\n  up now\n─────", 1),
                 "only the prefix": ("❯ [timer abc123]\n─────", 0),
                 "no prompt": ("  [timer abc123] wake up\n─────", 0)}
        for name, (screen, y) in fine.items():
            with self.subTest(name):
                self.assertIsNone(panewake.readback_problem(panewake.rows_of(screen), y, line))
        for name, (screen, y) in wrong.items():
            with self.subTest(name):
                self.assertIsNotNone(panewake.readback_problem(panewake.rows_of(screen), y, line))

    def test_a_line_ending_in_a_semicolon_is_refused(self):
        self.assertEqual(panewake.check_line("a; b"), "a; b")
        for bad in ("wake;", "wake \\;", ";"):
            with self.assertRaises(ValueError, msg=bad):
                panewake.check_line(bad)
        with tempfile.TemporaryDirectory() as state, mock.patch.object(panewake.Tmux, "run") as run:
            self.assertEqual(panewake.main(["--state-dir", state, "arm", "--pane", "%1", "--in", "1m",
                                            "--line", "wake up;"]), 2)
            run.assert_not_called()

    def test_files_are_private_whatever_the_umask(self):
        with tempfile.TemporaryDirectory() as base:
            old = os.umask(0o277)  # would make a plain 0600 create read-only, and lets nothing in
            try:
                directory = panewake.state_dir(Path(base) / "state")
                store = panewake.Store(directory, "abc123")
                store.write({"id": "abc123", "status": "armed"}, new=True)
                store.update(status="armed")
                store.log("one line")
                with store.lock():
                    pass
            finally:
                os.umask(old)
            self.assertEqual(directory.stat().st_mode & 0o777, 0o700)
            for path in directory.iterdir():
                self.assertEqual((path.name, path.stat().st_mode & 0o777), (path.name, 0o600))
            self.assertEqual(sorted(p.name for p in directory.iterdir()), ["abc123.json", "abc123.lock", "abc123.log"])
            with self.assertRaises(FileExistsError):
                store.write({"id": "abc123"}, new=True)  # a new timer never overwrites one
            (directory / "abc123.log").chmod(0o644)
            store.log("again")
            self.assertEqual((directory / "abc123.log").stat().st_mode & 0o777, 0o600)

    def test_arm_refuses_bad_arguments_before_touching_tmux(self):
        with tempfile.TemporaryDirectory() as state:
            base = ["--state-dir", state, "arm", "--line", "x"]
            for extra in (["--pane", "78", "--in", "1m"], ["--pane", "%78"],
                          ["--pane", "%78", "--in", "1m", "--at", "23:59"], ["--pane", "%78", "--in", "25h"],
                          ["--pane", "%78", "--in", "1m", "--retry", "0s"],
                          ["--pane", "%78", "--in", "1m", "--max-tries", "0"]):
                with self.subTest(extra), mock.patch.object(panewake.Tmux, "run") as run:
                    self.assertEqual(panewake.main(base + extra), 2)
                    run.assert_not_called()


@unittest.skipUnless(shutil.which("tmux"), "tmux is not installed")
class PrivateServer(unittest.TestCase):
    """The real tool and a detached sleeper against a fake prompt on a private tmux server."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pw-"))  # short: a unix socket path must fit 108 bytes
        self.socket = str(self.tmp / "s")
        self.state = self.tmp / "state"
        self.record = self.tmp / "record.txt"
        self.env = {k: v for k, v in os.environ.items() if k != "TMUX"} | {"TMUX_TMPDIR": str(self.tmp)}
        self.addCleanup(self.cleanup)

    def cleanup(self):
        for path in self.state.glob("*.json") if self.state.exists() else []:
            state = json.loads(path.read_text())
            pid = state.get("pid")
            if pid and self._ours(pid):
                os.kill(pid, 15)
        subprocess.run(["tmux", "-S", self.socket, "kill-server"], env=self.env, capture_output=True)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _ours(self, pid):
        try:
            return str(self.state) in Path(f"/proc/{pid}/cmdline").read_bytes().decode(errors="replace")
        except OSError:
            return False

    def tmux(self, *args):
        return subprocess.run(["tmux", "-S", self.socket, *args], env=self.env, capture_output=True,
                              text=True, check=True).stdout

    def start(self, *fake):
        command = shlex.join([sys.executable, str(FAKE), "--record", str(self.record), *fake])
        # A named window, as the team's are: -n also turns tmux's automatic rename off for it.
        self.tmux("-f", "/dev/null", "new-session", "-d", "-x", "80", "-y", "12", "-s", "t", "-n", "seat", command)
        pane = self.tmux("display-message", "-p", "-t", "t", "#{pane_id}").strip()
        self.wait(lambda: "─" in self.tmux("capture-pane", "-p", "-t", pane), "the fake prompt to draw")
        return pane

    def wait(self, condition, what, timeout=30):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if condition():
                return
            time.sleep(0.2)
        self.fail(f"timed out waiting for {what}")

    def cli(self, *args):
        return subprocess.run([sys.executable, str(TOOL), "--state-dir", str(self.state), *args], env=self.env,
                              capture_output=True, text=True, timeout=30)

    def arm(self, pane, *extra, line="wake up"):
        done = self.cli("arm", "--pane", pane, "--socket", self.socket, "--line", line, *extra)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.split()[0]

    def status(self, ident):
        return json.loads((self.state / f"{ident}.json").read_text())

    def log(self, ident):
        return (self.state / f"{ident}.log").read_text()

    def settle(self, ident, timeout=40):
        """The final status, once the sleeper has also exited: nothing can follow it."""
        self.wait(lambda: self.status(ident)["status"] in panewake.DONE, f"timer {ident} to finish", timeout)
        pid = self.status(ident)["pid"]
        self.wait(lambda: not self._ours(pid), f"the sleeper of {ident} to exit", 10)
        return self.status(ident)["status"]

    def recorded(self):
        return self.record.read_text().splitlines() if self.record.exists() else []

    def test_delivers_once_to_an_idle_claude_prompt(self):
        pane = self.start()
        ident = self.arm(pane, "--in", "1s", "--retry", "1s", "--max-tries", "3")
        self.assertEqual(self.settle(ident), "delivered", self.log(ident))
        self.assertEqual(self.recorded(), [f"[timer {ident}] wake up"])
        log = self.log(ident)
        self.assertEqual((log.count("sent the line once"), log.count("one Enter sent")), (1, 1))
        self.assertEqual(self.cli("extend", ident, "30m").returncode, 1)  # finished: arm a new one

    def test_delivers_to_a_codex_prompt_with_its_dim_placeholder(self):
        pane = self.start("--prompt", "›", "--placeholder", "Ask Codex to do anything")
        ident = self.arm(pane, "--in", "1s", "--retry", "1s", "--max-tries", "3")
        self.assertEqual(self.settle(ident), "delivered", self.log(ident))
        self.assertEqual(self.recorded(), [f"[timer {ident}] wake up"])

    def refused(self, pane, reason, prepare=None):
        before = self.tmux("capture-pane", "-p", "-t", pane)
        ident = self.arm(pane, "--in", "1s", "--retry", "1s", "--max-tries", "2")
        if prepare:
            prepare(pane)
        self.assertEqual(self.settle(ident), "not delivered", self.log(ident))
        log = self.log(ident)
        self.assertIn(reason, log)
        self.assertNotIn("sent the line", log)
        self.assertEqual(self.recorded(), [])
        return before, ident

    def test_refuses_a_row_that_holds_text(self):
        pane = self.start("--draft", "half typed by the human")
        before, _ = self.refused(pane, "the caret is at column")
        self.assertEqual(self.tmux("capture-pane", "-p", "-t", pane), before)  # the draft is untouched

    def test_refuses_a_draft_whose_caret_is_at_the_start(self):
        pane = self.start("--draft", "a draft", "--caret-start")
        self.refused(pane, "the input row holds text")

    def test_refuses_a_pane_in_copy_mode(self):
        pane = self.start()
        self.refused(pane, "tmux mode", prepare=lambda p: self.tmux("copy-mode", "-t", p))

    def test_refuses_a_changing_screen(self):
        pane = self.start("--busy")
        self.refused(pane, "the screen changed between two reads")

    def test_refuses_a_pane_whose_program_was_replaced(self):
        pane = self.start()
        command = shlex.join([sys.executable, str(FAKE), "--record", str(self.record)])
        self.refused(pane, "not the pane that was armed",
                     prepare=lambda p: self.tmux("respawn-pane", "-k", "-t", p, command))

    def test_a_failed_read_back_sends_no_enter_and_no_second_line(self):
        pane = self.start("--swallow")
        ident = self.arm(pane, "--in", "1s", "--retry", "1s", "--max-tries", "3")
        self.assertEqual(self.settle(ident), "not delivered", self.log(ident))
        log = self.log(ident)
        self.assertEqual(log.count("sent the line once"), 1)
        self.assertIn("read-back failed", log)
        self.assertNotIn("one Enter sent", log)
        self.assertIn("no Enter sent", log)
        self.assertEqual(self.recorded(), [])
        self.assertEqual(self.status(ident)["tries"], 1)  # no further try after a send

    def test_cancel(self):
        pane = self.start()
        ident = self.arm(pane, "--in", "30s")
        pid = self.status(ident)["pid"]
        self.assertEqual(os.getsid(pid), pid)  # its own session: it outlives the shell that armed it
        self.assertEqual(self.cli("cancel", ident).returncode, 0)
        self.wait(lambda: not self._ours(pid), "the sleeper to exit", 10)
        self.assertEqual(self.status(ident)["status"], "cancelled")
        self.assertIn("cancelled; the sleeper exits, nothing typed", self.log(ident))
        self.assertEqual(self.cli("cancel", ident).returncode, 1)
        self.assertEqual(self.cli("extend", ident, "30m").returncode, 1)
        self.assertEqual(self.recorded(), [])

    def test_extend(self):
        pane = self.start()
        ident = self.arm(pane, "--in", "30s")
        before = self.status(ident)["deadline_epoch"]
        done = self.cli("extend", ident, "30m")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(self.status(ident)["deadline_epoch"] - before, 1800)
        self.assertIn("extended by 30m", self.log(ident))
        self.assertIn(ident, self.cli("list").stdout)
        self.assertEqual(self.cli("cancel", ident).returncode, 0)

    def test_an_extended_deadline_is_waited_for(self):
        pane = self.start()
        ident = self.arm(pane, "--in", "2s", "--retry", "1s", "--max-tries", "3")
        self.assertEqual(self.cli("extend", ident, "3s").returncode, 0)
        time.sleep(3)
        self.assertEqual((self.status(ident)["status"], self.recorded()), ("armed", []))  # not at the old time
        self.assertEqual(self.settle(ident), "delivered", self.log(ident))
        self.assertEqual(self.recorded(), [f"[timer {ident}] wake up"])

    def test_a_second_sleeper_on_the_same_id_sends_nothing(self):
        # @Assay's double send: a second `_sleep <id>` while the first waits. Twice, to meet the race both ways.
        pane = self.start()
        sent = []
        for _ in range(2):
            ident = self.arm(pane, "--in", "2s", "--retry", "1s", "--max-tries", "3")
            second = subprocess.Popen([sys.executable, str(TOOL), "--state-dir", str(self.state), "_sleep", ident],
                                      env=self.env, start_new_session=True, stdout=subprocess.DEVNULL,
                                      stderr=subprocess.DEVNULL)
            self.assertEqual(self.settle(ident), "delivered", self.log(ident))
            second.wait(timeout=30)
            log = self.log(ident)
            self.assertEqual(log.count("sent the line once"), 1, log)
            self.assertEqual(log.count("one Enter sent"), 1, log)
            self.assertIn("not armed: this sleeper exits and sends nothing", log)
            sent.append(f"[timer {ident}] wake up")
            self.assertEqual(self.recorded(), sent)

    def test_text_typed_into_the_gap_refuses_the_enter(self):
        pane = self.start("--extra", " and the human's words")
        ident = self.arm(pane, "--in", "1s", "--retry", "1s", "--max-tries", "3")
        self.assertEqual(self.settle(ident), "not delivered", self.log(ident))
        log = self.log(ident)
        self.assertIn("read-back failed: the input row does not hold exactly the line sent", log)
        self.assertNotIn("one Enter sent", log)
        self.assertEqual(self.recorded(), [])

    def test_a_long_line_that_wraps_is_read_back_whole(self):
        pane = self.start()
        line = "Majkee's break should be over now: read STATUS, then the newest POINT, then decide " * 2
        line = line.strip()
        ident = self.arm(pane, "--in", "1s", "--retry", "1s", "--max-tries", "3", line=line)
        self.assertEqual(self.settle(ident), "delivered", self.log(ident))
        self.assertEqual(self.recorded(), [f"[timer {ident}] {line}"])

    def test_the_sleeper_outlives_the_shell_that_armed_it(self):
        pane = self.start()
        arm = shlex.join([sys.executable, str(TOOL), "--state-dir", str(self.state), "arm", "--pane", pane,
                          "--socket", self.socket, "--in", "2s", "--line", "from a shell that is gone"])
        shell = subprocess.run(["sh", "-c", f"{arm}; exit 0"], env=self.env, capture_output=True, text=True,
                               timeout=30)
        ident = shell.stdout.split()[0]
        self.assertEqual(self.settle(ident), "delivered", self.log(ident))
        self.assertEqual(self.recorded(), [f"[timer {ident}] from a shell that is gone"])


if __name__ == "__main__":
    unittest.main()
