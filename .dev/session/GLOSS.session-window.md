# GLOSS — session-window

`what: the operator's learning file for the session-window line — the "what are we doing and why" beside its sessions.`
`UNCANONICAL: never cite it as truth; the contract, STATUS and the witness rows are the truth surfaces.`
`scope: the whole line (X0, X1, X2, X3 …) · organ: ovitmugen (view family) · one GLOSS for the line, not one per session`
`written by: lead.seswin (Flight, Claude) · 2026-12-11 · first entry, after X2 closed · guide: ~/reposoma/raw.guides/gloss/GUIDE.md`

## Big picture (read once)

**What the line is for.** You work with several CLI seats at once, each in its own tmux pane. You want to see, without
reading every screen, who is which seat, whether it is alive, busy, waiting for you, and how full its context is — and
the seats want the same about each other before they send something. The line builds that, smallest piece first.

**The seat record.** One record per seat, found by the seat's **name** (never by a pane number: panes are renumbered,
windows are shared). It has **two parts with one writer each**, because a file with several writers loses updates and
because a seat must never grant itself anything:
- the **runtime part** — what the CLI itself observes (its session id, model, context, state), written by small glue
  that runs inside your everyday Claude;
- the **owned part** — what someone else decides about the seat (its task, its caption, how to reach it, the
  checked binding), written by the roster maintainer of its group.

**A record is a hint, not a route and not a permission.** It helps a sender find a seat; who may send what stays with the
assignment and the carrier rules (Codex: the thread queue; Claude: a guarded paste after pane-look).

**Generations — why a record can say "rebound".** A seat's name outlives its CLI: you restart it, clear it, resume it.
Each new incarnation gets a new generation, started by the launcher *before* the CLI starts. Anything that still speaks
for an old incarnation is refused: an old generation, a process that is not the pane's own CLI, a nested `claude -p`, a
subagent's hook. So a reader never mistakes the new seat for the old one.

**Alive comes from the process, not from how fresh the record looks.** A crashed CLI can leave a young record; a busy
one can leave an old record. When the reader does not know, it says why: `pane absent` (no such pane) · `cli absent`
(the pane is there but the seat's CLI is not running in it — another command, a dead pane, a respawned one; added
2026-12-11 by contract amendment 1, in the reader from X3 on — until then the reader prints `pane absent` for it too) ·
`tmux call failed` · `glue silent` (the producer is past its own refresh) · `runtime
unavailable` (no producer exists — today every Codex seat) · `identity unconfirmed` (no checked binding, or the id
changed in place) · `unnamed` · `rebound`.

**working · idle · waiting is a hint.** It comes from hooks: a prompt makes "working", the end of a turn "idle", a
permission dialog "waiting". An interrupt leaves "working"; other dialogs are not seen. Ready-to-talk needs a current
look; the readiness word will live in pane-look, built on these words.

**The glue in your everyday Claude does nothing until a launcher binds the pane.** Unbound, it costs about 15 ms per
status-line render and per hook in a tmux pane, and writes nothing. Bound, about 65 ms, and it publishes.

**Where things are** (read the passage named, not the whole file):
- the law: `.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md · §1–§8`
- the tool: `toolbox/seatrec/README.md` (writer and glue, the CLI `seatrec.py`, the relay pane, the test-server kit)
- the glue in ia-sync: `claude/hooks/seatrec_write.py`, `claude/hooks/seatrec-glue.sh`, `claude/settings.json` hooks —
  **Claude only.** Codex has no glue yet: a Codex seat's record is the owned part alone (`runtime unavailable`), by the
  contract's §8, until a Codex producer has passed its own check (ledger `## Open` · row "The Codex side")
- what is open: `.dev/session/session-window-X.ledger.md · ## Open`, and `## Carry` for what the next head reads first

**Neighbours — so nothing is built twice.**
- `pane-view` (Team-X, `toolbox/pane-view/`): watch one pane's **screen**, also on another host. The seat record is the
  seat's **facts**. A helper window can show both.
- Roster = the system (kit `## Roster`): seats are found by the live tmux listing. A seat-record listing would be a
  second roster — Majkee's word first.
- pane-look: the look before any send; the seat record gives it the lookup half (name → pane, generation, id).
- The reminder spec (Team-X4, panewake `arm --at`) and this line's chess-clock row (ledger) touch the same need.
- ovitmugen is the organ: view, layout, process lifetime (`docs/ARCHITECTURE.md`, view row). The line is its view family.

## session-window-X0-substrate · no PAD

The line began here (2026-11-19, moved from ia-sync): what you wanted from a session window, and what the old fixed
helper panes got wrong ("the cage"). Closed for the record 2026-11-25 without a gate.

## session-window-X1-surface · no PAD

A trial, not a build: which of four places can carry a seat's status — the CLI's own status line, a second tmux status
row, a small relay pane under the CLI, the pane title — tried side by side on the tmux test server, judged by a witness.
The answer (GO 2026-12-07): one source, many views; build the source first and one view, the relay pane under Claude.

## session-window-X2-first-version · no PAD

**What it built.** The contract (one page, agreed through the manager and opposed by an independent reader), then the
source and the relay pane in `toolbox/seatrec/`, then the glue for ia-sync. Every piece was checked by a child that did
not write it; four runs on the test server were judged by the partner from raw evidence before reading the runner's
account.

**Why the runs mattered.** They found what tests on stand-ins could not: the test server's own environment blinded the
look before a send; the real CLI pauses its status line while a menu is open; a nested CLI and a subagent could have
marked a seat unconfirmed. And they found faults in the head's own checks — five reached the runs.

**What your GO did and did not do (2026-12-08).** The glue went into ia-sync as a reviewed merge — a commit, not a
deploy. The deploy came after, as its own step: on home on 2026-12-10 by the ia-sync machine seat (your `autoMode`
kept), and monitor's journal lists the hooks too. Merged, deployed, bound and witnessed are four different words: the
glue is merged and deployed; no seat is bound yet, so it does nothing; and the final revision was never witnessed live.

**What stayed open.** Liveness with a young record was never reached; interrupt and crash were not examined; `/clear`
means quit and relaunch to rebind; the word for "a pane that exists but is not the seat's"; the Codex side (your
"do not forget on codex side"): a Codex seat has no runtime part yet.

## Next — X3 (not framed yet)

What it is for, in one line: the first version in real use — deployed on home, real seats bound by a launcher, one live
run on the final revision. Its RUNBOOK carries `gloss: ../GLOSS.session-window.md`.
