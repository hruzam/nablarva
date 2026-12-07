---
kind: project convention — where things are tried, and what each place is called
status: in use since 2026-12-02 — linked from AGENTS.md on Majkee's yes; its home row in Houston's map gaveled by him (relay-X3-tests decision block 25). Names, rules and bindings change on his word.
verified: home only, 2026-12-01 · office and monitor mirror the file placement, but nobody has checked these places there
scope: nablarva. The parts marked team-level move to germline when a second project uses them; each fact has one home at a time.
changes: a name, rule or binding changes on Majkee's word, drafted by the head that needs it. Whoever edits this page runs `/trace-refs docs/test-places.md` first.
links_out:
  - toolbox/relaytest/README.md        # branch relay-tests until merged
  - toolbox/relaytest/HOSTS.md         # branch relay-tests until merged
  - toolbox/panewake/README.md
  - .dev/session/relay-X.ledger.md
  - .dev/session/session-window-X.ledger.md
  - .dev/session/terminal-workspace-X.ledger.md
origin: .dev/session/eSharp/candidate.test-places.convention.md · _bus/14.houston.consult.md · _bus/15.head.return.md (eSharp POINT e14, e15)
---

# Test places

The word "sandbox" used to name four different things. It now names none. Use the names below; give the full name once
in a document, then the short form. Socket, folder and launcher names that contain "sandbox" stay as they are — they are
lookup values, not descriptions.

| Name (short form) | What it is | Where, on home | Level |
|---|---|---|---|
| **tmux test server** (test server) | A standing, separate tmux server for interactive samples and side-by-side display comparisons. **No isolation.** | `tmux -L sandbox-server` | team |
| **isolated test run** (isolated run) | One scripted launch of a real CLI inside bubblewrap and Landlock, on its own private tmux socket, torn down when it ends. | `toolbox/relaytest/run.py` | team |
| **test login home** (test login) | A folder with separate logins of Majkee's same subscriptions. It keeps state from run to run. | `~/.local/share/nablarva/sandbox-home/` · launcher `sbx` | team |
| **development worktree** (dev worktree) | A Git checkout where a bed edits its test code. | `~/unikuklatrix/nablarva.wt/<name>` | project |
| **run worktree** | A clean, detached checkout at a named commit. Witnessed runs go from here and nowhere else. | `~/unikuklatrix/nablarva.wt/<name>` | project |

The places combine: an isolated run executes code from a run worktree and, when it needs a login, mounts the test login
home. The private tmux socket of an isolated run is **not** the tmux test server.

## Which place for which test

- You want to look at something for a while, or compare displays side by side, with Majkee's installed settings → test server.
- A CLI must act without seeing Majkee's real home or reaching a seat's pane; it is unattended, or not trusted yet → isolated run.
- You are changing test code → dev worktree. You are about to make a run that counts → run worktree.
- The test login home is never a place to work. Only Majkee's hands and the isolated-run launcher use it.

## tmux test server

- **Sessions:** `sandbox` for the session-window line (windows `codex-sample`, `claude-sample`, `session`); `sandbox-terwor`
  for the terminal-workspace line (window `terminal`). Pane ids are local to this server and repeat ids of the usual one.
- **Look, read-only:** `tmux -L sandbox-server list-panes -a -F '#{session_name} #{window_name} #{pane_id} #{pane_current_command}'`
- **Attach** from a fresh terminal: `tmux -L sandbox-server attach-session -t '=sandbox'`
- **Login:** a sample CLI started here runs on Majkee's **real** home and login, and writes into his real CLI state.
- **Who starts things:** Majkee, by hand. A group acts there only after his release, recorded in that group's bed.
- **Cost:** his subscription.

## Isolated test run

- **Read first:** `toolbox/relaytest/README.md`, section "Using isolated test runs from another group". The file is on
  branch `relay-tests` until that branch is merged; it is not in `core`.
- **On another host:** `toolbox/relaytest/HOSTS.md` (same branch) — how to make these places there and check them. This
  page keeps what the places are; the steps to build them live there.
