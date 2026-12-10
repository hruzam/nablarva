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
| [x] | `pane-view` (office terminal viewer, office-qualified 4/4) | `toolbox/pane-view/` (promoted 2026-12-09; 11/11 tests from there) | kit `## Scripts and tools` · row "pane-view" | 2 | — |
| [~] | pane-look exit 5 diagnostic (accepted, 11/11) | sitting raw candidate | ledger row "Pane-look diagnostic" | 2 | [ ] ia-sync source landing (germline-lead) |
| [~] | `receipt_evidence.py` pilot | sitting `raw/` | ledger `## Solved` → **Team-X receipt pilot and roster retrospective** → pilot note | 3+ | [ ] keep local until a second consumer (as planned) |
| [~] | `doc-locate` program + Houston audit clause | X4 `raw/doc-locate/` (8/8 tests) | ledger row Team-X4 (added now) | 2 | [ ] germline-lead lands it → kit `## Germline programs` row |
| [~] | guide-writing draft (locator section + writer rule 6) | X4 `raw/DRAFT…` | ledger row Team-X4 | 2 | [ ] guides keeper adopts (%148) |
| [~] | reminder spec (`timer\|reminder`) | X4 `raw/SPEC.reminder.md` (2/3 accepted) | ledger row Team-X4 | 2 | [ ] case 3; after that, one kit line under `## How seats talk` |
| [x] | team-X4 bed itself | `.dev/session/team-X4-geo-docs/` | **was orphan** → ledger row added now | 1 | — |

**Reading path.** The index column names the passage to read first. Rows marked `[~]` still point into a task bed.

## 2 · Today's products in use along the developer loop (example calls)

| Loop step | Product | The call a seat makes |
|---|---|---|
| 2 · team on its feet | `CLAUDE.md → @AGENTS.md` | nothing: a Claude seat started in nablarva has AGENTS.md at wake (P1 witness) |
| 3 · load tools + protocol | doc-locate | `locate.sh '<locator>'` with `docs/team-kit.md · ## How seats talk, and poke logs · row "carriers"` reads one row, not the chapter |
| 3 · find a seat | roster = the system | `tmux list-panes -a -F '#{window_name} #{pane_id} …' \| sort -u` (kit `## Roster`) |
| 4 · borrow the pen / buffer | TEACH → BUFFER → `release` | partner writes `raw/TEACH.*`, `raw/BUFFER.*`; pen merges, writes `_bus/00.*.release.md` |
| 4–7 · wait without poking | doorbell (own watch) | `doorbell.sh --bed <bed> --watch raw --action stdout` prints a notice when a stable file change is detected |
| 7 · come back on time | reminder spec | `panewake.py arm --pane %<own> --at HH:MM --line "[reminder] … task: <path>"`; cancel when it lands |
| 8 · deploy | install/deploy order | AGENTS "Installation and deploy" → kit row → `installation-check.md` → `deploy.sh --dry-run` / `run.sh` |
| 8 · test on another host | pane-view | `toolbox/pane-view/pane-view.sh --host office %N`, watch the office pane; Ctrl-C stops |
| 8 · find a failure cause | pane-look exit 5 (on landing) | `look.sh` prints tmux's own error and the failed stage instead of "not found" |
| 10 · full audit | Houston audit + doc-locate clause | `locate.sh --check <doc>` and every passage locator resolves, or it is a `mech` finding |
| 11 · docs written and indexed | locator rule (AGENTS Standing rules) | every pointer written as `<path> · ## <H2> · row "<label>"` |
| 13 · next run | ledger row + local CACHE.team.md | `team-X.ledger.md` row "Team-X4 · GEO + docs" → PLAN and this matrix. The team cache is local to the bed. |
context sources are here: /home/hruzam/unikuklatrix/nablarva/.dev/session/team-X4-geo-docs/MATRIX.today.md
## 3 · Since the matrix (2026-12-09 → 2026-12-10): what the team added

| ✓ | Product | Where (commit) | Index pointer | Status |
|---|---|---|---|---|
| [x] | **doc-locate** germline program: locate, `--check`, `--pointers`, `--map`, `--geo` | `~/ia-sync/germline/programs/doc-locate/` (ia-sync `09e1e41`), live in `~/.germline` | kit row pending (ing-germline); Houston index: `documentation-X2-normalisation/raw/INDEX.houston-claude.doc-locate.md` | landed; 16 tests; Cartan PASS ×3 |
| [x] | GEO label gaps closed (flight Claude binding, tunnel preamble) | ia-sync `09e1e41` | `--geo global` → 0 unlabelled | done |
| [x] | `pane-view` toolbox + kit row | `toolbox/pane-view/` | kit `## Scripts and tools · row "pane-view"` | office-qualified 4/4 |
| [x] | `pane-view` shell function (like tree-snapshot) | ia-sync `zsh/ai/temple-pane-view.zsh` | `zsh/AGENTS.md` map row; `keyboard.zsh` PARTITION 10 | deployed on home |
| [x] | Recipes repointed to the toolbox: sublime-keymap 1.4, markdown-preview-settings 1.1 | ia-sync `6006336`, `34e82da` | ia-sync `install-pkgs/README.md` | home receipts marked |
| [x] | Kit wake rows: decide and do · git holder · no card, read the cache · buffer → release | `docs/team-kit.md` opening | AGENTS → kit | live |
| [x] | Runbook guide: "No card, read the cache" + release as POINT | reposoma `raw.guides/runbook/GUIDE.md` (`565c20f`, `be65245`) | runbook `## Structure` | live |
| [x] | Guide text: row locator (navigation.md), one instruction source per scope (project-topology) | reposoma `8e6ef49` | guide-writing manifest | published by the guides keeper |
| [x] | `nablarva/CLAUDE.md → @AGENTS.md`; AGENTS lines: install/deploy order, L6 correction, pointer rule | nablarva `3350cfa`, `1df1327`, `83d5996`, `d1b82db` | loaded at start | live |
| [x] | documentation-X ledger + X2 normalisation chapter: substrate, workflow, roster, RUNBOOK draft, decisions, checklist | `.dev/session/documentation-X2-normalisation/` | kit `## Ledgers · row "documentation-X"` | released; RUNBOOK draft waits for "final" |
| [x] | Two cold-start cards (seniorDev, Cartan) | `~/reposoma/_cold-start/card/CS.docs-x2-normalisation-*` | X2 ledger row | vaulted |
| [x] | Reminder spec, all 3 acceptance cases | `team-X4-geo-docs/raw/SPEC.reminder.md` | team-X ledger (Solved) | passed |
| [x] | Seat compaction rules (seniorDev + Cartan) | `team-X4-geo-docs/SEAT.claude-seniorDev.md`, `raw/AUTOCOMPACT.cartan.md` | memory index + CACHE.team.md | live |
| [x] | ia-sync entry-budget consult (measured startup tokens) | `~/ia-sync/.dev/session/ia-sync-entry-budget/raw/RETURN.seniordev.md` | that bed | answered (AGENTS now 71 lines) |
| [x] | Human helpers: doc-locate (incl. `--geo`), tmux "watch one pane" | `~/reposoma/.majkee/helpers/` (private, gitignored) | operator only | written |
| [x] | Freehand brief evaluated (Cartan + seniorDev) | X2 `raw/OPINION.cartan.freehand.md`, RUNBOOK draft | X2 ledger row | deferred to a later bend review |

Open: kit row for doc-locate (ing-germline) · AGENTS clause (Majkee, K6) · X2 head + buddy start · deploy-time germline map deferred (if built: .gitignored).
