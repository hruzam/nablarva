"""The witness gate and the runs.md reader it stands on. Offline: no live start is possible here."""
import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support
from relaytest import reporting
from relaytest.reporting import append_run_row, read_rows, split_row
from relaytest import witness
from relaytest.witness import WitnessRequired, require_witness, witnessed_t1_rows

RUN_PY = support.TOOL_ROOT / "run.py"
RUN_2_ROW = ("| 20261130T020601Z-6376d498 | T1 | d661303000f9 · src f86f105416b3 | codex: codex-cli 0.172.0"
             " | accepted: pass · arrived: unknown · read: unknown"
             " | witness_wait: 76.872 · startup: 83.022 · after_queue: 180.414 · teardown: 0.108 · total: 263.743"
             " | 71477 | witnessed by: majkee · gate: witnessed by majkee at the call · model: gpt-6-luna |\n")


ALL_PASS = {"accepted": "pass", "arrived": "pass", "read": "pass"}


def summary(run_id, test, **extra):
    return {"run_id": run_id, "test": test, "facts": dict(ALL_PASS), "tokens": 0, **extra}


class Rows(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.runs_md = Path(self._scratch.name) / "runs.md"

    def tearDown(self):
        self._scratch.cleanup()

    def test_written_rows_read_back_by_header(self):
        append_run_row(self.runs_md, summary("r1", "T0"))
        append_run_row(self.runs_md, summary("r2", "T1", witnessed_by="majkee", error="a | b"))
        rows = read_rows(self.runs_md)
        self.assertEqual([(r["run id"], r["test"]) for r in rows], [("r1", "T0"), ("r2", "T1")])
        self.assertEqual(reporting.note_items(rows[1]), ["witnessed by: majkee", "error: a | b"])
        self.assertEqual(reporting.note_items(rows[0]), [])

    def test_split_row_reads_escaped_pipes(self):
        self.assertEqual(split_row("| a \\| b | c\\d |"), ["a | b", "c\\d"])
        self.assertEqual(split_row("not a row"), [])

    def test_lines_that_do_not_fit_are_skipped(self):
        self.runs_md.write_text(reporting.HEADER + "| too | few |\nprose line\n")
        append_run_row(self.runs_md, summary("r1", "T1"))
        self.assertEqual([r["run id"] for r in read_rows(self.runs_md)], ["r1"])

    def test_missing_file_has_no_rows(self):
        self.assertEqual(read_rows(self.runs_md), [])

    def test_witness_is_the_first_note(self):
        row = reporting.format_row(summary("r1", "T1", witnessed_by="majkee", error="x"))
        self.assertIn("| witnessed by: majkee · error: x |", row)


class Gate(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.runs_md = Path(self._scratch.name) / "runs.md"

    def tearDown(self):
        self._scratch.cleanup()

    def test_t0_needs_no_witness_and_may_record_one(self):
        self.assertIsNone(require_witness("T0", None, None))
        self.assertEqual(require_witness("T0", None, "majkee"), "majkee")

    def test_t1_and_t2_refuse_without_a_witness(self):
        append_run_row(self.runs_md, summary("r0", "T0", witnessed_by="majkee"))
        for test in ("T1", "T2", "T2b", "T3"):
            with self.assertRaises(WitnessRequired) as caught:
                require_witness(test, self.runs_md, None)
            self.assertIn("--witnessed-by majkee", str(caught.exception))

    def test_explicit_witness_opens_and_is_returned_for_the_row(self):
        self.assertEqual(require_witness("T1", None, "majkee"), "majkee")

    def test_only_majkee_can_witness(self):
        for name in ("Majkee", "head", "dev-cartan", ""):
            with self.assertRaises(WitnessRequired):
                require_witness("T1", None, name)

    def test_a_witnessed_t1_row_opens_later_runs(self):
        append_run_row(self.runs_md, summary("r1", "T1", witnessed_by="majkee"))
        self.assertIsNone(require_witness("T1", self.runs_md, None))
        self.assertIsNone(require_witness("T2", self.runs_md, None))

    def test_rows_that_do_not_count(self):
        append_run_row(self.runs_md, summary("r1", "T1"))                                   # not witnessed
        append_run_row(self.runs_md, summary("r2", "T0", witnessed_by="majkee"))            # not T1
        append_run_row(self.runs_md, summary("r3", "T1", witnessed_by="majkee", error="x"))  # broke
        append_run_row(self.runs_md, summary("r4", "T1", witnessed_by="head"))               # wrong witness
        self.assertEqual(witnessed_t1_rows(self.runs_md), [])
        with self.assertRaises(WitnessRequired):
            require_witness("T2", self.runs_md, None)

    def test_a_note_cannot_be_faked_through_the_error_text(self):
        append_run_row(self.runs_md, summary("r1", "T1", error="boom · witnessed by: majkee"))
        self.assertEqual(witnessed_t1_rows(self.runs_md), [])

    def test_missing_runs_md_refuses(self):
        with self.assertRaises(WitnessRequired):
            require_witness("T1", self.runs_md, None)


class HeadsRule(unittest.TestCase):
    """POINT 16: a watched T1 opens later runs only when all three facts pass and there is no error."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.runs_md = Path(self._scratch.name) / "runs.md"

    def tearDown(self):
        self._scratch.cleanup()

    def watched(self, facts, **extra):
        append_run_row(self.runs_md, summary("w1", "T1", witnessed_by="majkee", **extra) | {"facts": facts})

    def assert_refused(self, reason):
        self.assertEqual(witnessed_t1_rows(self.runs_md), [])
        with self.assertRaises(WitnessRequired) as caught:
            require_witness("T2", self.runs_md, None)
        self.assertIn(reason, str(caught.exception))

    def test_all_three_pass_opens(self):
        self.watched(ALL_PASS)
        self.assertIsNone(require_witness("T2", self.runs_md, None))

    def test_an_unknown_does_not_open(self):
        for fact in ("accepted", "arrived", "read"):
            with self.subTest(fact=fact):
                self.runs_md.unlink(missing_ok=True)
                self.watched(ALL_PASS | {fact: "unknown"})
                self.assert_refused(f"not all pass: {fact} unknown")

    def test_a_missing_fact_does_not_open(self):
        self.watched({"accepted": "pass", "arrived": "pass"})
        self.assert_refused("facts missing: read")

    def test_t1_run_2_row_does_not_open(self):
        # The row exactly as runs.md holds it (2026-11-30). Its read failed in fact: the turn
        # completed with no secret back (POINT 16). Under POINT 06's rule this row opened the gate.
        self.runs_md.write_text(reporting.HEADER + RUN_2_ROW)
        [row] = read_rows(self.runs_md)
        self.assertEqual(witness.refusal(row), "not all pass: arrived unknown, read unknown")
        self.assert_refused("20261130T020601Z-6376d498: not all pass: arrived unknown, read unknown")

    def test_refused_when_a_fact_failed(self):
        for fact in ("accepted", "arrived", "read"):
            with self.subTest(fact=fact):
                self.runs_md.unlink(missing_ok=True)
                self.watched({"accepted": "pass", "arrived": "pass", "read": "pass"} | {fact: "fail"})
                self.assert_refused(f"a fact failed: {fact}")

    def test_refused_when_it_ended_with_an_error(self):
        self.watched({"accepted": "pass", "arrived": "pass", "read": "pass"}, error="TimeoutError: x")
        self.assert_refused("ended with an error")

    def test_refused_when_it_ended_without_facts(self):
        self.watched({})
        self.assert_refused("ended without facts")

    def test_a_later_clean_watched_t1_opens_after_a_failed_one(self):
        self.watched({"accepted": "pass", "arrived": "pass", "read": "fail"})
        append_run_row(self.runs_md, summary("w2", "T1", witnessed_by="majkee"))
        self.assertEqual([row["run id"] for row in witnessed_t1_rows(self.runs_md)], ["w2"])

    def test_gate_basis_names_what_opened_it(self):
        self.watched({"accepted": "pass", "arrived": "pass", "read": "pass"})
        self.assertEqual(witness.gate_basis("T0", None, None), "not gated")
        self.assertEqual(witness.gate_basis("T1", None, "majkee"), "witnessed by majkee at the call")
        basis = witness.gate_basis("T2", self.runs_md, None)
        self.assertTrue(basis.startswith("opened by witnessed T1 w1; "), basis)
        self.assertIn("head's rule", basis)
        row = reporting.format_row(summary("r9", "T2", gate=basis))
        self.assertIn("gate: opened by witnessed T1 w1", row)

    def test_fact_items_reads_the_cell_back(self):
        self.watched({"accepted": "pass", "read": "unknown"})
        [row] = read_rows(self.runs_md)
        self.assertEqual(reporting.fact_items(row), {"accepted": "pass", "read": "unknown"})
        self.assertEqual(reporting.fact_items({"facts": "—"}), {})


WATCHED_NOTES = "witnessed by: majkee · gate: witnessed by majkee at the call · model: gpt-6-luna"


def hand_row(facts, notes=WATCHED_NOTES):
    """A runs.md row typed by hand: format_row would never write these shapes."""
    return f"| h1 | T1 | d661303000f9 | codex: codex-cli 0.172.0 | {facts} | total: 1 | 0 | {notes} |\n"


class HandEditedRows(unittest.TestCase):
    """POINT 18 (@Assay's findings): a hand-edited row must not open the gate."""

    CLEAN = "accepted: pass · arrived: pass · read: pass"

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.runs_md = Path(self._scratch.name) / "runs.md"

    def tearDown(self):
        self._scratch.cleanup()

    def refusal_of(self, line):
        self.runs_md.write_text(reporting.HEADER + line)
        [row] = read_rows(self.runs_md)
        return witness.refusal(row)

    def assert_refused(self, line, reason):
        self.assertEqual(self.refusal_of(line), reason)
        self.assertEqual(witnessed_t1_rows(self.runs_md), [])
        with self.assertRaises(WitnessRequired) as caught:
            require_witness("T2", self.runs_md, None)
        self.assertIn(reason, str(caught.exception))

    def test_the_clean_hand_row_opens(self):
        # The control: the shapes below differ from this one in a single place each.
        self.assertIsNone(self.refusal_of(hand_row(self.CLEAN)))

    def test_a_fact_named_twice_is_refused(self):
        self.assert_refused(hand_row("accepted: fail · accepted: pass · arrived: pass · read: pass"),
                            "fact named twice: accepted")
        self.assert_refused(hand_row("accepted: pass · arrived: pass · read: unknown · read: pass"),
                            "fact named twice: read")

    def test_error_anywhere_in_any_case_is_refused(self):
        for note in ("Error: x", "cleanup error: x", "ERROR", "error: TimeoutError: x"):
            with self.subTest(note=note):
                self.assert_refused(hand_row(self.CLEAN, f"{WATCHED_NOTES} · {note}"),
                                    f"ended with an error (note {note!r})")

    def test_no_gate_note_can_close_the_gate(self):
        # Every gate basis is written into a row's notes; none may carry the error word.
        self.runs_md.write_text(reporting.HEADER + hand_row(self.CLEAN))
        for basis in (witness.gate_basis("T0", None, None), witness.gate_basis("T1", None, "majkee"),
                      witness.gate_basis("T2", self.runs_md, None)):
            self.assertNotIn(witness.ERROR_WORD, basis.lower(), basis)

    def test_fact_names_keeps_repeats_in_order(self):
        row = {"facts": "accepted: fail · accepted: pass · read: pass"}
        self.assertEqual(reporting.fact_names(row), ["accepted", "accepted", "read"])
        self.assertEqual(reporting.fact_names({"facts": "—"}), [])


def _load_run_py():
    spec = importlib.util.spec_from_file_location("relaytest_run_cli", RUN_PY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@unittest.skipUnless("--witnessed-by" in RUN_PY.read_text(), "run.py has no --witnessed-by yet (dev-cartan's side)")
class RunPyWiring(unittest.TestCase):
    """run.py refuses T1 and T2 before anything is charged or started.

    Every live path is stubbed at every name it is bound to, in every loaded package
    module: the run entries are recording mocks, and the tmux wrapper, the run
    creator and the cap raise. So a moved import cannot reach a real run, the real
    runs folder or the real cap ledger.
    """

    RAISING = ("RunTmux", "create_run", "reserve_run", "private_directory")
    ENTRIES = ("run_t1", "run_t2", "run_t2b")

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.runs_md = Path(self._scratch.name) / "runs.md"
        self.runs_md.write_text(reporting.HEADER)
        for path in sorted((support.TOOL_ROOT / "relaytest").glob("*.py")):
            importlib.import_module("relaytest." + path.stem) if path.stem != "__init__" else None

    def tearDown(self):
        self._scratch.cleanup()

    def call(self, *argv):
        module = _load_run_py()
        live = {name: mock.MagicMock(return_value={"facts": {"accepted": "pass"}}) for name in self.ENTRIES}
        output = io.StringIO()
        with contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch.object(sys, "argv", ["run.py", *argv]))
            for name, loaded in list(sys.modules.items()):
                if name != "relaytest" and not name.startswith("relaytest."):
                    continue
                for attribute in self.RAISING:
                    if hasattr(loaded, attribute):
                        stack.enter_context(mock.patch.object(
                            loaded, attribute, mock.MagicMock(side_effect=AssertionError(
                                f"{name}.{attribute} reached in an offline test"))))
                for attribute, fake in live.items():
                    if hasattr(loaded, attribute):
                        stack.enter_context(mock.patch.object(loaded, attribute, fake))
            stack.enter_context(mock.patch("relaytest.live.run_t1", live["run_t1"], create=True))
            stack.enter_context(mock.patch("relaytest.live.run_t2", live["run_t2"], create=True))
            stack.enter_context(mock.patch("relaytest.live.run_t2b", live["run_t2b"], create=True))
            stack.enter_context(contextlib.redirect_stdout(output))
            stack.enter_context(contextlib.redirect_stderr(output))
            try:
                code = module.main()
            except SystemExit as exit_:
                code = exit_.code
        return code, output.getvalue(), live

    def test_t1_and_t2_refused_without_witness(self):
        for test in ("T1", "T2"):
            code, text, live = self.call("--live", test, "--runs-md", str(self.runs_md))
            self.assertNotEqual(code, 0, test)
            self.assertIn("witness", text.lower(), test)
            self.assertFalse(any(fake.called for fake in live.values()), test)

    def test_witnessed_t2_needs_a_clean_witnessed_t1_row_first(self):
        # POINT 20: run.py refuses it before run_t2 starts, from the same reader the gate uses.
        code, text, live = self.call("--live", "T2", "--runs-md", str(self.runs_md), "--witnessed-by", "majkee")
        self.assertNotEqual(code, 0)
        self.assertIn("T2 needs a witnessed T1", text)
        live["run_t2"].assert_not_called()
        append_run_row(self.runs_md, summary("t1", "T1", witnessed_by="majkee"))
        code, text, live = self.call("--live", "T2", "--runs-md", str(self.runs_md), "--witnessed-by", "majkee")
        live["run_t2"].assert_called_once()
        self.assertIn("majkee", repr(live["run_t2"].call_args))

    def test_t2b_needs_a_half_a_named_claude_model_and_a_clean_witnessed_t2(self):
        # POINT 24: all refused by run.py before run_t2b starts.
        base = ("--live", "T2b", "--runs-md", str(self.runs_md), "--witnessed-by", "majkee")
        for argv, reason in (((), "--half"), (("--half", "claude"), "--model"),
                             (("--half", "codex"), "T2b needs a clean witnessed T2")):
            code, text, live = self.call(*base, *argv)
            self.assertNotEqual(code, 0, argv)
            self.assertIn(reason, text, argv)
            live["run_t2b"].assert_not_called()
        append_run_row(self.runs_md, summary("t1", "T1", witnessed_by="majkee"))
        append_run_row(self.runs_md, {"run_id": "t2", "test": "T2", "witnessed_by": "majkee", "tokens": 0,
                                      "facts": {"unanswered": "pass", "cleanup": "pass"}})
        code, text, live = self.call(*base, "--half", "claude", "--model", "model-named")
        live["run_t2b"].assert_called_once()
        self.assertEqual(live["run_t2b"].call_args.kwargs["half"], "claude")
        self.assertEqual(live["run_t2b"].call_args.kwargs["model"], "model-named")

    def test_witnessed_t1_starts_and_passes_the_witness_on(self):
        code, text, live = self.call("--live", "T1", "--runs-md", str(self.runs_md), "--witnessed-by", "majkee")
        live["run_t1"].assert_called_once()
        self.assertIn("majkee", repr(live["run_t1"].call_args))


if __name__ == "__main__":
    unittest.main()
