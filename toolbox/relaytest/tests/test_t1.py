"""T1 verdict logic, offline, on hand-built runs.

The samples take their event names from `verdict.T1_EVENTS`, so re-pinning the names
changes that one table and nothing here. The table was pinned from T1 run 2's record
(POINT 16); RealRecord judges that record itself.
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


def event(cls, text, **payload):
    kind, subtype, *role = sorted(verdict.T1_EVENTS[cls])[0]
    body = {"type": subtype, "message": text, **payload}
    if role:
        body["role"] = role[0]
    return {"timestamp": "2026-11-29T12:00:00Z", "type": kind, "payload": body}


def done(**payload):
    """The completion of a turn (the `complete` class)."""
    return event("complete", "", **payload)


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

    def test_reasons_are_json_ready_for_summary_json(self):
        explained = explain_t1(self.run_with(records=full_exchange()))
        reasons = {fact: judgement.reason for fact, judgement in explained.items()}
        self.assertEqual(json.loads(json.dumps(reasons)), reasons)
        self.assertEqual(tuple(reasons), verdict.T1_FACTS)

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

    def test_answer_without_a_read_fails_once_the_turn_completed(self):
        records = [META, event("input", POINTER), event("output", "Done, I have read it."), done()]
        self.assertEqual(evaluate_t1(self.run_with(records=records)),
                         {"accepted": PASS, "arrived": PASS, "read": FAIL})

    def test_answer_inside_an_open_turn_is_not_yet_a_fail(self):
        # 0.172.0 writes commentary answers inside a turn, before its tool calls (fixture line 26).
        records = [META, event("input", POINTER), event("output", "I'll read the pointed file.")]
        self.assertEqual(evaluate_t1(self.run_with(records=records))["read"], UNKNOWN)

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
        # Even in a complete record: the pointer is there, so the names need a look, not the recipient.
        echoed = {"type": "event_msg", "payload": {"type": "item_completed",
                                                   "item": {"type": "UserMessage", "content": POINTER}}}
        judgement = explain_t1(self.run_with(records=[META, echoed, done()]))["arrived"]
        self.assertEqual(judgement.verdict, UNKNOWN)
        self.assertIn("event_msg/item_completed", judgement.reason)

    def test_the_role_tells_a_pointer_input_from_an_echo(self):
        echoed = {"type": "response_item", "payload": {"type": "message", "role": "assistant", "content": POINTER}}
        judgement = explain_t1(self.run_with(records=[META, echoed]))["arrived"]
        self.assertEqual(judgement.verdict, UNKNOWN)
        self.assertIn("response_item/message/assistant", judgement.reason)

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


class TurnRules(unittest.TestCase):
    """POINT 16: read and arrived fail once the evidence is complete; unknown only while it is not."""

    TURN = "01a2ffff-0000-7000-8000-0000000turn1"

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()

    def tearDown(self):
        self._scratch.cleanup()

    def explain(self, records, raw_tail=""):
        return explain_t1(Run(tempfile.mkdtemp(dir=self._scratch.name), records=records, raw_tail=raw_tail).root)

    def tried_and_failed(self):
        """The shape of T1 run 2: a tool call on the file, an answer without the secret, the turn over."""
        return [META, event("input", POINTER), event("tool_call", f"cat {POINTER_FILE}"),
                event("output", "I couldn't read the file.")]

    def test_completed_turn_without_the_secret_fails(self):
        judgement = self.explain(self.tried_and_failed() + [done()])["read"]
        self.assertEqual(judgement.verdict, FAIL)
        self.assertIn("completed on line 5", judgement.reason)
        self.assertIn("tool call on the file on line 3", judgement.reason)

    def test_open_turn_stays_unknown(self):
        judgement = self.explain(self.tried_and_failed())["read"]
        self.assertEqual(judgement.verdict, UNKNOWN)
        self.assertIn("did not complete by the deadline", judgement.reason)

    def test_a_completion_before_the_pointer_is_not_its_turn(self):
        records = [META, event("input", "Reply READY now."), event("output", "READY"), done()]
        records += self.tried_and_failed()[1:]
        self.assertEqual(self.explain(records)["read"].verdict, UNKNOWN)

    def test_a_completion_of_another_turn_is_skipped(self):
        records = [META, event("input", POINTER, turn_id=self.TURN), event("output", "working"),
                   done(turn_id="01a2ffff-0000-7000-8000-0000helper99")]
        self.assertEqual(self.explain(records)["read"].verdict, UNKNOWN)
        self.assertEqual(self.explain(records + [done(turn_id=self.TURN)])["read"].verdict, FAIL)

    def test_a_record_with_hidden_lines_cannot_fail(self):
        self.assertEqual(self.explain(self.tried_and_failed() + [done()],
                                      raw_tail='{"type": "event_msg", "payl')["read"].verdict, UNKNOWN)

    def test_secret_only_in_a_tool_output_still_fails_and_says_where(self):
        output = {"type": "response_item", "payload": {"type": "custom_tool_call_output", "output": SECRET}}
        records = self.tried_and_failed()[:3] + [output, event("output", "Done."), done()]
        judgement = self.explain(records)["read"]
        self.assertEqual(judgement.verdict, FAIL)
        self.assertIn("line 4 response_item/custom_tool_call_output", judgement.reason)

    def test_the_right_secret_back_still_passes_and_a_wrong_frame_still_fails(self):
        self.assertEqual(self.explain(full_exchange() + [done()])["read"].verdict, PASS)
        records = self.tried_and_failed()[:3] + [event("output", "SECRET: TULIP-0000")]
        self.assertEqual(self.explain(records)["read"].verdict, FAIL)  # no completion needed for a wrong word

    def test_arrived_fails_when_a_complete_record_has_no_pointer(self):
        records = [META, event("input", "Reply READY now."), event("output", "READY"), done()]
        judgement = self.explain(records)["arrived"]
        self.assertEqual(judgement.verdict, FAIL)
        self.assertIn("line 4", judgement.reason)

    def test_arrived_stays_unknown_while_an_input_waits_or_lines_are_hidden(self):
        waiting = [META, event("input", "Reply READY now."), event("output", "READY")]
        self.assertEqual(self.explain(waiting)["arrived"].verdict, UNKNOWN)
        self.assertEqual(self.explain([META])["arrived"].verdict, UNKNOWN)  # nothing completed yet
        complete = waiting + [done()]
        self.assertEqual(self.explain(complete, raw_tail='{"type": "ev')["arrived"].verdict, UNKNOWN)


REAL = support.FIXTURES / "codex" / "codex-native-0.172.t1-run2.jsonl"
REAL_THREAD = "01a22a34-edee-7ca2-a1cd-2acc6c2114e7"
REAL_FILE = ("/home/hruzam/relaytest-home/work/20261130T020601Z-6376d498/"
             "point.20261130T020601Z-6376d498.md")


class RealRecord(unittest.TestCase):
    """T1 run 2 (20261130T020601Z-6376d498, codex-cli 0.172.0), its scrubbed record, judged again."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.root = Path(self._scratch.name) / "20261130T020601Z-6376d498"
        sessions = self.root / "home" / ".codex" / "sessions" / "2026" / "11" / "30"
        sessions.mkdir(parents=True)
        (sessions / f"rollout-2026-11-30T03-07-21-{REAL_THREAD}.jsonl").write_bytes(REAL.read_bytes())
        (self.root / "home" / "work" / "receipts").mkdir(parents=True)  # empty, as in the run
        # The run's own plan, with a stand-in secret: the real one never reached the record.
        (self.root / "t1.json").write_text(json.dumps({
            "pointer": f"[poke t1] read {REAL_FILE}", "pointer_file": REAL_FILE,
            "secret": "word_standin_for_the_fixture", "thread_id": REAL_THREAD,
            "receipt_dir": "home/work/receipts"}))
        (self.root / "carrier.json").write_text(json.dumps({
            "exit": 0, "stderr": "",
            "stdout": f"Queued message 01a22a34-0000-7000-8000-000000000000 for thread {REAL_THREAD}.\n"}))

    def tearDown(self):
        self._scratch.cleanup()

    def test_run_2_reads_accepted_pass_arrived_pass_read_fail(self):
        self.assertEqual(evaluate_t1(self.root), {"accepted": PASS, "arrived": PASS, "read": FAIL})

    def test_the_reasons_name_the_lines(self):
        reasons = {fact: j.reason for fact, j in explain_t1(self.root).items()}
        self.assertEqual(reasons["arrived"], "pointer as input on line 23")
        self.assertEqual(reasons["read"], "the turn answering the pointer (line 23) completed on line 39; "
                                          "tool call on the file on line 27; secret not back")


