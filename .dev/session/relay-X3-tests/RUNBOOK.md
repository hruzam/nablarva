# RUNBOOK: relay-X3-tests

```yaml
goal: >
  Tests that describe how a pointer travels between Claude Code and Codex sessions — written as ordinary code with a
  test loop, run on throwaway sessions in a sandbox, never on a living seat.
gate: >
  Majkee records GO or STOP on a witnessed packet of sandbox tests T0 to T2 — each fact reported as pass, fail or
  unknown — with the offline loop running; the tests describe, they qualify no carrier.
participant_1: [head (flight), {brand: claude, model: Opus 5.5, effort: xhigh}, host: home, role: "team leader and status_owner; plans, delegates, keeps its own context fresh; tmux window head, pane %78, session 4983b4d5-b039-4df6-b99f-43fce35c7d47; works in the main checkout"]
participant_2: [dev-cartan, {brand: codex, model: GPT-6.1-Sol, effort: xhigh}, host: home, role: "main coder, second in command, second pair of eyes for the head; window dev-cartan, pane %102, thread 01a22527-30a3-7ec2-a189-2dc14bb808d7; works in the worktree", instrument: relay]
participant_3: [dev-trajectory, {brand: claude, model: Opus 5.5, effort: xhigh}, host: home, role: "second coder, beside dev-cartan or on its own task from the head; window dev-trajectory, pane %107, session 2eefdd53…; works in the worktree"]
participant_4: [audit2, {brand: claude, model: Fable 5.2, effort: medium}, host: home, role: "checks the packet blind, after a larger piece of work — not every step; window audit2, pane %103"]
participant_5: [controller, {brand: codex, model: GPT-6.1 Terra, effort: high}, host: home, role: "git on a POINT (named paths, plain push); continuity helper; window supervisor-relay, pane %59, thread 01a226df-5255-76d1-b851-fa2f2757fba9 — reset by Majkee on 2026-11-29 and briefed for this bed too (../architecture-X2-goal-plan/_bus/04.lead.point.md)", instrument: relay]
participant_6: [exec desk, {brand: codex, model: GPT-6.1-Sol, effort: high}, host: home, role: "walks Majkee through a decision in plain language when one cannot be avoided; window exec, pane %68", instrument: relay]
participant_7: [majkee, {brand: human}, host: home, role: "GO or STOP on the packet; watches the first T1; every release; the hand that carries a pointer when no door exists"]
status_owner: head (flight)
corrected: "2026-11-29, by the author, before the head entered — the controller's new thread after its reset; the line on CACHE files, after Majkee's word that they are a seat's own continuity files. Nothing else."
schema_note: "runbook/GUIDE.md and status/GUIDE.md as read on 2026-11-26/27; authored through the /runbook posture by the lead of architecture-X2-goal-plan (flight · claude 689d87d0, window lead), who does not stay in this bed"
wake: "Majkee wakes the head with one line that names this file. The old auditor (window auditor, pane %66) is not in this bed: it is low on context; ask it only as an adviser. decisionRag (pane %105) joins when Majkee says so."
roster: "Majkee's own, on disk and not yet in Git: /home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/raw/roster.md. Where it and this file differ, his roster wins."
```

## Why this session exists

The research before it (`relay-X2-research`) ended with Majkee's GO on a verdict that says: do not build the relay
program now; the bridge that runs — a file, a one-line pointer to it, a watch — keeps serving. He wants to build
beside it, as coders: tests first. He signed this bed on 2026-11-29 (key K1). Everything below marked K1 to K3 is
his word, in `/home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/raw/decision.majkee.goal-plan.2026-11-27.md`.

## Fixed facts

- **Two places, one rule.** Code lives in the worktree (a second checkout of the repository on its own branch):
  `/home/hruzam/unikuklatrix/nablarva.wt/relay-tests`, branch `relay-tests`. That branch changes only
  `toolbox/relaytest/`. The bed — this file, STATUS, `_bus/`, `runs.md` — lives in the main checkout on `core`, at
  absolute paths. The worktree's own copy of `.dev/` is an old snapshot: never edit it there.
