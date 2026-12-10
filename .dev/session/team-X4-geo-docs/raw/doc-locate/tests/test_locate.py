"""doc-locate: scripts/locate.sh on synthetic documents in a temp dir. Run: python3 -m unittest -v test_locate"""
import subprocess
import tempfile
import unittest
from pathlib import Path

LOCATE = Path(__file__).resolve().parents[1] / "scripts/locate.sh"
DOC = """---
nav:
  - {at: "## Tools", read: wake}
---
# Kit

## Tools

- **pane-look** — read one pane · owner A · `before: typing`
  second line of the pane-look row
- **doorbell** — watch files · owner B

```sh
## not a heading inside a code block
- **pane-look** — not a row either
```

## Roster

- **live roster** — tmux listing
"""
DUP = "# D\n\n## A\n\n- **x** — one\n- **x** — two\n\n## A\n\ntext\n"


class Locate(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="doc-locate-"))
        self.doc = self.dir / "kit.md"
        self.doc.write_text(DOC)
        (self.dir / "dup.md").write_text(DUP)

    def run_(self, *args):
        return subprocess.run(["bash", str(LOCATE), *args], capture_output=True, text=True, cwd=self.dir)

    def test_one_string_locator_prints_exactly_the_row(self):
        r = self.run_('kit.md · ## Tools · row "pane-look"')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.splitlines(), ["- **pane-look** — read one pane · owner A · `before: typing`",
                                                 "  second line of the pane-look row"])

    def test_argument_form_and_section_only(self):
        r = self.run_("kit.md", "## Roster")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.splitlines()[0], "## Roster")
        self.assertIn("- **live roster** — tmux listing", r.stdout)
        self.assertNotIn("pane-look", r.stdout)

    def test_section_stops_at_next_h2_and_ignores_code_blocks(self):
        r = self.run_("kit.md", "## Tools")
        self.assertIn("## not a heading inside a code block", r.stdout)   # code content stays inside the section
        self.assertNotIn("## Roster", r.stdout)

    def test_row_inside_code_block_does_not_count(self):
        r = self.run_('kit.md · ## Tools · row "pane-look"')
        self.assertEqual(r.returncode, 0, "the fake row in the code block must not make the label ambiguous")

    def test_missing_or_ambiguous_prints_nothing_and_exits_3(self):
        for args in (['kit.md · ## Nope · row "x"'], ['kit.md · ## Tools · row "missing"'],
                     ["dup.md", "## A"], ['dup.md · ## A · row "x"'], ["nofile.md", "## A"]):
            with self.subTest(args=args):
                r = self.run_(*args)
                self.assertEqual((r.returncode, r.stdout), (3, ""), r.stderr)

    def test_h1_introduction_is_a_section(self):
        r = self.run_('kit.md · # Kit')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.splitlines()[0], "# Kit")
        self.assertNotIn("## Tools", r.stdout)

    def test_usage_errors_exit_2(self):
        for args in ([], ["kit.md", "Tools"], ["--check"], ["a", "## b", "c", "d"]):
            with self.subTest(args=args):
                self.assertEqual(self.run_(*args).returncode, 2)

    def test_check_reports_duplicates_and_passes_clean_docs(self):
        clean = self.run_("--check", "kit.md")
        self.assertEqual(clean.returncode, 0)
        bad = self.run_("--check", "dup.md")
        self.assertEqual(bad.returncode, 4)
        self.assertIn("duplicate H2: ## A", bad.stdout)
        self.assertIn("duplicate row label in ## A :: x", bad.stdout)

    def test_pointers_checks_every_written_locator(self):
        (self.dir / "brief.md").write_text(
            "# Brief\n\n## Refs\n\n- see `kit.md · ## Tools · row \"doorbell\"`\n"
            "- and `kit.md · ## Gone · row \"x\"`\n- template `<path> · ## <H2>` is skipped\n")
        r = self.run_("--pointers", "brief.md")
        self.assertEqual(r.returncode, 4)
        self.assertIn('ok    kit.md · ## Tools · row "doorbell"', r.stdout)
        self.assertIn('MISS  kit.md · ## Gone · row "x"', r.stdout)
        self.assertIn("pointers: 2 checked, 1 missing", r.stdout)

    def test_read_only(self):
        before = {p: p.read_bytes() for p in self.dir.iterdir()}
        self.run_('kit.md · ## Tools · row "doorbell"'); self.run_("--check", "dup.md")
        self.assertEqual({p: p.read_bytes() for p in self.dir.iterdir()}, before)


if __name__ == "__main__":
    unittest.main()
