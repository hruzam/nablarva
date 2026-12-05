"""Doorbell tests: temporary files and one isolated synthetic tmux server only."""
import json
import os
from pathlib import Path
import shlex
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "doorbell.sh"
FAKE = SCRIPT.parents[1] / "panewake" / "tests" / "fake_prompt.py"


def clean_env(root):
    env = {k: v for k, v in os.environ.items()
           if k not in ("TMUX", "BASH_ENV") and not k.startswith("DOORBELL_")}
    env["TMUX_TMPDIR"] = str(root)
    return env


class DoorbellTest(unittest.TestCase):
    def test_baseline_exclusions_and_one_stable_notice(self):
        with tempfile.TemporaryDirectory(prefix="doorbell-") as work:
            root = Path(work)
            bed, fork = root / "bed [literal]", root / "fork"
            (bed / "_bus").mkdir(parents=True)
            (bed / "raw").mkdir()
            fork.mkdir()
            state = root / "private" / "state"
            old = bed / "_bus" / "old.md"
            old.write_text("original")
            env = dict(clean_env(root), DOORBELL_BED=str(bed), DOORBELL_FORK=str(fork),
                       DOORBELL_STATE=str(state), DOORBELL_MAX="0")

            def run(*args, maximum="0"):
                return subprocess.run(["bash", str(SCRIPT), *args],
                                      env=dict(env, DOORBELL_MAX=maximum),
                                      capture_output=True, text=True, timeout=12)

            initial = run("fresh")
            self.assertEqual(initial.returncode, 3, initial.stderr)
            self.assertIn("nothing changed", initial.stdout)
            self.assertEqual(stat.S_IMODE(state.stat().st_mode), 0o600)
            baseline = state.read_bytes()
            (bed / "raw" / "pokes.log.md").write_text("own log")
            (fork / "pokes.fork.log.md").write_text("own fork log")
            (fork / "call.call.out").write_text("own call output")
            self.assertEqual(run().returncode, 3)
            self.assertEqual(state.read_bytes(), baseline)

            old.unlink()
            secret_content = "file-content-must-not-be-reported"
            (bed / "_bus" / "new.md").write_text(secret_content)
            notice = run(maximum="8")
            self.assertEqual(notice.returncode, 0, notice.stderr)
            self.assertEqual(notice.stdout.count("[doorbell]"), 1)
            self.assertIn("new or changed: _bus/new.md", notice.stdout)
            self.assertIn("removed: _bus/old.md", notice.stdout)
            self.assertNotIn(secret_content, notice.stdout + notice.stderr + state.read_text())
            self.assertNotEqual(state.read_bytes(), baseline)
            self.assertEqual(run().returncode, 3)

    def test_custom_watch_notice_and_argument_precedence(self):
        with tempfile.TemporaryDirectory(prefix="doorbell-") as work:
            root = Path(work)
            bed = root / "bed"
            watched = bed / "chosen"
            watched.mkdir(parents=True)
            (bed / "_bus").mkdir()
            state, notice = root / "private" / "state", root / "notice.txt"
            env = dict(clean_env(root), DOORBELL_BED=str(root / "wrong-bed"))
            args = ["--bed", str(bed), "--watch", "chosen", "--exclude", "chosen/skip*",
                    "--state", str(state), "--notice", str(notice), "--action", "notice",
                    "--interval", "0.01", "--stable", "0", "--timeout", "0"]

            def run(*extra):
                return subprocess.run(["bash", str(SCRIPT), *args, *extra], env=env,
                                      capture_output=True, text=True, timeout=8)

            self.assertEqual(run("fresh").returncode, 3)  # CLI bed wins; no fork needed.
            (bed / "_bus" / "outside-watch.md").write_text("outside")
            (watched / "skip-log.md").write_text("excluded")
            self.assertEqual(run().returncode, 3)
            (watched / "ready.md").write_text("never expose this content")
            result = run()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("chosen/ready.md", notice.read_text())
            self.assertNotIn("never expose this content", notice.read_text())
            self.assertNotIn("outside-watch", notice.read_text())
            self.assertEqual(stat.S_IMODE(notice.stat().st_mode), 0o600)
            self.assertEqual(run().returncode, 3)
            for extra in [("--timeout", "bad"), ("--interval", "0"),
                          ("--stable", "-1"), ("--action", "panewake"),
                          ("--action", "panewake", "--pane", "wrong"), ("--bed",)]:
                with self.subTest(extra=extra):
                    self.assertEqual(run(*extra).returncode, 2)

    @unittest.skipUnless(shutil.which("tmux"), "requires tmux for the private-server hand-off")
    def test_panewake_handoff_on_named_private_server(self):
        with tempfile.TemporaryDirectory(prefix="db-") as work:
            root = Path(work)
            socket = root / "s"
            bed = root / "bed"
            (bed / "_bus").mkdir(parents=True)
            state = root / "private" / "state"
            record = root / "record.txt"
            env = clean_env(root)

            def tmux(*args):
                return subprocess.run(["tmux", "-S", str(socket), *args], env=env,
                                      capture_output=True, text=True, check=True).stdout

            def run(*args):
                return subprocess.run(["bash", str(SCRIPT), "--bed", str(bed), "--state", str(state),
                                       "--stable", "0", "--timeout", "0", *args], env=env,
                                      capture_output=True, text=True, timeout=12)

            try:
                command = shlex.join([sys.executable, str(FAKE), "--record", str(record)])
                tmux("-f", "/dev/null", "new-session", "-d", "-x", "80", "-y", "12",
                     "-s", "test", "-n", "fake", command)
                pane = tmux("display-message", "-p", "-t", "test", "#{pane_id}").strip()
                end = time.monotonic() + 8
                while "─" not in tmux("capture-pane", "-p", "-t", pane):
                    self.assertLess(time.monotonic(), end, "fake prompt did not draw")
                    time.sleep(0.1)
                self.assertEqual(run("fresh").returncode, 3)
                (bed / "_bus" / "ready.md").write_text("content stays private")
                armed = run("--action", "panewake", "--pane", pane, "--socket", str(socket),
                            "--line", "doorbell handoff")
                self.assertEqual(armed.returncode, 0, armed.stderr)
                timers = list((state.parent / "panewake").glob("*.json"))
                self.assertEqual(len(timers), 1)
                end = time.monotonic() + 20
                while True:
                    timer = json.loads(timers[0].read_text())
                    if timer["status"] in ("delivered", "not delivered", "cancelled"):
                        break
                    self.assertLess(time.monotonic(), end, "private timer did not finish")
                    time.sleep(0.1)
                self.assertEqual(timer["status"], "delivered")
                self.assertEqual(timer["socket"], str(socket))
                self.assertEqual(timer["pane"], pane)
                self.assertEqual(record.read_text().splitlines(),
                                 [f'[timer {timer["id"]}] doorbell handoff'])
                self.assertIn("_bus/ready.md", (state.parent / "notice.txt").read_text())
            finally:
                for path in (state.parent / "panewake").glob("*.json"):
                    timer = json.loads(path.read_text())
                    pid = timer.get("pid")
                    if pid:
                        try:
                            cmd = Path(f"/proc/{pid}/cmdline").read_bytes()
                            if str(state.parent / "panewake").encode() in cmd:
                                os.kill(pid, signal.SIGTERM)
                        except (FileNotFoundError, ProcessLookupError):
                            pass
                subprocess.run(["tmux", "-S", str(socket), "kill-server"], env=env,
                               capture_output=True)


if __name__ == "__main__":
    unittest.main()
