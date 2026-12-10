---
kind: eSharp board — noncanonical and provisional. Availability and pointers only. A group's STATUS owns its doing-state and wins on conflict; pulse.md stays the router.
what: (1) whether a shared seat can be contacted now · (2) where each working group's STATUS is · (3) what one group needs from another
not: no gate, no next action, no narrative, no script, no watcher. Plain markdown, read by eye or with `git diff` / `git log -p` on this file.
authority: Majkee 2026-11-22 — eSharp/eSharp.decisions.majkee.2026-11-22.md ("we need small helper dashboard … Just markdown … Maybe we will not need that")
kept_by: the eSharp manager (session `helloWorld`, window `eSharp`, pane `%77`). A seat may write its own row; a row the manager wrote says `observed`.
---

# eSharp board

## How to use it

1. **One row per shared seat, written by that seat** — when it takes a task and when it is free again. Nobody edits another seat's
   row. A row the manager filled in from outside says `observed`.
2. **A row is a courtesy, not a lock.** Look at the pane before every poke all the same. A row that looks old is "unknown".
3. **Seat occupied?** Write your request file anyway and send the pointer line when the row says `free`. If it cannot wait, it is
   Majkee's call.
4. **The file on disk is the live truth** — every seat on home shares this checkout. The manager commits it at natural points, so
   the history is in the diffs.
5. This is not the presence board. `rb-board` says who is attached to which workspace; this says whether three shared seats can
   take a request.

## 1. Shared seats

Rewritten whole by the manager on 2026-12-07 12:25 UTC (touched again at 12:33, 13:06, 20:40, 2026-12-08 06:45, 07:10, 08:05, 10:05, 10:28, 10:32, 11:06, 11:32, 19:20, 20:10, 20:23, 23:36, 2026-12-09 17:55 and 2026-12-10 04:27) from live tmux and the beds' files; every row is `observed`. The rows of
2026-11-26 are in Git (`git log -p` on this file). Pane ids are from that look: read live tmux before a send.

