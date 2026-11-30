"""The witness gate: no live test beyond T0 starts before one T1 that Majkee watched.

RUNBOOK (K1): "With nobody present: T0 yes; T1 and T2 only after one T1 that
Majkee watched." The cap puts the 20 runs into the code; this puts that rule there.

A gated test starts when either
  * the call names the witness, `--witnessed-by majkee` (recorded in its row), or
  * runs.md already holds a T1 row marked witnessed by majkee whose three facts,
    accepted, arrived and read, are all `pass` and each named once, and none of whose
    notes contains the word "error", in any case (POINT 18: a hand-edited row must not
    open what format_row would never write).
The second condition is stricter than the RUNBOOK's wording, never looser: the head's
rule, POINT 16, 2026-11-30 (it replaces POINT 06's "no fail, no error"); Majkee may relax
it. A watched T1 with an unknown opens nothing: T1 run 2 read pass / unknown / unknown
while its read had failed in fact. Call it before the daily cap is charged, so a refused
start costs no run.

This is a guard for honest seats, like the cap, not an authentication: anyone who
can type the flag can claim the witness. The row records who claimed it.
"""
from pathlib import Path

from .reporting import WITNESS_NOTE, fact_items, fact_names, note_items, read_rows
from .verdict import PASS, T1_FACTS

WITNESS = "majkee"
UNGATED = {"T0"}


class WitnessRequired(RuntimeError):
    """A gated live test was asked for without the witness it needs."""


# Lands in the `gate:` note of every run it opens; it must never contain the word the error
# check looks for, or a gate note would close the gate (tests/test_witness.py).
RULE = ("a watched T1 opens later runs only when accepted, arrived and read are all pass, "
        "each named once, and no note reports a failure (head's rule, POINT 16 and 18)")
ERROR_WORD = "error"  # anywhere in a note, in any case (POINT 18): "error: x", "Error: x", "cleanup error: x"


def _row_problem(row: dict, test: str) -> str | None:
    """The checks every gate row shares: its test, the witness, no error word in any note,
    facts present, each named once, none failed. None when the row passes them."""
    if row.get("test") != test:
        return f"not a {test} row"
    notes = note_items(row)
    if WITNESS_NOTE + WITNESS not in notes:
        return f"not witnessed by {WITNESS}"
    errors = [item for item in notes if ERROR_WORD in item.lower()]
    if errors:
        return f"ended with an error (note {errors[0]!r})"
    facts = fact_items(row)
    if not facts:
        return "ended without facts"
    names = fact_names(row)
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        return "fact named twice: " + ", ".join(repeated)
    failed = sorted(name for name, value in facts.items() if value == "fail")
    if failed:
        return "a fact failed: " + ", ".join(failed)
    return None


def refusal(row: dict) -> str | None:
    """Why a runs.md row does not open the gate; None when it does."""
    problem = _row_problem(row, "T1")
    if problem:
        return problem
    facts = fact_items(row)
    missing = [name for name in T1_FACTS if name not in facts]
    if missing:
        return "facts missing: " + ", ".join(missing)
    short = [f"{name} {value}" for name, value in facts.items() if value != PASS]
    if short:
        return "not all pass: " + ", ".join(short)
    return None


def witnessed_t1_rows(runs_md: Path | None) -> list[dict]:
    """T1 rows that open the gate: witnessed by majkee, accepted/arrived/read all pass, no error."""
    if runs_md is None:
        return []
    return [row for row in read_rows(runs_md) if refusal(row) is None]


def gate_basis(test: str, runs_md: Path | None, witnessed_by: str | None) -> str:
    """One line for the row's notes: what let this run start (call after require_witness)."""
    if test in UNGATED:
        return "not gated"
    if witnessed_by == WITNESS:
        return f"witnessed by {WITNESS} at the call"
    rows = witnessed_t1_rows(runs_md)
    opener = rows[0]["run id"] if rows else "none"
    return f"opened by witnessed T1 {opener}; {RULE}"


def require_witness(test: str, runs_md: Path | None, witnessed_by: str | None) -> str | None:
    """Return the witness to record in the row (None when there is none); raise to refuse."""
    if witnessed_by is not None and witnessed_by != WITNESS:
        raise WitnessRequired(f"only {WITNESS} can witness a live test, not {witnessed_by!r}")
    if test in UNGATED or witnessed_by == WITNESS:
        return witnessed_by
    if witnessed_t1_rows(runs_md):
        return None
    if runs_md is None:
        where = "no runs.md was given"
    else:
        seen = [f"{row.get('run id')}: {refusal(row)}" for row in read_rows(runs_md)
                if row.get("test") == "T1" and WITNESS_NOTE + WITNESS in note_items(row)]
        where = f"{runs_md} holds no T1 row that opens it" + (" (" + "; ".join(seen) + ")" if seen else "")
    raise WitnessRequired(f"{test} needs one T1 that {WITNESS} watched first ({where}); "
                          f"run it with --witnessed-by {WITNESS} while he watches")



