---
kind: TASK — assay of the fixes after run 2 (piece 1 Revision 4, piece 2 Revision 4); for one assay child of lead.seswin that wrote none of it
by: lead.seswin · 2026-12-08
subject: /home/hruzam/unikuklatrix/nablarva.wt/seatrec — `git diff 3aa71f0` plus the untracked files (`git status --porcelain -uall`)
verdict_path: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ASSAY.seatrec-3-fixes.md
---

# Assay — the fixes after run 2

**One sentence.** Judge whether the changes since `3aa71f0` fix what run 2's witness found and break nothing — from the
code and your own evidence — PASS or FAIL, item by item.

## Order (evidence before account)

1. The contract, §3, §4, §8: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`
2. What was found: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/WITNESS.run-2.md`
   (rows C13, C14, C15) and run 1's stop (NO_COLOR) in `raw/ACCOUNT.run-1.md`.
3. The checklist below. Then the diff and the new files; then the full suite from the worktree root:
   `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests`.
4. Your own probes (temp dir, private tmux servers, stand-ins only), at least one per item.
5. Only then the writers' accounts: the "Revision 4" sections of `raw/HANDOFF.seatrec-1-source.md` and
   `raw/HANDOFF.seatrec-2-relay.md`. Say where they overstate.

## Checklist

1. `bind --cli codex` writes the owned part and the pane options only — no `<seat>.runtime`; an older runtime part is
   retired (removed); the reader says `runtime unavailable` for it, liveness from the process, never `glue silent`.
2. The glue refuses to create a runtime part for a seat whose owned `binding.cli` is codex.
3. A seat rebound from claude to codex has no current runtime part; from codex to claude, the Claude glue publishes again.
4. `kit/bind.sh` records the pane's prior `@seat_*` and `teardown.sh` restores them exactly, the CLI running or not;
   it refuses the same wrong targets `start-claude.sh` refuses.
5. No bytecode: every python call the kit makes runs with `-B`; `toolbox/seatrec/.gitignore` lists `__pycache__/`;
   a kit sequence from a clean copy leaves no `__pycache__`.
6. `start-claude.sh` unsets `NO_COLOR` for the CLI (check the exec'd environment of a stand-in), and says so in the receipt.
7. Every file the kit writes in the run folder is 0600 (`kit.made` included).
8. Nothing earlier regressed: the full suite passes, and piece 1's earlier invariants (generation, ancestry, the latch,
   dead panes, malformed parts) still hold under one probe each.

## Rails

- Every command that could write a seat record runs with `SEATREC_STATE_DIR` set to your temp dir — the real
  `~/.local/state/nablarva/seats/` is never written. Check its listing before and after, and report both.
- Read-only on the worktree; no git writes. tmux only on private servers you create; never the default server, never
  `-L sandbox-server`. **Never a real `claude` or `codex`**: put your stand-in first on PATH and start every pane with
  `-f /dev/null` and an environment you set (`env -i …`), so no shell profile can rewrite PATH — the last assay slipped
  here once. Never read or list `.majkee/` or `.hlm/`. Fix nothing. Remove your temp dir.

## Verdict (at verdict_path, via your shell; short)

First line `PASS` or `FAIL`. One row per item and probe with its evidence. Then where the accounts overstate. Then any
defect the head should know even under a PASS, strongest first.
