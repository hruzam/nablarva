# relay-X scripts register

`checked: 2026-12-02T11:57:36Z · dev-cartan · POINT 90 · decision blocks 45/46/50`

Keep the durable tools where they are, preserve the private one-off scripts as evidence, and retire stale launch paths from use.
The supposedly missing X1 samplers are retained on **home and office**: eight watches and four distinct tracker/chain pairs.
No script is moved, promoted, deleted or run by this register; the verdicts below concern future use.
`live` means the script/recipe is present today, **not** that a process is running or that an old experiment may be replayed.
`replaced` names a retained predecessor; `lost` is a missing alias target; `unknown` is a definition not verified from saved code.
One row per named script/variant or inline helper; the two private-only groups are counted without publishing names.
Imported library modules, unittest cases, capture outputs, instructions and bus records are not additional scripts.

Paths: `N=~/unikuklatrix/nablarva`; `T=~/unikuklatrix/nablarva.wt/relay-tests`; `I=~/ia-sync`.
`B=.dev/session/relay-X3-tests`; `R=~/.local/share/nablarva/rescued-cache/2026-12-02`.
`C1=~/.local/share/nablarva/custody/x1-probes-2026-11-22`; `C2=~/.local/share/nablarva/custody/x1-chooser-2026-11-23`.
`S=/tmp/claude-1000/-home-hruzam-unikuklatrix-nablarva/4983b4d5-b039-4df6-b99f-43fce35c7d47/scratchpad`.
For a rescued script, “same suffix in R” replaces the `~/.cache/nablarva/` prefix with `R/`.

Checks actually run today (read-only; no CLI, pane, daemon, test suite or model started):
- **H:** Python `lstat/is_file/readlink`, byte counts and SHA-256; bounded `os.walk` / `rg --files`, no linked-directory traversal.
- **G:** `git ls-files --error-unmatch`, scoped `git status --porcelain`; checked repositories: N core `4c32979`, T relay-tests `6411882`, I `5ea7bea`.
- **O:** [RETURN 89](relay-X3-tests/_bus/89.codex-rag.return.md), today's office SSH metadata/Git scan. All 16 custody-script paths and sizes match home; office contents/hashes were not read or compared.
- **P:** `sed/rg` re-read the saved inline recipe/inventory; no standalone `setf`, `rep`, `sbx`, `poke` or `status-check` file found under N/toolbox, B or the X0 carryover.
- All nine rescued scripts exist in both trees and match SHA-256. Two continuity wrappers and four sibling launchers remain private by kind/count.

