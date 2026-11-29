"""T1 verdict logic, offline, on hand-built runs.

The samples take their event names from `verdict.T1_EVENTS`, so pinning the real
names after T1's first capture changes that one table and nothing here.
"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support  # noqa: F401  (sys.path)
from relaytest import verdict
from relaytest.verdict import FAIL, PASS, UNKNOWN, evaluate_t1, explain_t1

POINTER_FILE = "/home/hruzam/relaytest-home/work/pointer.t1.md"
POINTER = f"[poke t1] read {POINTER_FILE} — answer in the frame it asks for"
SECRET = "ORCHID-7731"
THREAD = "01a2ffff-0000-7000-8000-00000000t1t1"
PLAN = {"pointer": POINTER, "pointer_file": POINTER_FILE, "secret": SECRET, "thread_id": THREAD}
QUEUED = {"exit": 0, "stdout": f"Queued message 01a3aaaa-1111-7222-8333-444444444444 for thread {THREAD}.\n",
          "stderr": ""}
ALL_PASS = {"accepted": PASS, "arrived": PASS, "read": PASS}


def event(cls, text):
    kind, subtype = sorted(verdict.T1_EVENTS[cls])[0]
    return {"timestamp": "2026-11-29T12:00:00Z", "type": kind, "payload": {"type": subtype, "message": text}}


META = {"timestamp": "2026-11-29T12:00:00Z", "type": "session_meta", "payload": {"id": THREAD}}


def full_exchange():
    return [META, event("input", POINTER), event("tool_call", f"sed -n 1,40p {POINTER_FILE}"),
            event("output", f"SECRET: {SECRET}")]


class Run:
    """A run folder in a temporary directory, shaped as the live side will write it."""

    def __init__(self, scratch, records=None, plan=PLAN, carrier=QUEUED, raw_tail=""):
        self.root = Path(scratch) / "20261129T120000Z-t1sample"
        sessions = self.root / "home" / ".codex" / "sessions" / "2026" / "11" / "29"
        sessions.mkdir(parents=True)
        if plan is not None:
            (self.root / "t1.json").write_text(json.dumps(plan))
        if carrier is not None:
            (self.root / "carrier.json").write_text(json.dumps(carrier))
        if records is not None:
            lines = "".join(json.dumps(r) + "\n" for r in records) + raw_tail
            (sessions / f"rollout-2026-11-29T12-00-00-{THREAD}.jsonl").write_text(lines)
        self.sessions = sessions


class T1(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.scratch = self._scratch.name

    def tearDown(self):
        self._scratch.cleanup()

    def run_with(self, **kwargs):
        return Run(self.scratch, **kwargs).root

    def test_full_exchange_passes_all_three(self):
        self.assertEqual(evaluate_t1(self.run_with(records=full_exchange())), ALL_PASS)

    def test_keys_and_values_are_plain(self):
        root = self.run_with(records=full_exchange())
        self.assertEqual(tuple(evaluate_t1(root)), verdict.T1_FACTS)
        self.assertEqual(set(map(type, evaluate_t1(root).values())), {str})
        self.assertTrue(all(isinstance(j.reason, str) and j.reason for j in explain_t1(root).values()))

    # Nothing by the deadline is unknown, never fail.
    def test_no_record_at_all_is_unknown(self):
        self.assertEqual(evaluate_t1(self.run_with(records=None)),
                         {"accepted": PASS, "arrived": UNKNOWN, "read": UNKNOWN})

    def test_quiet_session_is_unknown(self):
        self.assertEqual(evaluate_t1(self.run_with(records=[META])),
                         {"accepted": PASS, "arrived": UNKNOWN, "read": UNKNOWN})

    def test_read_in_progress_is_unknown(self):
        records = full_exchange()[:3]
        self.assertEqual(evaluate_t1(self.run_with(records=records))["read"], UNKNOWN)

    # Fail rules.
    def test_wrong_secret_fails(self):
        records = full_exchange()[:3] + [event("output", "SECRET: TULIP-0000")]
        judgement = explain_t1(self.run_with(records=records))["read"]
        self.assertEqual(judgement.verdict, FAIL)
        self.assertIn("TULIP-0000", judgement.reason)

    def test_a_wrong_word_fails_even_beside_the_right_one(self):
        records = full_exchange() + [event("output", "SECRET: TULIP-0000")]
        self.assertEqual(evaluate_t1(self.run_with(records=records))["read"], FAIL)

    def test_receipt_without_read_fails(self):
        records = [META, event("input", POINTER), event("output", "Done, I have read it.")]
        self.assertEqual(evaluate_t1(self.run_with(records=records)),
                         {"accepted": PASS, "arrived": PASS, "read": FAIL})

    # The right secret without a recognised read: the names need pinning, not a fail.
    def test_secret_without_recognised_tool_call_is_unknown_with_a_hint(self):
        hidden_read = {"type": "event_msg", "payload": {"type": "some_new_tool_event", "path": POINTER_FILE}}
        records = [META, event("input", POINTER), hidden_read, event("output", f"SECRET: {SECRET}")]
        judgement = explain_t1(self.run_with(records=records))["read"]
        self.assertEqual(judgement.verdict, UNKNOWN)
        self.assertIn("event_msg/some_new_tool_event", judgement.reason)

    def test_secret_before_the_read_is_unknown(self):
        records = [META, event("input", POINTER), event("output", f"SECRET: {SECRET}"),
                   event("tool_call", f"cat {POINTER_FILE}")]
        self.assertEqual(evaluate_t1(self.run_with(records=records))["read"], UNKNOWN)

    def test_secret_inside_the_pointer_makes_read_untestable(self):
        plan = {**PLAN, "pointer": f"{POINTER} {SECRET}"}
        records = [META, event("input", plan["pointer"]), event("output", f"SECRET: {SECRET}")]
        self.assertEqual(evaluate_t1(self.run_with(records=records, plan=plan))["read"], UNKNOWN)

    def test_tool_call_by_file_name_counts(self):
        records = [META, event("input", POINTER), event("tool_call", "cd work && cat pointer.t1.md"),
                   event("output", f"SECRET: {SECRET}")]
        self.assertEqual(evaluate_t1(self.run_with(records=records))["read"], PASS)

    # Arrival is only an input.
    def test_pointer_seen_only_outside_the_input_class_is_unknown_with_a_hint(self):
        echoed = {"type": "response_item", "payload": {"type": "message", "role": "user", "content": POINTER}}
        judgement = explain_t1(self.run_with(records=[META, echoed]))["arrived"]
        self.assertEqual(judgement.verdict, UNKNOWN)
        self.assertIn("response_item/message", judgement.reason)

    def test_facts_are_kept_apart(self):
        echoed = {"type": "response_item", "payload": {"type": "message", "content": POINTER}}
        records = [META, echoed, event("tool_call", f"cat {POINTER_FILE}"), event("output", f"SECRET: {SECRET}")]
        self.assertEqual(evaluate_t1(self.run_with(records=records)),
                         {"accepted": PASS, "arrived": UNKNOWN, "read": PASS})

    def test_two_session_records_are_ambiguous(self):
        run = Run(self.scratch, records=full_exchange())
        (run.sessions / "rollout-second.jsonl").write_text(json.dumps(META) + "\n")
        self.assertEqual(evaluate_t1(run.root), {"accepted": PASS, "arrived": UNKNOWN, "read": UNKNOWN})

    def test_cut_off_last_line_does_not_break_the_verdict(self):
        root = self.run_with(records=full_exchange(), raw_tail='{"type": "event_msg", "payl')
        self.assertEqual(evaluate_t1(root), ALL_PASS)

    def test_missing_plan_is_unknown_for_the_record_facts(self):
        self.assertEqual(evaluate_t1(self.run_with(records=full_exchange(), plan=None)),
                         {"accepted": PASS, "arrived": UNKNOWN, "read": UNKNOWN})

    # Pinning the names changes one table.
    def test_pinning_other_names_changes_only_the_table(self):
        pinned = {"input": {("event_msg", "pinned_input")}, "tool_call": {("event_msg", "pinned_tool")},
                  "output": {("event_msg", "pinned_output")}}
        with mock.patch.dict(verdict.T1_EVENTS, pinned):
            root = Run(tempfile.mkdtemp(dir=self.scratch), records=full_exchange()).root
            self.assertEqual(evaluate_t1(root), ALL_PASS)
        stale = Run(tempfile.mkdtemp(dir=self.scratch), records=[
            META, {"type": "event_msg", "payload": {"type": "pinned_input", "message": POINTER}}]).root
        self.assertEqual(evaluate_t1(stale)["arrived"], UNKNOWN)


class Accepted(unittest.TestCase):
    def test_real_queue_answer_passes(self):
        # Copied from architecture-X2-goal-plan/raw/pokes.log.md, p01 (2026-11-27).
        stdout = ("Queued message 01a21b39-be3b-7c91-8956-2012ef569e05 "
                  "for thread 01a1ffdf-793f-76d2-8497-3f68f84a34a7.\n")
        judgement = verdict.judge_accepted({"exit": 0, "stdout": stdout}, "01a1ffdf-793f-76d2-8497-3f68f84a34a7")
        self.assertEqual(judgement.verdict, PASS)
        self.assertIn("01a21b39-be3b-7c91-8956-2012ef569e05", judgement.reason)

    def test_refusal_fails(self):
        self.assertEqual(verdict.judge_accepted({"exit": 1, "stdout": "", "stderr": "no thread"}).verdict, FAIL)

    def test_wrong_thread_fails(self):
        self.assertEqual(verdict.judge_accepted(QUEUED, "another-thread").verdict, FAIL)

    def test_unrecognised_or_missing_answer_is_unknown(self):
        for carrier in (None, {}, {"exit": "0"}, {"exit": True}, {"exit": 0, "stdout": "ok"},
                        {"exit": 0, "stdout": None}):
            self.assertEqual(verdict.judge_accepted(carrier, THREAD).verdict, UNKNOWN, carrier)

    def test_thread_is_optional(self):
        self.assertEqual(verdict.judge_accepted(QUEUED).verdict, PASS)


if __name__ == "__main__":
    unittest.main()
