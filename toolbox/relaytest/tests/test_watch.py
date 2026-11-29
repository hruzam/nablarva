"""The save loop, with a fake suite runner and a fake clock: nothing is executed."""
import io
import os
import tempfile
import unittest
from pathlib import Path

import support  # noqa: F401  (sys.path)
from relaytest import watch
from relaytest.watch import snapshot, watch_tests


class Snapshot(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.tool = Path(self._scratch.name)
        (self.tool / "relaytest").mkdir()
        self.module = self.tool / "relaytest" / "a.py"
        self.module.write_text("x = 1\n")

    def tearDown(self):
        self._scratch.cleanup()

    def test_sees_add_change_and_delete(self):
        first = snapshot(self.tool)
        self.assertEqual(set(first), {"relaytest/a.py"})
        os.utime(self.module, ns=(1, 1))
        self.assertNotEqual(snapshot(self.tool), first)
        (self.tool / "b.json").write_text("{}")
        self.assertIn("b.json", snapshot(self.tool))
        self.module.unlink()
        self.assertNotIn("relaytest/a.py", snapshot(self.tool))

    def test_ignores_caches_and_editor_files(self):
        before = snapshot(self.tool)
        (self.tool / "relaytest" / "__pycache__").mkdir()
        (self.tool / "relaytest" / "__pycache__" / "a.cpython-314.pyc").write_bytes(b"")
        for name in ("a.py.swp", "a.py~", ".#a.py"):
            (self.tool / name).write_text("")
        self.assertEqual(snapshot(self.tool), before)


class Loop(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.repo = Path(self._scratch.name)
        self.tool = self.repo / watch.TOOL
        self.tool.mkdir(parents=True)
        self.source = self.tool / "m.py"
        self.source.write_text("x = 1\n")
        self.out = io.StringIO()

    def tearDown(self):
        self._scratch.cleanup()

    def test_runs_once_then_again_after_a_change(self):
        results = iter([1, 0])
        sleeps = []

        def fake_sleep(seconds):
            sleeps.append(seconds)
            if len(sleeps) == 2:  # a save lands during the second poll
                os.utime(self.source, ns=(10**9, 10**9))

        last = watch_tests(self.repo, 0.25, run=lambda: next(results), sleep=fake_sleep,
                           max_runs=2, out=self.out)
        self.assertEqual(last, 0)
        self.assertTrue(all(seconds == 0.25 for seconds in sleeps))
        self.assertIn("RED (exit 1)", self.out.getvalue())
        self.assertIn("green", self.out.getvalue())

    def test_no_change_means_no_rerun(self):
        calls = []

        def fake_sleep(_):
            if len(calls) == 1 and fake_sleep.polls == 5:
                raise KeyboardInterrupt
            fake_sleep.polls += 1
        fake_sleep.polls = 0

        last = watch_tests(self.repo, run=lambda: calls.append(1) or 0, sleep=fake_sleep, out=self.out)
        self.assertEqual((last, len(calls)), (0, 1))
        self.assertIn("stopped", self.out.getvalue())

    def test_interrupt_before_first_run_returns_130(self):
        def interrupted():
            raise KeyboardInterrupt
        self.assertEqual(watch_tests(self.repo, run=interrupted, out=self.out), 130)

    def test_bad_interval_and_missing_tool_folder(self):
        with self.assertRaises(ValueError):
            watch_tests(self.repo, 0, run=lambda: 0, out=self.out)
        with self.assertRaises(FileNotFoundError):
            watch_tests(self.repo / "elsewhere", run=lambda: 0, out=self.out)

    def test_command_matches_the_documented_offline_loop(self):
        command = watch.test_command()
        self.assertEqual(command[1:], ["-m", "unittest", "discover", "toolbox/relaytest/tests"])
        self.assertIn("python3 -m unittest discover toolbox/relaytest/tests",
                      (support.TOOL_ROOT / "README.md").read_text())


if __name__ == "__main__":
    unittest.main()
