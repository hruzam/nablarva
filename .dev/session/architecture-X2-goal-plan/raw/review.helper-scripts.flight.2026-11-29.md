---
kind: review — helper scripts for the team's daily moves. A proposal for later use; nothing here is built or released.
by: lead (flight · claude 689d87d0) · 2026-11-29 · home · at Majkee's request in the lead's pane
basis: what this seat typed by hand across relay-X2-research and architecture-X2-goal-plan (23 pointers, about 20 status edits), and a look at what exists on this host. One reader, not checked by a second seat.
looked_at: scripts tracked in this repository · `/home/hruzam/.config/zsh/ai/` (file names and headers) · `/home/hruzam/reposoma/raw.guides/` (scripts only) · `/home/hruzam/.local/bin/` (names)
not_looked_at: the office host · `~/ia-sync/` beyond one search · anything under `.majkee/` or `.hlm/`
---

# 1 · What I did by hand, again and again

| Move | Times | How it went wrong when done by hand |
|---|---|---|
| **Send a pointer** to a Codex seat: look at its pane, call `codex queue`, write the log entry | 23 | The same 12-line shell block pasted each time and edited by hand: the pointer's number, the thread id, the running count. After the controller's reset the old thread id was still in two launchers within the hour. |
| **Wait for the answer file** with a deadline, then show Git state | 23 | Never wrong, but six lines retyped each time. |
| **Edit a STATUS file** and check that its header still parses | ~20 | Twice a replacement missed its anchor; the check caught it. Without the check a broken header would have gone into Git. |
| **Ask the controller for a commit** — a POINT with the same gates and the same closing steps | 5 | The gates were copied from the previous POINT; a stale line (cache files) travelled with them. |
| **Stay awake** for a long unattended stretch | 3 | Worked: one background timer, no cron. |

# 2 · What already exists on this host — none of it covers the moves above

- `relay-X0-carryover/scripts/c04-custody.py`, `capture-folders-custody.py` — private evidence folders with checks.
  Their pattern (refuse a folder inside a Git checkout; strict file modes) is what the relay tests reuse.
- `toolbox/sublime-observer/` — holds the disposable trial under bubblewrap that the test sandbox copies.
- `/home/hruzam/.config/zsh/ai/codex-run.zsh` — starts a *new* headless Codex for one prompt. Different from
  `codex queue`, which speaks to a session that already runs. Useful for a one-shot Codex child, not for a pointer.
- `/home/hruzam/.config/zsh/ai/rc.sh`, `raw.guides/remote-control/spawn-rc*.sh` — launch remote-control sessions.
- `/home/hruzam/.config/zsh/ai/doorbell-smoke.zsh` — tests a different doorbell (the one after a commit), office only.
- The `sbx` function in `raw/sandbox-drafted.2026-11-29.md` — good for logging in and checking the login. It only
  changes `HOME`; a program started with it can still read the real home by its full path. Tests must not use it
  as their isolation — they use bubblewrap.
- Stale: `/home/hruzam/.local/bin/ctr` and `tcr` are links to a folder that no longer exists.
- Not found in this checkout: the sender with the exit code 27 ("uncertain send") that the fallback decision of
  14 November speaks of.

# 3 · What changed since you first asked

1. **The team is now mostly Claude seats.** `codex queue` reaches Codex seats only — two of the five new ones. A
   pointer helper built today covers the smaller half. The other half is the one-line paste into a Claude pane, and
   that waits for your decision on the pointer-line draft (worklist M4). This is the biggest gap, and a script
   cannot close it before that decision.
2. **A seat's address goes stale.** A reset gives a new thread id. A helper must take the address fresh and compare
   it with the pane's footer before sending — never from a launcher.
3. **The tests bed will write a tmux wrapper anyway** (`toolbox/relaytest/`), for sandbox panes only. The look-first
   check is the same code for a sandbox pane and a living one. Write it once there, use it in both.

# 4 · What I would build — three small things, in this order

1. **`poke`** — one command: look at the pane (right id in the footer, input row empty, not working), call
   `codex queue`, append the log entry with its fields, print the deadline. With `--watch` it waits for the answer
   file and stops at the deadline. About 60 lines. *Why:* 23 hand-made copies; and your count of interventions is only
   as good as the log entries, which a script writes the same way every time. *Needs your word:* it is a tool that
   touches living seats, so it needs a release of its own; and it makes a provisional practice sturdier — say so on
   purpose, or leave it by hand.
2. **`status-check`** — reads a STATUS or RUNBOOK file, parses its header, and fails when a required field is
   missing or there is not exactly one `next`. About 20 lines, no risk, touches nothing. *Why:* it caught two of my
   own errors when I ran it inline.
3. **A POINT template for commits** — a text file, not a script: the gates and closing steps once, kept current in
   one place. *Why:* copied gates carry stale lines.

# 5 · What I would not build

- **A cron job or a daemon to wake a seat.** The in-session timer did the job; a daemon is one more thing to stop.
- **A registry of seats** (window, pane, id) for the helper to read. The shared record's identity part is planned in
  the spine slice; a second list beside it would go stale the same way the launchers did. Until then `poke` takes
  the id as an argument and checks it against the footer.
- **A tool that rewrites STATUS for you.** STATUS is prose with one owner; only the check is worth a script.