- **Back to core:** plain merge only (`git merge core` inside the worktree to catch up; `git merge --no-ff
  relay-tests` on core to return). Before that merge, `git diff --name-only core...relay-tests` lists only
  `toolbox/relaytest/`, or stop. Never rebase, never force, never amend (the repository's branch rule, lock L12).
- **The sandbox.** Each run makes its own tmux server on a socket inside its run folder, with an empty
  configuration. Each CLI runs inside bubblewrap (`bwrap`, a Linux tool that gives a process its own view of the
  disk). One wrapper is the only way the code calls tmux, and it refuses every other socket. Teardown kills only
  the server that run made. Private run output: `/home/hruzam/.local/share/nablarva/relaytest/runs/`, outside Git.
- **Login (K2).** No API keys. Majkee logged his own subscriptions into one sandbox-only home that persists:
  `/home/hruzam/.local/share/nablarva/sandbox-home/` (`.codex` and `.claude` inside). T0 runs with a blank home.
  Only after T0 passes is that folder bound into a run — the whole folder, not single files (a CLI that saves by
  renaming cannot replace a single bound file). His real `~/.codex` and `~/.claude` are never visible in a run.
- **Spend (K1).** Every live run uses his subscription, the same one the living seats work on. At most 20 live runs
  a day, counted by the test launcher itself. With nobody present: T0 yes; T1 and T2 only after one T1 that Majkee
  watched.
- **Typing (K3a).** Test code may paste and press keys only in a pane its own run created on its own server —
  always through the wrapper, always after reading the screen. Never in a living pane.
- **Language.** Python 3, standard library, `unittest`, no packages. A test helper's language is the team's choice
  and does not decide the product's language (that is still open, docket item 2 in `flag.md`).
- **Two speeds.** Offline tests (parsers, guards, pass/fail logic on stored samples) run on every save and cost
  nothing. Live tests start real CLIs, cost tokens, and run on demand.

## The tests

| | Does | Facts, each from its own source |
|---|---|---|
| **T0** sandbox proof | a plain shell in the sandbox, blank home; then teardown | the real home is invisible · `TMUX` unset · no socket or process left. No tokens. **Nothing else runs until T0 passes.** |
| **T1** wake and read | a throwaway Codex gets a pointer through `codex queue` | *accepted* — the carrier's answer · *arrived* — the pointer as an input in that session's own record · *read* — a tool call on the file, and a secret word that exists only in the file coming back |
| **T2** a decision is outstanding | a throwaway Codex is brought to its approval menu; a second pointer is sent; killed unanswered | three observations kept apart, they may disagree: the record holds a request with no result · a status code in the raw terminal stream (predicted, never measured here) · the menu on the screen |
| **T2b** (K3a) | the approval menu is answered on purpose, in Claude and in Codex | how each reacts, from its record and its screen |

Then, in this order: T3 — T2 under Codex's automatic reviewer · T4 — what a routine exchange costs in tokens ·
T5 — a Claude recipient · T6 (K3c) — the one question kept for the unopened pty chapter: bracketed and unbracketed
paste × Enter after 0, 500 ms and 2 s, plus one closed-loop row (Enter once the pointer shows on screen, confirmed
in the session's record, Enter repeated at most once); versions recorded; the finding goes to the relay ledger ·
last and low (K3b) — read hcom's source for ideas worth taking, its approval handling first. Nothing of hcom is
installed or run; running its test needs Majkee's word again.

**Reading a result.** *Fail:* the sandbox leaked, a wrong secret word, a menu answered by anything in T2.
*Unknown:* a delivery or a state not seen by the deadline — it stays in the table and is never repeated blindly.
Each independent trial gets a fresh recipient; never reuse a session after a menu or an aborted turn. One row per
live run in `runs.md`: run id, tool commit, CLI versions, result per fact, durations, tokens.

## prompt-0 — head

```text
You are the head and status_owner of /home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/.
Read RUNBOOK.md and STATUS.md there, then raw/check.relay-tests.md in ../architecture-X2-goal-plan/ (the design
this bed starts from — a proposal, where it and the RUNBOOK differ the RUNBOOK wins).
1. Brief the two developers: the worktree rule, T0 first, the offline loop from the first commit.
2. T0: built, run, passed — before anything else is built on it and before the sandbox login is bound.
3. T1, the first one with Majkee watching. Then T2 and T2b.
4. audit2 checks the packet once, blind. Then one ask to Majkee: GO or STOP, in a file he can write into.
You plan and delegate; the developers write the code. STATUS is yours alone. Keep it lean: no bus cycle for what
two coders can settle in the code; a second audit round only for an error of fact; explain every code where you
use it — Majkee reads this in his second language.
```

## Known constraints and holds

- No living CLI is killed, restarted or typed into. No tmux command reaches the default server. Tests touch only
  what their own run created.
- **Reaching a living seat.** Toward a Codex seat: `codex queue` after looking at its pane, by the provisional
  pointer guide (`/home/hruzam/reposoma/raw.guides/bus/res/file-poke.md`). Toward a Claude seat there is no such
  door, and this launcher authorizes none: an agent typing into a living pane is what lock L4 forbids. Majkee
  decides it (the pointer-line draft in `../architecture-X2-goal-plan/raw/draft.flag-lines.nabla.2026-11-28.md`);
  until then his hand carries the line, or the sender uses a subagent of its own instead of the seat.
- Pointers between living seats are logged in `raw/pokes.log.md` with the field "operator had to step in" — the
  count Majkee accepted (three in fifty returns the question to him); its state is in the relay ledger's open list. Test runs are
  planned samples and never enter it.
- `CACHE.<window name>.md` is a seat's own continuity file for a long session; how the team uses them is the head's
  to settle with the roster (Majkee, 2026-11-29). Git does not ignore them here today. `.majkee/` and `.hlm/` are
  never read or listed (lock L22). Nothing private goes into Git.
- Not known yet, to be recorded when first seen: which first-run screens a fresh home shows (Nabla's suggestion:
  answer them in configuration before start, so typing is left for what configuration cannot answer) · whether a
  sandbox session shows up in the living seats' own session lists · where `codex queue` keeps an accepted message.

## What closes the gate

`runs.md` with T0, T1, T2 and T2b, each fact pass, fail or unknown · the offline loop running on save · audit2's
one check · Majkee's GO or STOP in `raw/decision.majkee.*.md`. The later tests do not hold the gate: what is not
done by then goes into the relay ledger's open list.

## References

- The verdict this stands on: `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X2-research/research-verdict.md` (with Erratum 1).
- The line's ledger (what closed, what is open): `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X.ledger.md`.
- The signed plan: `/home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/GOAL.plan.md`, item 1.
- How the sandbox login was made: `…/architecture-X2-goal-plan/raw/sandbox-drafted.2026-11-29.md` (Majkee's, on disk).
- What two relay beds taught about running a session: `/home/hruzam/unikuklatrix/nablarva/.dev/observations/relay-X2-research.flight.2026-11-27.md`.
- Offline fixtures to reuse by reference: `.dev/session/nablarva-02-pipe-qualification/` at commit 91ce741 — that
  folder leaves the repository (key K4); cite the commit, not the path.

## What this session deliberately does not do

It qualifies no carrier and chooses none. It does not open the pty or the tracker chapter (they take the next free
numbers when Majkee opens them). It installs no outside tool. It builds no status display — that belongs to
`session-window-X1-surface`.