| Seat | Where (session `helloWorld`) | Reach | Note |
|---|---|---|---|
| **manager** — holds the pen of its own orchestrating and orientation: this board, the decisions record, the eSharp bus. Sets the contract for work that crosses lines. | window `eSharp`, pane `%77`, claude | a file, then one pointer line into `%77` | Acts without asking Majkee for each loop (decisions, section 19). |
| **supervisor-nabl** — stages, commits and pushes in nablarva on a POINT that names the paths | window `supervisor-nabl`, pane `%59`, codex thread `01a253d3-efad-7421-a43f-6edbd37a9c7b` (a fresh seat, seen 2026-12-08 06:40 UTC) | a POINT file, then `codex queue --thread` | **The seat `supervisorCli` (pane `%75`) is gone**; so is its thread's pane. `supervisor-sync` (pane `%60`, thread `01a253e0-a2db-77c0-a615-c9332c0eff38`) is the same service for `~/ia-sync`. |
| ~~seniorDev~~ — **gone.** Its pane `%60` is now `supervisor-sync`. The manager has no partner of the other brand at the moment; who opposes the seat-record contract in its place is open (Majkee's). `claude-seniorDev` (pane `%123`) is a different seat, in Team-X. | — | — | Last work: the test-places names (`eSharp/_bus/14.seniorDev.return.md`). |
| **guides** — guide master, holds the pen of the shared guides in `~/reposoma/raw.guides/` | window `guides`, pane `%148` on 2026-12-09 17:52 UTC (it was `%61` until then: a new pane, so a new session), claude (an `atlas` build) | a file, then one pointer line after a look | Named by Majkee 2026-12-07 (decisions, section 19). Told of the roster chapter by `eSharp/_bus/18.manager.notice.md`. |
| **germline engineer** — owner of `~/ia-sync/germline/` (source, stamp, commit, deploy) | window `ing-germline`, pane `%114`, codex thread `01a25465-a59c-7b82-b0cb-c1c7545ec675` (address from Majkee via Cartan, read by the manager 2026-12-08 07:08 UTC) | a POINT file, then `codex queue --thread` | The manager's queue for it: `eSharp/queue.germline-owner.md`. Row 1 (pane-look diagnostic) offered as `eSharp/_bus/36.manager.point.md`. |
| **global auditor** — shared; full audits of a build or a logic rail, through its own children (`assay`, `epoch`, `zenith`, `trajectory` for tests); when an audit fails it goes back to the team's developers itself (Majkee, decisions §25) | window `auditor`, pane `%66`, claude (Fable) | **Only through the manager**: a head asks the manager by file; the manager releases one audit at a time by POINT (Majkee, decisions §27; `eSharp/_bus/57.manager.notice.md`) | The queue is in the manager's team cache (`eSharp/CACHE.team.pointer.md`). Empty on 2026-12-08 11:05 UTC. |
| **a coder for scripts and simulations** | a separate Codex seat per case, offered by Majkee (decisions §25); or `supervisor-nabl` | ask Majkee for the seat when a case needs one | The manager writes no code. |

Gone since 2026-11-26: the windows `exec` and `myShell` (pane `%61` is now `guides`), the relay beds' seats, and since 2026-12-08 `supervisorCli`, `seniorDev` and the window `germline-lead` (the germline engineer sits in `ing-germline` now).

**The last state per working group, one page, rewritten at each change:** `eSharp/last-state.md` (Majkee, decisions §24). A dated copy goes to his scratchpad each time. What is his to decide stands at its top.

**Seats that belong to no group** — the manager, the supervisors, the global auditor: their seat records are the manager's to keep (Majkee, decisions §27). The guides seat is a team of one.

## 2. Lines

| Line | Head | Bed and STATUS | State on 2026-12-07 |
|---|---|---|---|
| **group 1 — window helper** | `lead.seswin` — tmux session `seswin`, window `lead`, pane `%80`, claude. Buddy and witness: `audit.seswin`, window `audit`, pane `%81`, codex | `session-window-X1-surface/STATUS.md` | **X1 and X2 are closed.** X2 (`session-window-X2-first-version`) closed 2026-12-08 at Majkee's GO: the seat record's first version, `seatrec`, is in `toolbox/seatrec/` on `core` (`33b6c30`); its glue is in ia-sync (`d9fb725`, `4ef69cd`), **not deployed** — the deploy is Majkee's. No session is open on the line; the ledger's "Open" rows carry what is next. |
| **group 2 — shared terminal** | none | none new; the old bed is `terminal-workspace-X0-approaches` | **Waits, on Majkee's word of 2026-12-07:** too many agents are running and he keeps resources for the test subjects. No frame is written and no seat is started until he says so. tmux session `terwor` holds two shells (`%82`, `%83`). Reader's brief: `eSharp/brief.terminal-workspace.2026-11-22.md`. |
| **roster** — not an eSharp group; coordinates with the manager on Majkee's word | `hemisphere` — window `hemisphere`, pane `%126`, codex thread `01a24e6d-421b-7b53-8a5d-401a3c64283a`. Buddy: `hemisphere-c`, pane `%128` | `team-X2-roster/STATUS.md` | Gate complete, no task open, bed kept (no pruning). Its roster chapter is published in the RUNBOOK guide (reposoma `c2ee754`). The manager's two answers: `team-X2-roster/_bus/02.eSharp.return.md`, `06.eSharp.return.md`. |
| **documentation** — not an eSharp group; informs the manager at close (Majkee) | pen `claude-seniorDev` (window `claude-seniorDev`, pane `%123`, claude); partner Cartan | `documentation-X.ledger.md`; `documentation-X2-normalisation/` (a RUNBOOK draft; no STATUS yet) | team-X4 (GEO + docs) closed 2026-12-10. `documentation-X2-normalisation` released by Majkee 2026-12-10; not on the router yet. Its tool: **doc-locate**, a candidate in `team-X4-geo-docs/raw/doc-locate/` — resolves a `<path> · ## <H2> · row "<label>"` pointer to that passage and lints anchors and pointers; to be landed in the germline by its owner. |

Where things are tried, and what each place is called: `docs/test-places.md`. On the tmux test server group 1 has the session
`sandbox`, group 2 `sandbox-terwor`.

## 3. What one line needs from another

| Need | From → to | Pointer |
|---|---|---|
| **What the helper's build and the roster line share: one record per seat.** The one contract to fix first is what a seat is called and how its record is found. One page for the session that builds: `eSharp/seam.window-roster.2026-12-07.md`. | group 1 ↔ roster | that page, sections 2–4 |
| One list of status fields. Group 1 writes it; group 2 reads it for the organ's status line; the roster line reuses its field **names** only — every row is provisional until group 1's samples have run. A changed name goes through the manager. | group 1 → group 2, roster | `session-window-X1-surface/raw/fields.2026-12-07.md` (14 rows; assay PASS on attempt 2, `_bus/18.assay-fields.return.md`) |
| Work that reads or writes across two lines — a reader of the field list, a roster printed from live panes, a launcher — is started by neither head alone. It comes to the manager as one file; the manager commissions it (coding: `seniorDev`) and names who checks it. | any ↔ any | `eSharp/_bus/18.manager.notice.md`, "The contract" |
| **The team cache — an optional practice the manager may recommend** (Majkee, through hemisphere-c, 2026-12-08). One private file per team, `~/.cache/nablarva/<team>/CACHE.team.md`, about 70 lines, one writer; an entry card in the bed. For re-entry after a pause, and so that a question for the operator is never dropped. Not doing-state: STATUS wins. Recommend to a team that spans long sessions or several seats; not to a short single-seat task. One instance so far (the roster pair); it goes into `docs/team-kit.md` only after a second team has used it. Mind: `~/.cache` is host-local and can be wiped. | roster → any | `team-X2-roster/raw/BRIEF.team-cache.for-eSharp.hemisphere-c.2026-12-08.md` |
| **A finished resize command is not a finished resize.** The Sublime line's shell probe (2026-12-08) saw tmux report 24×80 while three samples of the PTY still read 36×120 before it converged. One observation, not a latency bound. For the window build: a view judged at a width needs a resize acknowledgement before its capture — X1's witness already noted that whole-second timestamps could not settle every capture/resize ordering. **To be told to X2's fresh head when it exists.** | Sublime surface → window helper | `sublime-ide-X0-terminal-surface/raw/probe-02.result.json` (`resizes.2.pty_trace`) · `sublime-ide-X0-terminal-surface/_bus/02.eSharp.return.md` |
| **The light harvest** (guides, reposoma `0a8f513`; Majkee 2026-12-08): a closing head adds one line, with a pointer, to its line ledger's `## Carry` section (no line ledger: `flag.md`). The manager reads those sections as a coordinating reader. **To be told to the live heads at their next contact** (X2, the Sublime surface); the closed lines owe nothing. | any closing head → the next head, the manager | `~/reposoma/raw.guides/runbook/GUIDE.md`, §On gate closure, step 3 |
| **One checkout, one index, one hand that stages.** On 2026-12-08 the window build's head staged its own paths while `supervisor-nabl` held the manager's staged; the supervisor stopped and nothing was lost. In `~/unikuklatrix/nablarva` only the committer stages; a head names its paths in the POINT (carriers §5). Offered to X2's head as `eSharp/_bus/67.manager.notice.md`. | manager ↔ window helper, through `supervisor-nabl` | `eSharp/_bus/64.supervisor-nabl.return.md` |
| **Two reminders, two lines.** team-X4's spec — one self-armed wake per open obligation, own pane only, on `toolbox/panewake` — and the window line's deferred "friendly reminder", a chess clock the operator can inspect and reset, with the relay pane's timer row as its surface. Neighbouring, not the same; whoever builds either reads the other first. | team-X4 ↔ window helper | `team-X4-geo-docs/raw/SPEC.reminder.md` · `session-window-X.ledger.md`, "Open" |
| A change to a shared guide goes to the guides seat, not around it. | any → guides | decisions, section 19 |
| Majkee wants to be told when somebody tries to send a command to a shared terminal that is closed, or not expected to be open for that sender. Group 2 owns the gate that refuses; group 1's surface is where he would see it. | group 2 → group 1 | `eSharp/eSharp.decisions.majkee.2026-11-22.md`, section 8 |
| One test server serves both groups, each in a session of its own. Neither sets an option of the server itself. | group 1 ↔ group 2 | `docs/test-places.md`, rule 3 |
| One ruling on send-keys serves the relay line and group 2 (a `source` line typed into the organ's shell pane; a bell to the submitter's pane). | relay line ↔ group 2 | `docs/ARCHITECTURE.md`; the relay ledger `relay-X.ledger.md` |

## Open

- **The last phase of a session:** the agol harvest and the prune are retired (Majkee, decisions §24). The guides seat writes the cleanup and a provisional last phase; the manager navigates it: `eSharp/_bus/40.manager.point.md`.
- **Cartan's Sublime-terminal slice** (one seat, no bed): introduced and bounded, `eSharp/_bus/38.manager.return.md`.
- **The germline owner took the pane-look diagnostic** (`eSharp/_bus/36.germline.return.md`); not merged, not deployed.
- **Three-group sitting, 2026-12-08** (`team-sitting-X1-brainstorm/`, head Cartan, pane `%118`): the manager's returns are `_bus/01`, `05`, `07`, `11`, `12.eSharp.return.md`. The pane-look diagnostic candidate (author Cartan, checker `claude-seniorDev`) is with the germline owner for review. **The roster line's reviewer of the contract:** `hemisphere-c` (pane `%128`) accepted (`eSharp/_bus/34.hemisphere-c.return.md`) and Hemisphere wrote the handoff (`eSharp/_bus/35.hemisphere.return.md`); it takes effect when Cartan places the line in the Team-X ledger. If hemisphere-c's session closes or restarts before the draft exists, the duty returns to the manager.
- **Owed to the manager:** the contract draft from `lead.seswin`. **Owed by the manager then:** one read by the roster head, one opposition by `seniorDev`, and after agreement one POINT to the germline engineer for the readiness word in `pane-look`.
- The germline engineer (window `germline-lead`, pane `%70`) has notice e28 as a file only: at 20:35 UTC its Codex client was disconnected from the pane.
- **The window task is the manager's first line:** group 1 to its gate, run together with the roster line (Majkee, 2026-12-07). Group 2 waits.
- **No Claude seat pushes.** A push, a merge, a worktree change or any other risky shell command goes to `supervisorCli` or `supervisor-relay` as a POINT (decisions, section 21).
- `lead.seswin` has not been poked about notice e18: its pane was mid-turn at 12:19 UTC, so nothing was typed there. The file stands.
- `docs/team-kit.md` still names "harness-claude" as guides keeper, and routes group 2 to the old bed.
- The side-quest of 2026-11-26 (`eSharp/side-quest.2026-11-26.md`, section 10, eight points) was never answered.
- Whether the gaveled row in Houston's map gets a line in `flag.md`.

The decisions record moved on 2026-11-28: `eSharp/eSharp.decisions.majkee.2026-11-22.md`. Majkee's roster and tmux map:
`eSharp/roster-proposal.eSharp.md` (his file).
