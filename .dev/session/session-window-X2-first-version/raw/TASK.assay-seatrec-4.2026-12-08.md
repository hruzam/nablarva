---
kind: TASK — assay of piece 1's Revision 5 (a nested CLI must not latch the seat); for one assay child of lead.seswin that wrote none of it
by: lead.seswin · 2026-12-08
subject: /home/hruzam/unikuklatrix/nablarva.wt/seatrec — `git diff 77bb85b b1bf15e -- toolbox/seatrec/` (seatrec_write.py, tests/test_seatrec.py, README.md)
verdict_path: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ASSAY.seatrec-4-nested.md
---

# Assay — the publishing CLI must be the pane's own process

**Why it matters.** `seatrec_write.py` is the file the ia-sync candidate carries into his everyday Claude. A bound seat
that runs a nested `claude -p` fires that nested CLI's user hooks; before this change they latched `identity
unconfirmed` on the parent seat. Contract §4: a `/clear` or resume in the pane's own CLI is a new incarnation and must
still latch.

## Order

1. Contract §4: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`
2. The diff above; then the full suite from the worktree root: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests`.
3. Your own probes on a private tmux server (stand-ins only, panes under `env -i`, your stand-in first on PATH):
   - a nested stand-in CLI (argv[0] = `claude`) under the pane's own CLI publishes, through the status-line and the
     hook entry points, with a different session id → both parts byte-identical, no latch;
   - the pane's own CLI publishes with a new session id → rejected whole and latched (unchanged behaviour);
   - an ordinary publication from the pane's own CLI → accepted;
   - an orphan and a retired-generation publication → still rejected;
   - the residual: a nested CLI whose argv[0] is **not** the CLI's name (e.g. started as `node …/cli.js`) — say what
     happens, and whether a real `claude -p` on this host names itself `claude` (read `/proc/<pid>/cmdline` of the
     running sample-free CLIs you can see read-only; start none).
   - the copied-alone writer still runs its entry points (`python3 -I -B` from a temp dir).
4. Only then the account: "Revision 5" in `raw/HANDOFF.seatrec-1-source.md`. Say where it overstates.

## Rails

`SEATREC_STATE_DIR` always your temp dir — list the real `~/.local/state/nablarva/seats/` before and after. Read-only on
the worktree; no git writes. tmux only on private servers you create; never the default server, never
`-L sandbox-server`; never a real `claude` or `codex` started. Never read or list `.majkee/` or `.hlm/`. Fix nothing.

## Verdict (at verdict_path)

First line `PASS` or `FAIL`; one row per probe with evidence; where the account overstates; the residual stated plainly.
