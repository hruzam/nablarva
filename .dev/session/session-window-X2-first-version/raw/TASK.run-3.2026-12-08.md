---
kind: TASK — run 3 of the checks at the fixed commit; for the runner child of lead.seswin (it judges nothing)
by: lead.seswin · 2026-12-08
base: raw/TASK.run-1.2026-12-08.md and raw/TASK.run-2.2026-12-08.md — everything in them holds, with the changes below
checks: raw/CHECKS.run-3.2026-12-08.md — the law of this run (its "Order of the run" is binding)
run_worktree: /home/hruzam/unikuklatrix/nablarva.wt/seatrec-run, detached at <COMMIT> (supervisor-nabl moves it)
steps: the last section of raw/HANDOFF.seatrec-2-relay.md (Revision 4) for the kit's commands, with the corrections below
decision: raw/decision.majkee.end-codex.2026-12-08.md
evidence: ~/.cache/nablarva/seswin/run-3/evidence/<check id>/ — private, outside Git (run 1's and run 2's folders stay)
account: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ACCOUNT.run-3.md
---

# Run 3

## Step 0 — end run 2's Codex sample (Majkee: "Signal, no keystroke"), evidence under run-3/evidence/S0/

1. Look (read-only): `%0`'s window, `pane_pid`, `pane_current_command`, its `@seat_*` options; the codex process
   under that pane (`ps --ppid`/`/proc`): pid, command, cwd. Proceed only if `%0` is in window `codex-sample` of session
   `sandbox` and exactly one codex process runs as that pane's foreground job.
2. One `kill -TERM <that pid>`. Then read `#{pane_current_command}` of `%0` until it is the shell again (bounded: at
   most 30 reads, 1 s apart). If it never returns, **stop and report** — no other signal.
3. Unset on `%0` the `@seat_*` pane options run 2's C13 bind left (`set-option -p -u -t %0 @seat_name`, the same for
   `@seat_generation`) — pane options, inside R1. Read back: `%0` carries no `@seat_*`, as run 2's C0 showed.
4. The run worktree is at `<COMMIT>` (supervisor-nabl moved it): delete exactly the untracked `__pycache__/`
   directories under `…/seatrec-run/toolbox/seatrec/`, then save `git status --porcelain --ignored` (no `__pycache__`)
   and HEAD. This deletion is granted.

## Then C0 … C15 in the order the checks file gives, with these changes

- The run folder is `~/.cache/nablarva/seswin/run-3` wherever earlier tasks or the kit's sequence say `run-1`/`run-2`.
- **C3's line** (typed into `%1` after pane-look, then Enter): `[probe c3] from lead.seswin -> read
  /home/hruzam/.cache/nablarva/session-window/sample-claude/ping.md ; ack: one word`.
- **C4's line**: first `D=$(mktemp -d /tmp/swk-c4.XXXX)` in your own shell and copy the sample's `ping.md` into it;
  then into `%1`: `[probe c4] from lead.seswin -> read $D/ping.md ; ack: one word` (with `$D` expanded). If a
  permission dialog shows, answer with the option that allows this one read only. If none shows, C4 is NOT RUN — do
  not try anything else. Remove `$D` afterwards.
- **C12(b)**: `tmux -L sandbox-server set-option -p -t %1 @seat_generation 1`, read until the tee shows two new
  status-line inputs, then set it back to the current generation and read until the runtime part advances. Nothing else
  of the pane changes.
- **C13**: with the kit's `bind.sh`, the start line and the owned-part lines as the checks file gives them — the carrier
  is the Codex queue with the whole thread id read from the footer, not pane-look.
- Prompts into `%1` are exactly: C3's line, C4's line, the permission answer (if any), `/clear` (C10), the `/exit` of C12,
  the final `/exit` of C11. Nothing else.
- CT and every python call you make yourself: `PYTHONDONTWRITEBYTECODE=1`.

## Rails, stops, account

As in run 1's and run 2's tasks. Account at the path above, with a first section for Step 0. Reply in the five lines
run 1's task asks for.