| # | Script or inline helper | What it does | Location, host and Git | State and today's check | Verdict |
|---:|---|---|---|---|---|
| 1 | old look.sh | Position-based pane check | home `S/look.sh`; not Git | replaced; H 1481 B, deployed successor checked | retire; use pane-look |
| 2 | old watch.sh | Finite bus size/append watcher | home `S/watch.sh`; not Git | replaced; H 1128 B, bed hard-coded | retire; use exact-return recipe below |
| 3 | pane-look look.sh | Read pane identity, caret and stable screen; never types | home `I/germline/programs/pane-look/scripts/look.sh` (Git) → `~/.germline/programs/pane-look/scripts/look.sh` (deployed, not Git) | live; G+H, both SHA-256 equal | keep in place |
| 4 | panewake.py | Guarded, finite wake to one bound pane | home `N/toolbox/panewake/panewake.py`; Git | live; G+H 21183 B | keep in place |
| 5 | panewake fake_prompt.py | Disposable agent prompt for private-server tests | home `N/toolbox/panewake/tests/fake_prompt.py`; Git | live; G+H 4145 B | keep in place |
| 6 | relaytest run.py | Offline suite/watch and explicitly requested live tiers | home `T/toolbox/relaytest/run.py`; Git, branch relay-tests | live; G+H 3487 B; watch is restartable code, not a durable job | keep in place |
| 7 | relaytest landlock.py | Apply child-only abstract-socket and signal scopes | home `T/toolbox/relaytest/relaytest/landlock.py`; Git | live; G+H 3536 B | keep in place |
| 8 | relaytest t1_subject.py | Supervise isolated Codex T1 and native queue child | home `T/toolbox/relaytest/relaytest/t1_subject.py`; Git | live; G+H 7872 B | keep in place |
| 9 | relaytest t2_subject.py | Supervise isolated Codex T2 approval trial | home `T/toolbox/relaytest/relaytest/t2_subject.py`; Git | live; G+H 8222 B | keep in place |
| 10 | relaytest t2b_claude_subject.py | Supervise the isolated Claude T2b half | home `T/toolbox/relaytest/relaytest/t2b_claude_subject.py`; Git | live; G+H 4774 B | keep in place |
| 11 | relaytest fake_menu.py | Disposable approval menu and byte recorder for tests | home `T/toolbox/relaytest/tests/fake_menu.py`; Git | live; G+H 988 B | keep in place |
| 12 | c04-custody.py | Copy/restore eight pinned C04 inputs with hash checks | home `N/.dev/session/relay-X0-carryover/scripts/c04-custody.py`; Git | live; G+H 5201 B; source availability not requalified | keep in place; historical pin set |
| 13 | capture-folders-custody.py | Copy whole capture folders into new private custody | home `N/.dev/session/relay-X0-carryover/scripts/capture-folders-custody.py`; Git | live; G+H 5265 B; no capture copy run | keep in place |
| 14 | p68.combine.experiment.py | Compare merge policies against synthetic planted changes | home `N/B/raw/p68.combine.experiment.py`; Git | live; G+H 15990 B | keep in place; experiment evidence |
| 15 | p69.merge.py | Three-way collected-vault merge with home winning conflicts and an aside | home `N/B/raw/p69.merge.py`; Git | live; G+H 25746 B | keep in place; bounded historical operation, no automatic replay |
| 16 | doorbell.sh | Configured path watch; private notice or guarded panewake hand-off | home `N/toolbox/doorbell/doorbell.sh`; Git; original cache/rescue retained | live; 2026-12-05 CLI options and 3 filesystem/private-server tests PASS | keep in place; private state/output stay outside Git |
| 17 | notice.sh | Finite tmux status-area notice without pane input | home `~/.cache/nablarva/relay-x1-doorbell/notice.sh` + same suffix in R; neither Git | live; H 549 B; rescue SHA-256 equal | keep in place, private |
| 18 | start-sample.sh | Start the second X1 sample with fixed launch instructions | home `~/.cache/nablarva/relay-x1-samples/2026-11-23/start-sample.sh` + same suffix in R; neither Git | live; H 337 B; rescue SHA-256 equal | keep in place as private evidence; old binding is not reusable |
| 19 | start-sample-2.sh | Start the third X1 sample with fixed launch instructions | home `~/.cache/nablarva/relay-x1-samples/2026-11-23/start-sample-2.sh` + same suffix in R; neither Git | live; H 368 B; rescue SHA-256 equal | keep in place as private evidence; old binding is not reusable |
| 20 | build-cache.js | Cut/deduplicate the X1 private transcript cache | home `~/.cache/nablarva/relay-x1-cache/build-cache.js` + same suffix in R; neither Git | live; H 6729 B; rescue SHA-256 equal | keep in place, private; no promotion of fixed transcript bindings |
| 21 | head-cache.js | Build this bed's head continuity card | home `~/.local/share/nablarva/continuity/head-cache.js`; not Git | live; H 5359 B; bed-bound implementation | keep in place, private |
| 22 | developer-cache.js | Build this bed's developer continuity cards | home `~/.local/share/nablarva/continuity/developer-cache.js`; not Git | live; H 4786 B; bed-bound implementation | keep in place, private |
| 23 | Private continuity wrappers (2 JavaScript files) | Select fixed developer-card inputs | home continuity folder; `<private: see MANIFEST>`; not Git | live; H 2 files, 72 + 76 B | keep in place, private |
| 24 | Private session-window launchers (4 shell files) | Start the sibling bed's prepared trial sessions | home cache + R; `<private: see MANIFEST>`; neither Git | live; H 4 files, all four rescue hashes equal | keep in place, private; sibling owner decides reuse |
| 25 | c07.watch.sh | Bounded detached pane/metadata sampler | home + office `C1/c07.watch.sh`; not Git | live; H 1420 B + O | keep in place, private evidence |
| 26 | c08.watch.sh | Bounded paste/submit observation sampler | home + office `C1/c08.watch.sh`; not Git | live; H 1488 B + O | keep in place, private evidence |
| 27 | c11.watch.sh | Bounded C1 sampler with outside-folder state | home + office `C1/c11.watch.sh`; not Git | live; H 1743 B + O | keep in place, private evidence |
| 28 | c12.watch.sh | Bounded C2 sampler with outside-folder state | home + office `C1/c12.watch.sh`; not Git | live; H 1743 B + O | keep in place, private evidence |
| 29 | c19.watch.sh | Bounded first-chooser sampler | home + office `C2/c19.watch.sh`; not Git | live; H 1605 B + O | keep in place, private evidence |
| 30 | c23.watch.sh | Bounded interrupted-turn sampler | home + office `C2/c23.watch.sh`; not Git | live; H 1601 B + O | keep in place, private evidence |
| 31 | c24.watch.sh | Bounded second-sample/chooser sampler | home + office `C2/c24.watch.sh`; not Git | live; H 2378 B + O | keep in place, private evidence |
| 32 | c26.watch.sh | Bounded third-sample/chooser sampler | home + office `C2/c26.watch.sh`; not Git | live; H 2379 B + O | keep in place, private evidence |
| 33 | tracker.py (first tracker) | Sample bound pane and rollout/receipt metadata | home + office `C1/tracker.2EvwcVSe/tracker.py`; not Git | live; H 5934 B + O | keep in place, private evidence |
| 34 | chain.py (first tracker) | Sample process chain, PTY and output provenance | home + office `C1/tracker.2EvwcVSe/chain.py`; not Git | live; H 5887 B + O | keep in place, private evidence |
| 35 | tracker.py (manual tracker) | Sample bound pane and rollout/receipt metadata | home + office `C1/tracker-manual.u7ady8az/tracker.py`; not Git | live; H 5884 B + O | keep in place, private evidence |
| 36 | chain.py (manual tracker) | Sample process chain, PTY and output provenance | home + office `C1/tracker-manual.u7ady8az/chain.py`; not Git | live; H 5839 B + O | keep in place, private evidence |
| 37 | tracker.py (chooser tracker) | Sample bound pane and rollout/receipt metadata | home + office `C2/tracker-chooser.21swz5ue/tracker.py`; not Git | live; H 6057 B + O | keep in place, private evidence |
| 38 | chain.py (chooser tracker) | Sample process chain, PTY and output provenance | home + office `C2/tracker-chooser.21swz5ue/chain.py`; not Git | live; H 5790 B + O | keep in place, private evidence |
| 39 | tracker.py (later sample tracker) | Retained later X1 tracker variant | home + office `C2/tracker-sample2-2026-11-26.rsztjnz1/tracker.py`; not Git | live; H 6059 B + O; purpose from custody role, body not inspected | keep in place, private evidence |
| 40 | chain.py (later sample tracker) | Retained later X1 chain variant | home + office `C2/tracker-sample2-2026-11-26.rsztjnz1/chain.py`; not Git | live; H 5786 B + O; purpose from custody role, body not inspected | keep in place, private evidence |
| 41 | statusline.sh | Claude status line hook | home `I/claude/hooks/statusline.sh`; Git | live; G+H 1144 B; deployed hook not inspected | keep in place |
| 42 | codex-run.zsh | Headless one-shot Codex launcher and completion check | home `I/zsh/ai/codex-run.zsh` (Git) → `~/.config/zsh/ai/codex-run.zsh` (not Git) | live; G+H 5725 B; installed SHA-256 equal | keep in place |
| 43 | rc.sh | Current remote-control launcher/engine | home `I/zsh/ai/rc.sh` (Git) → `~/.config/zsh/ai/rc.sh` (not Git) | live; G+H 8373 B; installed SHA-256 equal | keep in place |
| 44 | doorbell-smoke.zsh | Office-specific canon-doorbell smoke probe | home `I/zsh/ai/doorbell-smoke.zsh` (Git) → `~/.config/zsh/ai/doorbell-smoke.zsh` (not Git); office installation unchecked | live; G+H 10984 B; home installed SHA-256 equal | keep in place; office-only probe, no run here |
| 45 | spawn-rc.sh | Legacy PTY remote-control launcher | home `~/reposoma/raw.guides/remote-control/spawn-rc.sh`; Git | replaced; G+H 2187 B; current GUIDE marks absorbed into rc.sh | retire from use; retain provenance |
| 46 | spawn-rc-term.sh | Legacy tmux remote-control launcher | home `~/reposoma/raw.guides/remote-control/spawn-rc-term.sh`; Git | replaced; G+H 4065 B; retirement header + current GUIDE | retire from use; retain provenance |
| 47 | ctr | Tree-converter alias | home `~/.local/bin/ctr`; link, not Git | lost; target missing; H dangling link to removed toolbox.tree-convertor.sh | retire broken alias; no deletion in this task |
| 48 | tcr | Tree-converter alias | home `~/.local/bin/tcr`; link, not Git | lost; target missing; H same dangling target as ctr | retire broken alias; no deletion in this task |
| 49 | sbx() | Operator login convenience; changes HOME, not filesystem isolation | home; definition private, not Git; public description in another-host draft | unknown; H definition file exists, contents and active shell definition not read | keep in place, private; never substitute for relaytest isolation |
| 50 | setf | Inline exact STATUS-field edit with YAML check | historical inline Python in public X1 inventory; no saved script found on home | unknown; P text retained, named-file scan has no standalone helper | retire ad hoc helper; no promotion without owned edit contract |
| 51 | rep | Inline exact STATUS-text replacement with YAML check | historical inline Python in public X1 inventory; no saved script found on home | unknown; P text retained, named-file scan has no standalone helper | retire ad hoc helper; no promotion without owned edit contract |
| 52 | Exact-RETURN file-watch recipe | Poll a named completion marker; harness wakes its own seat on exit | home `N/.dev/observations/relay-X3-tests.flight.2026-12-01.md`, 03:15 addendum; Git, inline shell | live; P recipe re-read today; no standalone daemon or watch started | keep in place; finite owner/deadline and explicit completed marker |

