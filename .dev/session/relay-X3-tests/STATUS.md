# STATUS: relay-X3-tests

```yaml
updated: 2026-11-29 11:10 UTC
writer: head (flight · claude 4983b4d5 · window head, pane %78) — took this file over at entry, 2026-11-29
host: home · hruzam
worktree: 'bed: /home/hruzam/unikuklatrix/nablarva · core. Code: /home/hruzam/unikuklatrix/nablarva.wt/relay-tests · branch relay-tests, made by Majkee at c09bc38, nothing committed on it yet.'
gate: >
  Majkee records GO or STOP on a witnessed packet of sandbox tests T0 to T2 — each fact reported as pass, fail or
  unknown — with the offline loop running; the tests describe, they qualify no carrier.
checkpoint: >
  prompt-0 step 1 is done: both developers are briefed (_bus/01.head.point.md). dev-cartan's part A (tmux
  wrapper, sandbox, T0 runner) is written and passes its own ad-hoc offline checks, and it waits for part B.
  dev-trajectory's part B (offline loop, guard test, daily cap, T0 verdict logic) is started. No unittest is
  green yet, no live run has happened, nothing is committed, and the sandbox login is not bound.
in_flight:
- 'dev-trajectory: part B, against dev-cartan''s README. RETURN _bus/01.dev-trajectory.return.md.'
- 'dev-cartan: waits for part B; then milestone 1 (green offline loop), then T0. RETURN _bus/01.dev-cartan.return.md.'
settled_by_head:
- 'CACHE files (a seat''s own continuity file, roster line 53): they live in this bed as CACHE.<window name>.md and are never committed. The repository .gitignore gains the line CACHE.*.md on core. The three old CACHE files in relay-X1-probes stay tracked; the rule does not untrack them.'
routes (Majkee, raw/decision.majkee.routes.2026-11-29.md):
- 'head -> dev-trajectory (pane %107): the head types one line after looking first.'
- 'head -> dev-cartan and the controller: codex queue after looking first.'
- 'the controller (supervisor-relay, %59) is this team''s supervisor and may carry the head''s lines to the Claude seats dev-trajectory and audit2.'
open_for_T1 (dev-cartan's critique, 11:09 UTC):
- 'The sandbox keeps the host network, so abstract unix sockets stay reachable. T0 passing does not show that a sandboxed CLI stays out of the living seats'' session lists; T0 records a canary for it, and the question stays open.'
- 'T0 does not show that Codex''s own sandbox works inside bubblewrap.'
recovery_probe: >
  git -C /home/hruzam/unikuklatrix/nablarva.wt/relay-tests log --oneline core..relay-tests -- toolbox/relaytest — no
  line means no code yet: read _bus/ for the developers' RETURNs. Lines mean work exists: read runs.md in this bed
  before building anything on it.
holds:
- No living CLI is killed, restarted or typed into; tests touch only what their own run created.
- Nothing runs before T0 passes; the sandbox login is bound only after that.
- At most 20 live runs a day (T0 included). With nobody present - T0 yes; T1 and T2 only after one T1 that Majkee watched.
- Toward a living Claude seat only the routes above; no other seat types into a Claude pane.
- The worktree's copy of .dev/ is never edited; the bed lives in the main checkout.
next: >
  The developers' RETURNs in _bus/: milestone 1 is the skeleton plus a green offline loop, which then gets the first
  commit through the controller; milestone 2 is T0 run, with its row in runs.md.
expected: a first commit under toolbox/relaytest/ on the branch relay-tests; then T0 passed and recorded.
```