- **What the wall does:** Majkee's real home and his tmux are invisible; abstract Unix sockets and signals are scoped.
  **What it does not:** TCP uses the host's network, and a run with a login shares the test login home with every earlier run.
- **Shape of the first run:** `python3 toolbox/relaytest/run.py --live T0 --runs-md /absolute/path/to/your/bed/runs.md`.
  T0 uses a blank home and no tokens. Nothing with a login runs until a T0 on the same code has passed.
- **Who starts things:** the head of the group, under the witness rule Majkee gave **that group** in its RUNBOOK. No
  RUNBOOK with such a rule means no run, T0 included.
- **Cost:** 20 live runs per UTC day for all groups together, T0 included; his subscription for runs with a login.
- **Evidence:** `~/.local/share/nablarva/relaytest/runs/`, private. Print only the fields you need.

## Test login home

- **Setup** of the logins is Majkee's and is kept in his own notes; it is not repeated here. No API keys.
- **`sbx <command>`** runs a command with `HOME` and `CODEX_HOME` pointed at the folder. It swaps the login and nothing
  else: no wall. It is Majkee's alone, for setup and first-run screens. Check: `sbx claude auth status`, `sbx codex login status`.
- **Read-only look, one field:** whether Claude there is past its first-run screen —
  `python3 -c "import json;print(json.load(open('/home/hruzam/.local/share/nablarva/sandbox-home/.claude.json')).get('hasCompletedOnboarding'))"`.
  Print nothing else from a file in that folder.
- **It carries state:** CLI histories and Codex's databases stay between runs. Cleanup is Majkee's word only.

## Worktrees

- **Today:** `nablarva.wt/relay-tests` (branch `relay-tests`) is the relay line's dev worktree; `nablarva.wt/relay-run`
  is its run worktree. Both are that line's; no other group edits or moves them.
- **Another group makes its own run worktree:** `git worktree add --detach <own-path> <named-commit>`. The same commit, kept
  clean, gives the same source hash, which is what a passed T0 is matched against.
- Test code is not developed in the shared `core` checkout that every seat on the host works in.

## Rules

1. **A name grants nothing.** A place, a clean worktree or an earlier passed run is not a release. The release and the
   witness rule are Majkee's, written in the owning group's bed.
2. **Real login only on the test server**, for reviewed samples that Majkee starts. **Test login only through the
   isolated-run launcher**, apart from his own `sbx`.
3. **On the test server, name the server and check the target before every change.** Change only your own session and its
   windows; nothing server-wide, because both lines share the server.
4. **No seat lives on the test server or in an isolated run.** Seats live on the usual tmux server.
5. **One isolated run at a time on the host.** No lock enforces it yet. Ask Majkee before a live run.
6. **Never** sign in to an account connector with the test login, change or delete a file in the test login home, or
   print a login file.
7. **Private stays out of Git:** captures, transcripts, run folders, login material. The remote is public.

## Before typing into another pane

Look first, read-only: `bash ~/.germline/programs/pane-look/scripts/look.sh %N` (its `controller.md` and `checklist.md`
are beside it). A wake timer for a seat's own pane: `toolbox/panewake/README.md`.

## Where the lines keep their own truth

Each line's ledger names its live bed, and the bed's RUNBOOK and STATUS hold what is released there today:
`.dev/session/relay-X.ledger.md` · `.dev/session/session-window-X.ledger.md` · `.dev/session/terminal-workspace-X.ledger.md`.

## Not decided

- Whether `relay-tests` is merged into `core`, and whether a host-wide run lock is built before a second group makes an
  isolated run. Both are Majkee's word.
- A lasting home for the session-window line's sample scripts. The working copy is in `~/.cache/nablarva/session-window/`.
  Since 2026-12-07 they also have a tracked copy in that line's bed (`session-window-X1-surface/res/sample-scripts/`,
  with checksums), so a cache wipe no longer loses them. Beds are no longer pruned (Majkee, 2026-12-07), so that copy stays;
  whether the scripts get a home outside a bed is open. This page links to neither.
- A mechanical link check for this page. Until one exists: Houston's audit checks that pointers resolve; `/trace-refs`
  lists who links here.
