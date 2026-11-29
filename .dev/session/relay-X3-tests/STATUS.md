# STATUS: relay-X3-tests

```yaml
updated: 2026-11-29 12:16 UTC
writer: head (flight · claude 4983b4d5 · window head, pane %78) — took this file over at entry, 2026-11-29
host: home · hruzam
worktree: 'bed: /home/hruzam/unikuklatrix/nablarva · core at 7077a7e (pushed). Code: /home/hruzam/unikuklatrix/nablarva.wt/relay-tests · branch relay-tests at 7f09734 (pushed; the tree T0 run 2 passed on, source hash 65c825b6… checked by the head).'
gate: >
  Majkee records GO or STOP on a witnessed packet of sandbox tests T0 to T2 — each fact reported as pass, fail or
  unknown — with the offline loop running; the tests describe, they qualify no carrier.
checkpoint: >
  prompt-0 step 3 is prepared, not run. T0 passed three times: run 2 on the first sandbox, and run 3 on the sandbox
  scoped by Landlock (a kernel feature, ABI 7 here). In run 3 the host's abstract sockets are still listed inside,
  but a connection to them is refused (EPERM, a canary checked by the head). T1 is built and offline-green (209
  checked by the head at 11:56Z; 211 per dev-trajectory at 12:02Z), but not run, and the sandbox login has not yet
  been bound into any run. 3 of 20 live runs used today, all T0.
in_flight:
- 'Both developers frozen (12:15 UTC). The head checked: 224 OK none skipped, full-tree hash 63305214…, and B''s pin 7f354b0a…. POINT 08 to the controller: commit A (code, with a hash check) and commit B (bed). ASK.majkee.md is never staged.'
- 'After the commit: ASK.majkee.md item A1 turns READY with the exact command, and Majkee starts the first T1.'
settled_by_head:
- 'Model for T1: the smallest by explicit nano/mini label, low effort; hidden entries and ties are refused; the exact id goes into the row and is printed before the first model turn. If it cannot read the file, the next trial changes only the model, one tier up.'
- 'The sandbox login''s leftovers (work/<run id>/, Codex records): keep everything and delete nothing in Majkee''s sandbox-home; a cleanup rule is proposed to him at the gate.'
- 'Witness rule (POINT 06): one watched T1 opens unattended T1/T2 runs only if it ended with no fact fail and no error. This is stricter than the RUNBOOK''s wording, never looser, and Majkee may relax it.'
- 'CACHE files (a seat''s own continuity file, roster line 53): they live in this bed as CACHE.<window name>.md and are never committed. The repository .gitignore gains the line CACHE.*.md on core. The three old CACHE files in relay-X1-probes stay tracked; the rule does not untrack them.'
routes (Majkee, raw/decision.majkee.routes.2026-11-29.md):
- 'head -> Majkee: everything the head needs from him goes into ASK.majkee.md in this bed (newest on top, never committed, so it shows in git status).'
- 'The lead (window lead, pane %70) can be asked for experience from the earlier beds.'
- 'Also Majkee''s word in the lead''s pane, ../architecture-X2-goal-plan/raw/decision.majkee.controller-carries.2026-11-29.md: the controller carries heads'' pointer lines to Claude seats, for now and not forever. It belongs to roster or session design. The head read it at 12:17 UTC, as the lead''s handoff h02 that the controller rightly did not type (the head''s input row showed a dim suggestion, and the footer hid the session id). Nothing needs resending.'
- 'head -> dev-trajectory (pane %107): the head types one line after looking first.'
- 'head -> dev-cartan and the controller: codex queue after looking first.'
- 'the controller (supervisor-relay, %59) is this team''s supervisor and may carry the head''s lines to the Claude seats dev-trajectory and audit2.'
open_for_T1:
- 'Abstract sockets: closed by Landlock scoping since T0 run 3. The host canary is unreachable (EPERM) though still listed. The host network itself stays shared, which the CLIs need for their API.'
- 'Not yet observed, T1 shows them: first-run screens; whether Codex''s own sandbox works inside bubblewrap; where codex queue keeps an accepted message; the record''s event and token shapes; whether a sandbox session appears in the living seats'' lists.'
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
  Both developers frozen; the commit; then ASK.majkee.md item A1 turns READY with the exact command. Majkee starts the first
  T1 himself in his own shell and watches it read-only (a few thousand tokens on his sandbox login).
owed_at_closure:
- 'The observations record of this bed gets a chapter on team design: how a Claude head with Codex controller and coder seats worked, what helped, and what got in the way (Majkee''s request in decision.majkee.controller-carries, point 1).'
expected: T1 built and offline-green; the first T1 run with Majkee watching.
```
