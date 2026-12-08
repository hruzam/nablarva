---
kind: TASK — run 4, a focused run before the gate; for the runner child of lead.seswin (it judges nothing)
by: lead.seswin · 2026-12-08
base: raw/TASK.run-1, raw/TASK.run-2 and raw/TASK.run-3 (2026-12-08) — their rails, stops and conventions hold, with the changes below
checks: raw/CHECKS.run-4.2026-12-08.md — the law of this run (its "Order" is binding)
run_worktree: /home/hruzam/unikuklatrix/nablarva.wt/seatrec-run, detached at b1bf15e
decision: raw/decision.majkee.run-4.2026-12-08.md
evidence: ~/.cache/nablarva/seswin/run-4/evidence/<check id>/ — private, outside Git (earlier runs' folders stay)
account: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ACCOUNT.run-4.md
---

# Run 4

## Before C0

- No Step 0 signal: run 3's Codex sample in `%0` **keeps running**; nothing is typed into `%0`, and no signal is sent.
- The run worktree is at `b1bf15e`; `git status --porcelain --ignored` must be empty (no `__pycache__`); if not,
  delete exactly the untracked `__pycache__/` directories under its `toolbox/seatrec/` (granted) and save the status.

## The checks, in the order the checks file gives, with these notes

- Run folder `~/.cache/nablarva/seswin/run-4` wherever the kit's sequence or earlier tasks say another.
- **C1:** the kit now starts the sample with `--permission-mode manual` by itself (do not add it to the start line);
  save `/proc/<pid>/cmdline` of the CLI.
- **Layout** right after C2, as in run 3, so the relay is showing before C4.
- **C4:** X1's fixed line pointing at a `ping.md` copy in a fresh `mktemp -d /tmp/swk-c4.XXXX` folder; when the
  permission dialog shows, save its capture and a snapshot, then answer with the option that allows **this one read
  only**; then snapshots until idle. Remove the folder. If no dialog shows, C4 is NOT RUN — try nothing else.
- **C13′:** in your own shell with `SEATREC_STATE_DIR=~/.cache/nablarva/seswin/run-3/state` (run 3's Codex seat):
  read its generation from the owned part; copy both parts; `state-set codex-sample --expect-gen <g>` with
  `carrier.kind=codex-queue carrier.target=<the thread id already recorded there> carrier.scope=thread
  carrier.provenance=declared` and **no** `carrier.checked_at` (expect refusal); copy both parts; then the same line
  with `carrier.checked_at=now`; the reader. Nothing typed into `%0`.
- **C11:** with the relay showing generation 1: read the tee and the runtime part until a new status-line input has
  arrived and the newest status-line `at` advanced; then at once pane-look on `%1` and `/exit`; read `#{pane_dead}` of
  `%1` every 0.2 s (bounded: 150 reads); on the first `1`, run the reader immediately and save its output with its
  start time; capture the relay pane every 0.5 s until it is gone (bounded: 60 captures). Save the newest status-line
  `at` from the runtime part as it was at the dead read.
- **C14:** `respawn.sh`, then `teardown.sh` (the relay is already gone); read back both panes' options and sizes.
- Every python call you make: `PYTHONDONTWRITEBYTECODE=1`. Prompts into `%1` are exactly: C4's line, its one
  permission answer, and C11's `/exit`.

## Account

At the path above; no ids, captures, transcripts or record contents. Reply in the five lines run 1's task asks for.
