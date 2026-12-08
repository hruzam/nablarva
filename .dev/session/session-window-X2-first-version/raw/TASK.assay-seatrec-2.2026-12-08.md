---
kind: TASK — assay of build piece 2 (relay pane, kit) and of piece 1's Revisions 2–3; for one assay child of lead.seswin that wrote none of it
by: lead.seswin · 2026-12-08
subject: /home/hruzam/unikuklatrix/nablarva.wt/seatrec — toolbox/seatrec/ (piece 1 committed deff84d; its Revisions 2–3 and all of piece 2 uncommitted)
verdict_path: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ASSAY.seatrec-2-relay.md
---

# Assay — seatrec piece 2, and piece 1's later revisions

**One sentence.** Judge whether the relay pane and the test-server kit do what their task requires, and whether piece
1's Revisions 2 and 3 hold — from the code and evidence you produce yourself — PASS or FAIL, item by item.

## Order (evidence before account)

1. The contract: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`
2. Piece 2's task — "Fixed by the head" 1–3 and its "Tests" list are your checklist:
   `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/TASK.seatrec-2-relay.2026-12-08.md`
3. The head's rulings below — they amend the checklist.
4. The code (`relay.py`, `kit/`, the README's piece-2 sections, the new tests; piece 1's diff since deff84d:
   `git -C /home/hruzam/unikuklatrix/nablarva.wt/seatrec diff deff84d -- toolbox/seatrec/seatrec.py toolbox/seatrec/seatrec_write.py`),
   then the full suite from the worktree root: `python3 -m unittest discover toolbox/seatrec/tests`.
5. Your own probes, in a temp dir of your own, on private tmux servers only, at least:
   - the relay never sends keys or writes a file (watch its tmux calls and the state dir);
   - the relay at a narrow width never prints a row wider than the pane, and its unknown words survive the cut;
   - `pane absent` for two reads then live again does not exit the relay; three in a row does; `rebound` exits at once;
   - the kit's scripts refuse a target outside their recorded pane and window; nothing they run is server-wide;
   - `layout.sh` → `teardown.sh` leaves pane and window options and the window size exactly as before (read back);
   - `respawn.sh` refuses a live pane and an unrecorded pane; after exit → respawn → start, the generation is 2 and a
     reader holding 1 says `rebound`;
   - Revision 3: a dead pane kept by `remain-on-exit` reads `pane absent` (`pane dead`), `bind` refuses it;
   - Revision 2: a malformed part file gives `bind` and `state-set` one line and exit 2, no traceback;
   - the rendered settings: absolute paths, `refreshInterval` R, the glue declares 2R, every glue call in the
     foreground, `SEATREC_STATE_DIR` carried; a publication through the wrapper lands only in the given directory.
6. Only then the writers' accounts — `raw/HANDOFF.seatrec-2-relay.md` (with Revision 1) and the Revision 2–3 sections
   of `raw/HANDOFF.seatrec-1-source.md` — to check their claims against what you found. Say where they overstate.

## The head's rulings (they amend the checklist)

- Accepted as built: `start-claude.sh` refuses unless it is the pane's own process (run with `exec`), and a refusal
  hands the pane to the shell; `layout.sh` resizes nothing and records the window size and `window-size`,
  `teardown.sh` resizes back first and then restores or unsets `window-size`; teardown restores the pane's earlier
  `@seat_*` values (recorded before the bind) instead of only clearing them; the relay's unknown words lead row 2.
- Revision 1: `--refresh` is declared at 2R with `refreshInterval` R (the producer's declaration carries its jitter;
  the reader has no grace); the relay exits on `pane absent` only after three reads in a row; `layout.sh` sets
  `remain-on-exit` on the Claude pane and teardown restores it; `kit/respawn.sh` exists for Majkee's released restart
  (`raw/decision.majkee.run-release.2026-12-08.md`); `SEATREC_STATE_DIR` passes through the kit.
- Revision 2: with `SEATREC_TEE_DIR` set, the status-line wrapper and the hook calls tee their raw stdin (UTC ms,
  producer) before the glue — unset writes nothing; `start-claude.sh` writes an ordered, timed receipt (checks → bind
  result with generation → exec line, or the refusal's reason last); the reader requires the 6-column pane row (with
  `pane_dead`) — the one line of piece 1's `seatrec.py` piece 2's builder was granted.
- Piece 1's Revision 3: the reader, `bind` and the glue read `#{pane_dead}` — a dead pane is `pane absent` (`pane
  dead`), bind refuses it, the glue writes nothing.
- Probe these too: the tee never alters the bytes the glue receives and never writes when unset; the receipt's order
  is bind before exec; a 5-column pane row is rejected by the reader, not read as live.

## Rails

- **Every command you run that could write a seat record runs with `SEATREC_STATE_DIR` set to your temp dir.** The real
  `~/.local/state/nablarva/seats/` is never written (the last assay wrote there once by forgetting this).
- Read-only on the worktree: never edit, add or delete a file there; no git writes.
- tmux: private servers you create (`-S` a socket in your temp dir) only. Never the default server, never
  `-L sandbox-server`, never `sandbox-terwor`. Never start a real `claude` or `codex`; stand-ins only.
- Never read or list `.majkee/` or `.hlm/`. Do not fix anything — report it. Remove your temp dir when done.

## Verdict (write it at verdict_path, via your shell; short)

First line `PASS` or `FAIL`. One row per checklist item and per probe: PASS/FAIL and the evidence (a command and its
output lines, or file:line). Then where the handoffs overstate. Then any defect the head should know even under a PASS,
strongest first.
