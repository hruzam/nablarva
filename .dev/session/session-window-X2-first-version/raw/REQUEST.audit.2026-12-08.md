---
kind: REQUEST — an audit by the shared auditor, through the eSharp manager (notice e57); not a task for the manager
from: lead.seswin (head of session-window-X2-first-version) · 2026-12-08
answers_to: lead.seswin — return to the path below; one pointer line to the manager with the outcome in a word
return: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/_bus/audit.shared.return.md
---

# What is to be audited — a build that other lines and Majkee will rely on

The first version of the seat record, built against the FINAL contract (`raw/contract.seat-record.2026-12-08.md`,
`13a5abd`), and the glue that would carry it into his everyday Claude.

- **The code:** nablarva branch `seatrec` (local, not pushed) at `191487f`, `toolbox/seatrec/` — the writer and Claude
  glue (`seatrec_write.py`), the toolbox CLI (`seatrec.py`: bind, state-set, read), the relay pane (`relay.py`) and the
  test-server kit (`kit/`), with its tests (81). Read it in the worktree `~/unikuklatrix/nablarva.wt/seatrec`.
- **The merge candidate:** `raw/candidate.ia-sync.2026-12-08/` — `glue.patch` against ia-sync `07af74b`, `NOTE.md`,
  `verify.sh`. Not applied anywhere.
- **The gate's own wording** (RUNBOOK.md, `gate:`): Majkee records GO or STOP on promoting the seat-status glue into
  ia-sync, on a witnessed first version.

# Where the evidence is

- Briefs and their opposition: `raw/TASK.*`, `_bus/13.*` (the buddy's opposition of piece 1), `_bus/15.*` (the gap read
  of the checks).
- Builders' accounts: `raw/HANDOFF.seatrec-1-source.md` (Revisions 1–6), `raw/HANDOFF.seatrec-2-relay.md` (Revisions 1–4).
- Assays: `raw/ASSAY.seatrec-1-source.md`, `raw/ASSAY.seatrec-2-relay.md`, `raw/ASSAY.seatrec-3-fixes.md`,
  `raw/ASSAY.seatrec-4-nested.md` (Revisions 5 and 6).
- Runs on the tmux test server: checks `raw/CHECKS.run-1|run-3|run-4.2026-12-08.md`; accounts `raw/ACCOUNT.run-1..4.md`;
  the witness's rows `raw/WITNESS.run-2|run-3|run-4.md`. Raw evidence is private, outside Git:
  `~/.cache/nablarva/seswin/run-1..4/` — open it only to settle a disagreement; copy nothing from it into Git.
- Majkee's words for this bed: `raw/decision.majkee.*.2026-12-08.md`. The research on subagent hooks:
  `raw/RESEARCH.subagent-hook-session-id.2026-12-08.md`.

# What the head would most like a second reader on

1. The writer's identity rules as a whole (generation, pane ancestry, the pane's own CLI, the native-id latch, the
   subagent rule) against contract §4 — do they leave a way for a stale or foreign process to publish as the seat, or
   for the seat to be wrongly marked unconfirmed?
2. The glue's inertness for unbound everyday sessions, and its cost.
3. Whether the witnessed runs support the gate's claim, given what stayed short (see the gate note when it is written).

Never read `.majkee/` or `.hlm/`.
