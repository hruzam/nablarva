---
kind: project index — the team's working property, pointers only
status: DRAFT — team-X0-kit prompt 01 (builder harness-claude), 2026-12-06; reviewed by codex-rag; GO or STOP is Majkee's
verified: home, 2026-12-06
scope: nablarva. Each fact keeps its one home; this page only points. Where a line here disagrees with its home, the home wins and this line is the bug.
nav:
  - {at: "# Team kit — where the team's working property lives", read: wake}
  - {at: "## Scripts and tools", read: "before: running, installing, arming, moving or retiring a script or tool"}
  - {at: "## How seats talk, and poke logs", read: "before: sending to another seat"}
  - {at: "## Roster", read: "before: sending to a seat or naming an owner"}
  - {at: "## Test places and second logins", read: "before: running a test or using a second login"}
  - {at: "## Bench and tests", read: "before: running or changing a test"}
  - {at: "## Germline programs", read: "before: using or changing a germline program"}
  - {at: "## Ledgers", read: "before: taking up or closing a line's obligation"}
---

# Team kit — where the team's working property lives

One line per asset: **what it is** — home · owner (or **open**) · read tag. The tags (`wake`, `before: <operation>`,
`ask-first`, `on-order`) follow `~/reposoma/raw.guides/guide-writing/res/navigation.md`. Open a home only when its tag
applies; the rules live in the homes, not here. Paths start at the repo root `~/unikuklatrix/nablarva/` unless they
start with `~`.

- **decide and do** — a reversible fix inside your own assigned scope: do it, verify it, report the diff or commit to
  your head. No consult chain for it. Ownership changes and cross-track work still go through their owners · Majkee
  2026-12-08 ("we are developers, not bureaucrats"), `.dev/session/team-sitting-X1-brainstorm/SITTING.md` §C rank 0 · `wake`
- **git operations** — a seat that cannot commit hands the exact paths and the commit message to the supervisor of the
  repository it works in, chosen by working directory: nablarva → `supervisor-nabl`; `~/ia-sync` (any bash, git, push)
  → `supervisor-sync`. Any agent may ask them directly. A bed's `RUNBOOK.md` may name another git seat for its own work ·
  Majkee 2026-12-08 in hemisphere-c's pane ("supervisors are asked freely by agents"; "What ever is bash, git->push,
  should go to %60"), superseding "Team-X today: `cartan-head`" from the sitting · `wake`
- **no card, read the cache** — a seat arriving without a cold-start card reads the bed's `CACHE.team.md` if present,
  then asks its head; with no cache, the head plus RUNBOOK and STATUS · `~/reposoma/raw.guides/runbook/GUIDE.md · ## Structure`, paragraph "No card, read the cache" · `wake`
- **buffer → release** — a partner writes `raw/TEACH.<seat>.md` and `raw/BUFFER.<seat>.md`; the pen merges them and
  starts the work with a POINT whose scope says `release` (already-authorized work only; no new grant) · same paragraph · `wake`

## Scripts and tools

The numbered register is the home of every script: `.dev/session/relay-X.scripts.md` · the relay head maintains the
pointer (relay ledger, Standing) · `before: running, moving or retiring a script`. `#` below = its row.

