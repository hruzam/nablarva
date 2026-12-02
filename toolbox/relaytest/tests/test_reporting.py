"""The runs.md row, written into a temporary file."""
import tempfile
import unittest
from pathlib import Path

import support  # noqa: F401  (sys.path)
from relaytest import reporting
from relaytest.reporting import append_run_row, format_row

SUMMARY = {  # the shape live.run_t0 builds
    "run_id": "20261129T120000Z-1a2b3c4d",
    "run_root": "/home/hruzam/.local/share/nablarva/relaytest/runs/20261129T120000Z-1a2b3c4d",
    "tool_commit": "c09bc38f0e1d2c3b4a5968778695a4b3c2d1e0f9",
    "tool_source_sha256": "ab" * 32,
    "cli_versions": {"codex": "codex-cli 0.170.0", "claude": "2.1.330 (Claude Code)"},
    "durations": {"probe": 1.204, "teardown": 0.311, "total": 1.62},
    "tokens": 0,
    "abstract_unix_sockets_visible": True,
    "facts": {"real_home_invisible": "pass", "tmux_unset": "pass", "cleanup": "pass"},
}

ROW = ("| 20261129T120000Z-1a2b3c4d | T0 | c09bc38f0e1d · src abababababab"
       " | codex: codex-cli 0.170.0 · claude: 2.1.330 (Claude Code)"
       " | real_home_invisible: pass · tmux_unset: pass · cleanup: pass"
       " | probe: 1.204 · teardown: 0.311 · total: 1.62 | 0"
       " | host abstract sockets visible inside: yes |\n")


class Row(unittest.TestCase):
    def test_full_summary_row(self):
        self.assertEqual(format_row(SUMMARY), ROW)

    def test_row_has_as_many_cells_as_the_header(self):
        header = [line for line in reporting.HEADER.splitlines() if line.startswith("| run id")][0]
        self.assertEqual(format_row(SUMMARY).count(" | "), header.count(" | "))

    def test_pipes_and_newlines_cannot_break_the_table(self):
        row = format_row({**SUMMARY, "error": "TimeoutError: a | b\nsecond line"})
        self.assertIn("error: TimeoutError: a \\| b second line", row)
        self.assertEqual(row.count("\n"), 1)

    def test_errors_and_unknown_diagnostic_go_to_notes(self):
        row = format_row({**SUMMARY, "abstract_unix_sockets_visible": None, "cleanup_error": "boom"})
        self.assertIn("cleanup error: boom · host abstract sockets visible inside: unknown |", row)

    def test_sparse_summary_uses_dashes(self):
        self.assertEqual(format_row({"run_id": "r1"}), "| r1 | T0 | — | — | — | — | — | — |\n")

    def test_chosen_model_is_a_note(self):
        row = format_row({**SUMMARY, "model": "gpt-6.2-nano"})
        self.assertIn("| model: gpt-6.2-nano · host abstract sockets visible inside: yes |", row)
        self.assertEqual(format_row({**SUMMARY, "model": None}), ROW)

    def test_reasons_stay_out_of_the_row(self):
        # Reasons belong in summary.json; the runs.md row stays one compact line.
        reasons = {"read": "file read on line 3 | secret back on line 4"}
        self.assertEqual(format_row({**SUMMARY, "reasons": reasons}), ROW)

    def test_run_id_is_required(self):
        for bad in ({}, {"run_id": ""}, None):
            with self.assertRaises(ValueError):
                format_row(bad)


class Append(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.path = Path(self._scratch.name) / "runs.md"

    def tearDown(self):
        self._scratch.cleanup()

    def test_new_file_gets_header_then_rows(self):
        append_run_row(self.path, SUMMARY)
        append_run_row(self.path, {**SUMMARY, "run_id": "second"})
        text = self.path.read_text()
        self.assertTrue(text.startswith(reporting.HEADER))
        self.assertEqual(text.count("| run id |"), 1)
        self.assertEqual(text[len(reporting.HEADER):].splitlines(), [ROW.strip(), format_row(
            {**SUMMARY, "run_id": "second"}).strip()])

    def test_empty_existing_file_gets_the_header(self):
        self.path.write_text("")
        append_run_row(self.path, SUMMARY)
        self.assertEqual(self.path.read_text(), reporting.HEADER + ROW)

    def test_existing_text_without_final_newline_is_kept(self):
        self.path.write_text("# runs\n\n| run id |")
        append_run_row(self.path, SUMMARY)
        self.assertEqual(self.path.read_text(), "# runs\n\n| run id |\n" + ROW)

    def test_invalid_summary_leaves_no_file(self):
        with self.assertRaises(ValueError):
            append_run_row(self.path, {"facts": {}})
        self.assertFalse(self.path.exists())

    def test_symlink_is_refused(self):
        target = Path(self._scratch.name) / "elsewhere.md"
        target.write_text("")
        self.path.symlink_to(target)
        with self.assertRaises(OSError):
            append_run_row(self.path, SUMMARY)
        self.assertEqual(target.read_text(), "")


if __name__ == "__main__":
    unittest.main()
