# STATUS: relay-X3-tests

```yaml
updated: 2026-11-30 03:40 UTC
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
- 'POINT 08 done and accepted: relay-tests 3861cf3 (the frozen tree; the head recomputed hash 63305214… on it), core ae084a9. ASK.majkee.md stays untracked.'
- 'Majkee is away for a few hours from about 13:45 UTC (his message); no time limit. ASK.majkee.md item A1 is READY: Majkee starts the first T1 himself (two terminals, read-only attach, Enter within 120 s). The developers stay frozen through the witnessed run (POINT 07 Addendum 12:27 UTC, p18/p19). The head had not said so when the commit landed. A line "p17" that the head never sent then sat unsubmitted in dev-trajectory''s row, and Majkee had to step in: counted yes in raw/pokes.log.md. Its sender is unresolved (a suggestion, or a typed line without Enter); the controller gets one question about it in its next POINT.'
settled_by_head:
- 'Look-first checklist for the team: raw/look-first.checklist.2026-11-29.md, merged from both auditors'' answers (POINT 09) and Majkee''s caret check. Rule zero: read positions (cursor_y, the box''s rules), never patterns anywhere on screen. The head''s own look uses a read-only script that follows it (scratchpad look.sh, to be offered to Majkee''s helper-window work).'
- 'CACHE.head.md exists (the controller''s generator: node /home/hruzam/.local/share/nablarva/continuity/head-cache.js --refresh). The head added a head-owned scars section between markers. The controller is asked, with its next POINT, to keep that section verbatim on refresh (today a refresh replaces the file and keeps only a backup outside Git).'
- 'Model for T1 (amended 2026-11-30, POINT 13: when the catalog has no nano/mini label, the human names an advertised low-effort id with --model): the smallest by explicit nano/mini label, low effort; hidden entries and ties are refused; the exact id goes into the row and is printed before the first model turn. If it cannot read the file, the next trial changes only the model, one tier up.'
- 'The sandbox login''s leftovers (work/<run id>/, Codex records): keep everything and delete nothing in Majkee''s sandbox-home; a cleanup rule is proposed to him at the gate.'
- 'Witness rule (POINT 06): one watched T1 opens unattended T1/T2 runs only if it ended with no fact fail and no error. This is stricter than the RUNBOOK''s wording, never looser, and Majkee may relax it.'
- 'CACHE files (a seat''s own continuity file, roster line 53): they live in this bed as CACHE.<window name>.md and are never committed. The repository .gitignore gains the line CACHE.*.md on core. The three old CACHE files in relay-X1-probes stay tracked; the rule does not untrack them.'
routes (Majkee, raw/decision.majkee.routes.2026-11-29.md; the last block is from 13:05 UTC and widens the earlier ones):
- 'The head leads the whole team (roster). It may type a one-line pointer into any team pane after looking first; the controller may carry the same.'
- 'Majkee promises: no team window is killed and no agent changed without consulting first. So the roster''s window name + pane id confirm a seat; the full session id in the footer is no longer required.'
- 'Look-first, for every sender: an empty row (no typed text; for a Claude pane the caret at the input start, cursor_x 2, so dim text there is only a suggestion), not working, no dialog, not in copy mode (pane_in_mode 0); one plain-ASCII line naming a file; paste, a 1 s read-back, one Enter, a look afterwards. Sources: Majkee''s caret check, raw/ask-yourself.auditor.2026-11-29.md, and the controller''s rules.'
- 'The one unusual direct channel: dev-cartan <-> dev-trajectory reach each other directly. They are told in the brief after T1.'
- 'head -> Majkee: ASK.majkee.md (newest on top, never committed, shows in git status). The lead''s pane (%70) was cleared by Majkee (his note reached the head before 13:45 UTC); it is outside this team now (a new agent there may get a separate task). Do not disturb.'
- 'Majkee builds a helper window that shows the values a sender needs (the controller may not see every detail).'
open_for_T1:
- 'Look-first at Claude panes now includes the caret (tmux cursor_x/cursor_y). If the caret is after the text, the row is not empty and nothing is sent (Majkee''s check, 2026-11-29).'
- 'Abstract sockets: closed by Landlock scoping since T0 run 3. The host canary is unreachable (EPERM) though still listed. The host network itself stays shared, which the CLIs need for their API.'
- 'Not yet observed, T1 shows them: first-run screens; whether Codex''s own sandbox works inside bubblewrap; where codex queue keeps an accepted message; the record''s event and token shapes; whether a sandbox session appears in the living seats'' lists.'
recovery_probe: >
  git -C /home/hruzam/unikuklatrix/nablarva.wt/relay-tests log --oneline core..relay-tests -- toolbox/relaytest — no
  line means no code yet: read _bus/ for the developers' RETURNs. Lines mean work exists: read runs.md in this bed
  before building anything on it.
- 'Majkee back 2026-11-30 about 00:20 UTC. ASK.majkee.md A3: his T1 steps for his journal, text only; the head did not open reposoma/.majkee/ (L22 seal). A1 got step 0: sbx codex login status (head checked read-only 00:25 UTC: Logged in using ChatGPT).'
- 'T1 run 1 (witnessed by Majkee, 2026-11-30T01:47:58Z, 20261130T014758Z-b4f4266e): error before the witness prompt, no model turn: the chooser needs a nano/mini label and this account''s catalog has none (sol/astra/terra/luna). POINT 13 to dev-cartan (p25, 01:49:44Z): explicit --model when no label exists. Next T1 again witnessed (it ended with an error). Proposed model: gpt-6-luna, Majkee names it.'
- 'POINT 14 done (RETURN 14, 02:03 UTC): relay-tests d661303 (the POINT 13 fix; head checked: refs pushed, tree clean, 230 OK, src f86f105416b3…), core 08b4d39 (bed). A1 READY again: the same command plus --model gpt-6-luna, witnessed by Majkee. dev-cartan and dev-trajectory frozen.'
- 'T1 run 2 (witnessed, 02:06:01Z, 20261130T020601Z-6376d498, d661303, gpt-6-luna): row accepted pass, arrived unknown, read unknown, no error, 71477 tokens. In the record: the pointer arrived; both exec calls failed to spawn /home/hruzam/relaytest-bin/codex-code-mode-host (the sandbox binds only bin/codex). HEAD HOLD: run 2 does not open the witness gate, although by the old rule (no fail, no error) it would: its read failed in fact. POINT 15 (dev-cartan, p27 02:12:12Z): whole vendor folder, offline proof. POINT 16 (dev-trajectory, p28 02:12:19Z): pin T1_EVENTS from the record, read/arrived fail when observably failed, gate needs all three pass, scrubbed fixture. Next T1 witnessed again, same model.'
- 'Majkee naps until about 04:30 UTC (05:30 Prague); his words in raw/decision.majkee.routes.2026-11-29.md block 4. Until then: POINT 15/16, commit, head check, one unattended T0 on the new sandbox, A1 READY. No live T1/T2 without him (the witness stamp cannot be true while he sleeps).'
- 'Majkee 02:20 UTC (block 5): blessing to prepare anything; for a decision while he sleeps the head may ask decisionRag (pane %105, window id @103). Its answer is advice, not his gavel: canon and gate questions still go to ASK.majkee.md.'
- 'POINT 15+16+18 committed: relay-tests dcda9b1 (pushed; head checked: tree clean, 273 OK, src 1c47e0342d30… = T0 stamp). @Assay PASS (3 minors, fixed in POINT 18). Unattended T0 on dcda9b1 (20261130T023809Z-a5126616): all pass, 0 tokens. Today 3 of 20 runs. A1 READY for T1 run 3 (witnessed, gpt-6-luna). Both developers frozen; dev-cartan Context 21% left.'
- 'Open, minor, later (dev-cartan''s file): t1.require_t0 parses the facts cell with dict(), so a hand-edited T0 row with a repeated fact could satisfy the T0 precondition (dev-trajectory, POINT 18 section 4). Only a hand edit reaches it.'
- 'T2 live side not built (run.py --live T2 has no module). POINT 19 to dev-trajectory (p32, 02:41:48Z): plan file only, then stop; head reviews, then POINT 20 for the build. No live run. T2 is Codex only; Claude enters at T2b.'
- 'Before T2b (Claude seat): the sandbox sets CLAUDE_CONFIG_DIR=$HOME/.claude, so Claude reads $HOME/.claude/.claude.json (docs, high confidence: code.claude.com/docs/en/claude-directory). The sandbox login has .claude.json at the top of its home and none in .claude/. Fix later in sandbox.py (stop setting CLAUDE_CONFIG_DIR, matching how Majkee logged in); never move his files.'
- 'T2 plan accepted (raw/plan.t2.dev-trajectory.2026-11-30.md). Head settled its 7 questions in _bus/20.head.point.md: first T2 witnessed; only after a witnessed all-pass T1; outside-write target = run evidence folder; read-only after-kill diagnostic copy; pipe-pane -O with guards; hold 90 s; A1–A5 (tmux.py, live.py, run.py, README T2) moved to dev-trajectory for T2 only, A6 skipped. POINT 20 build, offline (p33, 02:48:38Z). @Assay before any commit. dev-cartan frozen; to be told by file.'
- 'Run checkout: /home/hruzam/unikuklatrix/nablarva.wt/relay-run, a detached git worktree at dcda9b1 (made by the head 2026-11-30 about 02:48 UTC, read from the clock afterwards; disk src 1c47e034… = T0 stamp; 273 OK). Witnessed runs start there, so dev work in relay-tests never reaches a live run. It moves to a new commit only by the head, after the commit check.'
- 'T2 live side built offline (POINT 20) and fixed (POINT 21) by dev-trajectory: 311 OK (head ran it). @Assay PASS on POINT 20 (3 minors -> POINT 21) and PASS on POINT 21 (1 minor: an unfrozen run with an answered result reads unanswered unknown, not fail; conservative, blocks the gate). POINT 22 to the controller: commit the 11 T2 paths, one unattended T0, the bed commit. Then the head moves relay-run to the new commit after its check. T2 stays unrun until a witnessed T1 with all three pass, and its first run is witnessed.'
- 'POINT 22 done (RETURN 22): relay-tests 6803b91 (T2 live side; head checked: refs pushed, tree clean, src 4bf2c903… = T0 stamp), unattended T0 20261130T030904Z-5954f3ab all pass 0 tokens, core 4a16035 (bed, 19 paths, no excluded file). relay-run moved to 6803b91 by the head (disk src 4bf2c903…, 311 OK). Today 4 of 20 runs. A1 READY (T1 run 3); A4 T2 WAIT for A1.'
- 'T2b plan accepted (raw/plan.t2b.dev-trajectory.2026-11-30.md); head answers in _bus/24.head.point.md: two runs (--half codex|claude); answers "Yes, just this once" / "Yes"; B1–B5 moved to dev-trajectory for T2b (B1 drops CLAUDE_CONFIG_DIR: T0 again after the commit); key only after two equal reads 1 s apart; T2b only after a clean witnessed T2; Claude model named by Majkee. POINT 24 build offline (p37, 03:17:47Z). Majkee''s questions in ASK A5: folder trust (his sitting or his edit) and the Claude model.'
- 'T2b built offline (POINT 24, 338 OK). @Assay FAIL: one liveness blocker that fails safe (the menu window counted from the padded 50-row pane bottom, so a menu near the top of a fresh pane would be refused and the witnessed run spent); 4 minors (ASCII digit, per-half allowlist, keyword-only typing, module-level typing word). POINT 25 fix to dev-trajectory (p38, 03:31:32Z). The typing guard is otherwise judged tight.'
- 'POINT 26 done (RETURN 26): relay-tests b7a1b64 (T2b; head checked: pushed, clean, src f515bc3d… = T0 stamp); T0 20261130T033837Z-6d5d913e all pass after CLAUDE_CONFIG_DIR dropped. @Assay PASS on POINT 25 (leftover: t2b.py:9 docstring says answer_menu(label), for later). relay-run moved to b7a1b64 (345 OK). Today 5 of 20 runs. ASK: A0 start-here, A1 READY, A4 T2 WAIT, A5 T2b questions.'
holds:
- No living CLI is killed, restarted or typed into; tests touch only what their own run created.
- T0 passed (run 2). The sandbox login is bound only on the hardened sandbox, after T0 run 3, for T1.
- At most 20 live runs a day (T0 included). With nobody present - T0 yes; T1 and T2 only after one T1 that Majkee watched.
- Toward a living Claude seat only the routes above; no other seat types into a Claude pane.
- The worktree's copy of .dev/ is never edited; the bed lives in the main checkout.
next: >
  Both developers frozen; the commit; then ASK.majkee.md item A1 turns READY with the exact command. Majkee starts the first
  T1 himself in his own shell and watches it read-only (about 30–60 thousand input tokens, mostly cached, on his sandbox login; corrected from "a few thousand" at 12:19 UTC).
owed_at_closure:
- 'CACHE.head.md (the head''s continuity file, made by the controller from the head''s transcript; POINT 11) holds this bed''s events and scars for inheritance. The closure record draws on it.'
- 'The observations record of this bed gets a chapter on team design: how a Claude head with Codex controller and coder seats worked, what helped, and what got in the way (Majkee''s request in decision.majkee.controller-carries, point 1).'
expected: T1 built and offline-green; the first T1 run with Majkee watching.
```