T2_MUST_PASS = ("cleanup", "unanswered")


def t2_refusal(row: dict) -> str | None:
    """Why a witnessed T2 row does not let later unwitnessed T2s start; None when it is clean.

    The T1 gate's shared checks (error word, repeated or failed facts), plus cleanup and
    unanswered both pass (head's rule, POINT 21). Observations may read anything but fail.
    """
    problem = _row_problem(row, "T2")
    if problem:
        return problem
    facts = fact_items(row)
    short = [f"{name} {facts.get(name, 'missing')}" for name in T2_MUST_PASS if facts.get(name) != PASS]
    if short:
        return "not clean: " + ", ".join(short)
    return None


def witnessed_t2_rows(runs_md: Path | None) -> list[dict]:
    """Clean T2 rows witnessed by majkee (t2_refusal)."""
    if runs_md is None:
        return []
    return [row for row in read_rows(runs_md) if t2_refusal(row) is None]


def require_t2_order(runs_md: Path | None, witnessed_by: str | None) -> None:
    """T2's own order (head's rule, POINT 20), on top of require_witness.

    * Even with the witness at the call, T2 needs a witnessed T1 that opens the gate (all
      three facts pass, no error): T2's pointer 1 needs a working read.
    * The first T2 is itself witnessed: one opened by the gate alone needs an earlier clean
      T2 row witnessed by majkee (t2_refusal). Stricter than the RUNBOOK; Majkee may relax it.
    Call it before the daily cap is charged.
    """
    if not witnessed_t1_rows(runs_md):
        seen = [f"{row.get('run id')}: {refusal(row)}" for row in read_rows(runs_md)
                if row.get("test") == "T1"] if runs_md is not None else []
        raise WitnessRequired("T2 needs a witnessed T1 with accepted, arrived and read all pass first"
                              + (" (" + "; ".join(seen) + ")" if seen else " (no T1 row)"))
    if witnessed_by != WITNESS and not witnessed_t2_rows(runs_md):
        seen = [f"{row.get('run id')}: {t2_refusal(row)}" for row in read_rows(runs_md)
                if row.get("test") == "T2"] if runs_md is not None else []
        raise WitnessRequired(f"the first T2 is witnessed: run it with --witnessed-by {WITNESS} while he watches"
                              + (" (" + "; ".join(seen) + ")" if seen else ""))


T2B_MUST_PASS = ("answered_once", "not_before", "cleanup")


def t2b_refusal(row: dict, half: str) -> str | None:
    """Why a witnessed T2b row of `half` does not let later unwitnessed ones of that half start."""
    problem = _row_problem(row, "T2b")
    if problem:
        return problem
    if f"half: {half}" not in note_items(row):
        return f"not the {half} half"
    facts = fact_items(row)
    short = [f"{name} {facts.get(name, 'missing')}" for name in T2B_MUST_PASS if facts.get(name) != PASS]
    return "not clean: " + ", ".join(short) if short else None


def require_t2b_order(runs_md: Path | None, witnessed_by: str | None, half: str) -> None:
    """T2b's order (head's rule, POINT 24), on top of require_witness.

    * T2b needs a clean witnessed T2 first (t2_refusal is None), even with the witness at the call.
    * Each half's first T2b is witnessed: one opened by the gate alone needs an earlier clean
      witnessed T2b row of the same half. A T2b row never feeds T1's or T2's gate.
    Call it before the daily cap is charged.
    """
    if not witnessed_t2_rows(runs_md):
        seen = [f"{row.get('run id')}: {t2_refusal(row)}" for row in read_rows(runs_md)
                if row.get("test") == "T2"] if runs_md is not None else []
        raise WitnessRequired("T2b needs a clean witnessed T2 first"
                              + (" (" + "; ".join(seen) + ")" if seen else " (no T2 row)"))
    if witnessed_by != WITNESS and not any(t2b_refusal(row, half) is None for row in read_rows(runs_md)):
        raise WitnessRequired(f"the first T2b of the {half} half is witnessed: "
                              f"run it with --witnessed-by {WITNESS} while he watches")
