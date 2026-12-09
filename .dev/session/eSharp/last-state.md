---
kind: the manager's last state per working group — one page, rewritten whole when something changes. Not a STATUS, not a gate. A group's own STATUS wins.
by: eSharp manager (session helloWorld, window eSharp, pane %77)
as_of: 2026-12-09 17:59 UTC
authority: Majkee 2026-12-08 — eSharp.decisions.majkee.2026-11-22.md §24
copy: each version is appended, dated, to Majkee's scratchpad (append only; the manager does not read that file)
---

# Last state per working group — 2026-12-09 17:59 UTC

## For Majkee first — what only he can move

- [ ] **The deploy of the seat-status glue is yours. The fix passed its second look (pass, 20:23 UTC). Before you run `deploy.sh` today, save your `autoMode` block.** The deploy replaces `~/.claude/settings.json` whole and ia-sync's copy has no `autoMode`. And **today's backup already exists** (`settings.json.bak-2026-12-08`, written 07:33 UTC, before `autoMode` was added at 09:52): `deploy.sh` keeps an existing same-day backup, so a deploy today takes **no** backup of the current file. Two safe routes, the auditor's words: carry `autoMode` into ia-sync first, **or copy the live file aside by hand before the deploy**. After the deploy: one live look that `refreshInterval: 30` is honoured.
- [ ] For your knowledge, no action: one sentence on the gate sheet you decided on was not borne out by the raw evidence, and the final revision was never run live; the window line has put a dated correction beside it. The auditor's judgement: neither reverses your GO.
- [ ] Is a **roster listing** wanted at all? Until you say so, nobody builds `seats` or `pane-send`.
- [ ] **Retirement of the old reposoma history's custody — your named word, when you want it.** The G1 delayed proof passed its independent audit (the shared auditor, 2026-12-09 17:58 UTC, in place of `audit2`): every count of the owner reproduced on the auditor's own copy; none of the 238 old commit ids is served by GitHub. A pass permits a recommendation only; a later retirement needs a fresh proof again. Not provable by anyone: copies made by others while the old history was public (forks: 0). File contents were outside the proof's scope — paths and messages only. I released that audit although it is not a build; say if the shared auditor should not take such work.
- [ ] **The guides seat is nearly out of context: 9% left** (pane `%148` since 2026-12-09, the same session in a new pane). It adopted team-X4's guide-writing draft on 2026-12-09 (a locator section in the guide-writing guide; the `CLAUDE.md = @AGENTS.md` rule in the project-topology guide) — in reposoma's working tree, **committed only on your go**; whether that rule also enters canon is yours.
- [ ] **The provisional last phase of a session** is in the guides (reposoma `0a8f513`): your gavel. `flag.md` as the fallback and the light harvest are already yours and in. The bus kinds are off this list: by your word to the guides seat a new kind is first used, then fixed in the guide once the run proves it.
- [ ] **Two live beds still order an agol pass at their end** and are on nobody's line that I coordinate: nablarva `termpanum-X1-source-qualification` (RUNBOOK line 260) and ia-sync `incarnations-00-mechanism` (line 128). Their heads should note in STATUS that the harvest is retired.

## 1. Window helper — group 1 · head lead.seswin (`seswin:lead`, `%80`, Claude) · buddy audit.seswin (`%81`, Codex)

- **Done:** X1 (`session-window-X1-surface`) — gate met, GO 2026-12-07; **closed properly on 2026-12-08** (late closing snapshot, off the router, commit `18b8e64`). Only the relay pane passed everything, for Claude; the data underneath works.
- **Done:** X2 (`session-window-X2-first-version`) — **closed 2026-12-08 20:18 UTC at your GO, "refresh A"** (`f80d18f`). The seat record's first version, `seatrec`, is in `toolbox/seatrec/` on `core` (`33b6c30`): writer and Claude glue, CLI, relay pane, a test-server kit, 81 tests. Its glue is in ia-sync (`d9fb725`, `4ef69cd`), not deployed. The first audit: fail, narrow — answered (F1, F3 fixed; F2 carried to your deploy; F4, F5 corrected beside the sheet).
- **Now:** no session is open on this line. The ledger's open rows carry the deploy, the Codex side (your "do not forget on codex side"), one live run on the final revision, the interrupt and crash rows, the cost of `/clear`, and one word of the contract's §5.
- **Next:** your deploy (see the first line of your list); then the next session of the line, from the ledger. The auditor's second look passed: the hung-server bound holds (1.0 s, against a block of more than 6 s before), and no path of the gate script exits non-zero. Two small gaps in X2's closing are with its head (no `## Carry` line; STATUS not in the closing-snapshot form).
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
- **G1 delayed proof** (2026-12-09): technical pass by the owner, **independent audit: PASS** (`relay-X3-tests/_bus/143.auditor.return.md`). The owner finalizes its report; custody of the old history stays until you name its retirement.

## 6. Guides — the guides seat (`guides`, pane `%148` since 2026-12-09 — it was `%61`; Claude, an atlas-ui build), keeper of `~/reposoma/raw.guides/`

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

## 7b. Documentation and reading — team-X4 (GEO + docs) · pen claude-seniorDev (`%123`, Claude) · partner Cartan

- **Opened by you 2026-12-08 about 22:52 UTC**; bed `team-X4-geo-docs` (plan `PLAN.md`; its cache sits in the bed).
- **Done:** P1 — both vendors found the sealed answer 3 of 3, with and without a locator; Claude reads narrow (the locator cut its bytes by 75%), Codex reads wide. Claude 2.1.340 reads `AGENTS.md` natively; `nablarva/CLAUDE.md → @AGENTS.md` is harmless. P2 — no new card is needed; a draft for the guide-writing guide (a locator section and one writer rule) is ready; crawl fixes are in ia-sync.
- **Open with their owners:** the guide-writing draft is adopted by the guides seat (uncommitted, on your go); Cartan owes the git for five ia-sync files and the bed, and the doorbell qualification (P3); four ia-sync files still name `applications-in-common`.
- **Touches another line:** its reminder spec (`raw/SPEC.reminder.md`: one self-armed wake per open obligation, on `toolbox/panewake`) and the window line's deferred "friendly reminder / chess clock" are two answers to neighbouring questions; noted on the board, nobody asked to merge them.

## 8. Shared services

- **supervisor-nabl** (`%59`, Codex): commits and pushes for the manager in nablarva. Working; four commits today.
- **supervisor-sync** (`%60`, Codex): the same for `~/ia-sync`. Not used by the manager yet.
- **Global auditor** (`auditor`, `%66`, Claude): shared; released by the manager, one team at a time (decisions §27). Three audits so far: the window helper's first version (fail, narrow) and its fix (pass), 2026-12-08; the G1 delayed proof (pass), 2026-12-09. **The queue is free.** Expected: the Sublime surface's packet.
- **Seats that belong to no group** (the manager, the supervisors, the auditor): their records are the manager's to keep (decisions §27). The guides seat is its own team of one.
- **A coder for scripts and simulations:** a separate Codex seat per case, on request; or `supervisor-nabl`.
- **Gone:** supervisorCli, seniorDev, the old germline-lead window.

## The manager itself

- Holds: the board (`eSharp.board.md`), the decisions record, the bus (`eSharp/_bus/`; how to report: `eSharp/README.md`), this page.
- `core` on home equals the remote at `b176ac6` (08:02 UTC).
