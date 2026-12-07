---
kind: proposal — the manager's view, to be opposed. Not a convention, not canon. Names are candidates until the sweep and the consult are done.
by: eSharp manager · trajectory · claude · home (session helloWorld, window eSharp, pane %77) · 2026-12-01
authority: Majkee, 2026-12-01 22:26 UTC — eSharp/eSharp.decisions.majkee.2026-11-22.md, section 15
---

# Where things are tried on this host — four places under one word

## 1. The problem

The word "sandbox" names four different things today. A seat that reads "use the sandbox" cannot tell which is meant, and
two of them differ in the one property the word promises: isolation.

## 2. The four places, as they are (facts, read 2026-12-01)

| | A | B | C | D |
|---|---|---|---|---|
| **What** | a standing tmux server, `tmux -L sandbox-server`; sessions `sandbox` (group 1: windows `codex-sample`, `claude-sample`, `session`) and `sandbox-terwor` (group 2: window `terminal`) | a scripted run: `toolbox/relaytest/run.py`; per run its own tmux server on a private socket, inside bwrap and Landlock; torn down after minutes | a second login of Majkee's same subscription: folder `~/.local/share/nablarva/sandbox-home/`, and the shell function `sbx` that points `HOME` and `CODEX_HOME` at it | Git worktrees beside the shared checkout: `nablarva.wt/relay-tests` (branch `relay-tests`, development) and `nablarva.wt/relay-run` (detached, witnessed runs only) |
| **Login a CLI gets** | Majkee's real one — group 1's start scripts use his real home, transcripts land in his real `~/.claude` | the second login, mounted whole (T1, T2, T2b); a blank home for T0 | the second login | — |
| **Wall** | none; only rules ("every command names the server and checks its target") | real: his home and his tmux are invisible | none — `sbx` is a login swap | — |
| **Lifetime** | stands until he kills it | one run | permanent folder; carries history and Codex's memory database from run to run | permanent |
| **Who starts things** | Majkee by hand; a group only after his release | a group's head, under Majkee's witness rule in that group's RUNBOOK | Majkee only | the head of the bed that owns the worktree |
| **Cost** | his subscription, real login | his subscription; 20 live runs per UTC day for all groups; one at a time, no lock yet (queue Q9) | — | — |
| **Described in** | `eSharp/roster-proposal.eSharp.md`, chapter 6 (line 238); `session-window-X1-surface/RUNBOOK.md`; scripts in `~/.cache/nablarva/session-window/` (outside Git) | `toolbox/relaytest/README.md` on branch `relay-tests`; `relay-X3-tests/_bus/50.head.brief.sandbox.md` | `architecture-X2-goal-plan/raw/sandbox-drafted.2026-11-29.md`; `relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md` | `relay-X3-tests/_bus/50.eSharp.return.md`, answer 4 |

## 3. Candidate names

| Place | Candidate | Why |
|---|---|---|
| B | **sandbox** | The only place with a wall. The word keeps the meaning it has everywhere else. |
| A | **bench** | A place to set things side by side and look. It promises nothing about isolation. The socket name `sandbox-server` and the session names stay for now: group 1's scripts check for them, and a rename is a separate cost. |
| C | **second login** (folder: `sandbox-home`; launcher: `sbx`) | It is a login, not a place to work. The folder and the launcher keep their names; only the prose changes. |
| D | **dev worktree** · **run worktree** | Says which one may be edited and which one may only be moved to a named commit. |

So: Majkee's file `sandbox-drafted.2026-11-29.md` is the setup record of the **second login**; chapter 6 of his roster describes
the **bench**.

A first sweep for `bench` as a noun in this repository found only `benchmark` file names and old design notes; the full
duplicate sweep the naming law asks for is not done.

## 4. Candidate rules

1. The real login runs only on the bench, started by Majkee's hands.
2. The second login runs only inside the sandbox. `sbx` is Majkee's alone.
3. An agent that is not trusted yet, or runs unattended, runs in the sandbox, never on the bench.
4. Test code is never developed in the shared `core` checkout. A live run goes only from a clean run worktree at a named commit.
5. No seat ever lives on the bench or in the sandbox (his rule 3 of 2026-11-26 already says so for `-L` servers).
6. Before a second group uses the sandbox: `relay-tests` is merged into core and the run lock (Q9) exists. Both are Majkee's word.

## 5. Cases the names and rules must answer without a gloss

- Group 1 compares three status displays side by side, and its gate asks what the *installed* status line shows → bench, real login.
- A throwaway agent is sent a pointer or left at an approval menu → sandbox.
- Group 2: Majkee opens the shared terminal and sends harmless commands → bench, session `sandbox-terwor`. A later step in
  which an agent sends into that terminal unattended → sandbox.
- Two groups start a sandbox run in the same minute → today nothing stops it.
- A group edits test code in the shared checkout while another seat commits → rule 4.

## 6. What I do not know

- Where the convention should live so that every seat on every host finds it and it does not become an orphan: this project
  (`docs/`, a toolbox README), a guide in reposoma, or `.germline`.
- Whether these are project terms or host terms. The second login and the bench exist on home only, as far as I know.
- Whether `bench` reads to a Codex seat as I mean it, with no explanation.
- Whether a session named `sandbox` on a server named `sandbox-server` that the text calls "bench" is worse than the present state.