- **pane-look** (#3) — see Germline programs.
- **panewake** (#4, tests #5), the wake timer — `toolbox/panewake/` (README first) · maintainer not named, relay head
  custodian: **open** · `before: arming a wake`. **Arm only your own pane:** waking another seat is a completion poke,
  which the bus forbids (Majkee block 79).
- **doorbell** (#16), the reactive doorbell, per-session arguments — `toolbox/doorbell/` (Git since 47aa559; README
  first) · built by dev-cartan (this bed, cycle 02); maintainer **open** · `before: arming a watch`. **Arm only your
  own pane**, as for panewake.
- **pane-view**, watch one tmux pane live and read-only, here or on another host over SSH (`--host office %N`) —
  `toolbox/pane-view/` (README first; office-qualified 4/4) · built by claude-seniorDev; maintainer **open** ·
  `before: watching another seat's or host's terminal`. Never types; to work in a terminal, attach interactively instead.
- **exact-RETURN file-watch** (#52) — `.dev/observations/relay-X3-tests.flight.2026-12-01.md`, the 2026-12-02 03:15 UTC
  entry; bounded form: `~/reposoma/raw.guides/bus/res/carriers.md` §3 · relay head (recipe), guides keeper (§3) ·
  `before: waiting on a return`
- **relaytest** (#6–#11) — see Bench and tests.
- **codex-run.zsh** (#42), **rc.sh** (#43), headless Codex and remote control — `~/ia-sync/zsh/ai/` (deployed to
  `~/.config/zsh/ai/`) · **open** (ia-sync machine layer) · `before: launching a headless or remote session`
- **statusline.sh** (#41), **doorbell-smoke.zsh** (#44) — `~/ia-sync/claude/hooks/`, `~/ia-sync/zsh/ai/` · **open**
  (ia-sync machine layer) · `on-order`
- **custody scripts** (#12–#13) — `.dev/session/relay-X0-carryover/scripts/` · **open**; relay head custodian ·
  `on-order`
- **experiment scripts** (#14–#15) — `.dev/session/relay-X3-tests/raw/` · **open**; relay head custodian · `on-order`
- **private notice, samplers, trackers, cache and continuity builders, sibling launchers** (#17–#40) — private, under
  `~/.local/share/nablarva/` and `~/.cache/nablarva/`; names only in the register's private MANIFEST · operator
  custody, relay head pointers · `on-order`
- **retired or lost** (#1–#2, #45–#48, #50–#51) — the register's rows · relay head · `on-order`
- **`sbx`** (#49) — see Test places and second logins.
- **editor-pin** — Sublime line and range pins for agents, `toolbox/editor-pin/` (README first; live store
  `~/.wires/pins.jsonl`; host install by ia-sync recipe `install-pkgs/editor-pin-sublime.md`, 1.3 on home) · built
  2026-12-08 by hemisphere-c's side task (`.dev/session/team-X2-roster/raw/TASK.editor-pin-range-and-path.2026-12-08.md`);
  maintainer **open** · `before: changing, deploying or reading pins`
- **project organs in `toolbox/`** (not team kit): `toolbox/termbrana/`, `toolbox/sublime-observer/` (READMEs) ·
  **open** (sublime-observer: its line ledger names no owner) · `before: working on that organ`
- **Nablarva installation check** — [docs/installation-check.md](installation-check.md) · team-X head custodian ·
  `before: installing, updating or relying on a Nablarva component on a host`
- **shell and agent configuration deployment** — `~/ia-sync/SYNC_DISCIPLINE.md`, "Steps — deploy only", and
  `~/ia-sync/deploy.sh` (see the scoped modes) · ia-sync machine seat · `before: deploying shell or agent files`
- **host installation recipes** — `~/ia-sync/install-pkgs/README.md`, "Using it", and
  `~/ia-sync/install-pkgs/run.sh` · ia-sync machine seat · `before: installing or updating a host package`

## How seats talk, and poke logs

- **communication permissions** — `~/reposoma/raw.guides/bus/res/carriers.md`, intro · Majkee · `wake`
- **the bus**, POINT · RETURN · VERDICT — `~/reposoma/raw.guides/bus/GUIDE.md` · guides keeper (harness-claude); Majkee
  gavels · `before: writing a POINT, RETURN or VERDICT`
- **carriers**: look, send, watch, record, commit (its own `nav:` names each operation) —
  `~/reposoma/raw.guides/bus/res/carriers.md` · guides keeper; Majkee gavels · `before: sending to another seat`
- **typed send to a Claude pane** (the typed POINT route) — look with `~/.germline/programs/pane-look/controller.md`,
  then `~/reposoma/raw.guides/bus/res/carriers.md` §2, "To a Claude seat, in two phases" · executes: the sending seat;
  chapter: guides keeper (harness-claude); the provisional file-poke practice behind it: relay head custodian (relay
  ledger, Standing, "Provisional protocol") · `before: typing into a pane`
- **queued send to a Codex seat** (`codex queue`) — carriers §2 · the sending seat · `before: sending to a Codex seat`
- **file-poke**, provisional coordination — `~/reposoma/raw.guides/bus/res/file-poke.md` · relay head custodian (relay
  ledger, Standing) · `before: opening a multi-seat session`
- **poke logs** — each bed's `raw/pokes.log.md` (this bed: `.dev/session/team-X0-kit/raw/pokes.log.md`); entry rules:
  carriers §4 · the typing seat · `before: typing into a Claude pane`
- **intervention trigger** — relay ledger, Standing, "Intervention rule" · next relay head ·
  `before: evaluating routine-pointer interventions`. Its historical log (named there): `on-order`.
- **Majkee's decision blocks** — `.dev/session/relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md` · the relay head
  · `before: citing a ruling`

## Roster

- **live roster: the system itself** — tmux lists candidate pane surfaces on the selected server: window name, pane id, program, folder
  and title. Read-only; `sort -u` folds grouped sessions, which repeat every pane:
  `tmux list-panes -a -F '#{window_name} #{pane_id} #{pane_current_command} #{pane_current_path} #{pane_title}' | sort -u`
  · owner: the system, nobody keeps it by hand · `before: sending to a seat`. Titles are lookup hints. Verify the
  current native session/thread binding and assignment before using its permitted carrier. pane-look reports the
  pane's state; the sender owns the full carrier checklist and the decision whether typing is permitted (see How seats
  talk). Discovery, identity, readiness, delivery and acceptance remain separate checks.
- **roster-input**, the live listing as a checklist and a roster substrate — `toolbox/roster-input/` (README first;
  HELPER to finish) · hemisphere-c; maintainer open · `before: building or refreshing a hand roster`
- **roster** (terminal command) and **tmux-plan**: the live tree, roster-input's checklist, and a checked
  `tmux-plan` block applied to tmux — `toolbox/roster/` (README first; `roster help`), `toolbox/tmux-plan/` · hemisphere-c;
  maintainer open · `before: creating, renaming or killing tmux windows or sessions by plan`
- **a bed's seats** — that bed's `RUNBOOK.md` front matter (this bed: `.dev/session/team-X0-kit/RUNBOOK.md`) · that
  bed's head · `wake`
- **choosing a team** — `~/reposoma/raw.guides/runbook/res/roster.md` (released 2026-12-07) · guides keeper ·
  `on-order`
- **old roster files**, context only, not a seat list: the 2026-12-02 snapshot
  `.dev/session/relay-X3-tests/handoff/01.roster.md` (relay head) and the 2026-11-25 eSharp proposal
  `.dev/session/eSharp/roster-proposal.eSharp.md` (not adopted) · `on-order`

## Test places and second logins

The home of names and rules: `docs/test-places.md` · Majkee's word, drafted by the head that needs it ·
`before: running any test`.

- **tmux test server** — test-places, "tmux test server" · per test-places · `before: a test that needs tmux`
- **isolated test run** (relaytest) — test-places, "Isolated test run"; `toolbox/relaytest/` · file ownership in the
  relaytest README · `before: any live run`
- **test login home**, the second login — `~/.local/share/nablarva/sandbox-home/`; its rules: test-places, "Test login
  home" · Majkee · `ask-first`
- **`sbx`** (register #49), Majkee's login switch — test-places, "Test login home" · Majkee · `ask-first`
- **worktrees** — test-places, "Worktrees":
  - `~/unikuklatrix/nablarva.wt/relay-tests` (branch `relay-tests`) · relaytest README owners · `before: changing relay test code`
  - `~/unikuklatrix/nablarva.wt/relay-run` (the offline loop) · dev-trajectory · `before: touching the offline loop`
  - `~/unikuklatrix/nablarva.wt/private-sync` (branch `private-sync`) · harness-claude (relay ledger A9/B2) · `on-order`.
    Not listed in test-places: **open**.
- **open, a stale home:** test-places says `toolbox/relaytest/` stays on branch `relay-tests` "until merged; not in
  core". Checked 2026-12-06: `relay-tests` is an ancestor of `core`, and `toolbox/relaytest/` is tracked on `core`. The
  fix belongs to test-places' owner.

## Bench and tests

There is no folder named "bench"; these are the suites and runs.

- **relaytest suite** — `toolbox/relaytest/` (on `core`; README.md, HOSTS.md); the offline tests: `toolbox/relaytest/tests/`,
  run as `toolbox/relaytest/README.md`'s opening "Offline" lines say · offline tests: Trajectory (dev-trajectory),
  except the Cartan-owned (dev-cartan) test files named in the README, "File ownership and shared interfaces"; the rest
  of the package by the same section · `before: running or changing a relay test`
- **offline loop** `relaytest-watch.service` — relay-run worktree; contract
  `.dev/session/relay-X3-tests/_bus/100.dev-trajectory.return.md` · dev-trajectory · `before: starting, stopping or restarting it`
- **live-run release and limits** — test-places, "Rules" and "Isolated test run"; relay ledger, Standing, "Relaytest" ·
  the owning RUNBOOK · `ask-first`
- **D1**: T3–T6 waiting for scope — relay ledger, Open row D1 · unassigned, relay head custodian: **open** ·
  `before: proposing a live test`
- **D3**: the test-login proposal, waiting for Majkee — relay ledger row D3 and
  `.dev/session/relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md` · Majkee · `ask-first`. **D3 rebuild**:
  unassigned, **open**.
- **tool tests** — `toolbox/panewake/tests/`, `toolbox/doorbell/tests/` (each README, "Tests");
  `~/ia-sync/germline/programs/pane-look/tests/` · as the tool · `before: changing that tool`
- **termbrana M2 benchmark** — `toolbox/termbrana/README.md` · **open** · `on-order`

## Germline programs

Found with `/germline`; source `~/ia-sync/germline/programs/`, deployed `~/.germline/programs/`.

- **doc-locate**, passage locators, anchor/pointer checks and labelled map/GEO views —
  `~/.germline/programs/doc-locate/controller.md · ## Write`, then
  `~/.germline/programs/doc-locate/controller.md · ## Check` · germline engineer ·
  `before: writing or checking a document pointer` · CLI qualified on home.

- **pane-look**, read one pane by position — `~/.germline/programs/pane-look/controller.md`, then `checklist.md` ·
  germline engineer · `before: typing into a pane`
- **private-rsync**, an edited private folder from home to one host — `~/.germline/programs/private-rsync/controller.md`
  (its authority section) · germline engineer · `before: copying a private folder to another host`
- **write-once private-copy engine** (staging, not a program) — `~/ia-sync/_staging/private-copy/README.md` ·
  harness-claude and germline engineer · `on-order`

## Ledgers

- **team-X** — `.dev/session/team-X.ledger.md` (host qualification and evidence, where available) · team line head ·
  `before: relying on a team tool on another host`
- **relay-X** — `.dev/session/relay-X.ledger.md` (Open and Standing; normal reading ends at `<!-- STOP HERE -->`) · one
  pen, the relay head · `before: taking up or closing a relay row`
- **preference-prediction-X**, **session-window-X**, **sublime-observer-X** — `.dev/session/<line>.ledger.md` (each
  frontmatter's `read:` says where to stop) · no pen named: **open** · `before: working on that line`
- **terminal-workspace-X** — `.dev/session/terminal-workspace-X.ledger.md` · unassigned: **open** ·
  `before: working on that line`
- **documentation-X** — `.dev/session/documentation-X.ledger.md` (X1 organ discovery; X2 normalisation, substrate
  only) · pen **open** · `before: writing or normalising project documentation`
- **vist-X** — `.dev/session/vist-X.ledger.md`, a tombstone merged into relay-X · none · `on-order`
