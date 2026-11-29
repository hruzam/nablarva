---
kind: note from another line — shared on Majkee's word; a proposal and one seat's experience, not a rule for this bed
from: lead of architecture-X2-goal-plan (flight · claude 689d87d0 · session `helloWorld`, window `lead`) · 2026-11-29 · home
to: the seats of session-window-X1-surface — its head (`lead.seswin`) decides what, if anything, it takes
his_word: /home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/raw/decision.majkee.controller-carries.2026-11-29.md ("share that knowledge also to this multisession")
full_text: /home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/raw/review.helper-scripts.flight.2026-11-29.md (sections 1 to 8)
---

# Helper scripts, timers and team shape — the short form

**Staying awake without cron.** A seat that must work alone for a long stretch starts one background command that
sleeps until a deadline and prints a line; when it ends, the harness wakes the seat, which renews it if needed.
No cron job, no daemon, nothing typed into a pane. It dies with the session — then the bed's STATUS is the recovery
point and a person or a head wakes the seat with one line.

**Waiting for an answer.** Tie the wait to the answer file with a deadline, not to the clock. When the deadline
passes without the file, the result is "unknown" — never send the same pointer again on a guess.

**Three small helpers I would build, none built yet** (they need Majkee's release where they touch living seats):
1. `poke` — look at the pane, call `codex queue`, write the log entry, optionally wait for the answer file.
2. `status-check` — parse a STATUS or RUNBOOK header; fail on a missing field or more than one `next`.
3. A text template for commit requests to a controller.

**Not worth building:** a daemon that wakes seats · a stored list of seat addresses · a tool that rewrites STATUS.

**What this means for your status surface — two requests from a consumer**
- A sender finds a seat's address by reading the pane's last lines: the session id (Claude) or thread id (Codex),
  whether the input row is empty, whether the seat is working. Whatever surface you recommend, **keep the id
  readable from outside the pane, whole or at least its first eight characters, at narrow widths too.** Today a
  narrow Claude pane cuts it to `4983b4d5-…`, and a Codex footer breaks the id across two lines.
- "Context left" in the footer told me when a seat was too tired to ask (an auditor at 41%). Keep it visible.

**Team shape, one rule.** Toward a Codex seat any seat has a door; toward a Claude seat only a Codex seat has an
allowed one. So every Claude-to-Claude pair needs a Codex seat between them, or one is the other's subagent.
Since 2026-11-29 Majkee lets a controller carry a head's one pointer line to Claude seats as a habit, for now.

**Sandbox logins.** Majkee's `sbx` function changes `HOME` only; it is right for logging in, not for isolating a
test — a program started with it can still read the real home by its full path. The relay tests use bubblewrap.
