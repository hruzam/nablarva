"""Daily live-run cap, offline: a temporary folder stands in for the private runs root."""
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import support  # noqa: F401  (sys.path)
from relaytest import cap
from relaytest.cap import CapReached, count_today, reserve_run

NOON = datetime(2026, 11, 29, 12, 0, tzinfo=timezone.utc)


class Cap(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.root = Path(self._scratch.name)
        self.ledger = self.root / cap.LEDGER_NAME

    def tearDown(self):
        self._scratch.cleanup()

    def test_first_run_is_one_and_ledger_is_private(self):
        self.assertEqual(reserve_run(self.root, now=NOON), 1)
        self.assertEqual(stat.S_IMODE(self.ledger.stat().st_mode), 0o600)
        self.assertEqual(self.ledger.read_text(), "2026-11-29T12:00:00.000000Z\n")

    def test_twenty_runs_then_refused_without_charge(self):
        for expected in range(1, 21):
            self.assertEqual(reserve_run(self.root, now=NOON), expected)
        with self.assertRaises(CapReached):
            reserve_run(self.root, now=NOON)
        self.assertEqual(len(self.ledger.read_text().splitlines()), 20)
        self.assertEqual(count_today(self.root, now=NOON), 20)

    def test_a_new_utc_day_starts_from_zero(self):
        for _ in range(20):
            reserve_run(self.root, now=NOON - timedelta(days=1))
        self.assertEqual(reserve_run(self.root, now=NOON), 1)

    def test_day_boundary_is_utc_not_local(self):
        late = datetime(2026, 11, 29, 23, 30, tzinfo=timezone(timedelta(hours=-2)))  # 01:30 UTC on the 30th
        reserve_run(self.root, now=NOON)
        self.assertEqual(reserve_run(self.root, now=late), 1)

    def test_unreadable_lines_count_against_today(self):
        self.ledger.write_text("garbage\n2026-11-28T10:00:00Z\n")
        self.assertEqual(reserve_run(self.root, limit=2, now=NOON), 2)
        with self.assertRaises(CapReached):
            reserve_run(self.root, limit=2, now=NOON)

    def test_missing_final_newline_is_repaired(self):
        self.ledger.write_text("2026-11-29T01:00:00Z")
        self.assertEqual(reserve_run(self.root, now=NOON), 2)
        self.assertEqual(len(self.ledger.read_text().splitlines()), 2)

    def test_limit_zero_refuses(self):
        with self.assertRaises(CapReached):
            reserve_run(self.root, limit=0, now=NOON)
        self.assertEqual(self.ledger.read_text(), "")

    def test_bad_limits_and_clocks_are_rejected(self):
        for bad in (-1, True, 2.5, "20"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                reserve_run(self.root, limit=bad, now=NOON)
        with self.assertRaises(ValueError):
            reserve_run(self.root, now=datetime(2026, 11, 29, 12, 0))  # naive

    def test_missing_runs_root_is_not_created(self):
        absent = self.root / "absent"
        with self.assertRaises(FileNotFoundError):
            reserve_run(absent, now=NOON)
        self.assertFalse(absent.exists())

    def test_symlinked_ledger_is_refused(self):
        target = self.root / "elsewhere"
        target.write_text("")
        self.ledger.symlink_to(target)
        with self.assertRaises(OSError):
            reserve_run(self.root, now=NOON)
        self.assertEqual(target.read_text(), "")

    def test_count_today_without_ledger_is_zero(self):
        self.assertEqual(count_today(self.root, now=NOON), 0)
        self.assertFalse(self.ledger.exists())

    def test_parallel_launchers_cannot_overspend(self):
        script = ("import sys; sys.path.insert(0, sys.argv[1]);"
                  "from relaytest.cap import reserve_run, CapReached\n"
                  "try:\n    reserve_run(sys.argv[2], limit=3); print('charged')\n"
                  "except CapReached:\n    print('refused')\n")
        workers = [subprocess.Popen([sys.executable, "-c", script, str(support.TOOL_ROOT), str(self.root)],
                                    stdout=subprocess.PIPE, text=True) for _ in range(8)]
        outcomes = [worker.communicate(timeout=30)[0].strip() for worker in workers]
        self.assertEqual(sorted(outcomes), ["charged"] * 3 + ["refused"] * 5)
        self.assertEqual(len(self.ledger.read_text().splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
