"""The seam between the live side (dev-cartan) and the verdict (dev-trajectory).

If the probe changes what it lists or where evidence lands, these fail before a
live run does. Importing the live module starts nothing.
"""
import ast
import re
import tempfile
import unittest
from pathlib import Path

import support  # noqa: F401  (sys.path)
from relaytest import live, verdict


class Seam(unittest.TestCase):
    def test_probe_lists_exactly_the_targets_the_verdict_requires(self):
        loop = re.search(r"for target in (.+?); do", live.PROBE)
        self.assertIsNotNone(loop, "probe loop not found")
        self.assertEqual(tuple(loop.group(1).split()), verdict.REQUIRED_INVISIBLE)

    def test_probe_writes_the_files_the_verdict_reads(self):
        for name in ("visibility.json", "visibility.txt", "environment.json"):
            self.assertIn(name, live.PROBE)

    def test_live_side_puts_evidence_where_evaluate_t0_reads_it(self):
        constants = {node.value for node in ast.walk(ast.parse(Path(live.__file__).read_text()))
                     if isinstance(node, ast.Constant) and isinstance(node.value, str)}
        for name in ("visibility.json", "visibility.txt", "environment.json", "teardown.json"):
            self.assertIn(name, constants)

    def test_probe_runs_in_a_c_locale_so_not_found_text_is_english(self):
        # sandbox_command only builds an argv list; nothing is started.
        from relaytest import sandbox
        with tempfile.TemporaryDirectory() as scratch:
            argv = sandbox.sandbox_command(Path(scratch), ["/bin/true"])
        pairs = {(argv[i + 1], argv[i + 2]) for i, arg in enumerate(argv) if arg == "--setenv"}
        self.assertIn(("LANG", "C.UTF-8"), pairs)
        self.assertNotIn("LC_ALL", {name for name, _ in pairs})


if __name__ == "__main__":
    unittest.main()
