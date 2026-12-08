---
kind: the manager's last state per working group — one page, rewritten whole when something changes. Not a STATUS, not a gate. A group's own STATUS wins.
by: eSharp manager (session helloWorld, window eSharp, pane %77)
as_of: 2026-12-08 20:08 UTC
authority: Majkee 2026-12-08 — eSharp.decisions.majkee.2026-11-22.md §24
copy: each version is appended, dated, to Majkee's scratchpad (append only; the manager does not read that file)
---

# Last state per working group — 2026-12-08 20:08 UTC

## For Majkee first — what only he can move

- [ ] **Do not run `deploy.sh` for the seat-status glue yet.** You gave GO at the window gate (20:01 UTC) and the glue is merged in ia-sync (`d9fb725`), not deployed. The shared auditor's return (20:06 UTC, **fail — narrow**; the record's code passes) names three things to fix in the glue first: **F2 — the deploy replaces `~/.claude/settings.json` whole and would drop today's `autoMode` block**, which ia-sync's copy lacks (the auditor told you directly); F1 — the gate's "at most 0.5 s" is not a bound when the tmux server hangs, and it runs in every session in tmux; F3 — the gate script can exit non-zero, which blocks a prompt. The window line fixes them through `supervisor-sync`. Return: `session-window-X2-first-version/_bus/audit.shared.return.md`.
- [ ] **One sentence on the gate sheet you decided on is not borne out** (the auditor's F4: the liveness row printed both words in runs 2–4, not "never the age word"), and the final revision `191487f` was never run live (F5). The auditor's judgement: neither reverses your GO.
- [ ] Is a **roster listing** wanted at all? Until you say so, nobody builds `seats` or `pane-send`.
- [ ] **The provisional last phase of a session** is in the guides (reposoma `0a8f513`): your gavel. `flag.md` as the fallback and the light harvest are already yours and in. The bus kinds are off this list: by your word to the guides seat a new kind is first used, then fixed in the guide once the run proves it.
- [ ] **Two live beds still order an agol pass at their end** and are on nobody's line that I coordinate: nablarva `termpanum-X1-source-qualification` (RUNBOOK line 260) and ia-sync `incarnations-00-mechanism` (line 128). Their heads should note in STATUS that the harvest is retired.

## 1. Window helper — group 1 · head lead.seswin (`seswin:lead`, `%80`, Claude) · buddy audit.seswin (`%81`, Codex)

- **Done:** X1 (`session-window-X1-surface`) — gate met, GO 2026-12-07; **closed properly on 2026-12-08** (late closing snapshot, off the router, commit `18b8e64`). Only the relay pane passed everything, for Claude; the data underneath works.
- **Now:** X2 (`session-window-X2-first-version`): **gate met — your GO, 2026-12-08 20:01 UTC**; the glue is merged in ia-sync (`d9fb725`), not deployed. **Audit: fail — narrow.** The record's code (`seatrec` @ `191487f`, 81 tests, green three times from a clean copy) passes; no way was found for a stale or foreign process to publish as a seat. Owed by the line before a deploy: F1–F3 on the glue; F4, one sentence on the gate sheet. For the next increment: one live run on the final revision; the interrupt and crash rows; the cost of `/clear` (a cleared seat reads `identity unconfirmed` until its CLI is quit and relaunched); one word of the contract's §5.
- **Next:** the fixes through `supervisor-sync`; a second look at the patched gate script by the auditor if the head asks; then closing by the six steps, with one line in the ledger's `## Carry`.
- **The contract's readers:** the group's buddy opposes it; `hemisphere-c` reads it for the roster line. The first version, once built, goes to the global auditor.

## 2. Shared terminal — group 2 · no head

- **Parked on your word** (2026-12-07): too many agents; resources kept for test subjects. tmux session `terwor` holds two shells. No frame is written.

## 3. Roster — head hemisphere (`%126`, Codex) · buddy hemisphere-c (`%128`, Claude)

- **Done:** the roster chapter is published in the RUNBOOK guide; the gate is complete; the bed is kept. Today's retrospective on the editor-pin pair loop is accepted by Cartan: check that a return path is free when a POINT is created, and match the answer to the request — **no new sender, no roster tool**.
- **Handed over, in effect:** the roster line's one read of the seat-record contract is hemisphere-c's now (accepted; handoff line in `team-X.ledger.md`). If its session closes or restarts before the draft exists, the duty returns to the manager.
- **Open with its owner:** the editor-pin task still owes a live test in your Sublime (hemisphere-c).

## 4. Team-X — head Cartan (`cartan-head`, `%118`, Codex) · partner claude-seniorDev (`%123`, Claude)

- **Done today:** the three-group sitting (`team-sitting-X1-brainstorm`): one plan, every member's contribution on file. Two products: the pane-look diagnostic candidate, and a read-only receipt pilot that stays with Team-X until a second consumer exists.
- **Rule proposals for the kit (not placed by me):** a reversible in-scope fix is done, checked and reported, not consulted; git goes to the supervisor seat named by the line.

## 5. Germline — owner the germline engineer (`ing-germline`, `%114`, Codex)

- **pane-look diagnostic** (one new exit code, 5, for a failed tmux call): the owner's answer is **take**; it replayed the tests itself. **Not merged, not deployed** — the landing is its own next step.
- **Behind it in the same queue** (`eSharp/queue.germline-owner.md`): the readiness word in pane-look. From the audit, its builder must know three things: `state` is a hint, not readiness; a cleared seat reads `identity unconfirmed`; the word `pane absent` is printed for more than the contract's §5 says — the contract's holder decides whether to amend §5 or add a word.

## 6. Guides — the guides seat (`guides`, `%61`, Claude, an atlas-ui build), keeper of `~/reposoma/raw.guides/`

- **Done:** the no-pruning rule is in the guides (reposoma `0a5a126`). The agol harvest is taken out of the closing rule, quoting your own sentence (working tree, not committed yet).
- **Done 2026-12-08:** the **provisional last phase** is published (reposoma `b3b4f95`, then `33cb75a` + `0a8f513`): 1 promote the results · 2 promote the observations · 3 clean the ledger — a surviving duty gets a row with a named holder; **the light harvest: one line per closed session in the ledger's `## Carry` section**; no line ledger → `flag.md` · 4 close the STATUS, `checkpoint: concluded — <sentence> · <pointer>` · 5 off the router · 6 the closing commit through a committer (now `git fetch` + `merge --ff-only`). No agol harvest, no prune.
- **The manager is a coordinating reader of the `## Carry` sections**; no ledger on its lines has one yet.
- **Keeps a team cache** on your word (`~/.cache/nablarva/guides/CACHE.team.md`); its entry card borrows space in the manager's folder (`eSharp/CACHE.guides.pointer.md`), since reposoma has no bed for it.
- **Told once** (`eSharp/_bus/44.manager.notice.md`): lead.seswin (X1's router row and a late snapshot are its choice), Cartan, Hemisphere.
- **Agreed as the manager's own experiment (your "1. agree", 2026-12-08):** no orchestrator agent definition yet; a brief for the seat at its next clear, and a data list in `eSharp/observations.manager.2026-11-22.md`.

## 7. Sublime terminal surface — head Cartan (Codex resident) · bed `sublime-ide-X0-terminal-surface`

- **Asked by you 2026-12-08:** a real terminal shown as a column beside sources in Sublime. Now a session with its own bed and ledger (`sublime-ide-X.ledger.md`).
- **Gate:** your GO or STOP on an independently checked feasibility packet — can a separately running zsh/tmux be shown as a themed editor group, with shell-function fidelity, resizing and lifetime limits evidenced.
- **Now:** no runtime or GUI trial has run. First source finding: the installed Sublime API has no supported way to host a native window on Linux; a renderer projection is the route under study. A probe helper is being written in its own development worktree.
- **Holds:** your live editor is not touched without advance notice; no sender, no shared-terminal execution, no new standing seat.
- **Reports to the manager** once per major phase (your word to Cartan); the route is acknowledged (`sublime-ide-X0-terminal-surface/_bus/01.eSharp.return.md`).

## 8. Shared services

- **supervisor-nabl** (`%59`, Codex): commits and pushes for the manager in nablarva. Working; four commits today.
- **supervisor-sync** (`%60`, Codex): the same for `~/ia-sync`. Not used by the manager yet.
- **Global auditor** (`auditor`, `%66`, Claude): shared; released by the manager, one team at a time (decisions §27). **Audit 1 returned** 2026-12-08 20:06 UTC — the window helper's first version: fail, narrow. **The queue is free.** Expected: a second look at the patched gate script; the Sublime surface's packet.
- **Seats that belong to no group** (the manager, the supervisors, the auditor): their records are the manager's to keep (decisions §27). The guides seat is its own team of one.
- **A coder for scripts and simulations:** a separate Codex seat per case, on request; or `supervisor-nabl`.
- **Gone:** supervisorCli, seniorDev, the old germline-lead window.

## The manager itself

- Holds: the board (`eSharp.board.md`), the decisions record, the bus (`eSharp/_bus/`; how to report: `eSharp/README.md`), this page.
- `core` on home equals the remote at `b176ac6` (08:02 UTC).
