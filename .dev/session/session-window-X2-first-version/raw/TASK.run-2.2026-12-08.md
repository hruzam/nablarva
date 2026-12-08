---
kind: TASK — close run 1 by Majkee's chosen route, then run 2 of the same checks; for the runner child of lead.seswin (it judges nothing)
by: lead.seswin · 2026-12-08
base: raw/TASK.run-1.2026-12-08.md — everything in it holds, with the changes below
decision: raw/decision.majkee.end-sample.2026-12-08.md
evidence: ~/.cache/nablarva/seswin/run-2/evidence/<check id>/ — private, outside Git (run 1's folder stays as it is)
account: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ACCOUNT.run-2.md
---

# Run 2

## Step 0 — close run 1 (Majkee: "Signal, no keystroke"), evidence under run-2/evidence/S0/

1. Look (read-only): `%1`'s `pane_pid`, `pane_current_command`, `pane_dead`, `remain-on-exit`, its `@seat_*`
   options; the process at that pid (`/proc/<pid>/comm`, its cwd). Proceed only if `%1` is in window `claude-sample` of
   session `sandbox`, runs `claude`, and the pid's command is claude.
2. `tmux -L sandbox-server set-option -p -t %1 remain-on-exit on`.
3. One `kill -TERM <that pid>`. Then read `#{pane_dead}` of `%1` until it is 1 (bounded: at most 30 reads, 1 s apart);
   if it never dies, **stop and report** — no other signal.
4. `respawn.sh claude-sample %1` from run 1's kit environment (`SEATREC_KIT_RUN=~/.cache/nablarva/seswin/run-1`,
   `SEATREC_STATE_DIR=…/run-1/state`), then `teardown.sh` with the same environment; then set `remain-on-exit` on `%1`
   back to its C0 value from run 1's evidence (`off` unless C0 says otherwise).
5. Read back and save: the listing, `%1`'s options (no `@seat_*` unless C0 had them), the window size, `%1` on a plain
   shell. If teardown or respawn refuses, stop and report.
6. The run worktree: delete exactly the untracked `__pycache__/` directories CT left under
   `/home/hruzam/unikuklatrix/nablarva.wt/seatrec-run/toolbox/seatrec/` — nothing else — then save
   `git -C …/seatrec-run status --porcelain` (must be empty) and its HEAD (3aa71f0). This one deletion is granted.

## Then the checks, C0, CT, C1–C15, exactly as run 1's task says, with these changes

- The run folder is `~/.cache/nablarva/seswin/run-2` everywhere run 1's task or the kit's sequence says `run-1`
  (`SEATREC_KIT_RUN`, `SEATREC_STATE_DIR=…/run-2/state`, `SEATREC_TEE_DIR=…/run-2/tee`).
- **The Claude start line carries `-u NO_COLOR`**: `cd ~/.cache/nablarva/session-window/sample-claude && exec env -u
  NO_COLOR SEATREC_KIT_RUN=… SEATREC_STATE_DIR=… SEATREC_TEE_DIR=… SEATREC_KIT_REFRESH=5 bash <RW>/toolbox/seatrec/kit/start-claude.sh claude-sample %1`.
  C1 also saves the CLI's environment entries `NO_COLOR`, `TERM`, `COLORTERM` (from `/proc/<pid>/environ`).
- The Codex start line in C13 also carries `env -u NO_COLOR` before `codex …`.
- CT runs with `PYTHONDONTWRITEBYTECODE=1` and `SEATREC_STATE_DIR=…/run-2/state` set, so it leaves nothing in the run
  worktree; C0's and C15's worktree status must be empty.
- Pane-look's row 5 is **not** relaxed. If emptiness is still ambiguous with `NO_COLOR` unset, stop again and report.

## Rails, stops, account

As in run 1's task. The account goes to the path above, with a first section for Step 0. Reply in the five lines run
1's task asks for.
