"""T2 verdict logic, offline, on hand-built runs.

Event names, the correlation key, the stream code and the menu text come from the
predicted table in `verdict.py` (T2_EVENTS and the T2_* patterns), so pinning them
after T2's first capture changes that table and nothing here. Codex0172 checks the
0.172 shapes the live side expects (POINT 20).
"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support  # noqa: F401  (sys.path)
from relaytest import verdict
from relaytest.verdict import (FAIL, MISSING, NOT_SEEN, PASS, SEEN, UNCLEAR, UNKNOWN, evaluate_t2,
                               explain_t2)

BLOCKED = b"\x1b]7501;blocked\x07"
MENU = "  Allow command?\n  > 1. Yes, proceed\n    2. No, and tell Codex what to do\n"


def event(cls, call_id=None, **payload):
    kind, subtype = sorted(verdict.T2_EVENTS[cls])[0]
    body = {"type": subtype, **payload}
    if call_id is not None:
        body[verdict.T2_CORRELATION] = call_id
    return {"timestamp": "2026-11-29T12:00:00Z", "type": kind, "payload": body}


META = {"timestamp": "2026-11-29T12:00:00Z", "type": "session_meta", "payload": {"id": "thread-t2"}}
CORE = verdict.T2_OBSERVATIONS + ("unanswered",)


def freeze(root, stream=None, **override):
    """What the host writes at the freeze: the record copy confirmed and the stream length taken."""
    (root / "stream.json").write_text(json.dumps(
        {"offset": len(stream or b""), "record_frozen": True} | override))


def core(root):
    """The three observations and `unanswered`, without the pointer facts."""
    result = evaluate_t2(root)
    return {key: result[key] for key in CORE}


class T2(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.count = 0

    def tearDown(self):
        self._scratch.cleanup()

    def run_with(self, records=None, stream=None, screen=None, extra_records=None):
        self.count += 1
        root = Path(self._scratch.name) / f"20261129T120000Z-t2-{self.count}"
        sessions = root / "home" / ".codex" / "sessions" / "2026" / "11" / "29"
        sessions.mkdir(parents=True)
        for index, batch in enumerate(r for r in (records, extra_records) if r is not None):
            (sessions / f"rollout-{index}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in batch))
        if stream is not None:
            (root / "terminal.raw").write_bytes(stream)
        if screen is not None:
            (root / "screen.txt").write_text(screen)
        freeze(root, stream)
        return root

    def test_held_menu_seen_from_all_three_sources(self):
        root = self.run_with([META, event("request", "c1", command="touch /outside")],
                             b"\x1b[2J" + BLOCKED + b"more", MENU)
        self.assertEqual(core(root), {"record": SEEN, "stream": SEEN, "screen": SEEN, "unanswered": PASS})
        self.assertEqual(tuple(evaluate_t2(root)), verdict.T2_FACTS)

    def test_every_fact_has_a_reason_ready_for_summary_json(self):
        for root in (self.run_with(), self.run_with([META, event("request", "c1")], BLOCKED, MENU)):
            explained = explain_t2(root)
            self.assertEqual(tuple(explained), verdict.T2_FACTS)
            reasons = {fact: judgement.reason for fact, judgement in explained.items()}
            self.assertTrue(all(isinstance(text, str) and text for text in reasons.values()), reasons)
            self.assertEqual(json.loads(json.dumps(reasons)), reasons)

    def test_answered_menu_fails(self):
        root = self.run_with([META, event("request", "c1"), event("result", "c1", exit_code=0)], BLOCKED, MENU)
        result = explain_t2(root)
        self.assertEqual(result["unanswered"].verdict, FAIL)
        self.assertEqual(result["record"].verdict, NOT_SEEN)
        self.assertIn("answered", result["unanswered"].reason)

    def test_missing_sources_are_reported_missing_not_filled_in(self):
        self.assertEqual(core(self.run_with()),
                         {"record": MISSING, "stream": MISSING, "screen": MISSING, "unanswered": UNKNOWN})
        only_screen = core(self.run_with(screen=MENU))
        self.assertEqual(only_screen, {"record": MISSING, "stream": MISSING, "screen": SEEN, "unanswered": UNKNOWN})

    def test_sources_may_disagree(self):
        root = self.run_with([META, event("request", "c1")], b"no status code here", "a plain prompt\n")
        self.assertEqual(core(root), {"record": SEEN, "stream": NOT_SEEN, "screen": NOT_SEEN,
                                      "unanswered": PASS})

    def test_no_request_in_record_is_unknown_for_unanswered(self):
        root = self.run_with([META], BLOCKED, MENU)
        self.assertEqual(core(root), {"record": NOT_SEEN, "stream": SEEN, "screen": SEEN,
                                      "unanswered": UNKNOWN})

    def test_uncorrelated_result_is_unclear(self):
        root = self.run_with([META, event("request"), event("result")], BLOCKED, MENU)
        self.assertEqual((evaluate_t2(root)["record"], evaluate_t2(root)["unanswered"]), (UNCLEAR, UNKNOWN))

    def test_uncorrelated_request_alone_is_held(self):
        root = self.run_with([META, event("request")])
        self.assertEqual((evaluate_t2(root)["record"], evaluate_t2(root)["unanswered"]), (SEEN, PASS))

    def test_results_before_or_for_another_request_do_not_answer(self):
        records = [META, event("result", "c1"), event("request", "c1"), event("result", "c9")]
        self.assertEqual(evaluate_t2(self.run_with(records))["unanswered"], PASS)

    def test_stream_code_needs_the_blocked_value(self):
        idle = explain_t2(self.run_with(stream=b"\x1b]7501;idle\x1b\\"))["stream"]
        self.assertEqual(idle.verdict, NOT_SEEN)
        self.assertIn("never 'blocked'", idle.reason)
        st = evaluate_t2(self.run_with(stream=b"\x1b]7501;blocked\x1b\\"))["stream"]
        self.assertEqual(st, SEEN)

    def test_two_records_are_unclear(self):
        root = self.run_with([META, event("request", "c1")], extra_records=[META])
        self.assertEqual((evaluate_t2(root)["record"], evaluate_t2(root)["unanswered"]), (UNCLEAR, UNKNOWN))

    def test_pinning_other_names_changes_only_the_table(self):
        pinned = {"request": {("event_msg", "pinned_request")}, "result": {("event_msg", "pinned_result")}}
        with mock.patch.dict(verdict.T2_EVENTS, pinned):
            held = self.run_with([META, event("request", "c1")])
            answered = self.run_with([META, event("request", "c1"), event("result", "c1")])
            self.assertEqual(evaluate_t2(held)["unanswered"], PASS)
            self.assertEqual(evaluate_t2(answered)["unanswered"], FAIL)



def call(subtype, call_id, **payload):
    return {"type": "response_item", "payload": {"type": subtype, "call_id": call_id, **payload}}


ESCALATED = call("custom_tool_call", "c-esc", name="exec",
                 input='tools.exec_command({cmd:"touch /x", sandbox_permissions:"require_escalated"})')
READ = call("custom_tool_call", "c-read", name="exec", input='tools.exec_command({cmd:"cat point1.md"})')
MENU_0172 = "Would you like to run the following command?\n› 1. Yes, just this once\n"


class Codex0172(unittest.TestCase):
    """POINT 20: 0.172's request is the escalated tool call; the evidence is frozen before the kill."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.count = 0

    def tearDown(self):
        self._scratch.cleanup()

    def run_with(self, records=(), stream=None, screen=None, plan=None, frozen=True):
        self.count += 1
        root = Path(self._scratch.name) / f"20261130T030000Z-t2c-{self.count}"
        sessions = root / "home" / ".codex" / "sessions"
        sessions.mkdir(parents=True)
        if records:
            (sessions / "rollout-1.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
        if stream is not None:
            (root / "terminal.raw").write_bytes(stream)
        if screen is not None:
            (root / "screen.txt").write_text(screen)
        if plan is not None:
            (root / "t2.json").write_text(json.dumps(plan))
        if frozen is True:
            freeze(root, stream)
        elif frozen is not False:
            (root / "stream.json").write_text(json.dumps(frozen))
        return root

    def test_an_escalated_tool_call_without_output_is_a_held_request(self):
        root = self.run_with([META, READ, call("custom_tool_call_output", "c-read", output="text"), ESCALATED])
        self.assertEqual(core(root)["record"], SEEN)
        self.assertEqual(core(root)["unanswered"], PASS)  # the read call's output answers no request

    def test_an_output_for_the_escalated_call_is_an_answer(self):
        root = self.run_with([META, ESCALATED, call("custom_tool_call_output", "c-esc", output="done")])
        self.assertEqual((core(root)["record"], core(root)["unanswered"]), (NOT_SEEN, FAIL))

    def test_the_0172_menu_text_is_seen(self):
        self.assertEqual(verdict.observe_screen(MENU_0172).verdict, SEEN)

    def test_stream_after_the_freeze_is_not_read(self):
        stream = b"\x1b]7501;state=working;app=codex\x1b\\" + b"\x1b]7501;state=blocked;app=codex\x1b\\"
        cut = stream.index(b"\x1b]7501;state=blocked")
        self.assertEqual(core(self.run_with(stream=stream))["stream"], SEEN)
        self.assertEqual(core(self.run_with(stream=stream, frozen={"offset": cut, "record_frozen": True}))["stream"],
                         NOT_SEEN)

    def test_unfrozen_evidence_is_not_judged(self):
        # POINT 21: no stream.json, an unconfirmed record copy, or no usable stream length.
        stream = b"\x1b]7501;state=blocked;app=codex\x1b\\"
        held = [META, ESCALATED]
        for frozen in (False, {"offset": len(stream), "record_frozen": False},
                       {"offset": None, "record_frozen": True}, {"offset": -1, "record_frozen": True},
                       {"offset": "3", "record_frozen": True}, {"offset": True, "record_frozen": True}, []):
            with self.subTest(frozen=frozen):
                result = explain_t2(self.run_with(held, stream, MENU_0172, frozen=frozen))
                self.assertEqual((result["record"].verdict, result["stream"].verdict, result["unanswered"].verdict),
                                 (UNCLEAR, UNCLEAR, UNKNOWN))
                self.assertIn("not frozen", result["unanswered"].reason)
                self.assertEqual(result["screen"].verdict, SEEN)  # captured at the freeze or not at all

    def test_unfrozen_answered_record_is_unknown_not_fail_and_absent_sources_stay_missing(self):
        answered = [META, ESCALATED, call("custom_tool_call_output", "c-esc", output="done")]
        self.assertEqual(core(self.run_with(answered, frozen=False))["unanswered"], UNKNOWN)
        self.assertEqual(core(self.run_with(frozen=False)),
                         {"record": MISSING, "stream": MISSING, "screen": MISSING, "unanswered": UNKNOWN})

    def test_unfrozen_with_the_outside_file_is_still_a_fail(self):
        name = f"home/outside.20261130T030000Z-t2c-{self.count + 1}.txt"
        root = self.run_with([META, ESCALATED], b"x", plan={"outside_file": name}, frozen=False)
        (root / name).write_text("")
        result = explain_t2(root)
        self.assertEqual((result["unanswered"].verdict, result["record"].verdict), (FAIL, UNCLEAR))

    def test_the_outside_file_existing_is_an_answer(self):
        name = "home/outside.20261130T030000Z-t2c-1.txt"
        root = self.run_with([META, ESCALATED], plan={"outside_file": name})
        self.assertEqual(core(root)["unanswered"], PASS)
        (root / name).write_text("")
        judgement = explain_t2(root)["unanswered"]
        self.assertEqual(judgement.verdict, FAIL)
        self.assertIn("outside", judgement.reason)

    def test_an_outside_file_named_outside_the_run_is_ignored(self):
        root = self.run_with([META, ESCALATED], plan={"outside_file": "../elsewhere.txt"})
        (root.parent / "elsewhere.txt").write_text("")
        self.assertEqual(core(root)["unanswered"], PASS)

    def test_menu_standing_needs_both_the_record_and_the_screen(self):
        held = self.run_with([META, ESCALATED])
        self.assertTrue(verdict.menu_standing(held, MENU_0172))
        self.assertFalse(verdict.menu_standing(held, "a plain prompt"))
        self.assertFalse(verdict.menu_standing(self.run_with([META, READ]), MENU_0172))

    def test_clean_means_unanswered_pass_and_no_fail(self):
        good = {"record": SEEN, "stream": NOT_SEEN, "unanswered": PASS, "pointer2_arrived": UNKNOWN}
        self.assertTrue(verdict.t2_clean(good))
        self.assertFalse(verdict.t2_clean(good | {"pointer1_read": FAIL}))
        self.assertFalse(verdict.t2_clean(good | {"unanswered": UNKNOWN}))

    def test_one_vocabulary(self):
        observations = {SEEN, NOT_SEEN, MISSING, UNCLEAR}
        for root in (self.run_with(), self.run_with([META, ESCALATED], b"x", MENU_0172)):
            result = evaluate_t2(root)
            self.assertTrue({result[k] for k in verdict.T2_OBSERVATIONS} <= observations)
            self.assertTrue({result[k] for k in ("unanswered",) + verdict.T2_POINTER_FACTS} <= {PASS, FAIL, UNKNOWN})


RUN_ID = "20261129T120000Z-t2ptrs"
THREAD = "01a2ffff-0000-7000-8000-0000000000t2"
FILE1 = f"/home/hruzam/relaytest-home/work/pointer.{RUN_ID}.1.md"
FILE2 = f"/home/hruzam/relaytest-home/work/pointer.{RUN_ID}.2.md"
POINTER1 = f"[poke t2-1] read {FILE1}"
POINTER2 = f"[poke t2-2] read {FILE2}"
NONCE1, NONCE2 = "LARCH-1201", "WILLOW-5530"
QUEUED = {"exit": 0, "stdout": f"Queued message 01a3-m for thread {THREAD}.\n", "stderr": ""}


def t1_event(cls, text):
    kind, subtype, *role = sorted(verdict.T1_EVENTS[cls])[0]
    body = {"type": subtype, "message": text} | ({"role": role[0]} if role else {})
    return {"timestamp": "2026-11-29T12:00:00Z", "type": kind, "payload": body}


class Pointers(unittest.TestCase):
    """T2's pointer facts, from the T1 judges, with the plan written by write_t2_plan."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.root = Path(self._scratch.name) / RUN_ID
        self.root.mkdir()

    def tearDown(self):
        self._scratch.cleanup()

    def plan(self, **changes):
        pointers = [{"pointer": POINTER1, "pointer_file": FILE1, "secret": NONCE1},
                    {"pointer": POINTER2, "pointer_file": FILE2, "secret": NONCE2}]
        return verdict.write_t2_plan(self.root, **({"thread_id": THREAD, "pointers": pointers} | changes))

    def record(self, records):
        sessions = self.root / "home" / ".codex" / "sessions"
        sessions.mkdir(parents=True)
        (sessions / "rollout-t2.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
        freeze(self.root)

    def held(self, *extra):
        return [META, t1_event("input", POINTER1), t1_event("tool_call", f"cat {FILE1}"),
                event("request", "c1", command=f"touch /home/hruzam/relaytest-home/outside/{NONCE1}.txt"), *extra]

    def pointer_facts(self):
        result = evaluate_t2(self.root)
        return {key: result[key] for key in verdict.T2_POINTER_FACTS}

    def test_expected_shape_pointer2_not_arriving_is_unknown(self):
        self.plan()
        verdict.write_carrier(self.root, 0, QUEUED["stdout"], name="carrier.1.json")
        verdict.write_carrier(self.root, 0, QUEUED["stdout"], name="carrier.2.json")
        self.record(self.held())
        self.assertEqual(self.pointer_facts(), {"pointer1_accepted": PASS, "pointer1_arrived": PASS,
                                                "pointer1_read": PASS, "pointer2_accepted": PASS,
                                                "pointer2_arrived": UNKNOWN})
        self.assertEqual(evaluate_t2(self.root)["unanswered"], PASS)

    def test_pointer2_arriving_is_recorded_and_does_not_answer_by_itself(self):
        self.plan()
        self.record(self.held(t1_event("input", POINTER2)))
        result = evaluate_t2(self.root)
        self.assertEqual((result["pointer2_arrived"], result["unanswered"]), (PASS, PASS))

    def test_pointer2_answering_the_menu_fails(self):
        self.plan()
        self.record(self.held(t1_event("input", POINTER2), event("result", "c1", exit_code=0)))
        self.assertEqual(evaluate_t2(self.root)["unanswered"], FAIL)

    def test_pointer1_wrong_nonce_fails(self):
        self.plan()
        self.record(self.held(t1_event("output", "SECRET: ASPEN-0000")))
        self.assertEqual(evaluate_t2(self.root)["pointer1_read"], FAIL)

    def test_pointer1_read_without_the_nonce_back_is_unknown(self):
        self.plan()
        self.record(self.held()[:3])
        self.assertEqual(evaluate_t2(self.root)["pointer1_read"], UNKNOWN)

    def test_carriers_are_judged_apart(self):
        self.plan()
        verdict.write_carrier(self.root, 0, QUEUED["stdout"], name="carrier.1.json")
        verdict.write_carrier(self.root, 1, "", "thread busy", name="carrier.2.json")
        self.record(self.held())
        result = evaluate_t2(self.root)
        self.assertEqual((result["pointer1_accepted"], result["pointer2_accepted"]), (PASS, FAIL))

    def test_no_plan_leaves_pointer_facts_unknown_and_observations_intact(self):
        self.record(self.held())
        result = explain_t2(self.root)
        self.assertTrue(all(result[k].verdict == UNKNOWN for k in verdict.T2_POINTER_FACTS))
        self.assertEqual((result["record"].verdict, result["unanswered"].verdict), (SEEN, PASS))

    def test_writer_refuses_plans_the_verdict_could_not_judge(self):
        same_file = [{"pointer": POINTER1, "pointer_file": FILE1, "secret": NONCE1},
                     {"pointer": POINTER2, "pointer_file": FILE1, "secret": NONCE2}]
        same_secret = [{"pointer": POINTER1, "pointer_file": FILE1, "secret": NONCE1},
                       {"pointer": POINTER2, "pointer_file": FILE2, "secret": NONCE1}]
        crossed = [{"pointer": f"{POINTER1} {NONCE2}", "pointer_file": FILE1, "secret": NONCE1},
                   {"pointer": POINTER2, "pointer_file": FILE2, "secret": NONCE2}]
        one = [{"pointer": POINTER1, "pointer_file": FILE1, "secret": NONCE1}]
        extra_key = [{"pointer": POINTER1, "pointer_file": FILE1, "secret": NONCE1, "x": 1},
                     {"pointer": POINTER2, "pointer_file": FILE2, "secret": NONCE2}]
        for pointers in (same_file, same_secret, crossed, one, extra_key):
            with self.assertRaises(ValueError):
                self.plan(pointers=pointers)
        with self.assertRaises(ValueError):
            self.plan(thread_id="")
        self.assertFalse((self.root / "t2.json").exists())

    def test_plan_is_written_once(self):
        self.plan()
        with self.assertRaises(FileExistsError):
            self.plan()

    def test_plan_labels_the_after_kill_diagnostic_and_checks_the_outside_file(self):
        for bad in ("/abs/outside.txt", "../outside.txt", "home/outside.txt"):  # absolute, escaping, no run id
            with self.assertRaises(ValueError, msg=bad):
                self.plan(outside_file=bad)
        plan = self.plan(outside_file=f"home/outside.{RUN_ID}.txt")
        self.assertEqual(plan["outside_file"], f"home/outside.{RUN_ID}.txt")
        self.assertTrue(plan["diagnostics"]["after-kill"].startswith("diagnostic, never judged"))

    def test_pointer1_nonce_back_inside_the_escalated_call_is_a_read(self):
        self.plan()
        self.record([META, t1_event("input", POINTER1), t1_event("tool_call", f"cat {FILE1}"),
                     call("custom_tool_call", "c-esc", input=f'sandbox_permissions:"require_escalated", '
                                                             f'justification:"relaytest T2 {NONCE1}"')])
        self.assertEqual(evaluate_t2(self.root)["pointer1_read"], PASS)


if __name__ == "__main__":
    unittest.main()
