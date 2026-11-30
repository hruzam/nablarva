# STATUS: relay-X3-tests

```yaml
updated: 2026-11-30 01:51 UTC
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
holds:
- No living CLI is killed, restarted or typed into; tests touch only what their own run created.
- T0 passed (run 2). The sandbox login is bound only on the hardened sandbox, after T0 run 3, for T1.
- At most 20 live runs a day (T0 included). With nobody present - T0 yes; T1 and T2 only after one T1 that Majkee watched.
- Toward a living Claude seat only the routes above; no other seat types into a Claude pane.
- The worktree's copy of .dev/ is never edited; the bed lives in the main checkout.
- 'Before T2 (open, unchecked): Majkee''s sbx launcher sets HOME and CODEX_HOME but not CLAUDE_CONFIG_DIR, while the run sets CLAUDE_CONFIG_DIR=$HOME/.claude. Credentials sit in the same place either way; Claude''s .claude.json may not (head ~75% sure). Check before the first T2, not needed for T1 (Codex only).'
next: >
  Both developers frozen; the commit; then ASK.majkee.md item A1 turns READY with the exact command. Majkee starts the first
  T1 himself in his own shell and watches it read-only (about 30–60 thousand input tokens, mostly cached, on his sandbox login; corrected from "a few thousand" at 12:19 UTC).
owed_at_closure:
- 'CACHE.head.md (the head''s continuity file, made by the controller from the head''s transcript; POINT 11) holds this bed''s events and scars for inheritance. The closure record draws on it.'
- 'The observations record of this bed gets a chapter on team design: how a Claude head with Codex controller and coder seats worked, what helped, and what got in the way (Majkee''s request in decision.majkee.controller-carries, point 1).'
expected: T1 built and offline-green; the first T1 run with Majkee watching.
```
