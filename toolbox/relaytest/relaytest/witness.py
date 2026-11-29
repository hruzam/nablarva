"""The witness gate: no live test beyond T0 starts before one T1 that Majkee watched.

RUNBOOK (K1): "With nobody present: T0 yes; T1 and T2 only after one T1 that
Majkee watched." The cap puts the 20 runs into the code; this puts that rule there.

A gated test starts when either
  * the call names the witness, `--witnessed-by majkee` (recorded in its row), or
  * runs.md already holds a T1 row marked witnessed by majkee that ended with facts,
    no fact `fail` and no `error:` note (`pass` and `unknown` both count).
The second condition is stricter than the RUNBOOK's wording, never looser: the head's
rule, POINT 06, 2026-11-29; Majkee may relax it. A watched T1 with a fail opens nothing.
Call it before the daily cap is charged, so a refused start costs no run.

This is a guard for honest seats, like the cap, not an authentication: anyone who
can type the flag can claim the witness. The row records who claimed it.
"""
from pathlib import Path

from .reporting import WITNESS_NOTE, fact_items, note_items, read_rows

WITNESS = "majkee"
UNGATED = {"T0"}


class WitnessRequired(RuntimeError):
    """A gated live test was asked for without the witness it needs."""


RULE = "a watched T1 opens later runs only with no fact fail and no error (head's rule, POINT 06)"


def refusal(row: dict) -> str | None:
    """Why a runs.md row does not open the gate; None when it does."""
    if row.get("test") != "T1":
        return "not a T1 row"
    notes = note_items(row)
    if WITNESS_NOTE + WITNESS not in notes:
        return f"not witnessed by {WITNESS}"
    if any(item.startswith("error:") for item in notes):
        return "ended with an error"
    facts = fact_items(row)
    if not facts:
        return "ended without facts"
    failed = sorted(name for name, value in facts.items() if value == "fail")
    if failed:
        return "a fact failed: " + ", ".join(failed)
    return None


def witnessed_t1_rows(runs_md: Path | None) -> list[dict]:
    """T1 rows that open the gate: witnessed by majkee, facts present, none fail, no error."""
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