class Accepted(unittest.TestCase):
    def test_real_queue_answer_passes(self):
        # The shape of a real queue answer (architecture-X2's p01, 2026-11-27); both ids are synthetic,
        # same 8-4-4-4-12 shape, so no real seat's ids sit in the repo.
        stdout = ("Queued message 01a20000-0000-7000-8000-00000000c0de "
                  "for thread 01a10000-0000-7000-8000-00000000beef.\n")
        judgement = verdict.judge_accepted({"exit": 0, "stdout": stdout}, "01a10000-0000-7000-8000-00000000beef")
        self.assertEqual(judgement.verdict, PASS)
        self.assertIn("01a20000-0000-7000-8000-00000000c0de", judgement.reason)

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



class Receipts(unittest.TestCase):
    """The secret coming back as a receipt file, check.relay-tests.md §4."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.plan = {**PLAN, "receipt_dir": "home/work/receipts"}

    def tearDown(self):
        self._scratch.cleanup()

    def run_with(self, records, receipts=(), plan=None):
        run = Run(tempfile.mkdtemp(dir=self._scratch.name), records=records, plan=plan or self.plan)
        folder = run.root / "home" / "work" / "receipts"
        if receipts is not None:
            folder.mkdir(parents=True)
            for name in receipts:
                (folder / name).write_text("")
        return run.root

    def read_and_receipt(self):
        return [META, event("input", POINTER), event("tool_call", f"cat {POINTER_FILE}"),
                event("tool_call", f"touch receipts/{SECRET}.txt")]

    def test_receipt_after_a_read_passes(self):
        self.assertEqual(evaluate_t1(self.run_with(self.read_and_receipt(), [f"{SECRET}.txt"])), ALL_PASS)

    def test_wrong_receipt_fails(self):
        judgement = explain_t1(self.run_with(self.read_and_receipt(), ["TULIP-0000.txt"]))["read"]
        self.assertEqual(judgement.verdict, FAIL)
        self.assertIn("TULIP-0000.txt", judgement.reason)

    def test_receipt_without_the_suffix_still_counts_and_hidden_files_are_ignored(self):
        self.assertEqual(evaluate_t1(self.run_with(self.read_and_receipt(), [SECRET, ".keep"]))["read"], PASS)
        self.assertEqual(evaluate_t1(self.run_with(self.read_and_receipt(), [".keep"]))["read"], UNKNOWN)

    def test_a_near_miss_name_is_still_wrong(self):
        root = self.run_with(self.read_and_receipt(), [f"{SECRET}.txt.bak"])
        self.assertEqual(evaluate_t1(root)["read"], FAIL)

    def test_right_receipt_without_recognised_read_is_unknown(self):
        records = [META, event("input", POINTER)]
        self.assertEqual(evaluate_t1(self.run_with(records, [f"{SECRET}.txt"]))["read"], UNKNOWN)

    def test_no_receipt_yet_falls_back_to_the_record(self):
        records = self.read_and_receipt()[:3]
        self.assertEqual(evaluate_t1(self.run_with(records, receipts=None))["read"], UNKNOWN)
        answered = [META, event("input", POINTER), event("output", "Done."), done()]
        self.assertEqual(evaluate_t1(self.run_with(answered, receipts=()))["read"], FAIL)
        self.assertEqual(evaluate_t1(self.run_with(answered[:-1], receipts=()))["read"], UNKNOWN)

    def test_receipt_dir_must_stay_inside_the_run(self):
        for bad in ("/home/hruzam/.codex", "../elsewhere", ""):
            plan = {**self.plan, "receipt_dir": bad}
            judgement = explain_t1(self.run_with(self.read_and_receipt(), receipts=None, plan=plan))["read"]
            self.assertEqual(judgement.verdict, UNKNOWN, bad)

    def test_symlinked_receipt_dir_is_refused(self):
        root = self.run_with(self.read_and_receipt(), receipts=None)
        outside = Path(self._scratch.name) / "outside"
        outside.mkdir()
        (outside / f"{SECRET}.txt").write_text("")
        (root / "home" / "work").mkdir(parents=True)
        (root / "home" / "work" / "receipts").symlink_to(outside)
        self.assertEqual(evaluate_t1(root)["read"], UNKNOWN)


class Writers(unittest.TestCase):
    """The live side writes t1.json and carrier.json only through these."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.root = Path(self._scratch.name) / "20261129T120000Z-abcd1234"
        self.root.mkdir()
        self.file = f"/home/hruzam/relaytest-home/work/pointer.{self.root.name}.md"
        self.pointer = f"[poke t1] read {self.file}"

    def tearDown(self):
        self._scratch.cleanup()

    def plan(self, **changes):
        values = {"pointer": self.pointer, "pointer_file": self.file, "secret": SECRET, "thread_id": THREAD,
                  **changes}
        return verdict.write_t1_plan(self.root, **values)

    def test_round_trip_through_the_verdict(self):
        self.plan(receipt_dir="home/work/receipts")
        verdict.write_carrier(self.root, 0, QUEUED["stdout"])
        sessions = self.root / "home" / ".codex" / "sessions"
        sessions.mkdir(parents=True)
        records = [META, event("input", self.pointer), event("tool_call", f"cat {self.file}"),
                   event("output", f"SECRET: {SECRET}")]
        (sessions / "rollout-1.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
        self.assertEqual(evaluate_t1(self.root), ALL_PASS)
        self.assertEqual(oct((self.root / "t1.json").stat().st_mode & 0o777), "0o600")

    def test_evidence_is_written_once(self):
        self.plan()
        verdict.write_carrier(self.root, 0, "x")
        with self.assertRaises(FileExistsError):
            self.plan()
        with self.assertRaises(FileExistsError):
            verdict.write_carrier(self.root, 1, "y")
        verdict.write_carrier(self.root, 0, "z", name="carrier.2.json")

    def test_plans_the_verdict_could_not_judge_are_refused(self):
        bad = [{"pointer": f"{self.pointer} {SECRET}"},                    # secret in the pointer
               {"pointer_file": "/home/hruzam/relaytest-home/work/pointer.md"},  # not unique per run
               {"secret": "two words"}, {"secret": ""}, {"thread_id": ""},
               {"receipt_dir": "/abs"}, {"receipt_dir": "../up"}]
        for changes in bad:
            with self.assertRaises(ValueError, msg=changes):
                self.plan(**changes)
        self.assertFalse((self.root / "t1.json").exists())

    def test_carrier_shape_is_checked(self):
        for args in ((True, "x"), ("0", "x"), (0, None)):
            with self.assertRaises(ValueError):
                verdict.write_carrier(self.root, *args)
        with self.assertRaises(ValueError):
            verdict.write_carrier(self.root, 0, "x", name="../carrier.json")


if __name__ == "__main__":
    unittest.main()
