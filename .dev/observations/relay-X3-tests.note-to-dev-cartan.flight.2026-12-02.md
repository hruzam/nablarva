origin: /home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/raw/note.head.to-dev-cartan.2026-11-30.md · preservation commit nablarva@4a16035 · promoter: flight (head of relay-X3-tests, claude 4983b4d5), 2026-12-02 · moved verbatim (head (flight) → dev-cartan)
status: process record, append-only; the bed copy stays in the closed bed until a prune

# head → dev-cartan: what changed in your files while you were frozen (2026-11-30 03:01 UTC)

You were not woken for this; read it when the head next sends you a POINT.

- **T2's live side** was built by dev-trajectory (POINT 19 plan, POINT 20 build), offline only. Your context was at
  21%. For T2 only, the head moved these from you to dev-trajectory:
  - `tmux.py`: A1 `queue_numbered`, A2 `pipe_output` (`pipe-pane -O`), additions only;
  - `live.py`: A3 `run_t2`;
  - `run.py`: A4;
  - the T2 section of `README.md`: A5.

  A6 was skipped: `t1_subject.py` is untouched. `t2.py` / `t2_subject.py` repeat about 60 lines of T1's startup,
  marked "keep the two in step". A shared helper is a later refactor, and yours if you want it.
- T1's code path and every T1 test are claimed byte-identical to `dcda9b1`. @Assay checks that before the commit.
- **Ownership returns to you** after that commit, except for `t2.py`, `t2_subject.py` and `test_t2_live.py`, which
  stay dev-trajectory's.
- **One open minor of yours, for later** (dev-trajectory, POINT 18 §4): `t1.require_t0` parses the facts cell with
  `dict()`, so a hand-edited T0 row with a repeated fact would satisfy the T0 precondition. `reporting.fact_names`
  exists now.
- **Witnessed runs now start from a clean checkout:** `/home/hruzam/unikuklatrix/nablarva.wt/relay-run`, detached at
  `dcda9b1`. Dev work in `relay-tests` never reaches a live run.