Sources: [crawl 65](relay-X3-tests/_bus/65.zenith.crawl.return.md), [ledger: Standing](relay-X.ledger.md),
[X1 inventory](eSharp/raw/inventory.relay-x1-helpers.2026-11-23.md),
[helper review](architecture-X2-goal-plan/raw/review.helper-scripts.flight.2026-11-29.md),
[automation placement history](relay-X3-tests/raw/automations.at-risk.head.2026-12-01.md),
[file-watch observation](../observations/relay-X3-tests.flight.2026-12-01.md), and the checked script headers/docs.
The rescue MANIFEST is private at `R/MANIFEST.md`; `<private: see MANIFEST>` suppresses private-only names.
Its four unnamed shell files are covered there; no separate continuity-wrapper MANIFEST was found in the continuity directory.

Limits and remaining questions:
- No assigned sampler is currently “lost”. The crawl's depth limit missed the home custody trees; office confirms retention. Other c09–c25 gaps were never established scripts; RETURN 89's not-found list is not proof of loss.
- `tracker.py` / `chain.py` are four variants, not four identical backups. Home SHA-256 differs per variant. Office's additional plugin `chain.py` is an unrelated filename collision, excluded.
- Two converter aliases have lost their common target. Whether another host holds that old converter is unknown; do not rebuild it from the alias.
- Active `sbx` and the saved bodies of inline `setf/rep` remain unverified. No operator login/auth content was read.
- CACHE builders remain private and bed-bound; a future generic builder needs its own contract and review before any toolbox/germline promotion. The sibling launchers remain their owner's decision.
- Proposals `poke`, `status-check`, a commit template and an observation-consumer watcher are not retained implementations. A template is not a script; none is silently promoted here.
- Host claims are home unless office is explicitly named. Monitor and unrelated office deployments were not checked. Verdict “retire” never orders deletion of custody or private evidence.
