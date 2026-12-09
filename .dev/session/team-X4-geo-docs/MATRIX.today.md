# What Team-X made today (2026-12-08/09) — reachability matrix

`claude-seniorDev · 2026-12-09 · scope: Team-X products (claude-seniorDev, Cartan, germline-lead); other lines' work (seatrec, eSharp) out of scope`
Reachable = an index a seat already reads points to it (AGENTS.md → kit → ledger, or ia-sync README/SYNC_DISCIPLINE).
Hops = reads from AGENTS.md to the product. Checked by `grep -F` over those indexes, under bash.

## 1 · Products

| ✓ | Product | Where (commit) | Index pointer | Hops | Action |
|---|---|---|---|---|---|
| [x] | Roster = the system (live tmux listing) | kit `## Roster` (7a30e67) | AGENTS:63 → kit | 2 | — |
| [x] | Install/deploy order + L6 correction + "pointers name the passage" | AGENTS Substrate map + Standing rules (1df1327, 83d5996, d1b82db) | AGENTS (loaded at start) | 0 | — |
| [x] | Kit wake rules: decide and do · git holder | kit opening (abfc1ec, 1dfe617) | AGENTS:63 → kit | 2 | — |
| [x] | `nablarva/CLAUDE.md` → `@AGENTS.md` | repo root (3350cfa) | loaded at start | 0 | — |
| [x] | editor-pin toolbox (reload fix) | `toolbox/editor-pin` (e3eca24, 9b05766, 39534b2) | kit + ledger + ia-sync README | 2 | — |
| [x] | Recipes: editor-pin-sublime 1.2→1.3, sublime-keymap 1.4, markdown-preview-settings 1.1, monitor targets | ia-sync (4bac650, 2b7e3aa, 6006336, 34e82da, 14e46aa) | ia-sync README (kit → "host installation recipes") | 3 | [ ] office checkout fast-forward (ledger row) |
| [x] | deploy.sh ships Claude hooks: SYNC_DISCIPLINE line | ia-sync (e8d3076) | kit → SYNC_DISCIPLINE | 3 | — |
| [x] | take-pin skill reads `~/.wires` | ia-sync claude/skills (645f1b4) | skill discovery (runtime) | 0 | — |
| [~] | `pane-view` (office terminal viewer, office-checked 4/4) | sitting `raw/office-terminal-stream/` | ledger → sitting bed → raw | 3+ | [ ] promote to `toolbox/pane-view/` + kit row under `## Scripts and tools` (owner open). Majkee asked for a "solid way". |
| [~] | pane-look exit 5 diagnostic (accepted, 11/11) | sitting raw candidate | ledger row "Pane-look diagnostic" | 2 | [ ] ia-sync source landing (germline-lead) |
| [~] | `receipt_evidence.py` pilot | sitting `raw/` | ledger `## Solved` → **Team-X receipt pilot and roster retrospective** → pilot note | 3+ | [ ] keep local until a second consumer (as planned) |
| [~] | `doc-locate` program + Houston audit clause | X4 `raw/doc-locate/` (8/8 tests) | ledger row Team-X4 (added now) | 2 | [ ] germline-lead lands it → kit `## Germline programs` row |
| [~] | guide-writing draft (locator section + writer rule 6) | X4 `raw/DRAFT…` | ledger row Team-X4 | 2 | [ ] guides keeper adopts (%148) |
| [~] | reminder spec (`timer\|reminder`) | X4 `raw/SPEC.reminder.md` (2/3 accepted) | ledger row Team-X4 | 2 | [ ] case 3; after that, one kit line under `## How seats talk` |
| [x] | team-X4 bed itself | `.dev/session/team-X4-geo-docs/` | **was orphan** → ledger row added now | 1 | — |

**Reading path.** The index column names the passage to read first. Rows marked `[~]` still point into a task bed.

## 2 · Your developer loop, mapped onto what exists today

| # | Step | Exists today (pointer) | Gap → lean fix |
|---|---|---|---|
| 1 | raw substrate | `.dev/session/<bed>/raw/` | — |
| 2 | team on its feet, state check, briefed if no cold-start card | cold-start vault (`~/reposoma/_cold-start/`), CACHE.team.md, STATUS | one wake line in the kit: "no card → read CACHE.team.md, then ask your head" |
| 3 | head loads scars, way of thinking, tools + protocol; coder learns the protocol | head.md (`.germline/head.md`), kit `## How seats talk`, carriers.md | the protocol is read **once per wake** by locator (kit row), not whole chapters |
| 4 | relay or borrow the pen; preflight: one member buffers or plans | TEACH/BUFFER pattern (this bed), `release` record | name it in the runbook guide as "buffer → release" (2 lines) |
| 5 | checks: research, ledger, Houston (strategic) | Epoch, team-X.ledger, Houston consult | — |
| 6 | Octopus → RUNBOOK (→ team caches) | Octopus planning, RUNBOOK + CACHE.team.md | — |
| 7 | cold start possible; polyp works from team caches | CACHE + cold-start cards; doorbell wakes (own pane) | — |
| 8 | deploy → test; not ok → 7 | ia-sync deploy.sh / run.sh; assay (independent check) | — |
| 9–10 | finish · full audit | Houston audit (+ doc-locate clause) | — |
| 11 | production deploy, docs written and indexed | installation-check → ia-sync; doc-locate lint | — |
| 12 | instructions or test by the user | Majkee's witness run | — |
| 13 | experiences for the next run, new ledger chapter | `.dev/observations/`, ledger Solved | — |

**What today showed about paperwork:** the work that moved fastest was decide-and-do (fix, `cmp`, mark, one journal
line) and file-landing doorbells. The cost sat in route questions and per-file pokes. Keep the bus for gates and
cross-track work only.
