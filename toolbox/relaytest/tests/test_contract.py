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



T1_MODULE = support.TOOL_ROOT / "relaytest" / "t1.py"


B_OWNED = {"cap.py", "verdict.py", "reporting.py", "watch.py", "records.py", "witness.py", "__init__.py"}


def _t1_sources() -> list[Path]:
    """The live side: every package module the B side does not own (README ownership list)."""
    package = support.TOOL_ROOT / "relaytest"
    return sorted(path for path in package.glob("*.py") if path.name not in B_OWNED)


def _t1_landed() -> bool:
    if not hasattr(live, "run_t1"):
        return False
    # live.run_t1 delegating to a module that is not written yet is not a landed side.
    return T1_MODULE.exists() or "from .t1 import" not in Path(live.__file__).read_text()


def _constants(paths) -> set:
    return {node.value for path in paths for node in ast.walk(ast.parse(path.read_text()))
            if isinstance(node, ast.Constant) and isinstance(node.value, str)}


@unittest.skipUnless(_t1_landed(), "T1's live side has not landed yet (dev-cartan)")
class T1Seam(unittest.TestCase):
    """The live side writes T1 evidence only through the verdict's writers (POINT 05, B3).

    It reads all of the live side's modules, because T1 may span several of them.
    """

    def test_live_uses_the_writers(self):
        source = "\n".join(path.read_text() for path in _t1_sources())
        for writer in ("write_t1_plan", "write_carrier"):
            self.assertIn(writer, source)

    def test_live_does_not_write_the_evidence_files_by_hand(self):
        constants = _constants(_t1_sources())
        for name in ("t1.json", "carrier.json"):
            self.assertNotIn(name, constants)

    def test_live_marks_its_row_as_t1(self):
        self.assertIn("T1", _constants(_t1_sources()))

    def test_live_writes_reasons_beside_the_facts(self):
        # POINT 06 addendum: explain_t1's reasons go into summary.json beside the verdicts.
        source = "\n".join(path.read_text() for path in _t1_sources())
        self.assertIn("explain_t1", source)
        self.assertIn("reasons", _constants(_t1_sources()))


class OneTable(unittest.TestCase):
    """One table of event names for both sides (POINT 07, agreed with dev-cartan)."""

    LIVE_CLASSES = ("metadata", "complete", "tokens")  # read by t1_subject/t1 as `(type, payload.type) in ...`

    def test_table_holds_every_class_as_sets_of_selectors(self):
        from relaytest.verdict import T1_EVENTS
        self.assertEqual(set(T1_EVENTS), {"input", "tool_call", "output", "metadata", "complete", "tokens"})
        for name, selectors in T1_EVENTS.items():
            self.assertIsInstance(selectors, set, name)
            for selector in selectors:
                self.assertTrue(isinstance(selector, tuple) and len(selector) in (2, 3)
                                and isinstance(selector[0], str), (name, selector))
                if len(selector) == 3:
                    self.assertIsInstance(selector[2], str, (name, selector))

    def test_the_live_side_classes_hold_pairs_only(self):
        # A role selector there would never match the live side's pair test, silently.
        from relaytest.verdict import T1_EVENTS
        for name in self.LIVE_CLASSES:
            self.assertTrue(all(len(selector) == 2 for selector in T1_EVENTS[name]), name)

    def test_every_selector_is_observed_in_the_real_record_or_named_as_kept(self):
        # POINT 16: only what the 0.172.0 record shows, plus the older tool calls kept by the head's word.
        from relaytest.records import read_rollout
        from relaytest.verdict import T1_EVENTS
        rollout = read_rollout(REAL_RECORD)
        unseen = {(name, selector) for name, selectors in T1_EVENTS.items() for selector in selectors
                  if not rollout.where({selector})}
        self.assertEqual(unseen, {("tool_call", ("response_item", "function_call")),
                                  ("tool_call", ("event_msg", "exec_command_begin"))})

    def test_session_meta_matches_without_a_payload_type(self):
        from relaytest.records import parse_jsonl
        from relaytest.verdict import T1_EVENTS
        rollout = parse_jsonl('{"type": "session_meta", "payload": {"id": "t", "cwd": "/w"}}\n')
        self.assertEqual(len(rollout.where(T1_EVENTS["metadata"])), 1)


def _live_side_switched() -> bool:
    return not any("BOOTSTRAP_EVENTS" in path.read_text() for path in _t1_sources())


REAL_RECORD = support.FIXTURES / "codex" / "codex-native-0.172.t1-run2.jsonl"
REAL_THREAD = "01a22a34-edee-7ca2-a1cd-2acc6c2114e7"
REAL_WORKDIR = Path("/home/hruzam/relaytest-home/work/20261130T020601Z-6376d498")


class LiveSideOnTheRealRecord(unittest.TestCase):
    """The live side's readers, unchanged, on T1 run 2's record with the pinned table (POINT 16)."""

    def test_the_thread_is_found_from_session_meta(self):
        from relaytest import t1_subject
        self.assertEqual(t1_subject.thread_from_record(REAL_RECORD, REAL_WORKDIR), REAL_THREAD)

    def test_both_turns_are_seen_to_complete(self):
        from relaytest import t1_subject
        events = t1_subject.read_events(REAL_RECORD)
        self.assertEqual(len(events), 39)
        self.assertTrue(t1_subject.completed(events[:18]))  # the READY turn, before the queue
        self.assertTrue(t1_subject.completed(events[18:]))  # the pointer's turn, after it
        self.assertFalse(t1_subject.completed(events[18:38]))

    def test_tokens_read_71477_from_token_count(self):
        from relaytest import t1
        with tempfile.TemporaryDirectory() as scratch:
            sessions = Path(scratch) / "home" / ".codex" / "sessions"
            sessions.mkdir(parents=True)
            (sessions / "rollout-real.jsonl").write_bytes(REAL_RECORD.read_bytes())
            self.assertEqual(t1.token_usage(Path(scratch))["total_tokens"], 71477)


@unittest.skipUnless(_live_side_switched(), "the live side still has its own BOOTSTRAP_EVENTS (dev-cartan)")
class LiveSideReadsTheSameTable(unittest.TestCase):
    def test_live_modules_read_the_verdict_table_object(self):
        # Either `from .verdict import T1_EVENTS` or `verdict.T1_EVENTS`; never a copy.
        import importlib
        from relaytest import verdict
        for path in _t1_sources():
            module = importlib.import_module("relaytest." + path.stem)
            if hasattr(module, "T1_EVENTS"):
                self.assertIs(module.T1_EVENTS, verdict.T1_EVENTS, path.name)
        subject = support.TOOL_ROOT / "relaytest" / "t1_subject.py"
        self.assertIn("T1_EVENTS", subject.read_text())


if __name__ == "__main__":
    unittest.main()