# 6 · Where they would live

`poke` and `status-check` in `toolbox/`, beside the test code, in Python with no packages like the rest; the POINT
template with the bus guide in `/home/hruzam/reposoma/raw.guides/bus/`. The names are yours — the naming rule asks
for a sweep before any name lands.

# 7 · The way out for what is not built — added the same day, on Majkee's question

| Need | Not built | What does the job instead | Where it stops working |
|---|---|---|---|
| A seat stays awake through a long stretch | cron job, daemon | The seat starts its own background timer (one line) and renews it; a wait on an answer is tied to the file with a deadline, not to the clock. Written once into the runbook guide as a pattern. | The timer dies with the session. |
| A seat that died, compacted badly or ran out of context comes back | the same | Nothing wakes it by itself, on purpose: a machine that wakes a seat types into its pane. The bed's STATUS is the recovery point (its `recovery_probe` and its one `next`); the controller — your roster's continuity helper — is asked by the head to look at the beds' STATUS dates and report a stale one; you or the head wake the seat with one line. | Nobody looks. Then the bed waits, and nothing is lost. |
| Find a seat's current address | a registry of seats | The pane is the registry. Launchers name the **window** only (you keep seats in their windows); `poke` reads the id from that pane's footer at the moment it sends; every RETURN states its writer's own id, so the last answer from a seat carries its address. | A narrow pane cuts the id short — then compare the visible beginning and say so in the log. Replaced later by the identity part of the shared record. |
| STATUS stays right | a tool that rewrites it | The owner writes it by hand, less often — at a closed cycle, a changed hold, before resting — and `status-check` proves the header still parses. | — |
| Reach a Claude seat | (blocked, not refused) | **Decided 2026-11-29** (`raw/decision.majkee.controller-carries.2026-11-29.md`): the controller carries a head's one line after looking, as a habit, for now. After your decision `poke` gets a second way of sending. The tests T5 and T6 will say how reliable paste-and-Enter is before it becomes routine. | Every line through the controller costs one extra hop and its context. |

# 8 · What I learned about team design — one seat's experience, for the analysis Majkee asked for

Majkee's two smallest teams: **A** — Claude head, Codex controller, Codex auditor or co-thinker, plus whoever the
session needs; **B** — Codex head, Codex controller (later perhaps Claude), Claude auditor, plus whoever is needed.
I ran shape A for two beds (`relay-X2-research`, `architecture-X2-goal-plan`). I have not seen shape B from inside.

**What the other vendor's seats were worth**
- *The Codex auditor found errors of fact I had repeated.* In the research verdict: one wrong condition and a
  correction not carried into three repetitions — three rounds until PASS. In the first draft of the GOAL plan: four
  wrong statements about existing beds. A reviewer of my own vendor, briefed by me, tends to agree with me.
- *The controller kept Git out of my context* and looked at every diff a second time. It refused nothing wrongly in
  seven commits and once held its bell back because my input row was not empty — the rule working.
- *The exec desk caught a sentence where I gave my own reading as the launcher's words*, before Majkee decided on it.

**What it cost**
- A cycle through the bus (a POINT, a pointer, a RETURN, a VERDICT) takes from under a minute to about twelve, and
  both seats' context. Used for every step it becomes the "pile of bureaucracy" Majkee named.
- The auditor's context ran down to 41% over two beds. An auditor is used up by reading; plan a fresh one per large
  packet (the roster's `audit2` does this).
- One seat held three jobs in the end: Git, carrying lines to Claude seats, continuity. When it is busy with one,
  the others wait; when it is reset, every stored address of it is wrong at once.

**What worked better than the bus**
- Four planning checks as children of the head, in parallel, each writing one file: minutes, not hours.
- One audit round; a second only for an error of fact.
- A reader who knew nothing, walking from the front door: it found gaps no insider saw (no way from `AGENTS.md` to
  the relay line; ten beds waiting for Majkee).

**The one rule of shape I would write down**
- Count the pairs of seats that must speak. Toward a Codex seat any seat has a door (`codex queue`). Toward a Claude
  seat only a Codex seat has an allowed one (one line after a look). So **every Claude-to-Claude pair needs a Codex
  seat between them, or one of the two is a subagent of the other.** Shape B has no such pair until a second Claude
  seat joins; shape A has one for every Claude seat added beside the head. That is why his "at least one Codex in
  every team" holds — and why the tests team (three Claude seats beside the head) leans on the controller.

**What I would do differently next time**
- Give the auditor the packet, not the drafts: an auditor that helped shape a text audits its own work afterwards.
- Name seats by window in every launcher, never by thread id.
- Ask Majkee once, in one file, with a recommended answer per line — the six keys came back complete; the earlier
  one-question-at-a-time asks did not.
- Decide before the session what the head does while it waits for him: a bed that waits must cost nothing.

**What can be counted, if someone analyses the sessions**
- The poke logs (`raw/pokes.log.md` of each bed): time from pointer to answer, the recipient's context left, the
  field "operator had to step in" — 12 routine pointers so far, none.
- The VERDICT files: how many REVISE per packet, and whether the cause was a fact, a wording or a scope.
- The process records in `.dev/observations/`: faults by kind. Mine so far: eight in the research bed, most of the
  kind "a claim repeated without checking its source".
