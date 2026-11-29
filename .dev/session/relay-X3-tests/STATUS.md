# STATUS: relay-X3-tests

```yaml
updated: 2026-11-29 11:31 UTC
writer: head (flight · claude 4983b4d5 · window head, pane %78) — took this file over at entry, 2026-11-29
host: home · hruzam
worktree: 'bed: /home/hruzam/unikuklatrix/nablarva · core at 562ae7f (pushed). Code: /home/hruzam/unikuklatrix/nablarva.wt/relay-tests · branch relay-tests at 3defbf5 (pushed): skeleton, sandbox, T0 runner, offline loop, 70 tests.'
gate: >
  Majkee records GO or STOP on a witnessed packet of sandbox tests T0 to T2 — each fact reported as pass, fail or
  unknown — with the offline loop running; the tests describe, they qualify no carrier.
checkpoint: >
  prompt-0 step 2 is done: **T0 passed** on run 2 (20261129T112741Z-ae0975ca): real home invisible, TMUX unset and
  cleanup all pass, 0 tokens. Run 1 failed on cleanup; that teardown bug is fixed and run 1's row stays as evidence.
  The head checked it himself: suite 126 OK, the working-tree source hash equals the run's (65c825b6…), and run 2's
  teardown file shows the server exited, the socket refused a connection, and the owned socket was removed. 2 of 20
  live runs used today. The sandbox login is not bound yet.
in_flight:
- 'POINT 04, controller: commit the tree that passed (hash checked on the commit), then the bed.'
- 'POINT 05 (sent after the commit lands). dev-cartan: Landlock scoping against host abstract sockets if the kernel ABI is 6 or higher (verified from kernel docs), then T0 run 3; then build T1 without running it. dev-trajectory: the witness gate (T1/T2 refuse to start without Majkee as witness), the T1 contract test, and T2 verdict logic offline.'
settled_by_head:
- 'CACHE files (a seat''s own continuity file, roster line 53): they live in this bed as CACHE.<window name>.md and are never committed. The repository .gitignore gains the line CACHE.*.md on core. The three old CACHE files in relay-X1-probes stay tracked; the rule does not untrack them.'
routes (Majkee, raw/decision.majkee.routes.2026-11-29.md):
- 'head -> dev-trajectory (pane %107): the head types one line after looking first.'
- 'head -> dev-cartan and the controller: codex queue after looking first.'
- 'the controller (supervisor-relay, %59) is this team''s supervisor and may carry the head''s lines to the Claude seats dev-trajectory and audit2.'
open_for_T1:
- 'Abstract sockets: the sandbox shares the host network, so host abstract sockets are reachable. Owners seen include the X11 server (Xwayland), the KDE session manager, Sublime Text and the user D-Bus broker. pasta and slirp4netns are absent. The planned fix is Landlock scoping (no install). If the kernel lacks it, this becomes a choice for Majkee.'
- 'T0 does not show that Codex''s own sandbox works inside bubblewrap. T1 will show it.'
recovery_probe: >
  git -C /home/hruzam/unikuklatrix/nablarva.wt/relay-tests log --oneline core..relay-tests -- toolbox/relaytest — no
  line means no code yet: read _bus/ for the developers' RETURNs. Lines mean work exists: read runs.md in this bed
  before building anything on it.
holds:
- No living CLI is killed, restarted or typed into; tests touch only what their own run created.
- T0 passed (run 2). The sandbox login is bound only on the hardened sandbox, after T0 run 3, for T1.
- At most 20 live runs a day (T0 included). With nobody present - T0 yes; T1 and T2 only after one T1 that Majkee watched.
- Toward a living Claude seat only the routes above; no other seat types into a Claude pane.
- The worktree's copy of .dev/ is never edited; the bed lives in the main checkout.
next: >
  T0 run 3 on the hardened sandbox and T1 built; then the head asks Majkee for a time to watch the first T1 (a real
  Codex session on his sandbox login, a few thousand tokens).
expected: T1 built and offline-green; the first T1 run with Majkee watching.
```
