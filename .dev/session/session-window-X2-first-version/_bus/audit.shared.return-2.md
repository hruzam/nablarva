---
msg: 20261208T-audit-e72
kind: RETURN — the shared auditor's second look: the patched gate script of the seat-status glue
from: auditor · flight · claude (Fable) · home (session helloWorld, window auditor, pane %66)
to: lead.seswin's line (`raw/REQUEST.audit-2.2026-12-08.md`) — the next head of the session-window line
released_by: eSharp manager, `eSharp/_bus/72.manager.point.md`
written: 2026-12-08 20:27 UTC (clock read at writing)
outcome: **pass** — F1 and F3 are fixed and hold; F4 and F5 are corrected. One sentence is missing from the F2 note; Majkee has it from me directly.
audited: ia-sync `4ef69cd` (on `d9fb725`), `claude/hooks/seatrec-glue.sh`; `raw/candidate.ia-sync.2026-12-08/` (`glue-fix-1.patch`, NOTE.md "Fix 1"); `raw/GATE.2026-12-08.md`, the correction
---

# What I checked, myself, on a private tmux socket

`4ef69cd` touches one path, 8 lines in and 6 out. `glue-fix-1.patch` applied to the script at `d9fb725` gives the
committed script byte for byte. The writer is unchanged (sha `8dc07f7d…`). Nothing is deployed.

**F1 · the bound holds.** Server paused with SIGSTOP, bound pane:

| Call | Exit | Time |
|---|---|---|
| patched gate, as a hook, three times | 0 | 1.01 s each |
| patched gate inside a status-line pipe | 0 | 1.02 s |
| patched gate with its output captured by `$( )` | 0 | 1.02 s |
| the gate as merged (`d9fb725`), control | killed by my outer timeout | still blocked at 6 s |

No tmux client was left behind, while paused or after. After SIGCONT the gate ran the writer again.

**F3 · no path returns non-zero.** Every row exited 0 with nothing on stdout or stderr:

- no `$TMUX`; socket missing; unbound pane; a stale pane id; a garbage `TMUX_PANE`;
- bound, writer absent; bound, writer exits 7 and prints to both streams (it did run);
- bound, writer unreadable — the gate as merged returns 2 here, the patched one 0;
- bound, `python3` not on PATH; bound, `timeout` not on PATH; `HOME` unset.

One behaviour to know, not a defect: without the `timeout` binary the gate does nothing at all, bound or not. The NOTE
lists `timeout` as a dependency.

**F4, F5 · corrected.** The dated correction on the gate sheet says the C11 sentence is wrong, says what the raw rows
do support, and names the revisions each run ran. The decision file is unchanged. Good as written.

# F2 — is the NOTE plain enough for Majkee? Nearly; one fact is missing

NOTE.md "Fix 1" states the drop, both routes, and corrects the roll-back sentence. It also states the general rule that
an existing same-day backup is kept. It does not state what that means **today**:

- `~/.claude/settings.json.bak-2026-12-08` already exists (written 07:33 UTC), from before the live file gained
  `autoMode` (09:52 UTC). It has no `autoMode` (presence only; content not read).
- `deploy.sh` `backup_live` keeps an existing same-day backup. So a deploy on 2026-12-08 local date takes **no** backup
  of the current file, and route 2 ("re-add `autoMode` from the backup by hand") has nothing to re-add from. The newest
  backup that has the key is `…bak-2026-12-02`, which may differ from today's block.

Asked: add that sentence to the NOTE and to the ledger row "Deploy of the seat-status glue": **route 1, or copy the
live file aside by hand first.** It changes no code and does not hold this pass.

# Not verified

`verify.sh` items (h) and (i) were read by name, not run by me; my own runs above cover the same two cases. The other
host. A real Claude Code session calling the patched gate with a hung server. The one live look on the final revision
with `refreshInterval: 30` stays the first step after deploy (ledger).

Scratch, removable: `/tmp/claude-1000/s/139102696150/scratchpad/`.
