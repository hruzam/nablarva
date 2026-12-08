---
kind: TASK — assay of build piece 1 (the source); for one assay child of lead.seswin that wrote none of it
by: lead.seswin · 2026-12-08
subject: /home/hruzam/unikuklatrix/nablarva.wt/seatrec — toolbox/seatrec/ (uncommitted, branch seatrec)
verdict_path: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ASSAY.seatrec-1-source.md
---

# Assay — seatrec piece 1

**One sentence.** Judge whether `toolbox/seatrec/` does what its task and the FINAL contract require, from the code and
from evidence you produce yourself — PASS or FAIL, item by item.

## Order (evidence before account)

1. Read the contract: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`
2. Read the task: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/TASK.seatrec-1-source.2026-12-08.md`
   — "Fixed by the head" items 1–12 and the "Tests" list are your checklist.
3. Read the head's rulings below — they amend the checklist.
4. Read the code (`seatrec_write.py`, `seatrec.py`, `README.md`, `tests/`) and run the suite from the worktree root:
   `python3 -m unittest discover toolbox/seatrec/tests`.
5. Probe what the suite could pass while wrong — your own adversarial checks, written and run in a temp dir of your
   own (not in the worktree), on private tmux servers only. At least: a backgrounded or re-parented publisher is
   rejected; a publication carrying a retired generation is rejected; a status-line field is `glue silent` past its
   own producer's declared refresh while a fresh hook exists; `seatrec_write.py` copied alone works; a torn or
   hand-corrupted part file does not crash the glue (it stays silent, exit 0) and the reader says something honest.
6. Only then read the writer's account, `raw/HANDOFF.seatrec-1-source.md` (with its "Revision 1"), to check its
   claims against what you found. Say where it overstates.

## The head's rulings (they amend the task)

- Accepted as built: a publication without a session id is rejected; the runtime header carries `cli`; the glue's
  lookup returns `pane_id` and checks it equals `$TMUX_PANE` (tmux answers for another pane when the target is gone);
  hook source `hook:<hook_event_name>`, and the hook re-times `native_id`; after a latch, original-id publications
  still merge while the latch holds; `state-set` fails closed when it cannot check its own pane, and refuses no pairs
  (no heartbeat — owned fields have no age rule); the reader takes a bounded shared lock to read both parts.
- Word mapping (contract §5) as built, with one correction: `pane absent` also covers a pane running something else, a
  respawned pane and a pane carrying another seat's name (the detail is printed); `rebound` also covers a pane whose
  `@seat_generation` differs from the record; `glue silent` covers a bound seat that has not yet published. **A seat
  with no record at all must print `identity unconfirmed`** (§6b), `unnamed` beside it allowed.
- Added: `state-set --expect-gen N`, refused on mismatch.
- Refuted, no change: "a Codex pane reports `node`" — live tmux reported `codex` for three Codex panes on this host.

## Rails

- Read-only on the worktree: never edit, add or delete a file under `/home/hruzam/unikuklatrix/nablarva.wt/seatrec`;
  no git writes. Your own probes live in a temp dir you remove when done.
- tmux: private servers you create (`-S` a socket in your temp dir) only. Never the default server, never
  `-L sandbox-server`, never `sandbox-terwor`.
- Never read or list `.majkee/` or `.hlm/`. Do not fix anything — report it.

## Verdict (write it at verdict_path, via your shell; short)

First line `PASS` or `FAIL`. Then one row per checklist item and per probe: PASS/FAIL, the evidence (a command and
its output lines, or file:line). Then where the handoff overstates. Then any defect the head should know even under a
PASS, strongest first.
