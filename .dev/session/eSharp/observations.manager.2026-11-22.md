---
kind: observations of the eSharp manager — noncanonical; what hurt and what helped, with a pointer each. No verdicts.
by: the engineer session d1ca16e9 as eSharp manager · started 2026-11-22
why: Majkee — "we can still collect the data … how it is working, where are the biggest pains or scars"
---

# What the shape showed so far

- **A push ships everyone's commits.** One checkout, several heads: when I wanted my two files pushed, five commits of the relay
  lead were waiting in the same branch. I did not push. → one push seat (sheet 1, E3).
- **One desk means a queue.** My sheet was ready while the desk was inside the relay lead's walkthrough (S1–S7 open). The board
  row said so and I did not poke. Nothing was lost; the wait is the price of one desk.
- **A second channel appeared at once.** Within an hour the same eight questions had two routes — the desk, and a markdown file
  he answers himself. I put the desk request on hold so that one answer cannot contradict another.
- **Readers made the study possible, and one of them blurred a point.** Two reader agents read 47 files for about 160k of their
  own tokens; I read two briefs and one card. One brief stated a lock sentence the lock does not contain, and one merged two
  different uses of send-keys into one. Both were caught only because I read the card and the lock lines myself.
- **A file written by another seat lands while you commit.** It happened twice in one day (the desk's page; a reader's brief). A
  path-scoped commit still sweeps an unread file if the path is a folder. Read before staging, or stage by file name.
- **A voice note is a decision with noise in it.** Organ names came through as other words. I recorded it as delivered and asked
  back the two points that carry weight.
- **Seats cost context even when idle-looking.** The controller went from 56% to 40% in one night mostly on small jobs; the
  opposer lost 6–17% per read. A group of three is three budgets to watch.

# 2026-11-25 — the day the manager kept forgetting

- **One wrong number in one setting stopped the manager.** The auto-compact window stood at 100,000 instead of 900,000: three
  compactions in an hour, each a summary of the one before. What survived was what was in files. His voice answers to sheet 2
  existed only in the session, so they were copied by script from the transcript into the record before anything else.
  → `../eSharp.decisions.majkee.2026-11-22.md`, sections 8 and 9.
- **The repair came by two routes, and they did not collide.** The controller changed the value on a POINT within four minutes;
  Majkee ran the native command at the computer eighteen minutes later. The POINT said "if the value is not 100000, change
  nothing" — a check-before line is cheap insurance when the human may act as well. → `_bus/01.manager.point.md`.
- **A wrong assumption failed safely.** The controller first looked for the key at the top level, stopped without writing, and
  corrected its check. → `_bus/01.controller.return.md`.
- **A voice answer answers what was heard.** Sheet 2 asked a yes or no on the sandbox release; the answer was a question back.
  The release stands as "proposed, not given" in the RUNBOOK instead of being read into his words.
- **Times written before the clock was read ran a quarter of an hour ahead.** Found at the validation step and corrected.

# 2026-11-26 — the first day with partners

- **The partner of the other brand changed a recommendation before it left.** I leaned to a test session on the usual tmux
  server; `seniorDev` opposed, and I withdrew. One POINT, one RETURN, three minutes. → `_bus/03.seniorDev.return.md`.
- **The lead found in its first read what two reads before it had missed.** A status row is an option of the tmux session, so
  one sandbox session for two groups cannot hold. Neither I nor the opposing read saw it. → `_bus/07.lead.seswin.return.md`.
- **A sheet that forbids "anything on any tmux server" forbids the reads its own STATUS asks for.** The lead ran two read-only
  queries and reported its own breach unasked. The fault was my wording: say what is allowed, not only what is forbidden.
- **I rewrote STATUS a minute after the pointer line went out,** so the seat read the old one. STATUS first, then the poke.
- **The whisper.** A Claude pane can show a suggested next prompt in its input row. It reads like a draft. The cursor tells
  them apart: at the start of the row for a suggestion, behind the text for typed words. What a bare Enter does there is not
  documented — so: look after the paste, Enter only when the pasted line is in the row.
- **A shared seat's input row can be in use for hours.** myShell's row held Majkee's own draft when I came to ask her; the
  request waited. A poke is not the only door — a request file that he passes on is as good.

## Data for an orchestrator definition — first entries, 2026-12-08 09:13 UTC

Majkee asked (2026-12-08): should there be an eSharp-based agent — an orchestrator bound to its tmux window name, able to
brief itself — or is it too early? The manager's answer was: too early for a definition, not too early for a brief. This
list is what a definition would be written from. One line per event; add, never rewrite.

**Out of role — the seat built or operated instead of delegating**
- 2026-12-01/02: wrote `docs/test-places.md` itself (a convention that `seniorDev`'s child had drafted).
- 2026-12-02: pushed `4c32979` itself. 2026-12-07: merged and pushed `dbf2fa0`, and fast-forwarded the shared checkout.
- 2026-12-07: wrote `raw/ff-shared-checkout.sh`; its first automatic fallback was unsound and was replaced after a test.
- Cause, as far as I can tell: the seat runs on an implementer's definition (`trajectory`: "I write code"); every
  orchestrating rule came later, from Majkee, one correction at a time.

**Majkee's corrections that a definition would carry from the start**
- 2026-12-07: no confirmation for a small inner loop (§19) · a Claude seat does not push; risky shell work goes to a
  supervisor (§21) · each head holds its own pen; the manager holds only its orchestrating (§19) · a bed is not pruned (§20).
- 2026-12-08: a last state per working group, his decisions at its top (§24).

**The picture went stale**
- 2026-12-08: three seats the board named were gone within a day (`supervisorCli`, `seniorDev`, `germline-lead`); one
  commit had been queued to a thread with no pane and never ran. Found only by a live look made for another reason.
- A window kept its pane and changed its role (`%60`: `seniorDev` → `supervisor-sync`; `%59`: `supervisor-relay` →
  `supervisor-nabl`). So a window name is a role label of the moment, not an identity.

**The bus under load**
- 2026-12-08, one morning: twelve inbound pointers from five seats; four carried a deadline of ten to fifteen minutes.
- Two number collisions in `_bus/` (38: Cartan took the next number; 40: the guides seat and the manager, minutes apart).
- Three times the seat stamped a file a few minutes ahead of the clock; fixed by reading `date` before writing a time.
- Two files waited unread in `_bus/` (a RETURN and a POINT with a deadline) because their pointer line could not be
  typed while Majkee's own message was in the input row.

**What re-entry took**
- 2026-11-26: one cold-start card (58 lines) and its four pointers were enough to resume; the card was stale in one
  debt line within the hour.
- 2026-12-08: the manager wrote "no poke" into a POINT of its own (e40) and then could not see the RETURN: it sat 56
  minutes until Majkee asked. A seat that cannot watch a file must ask for one pointer line on return.
- 2026-12-08: the manager's reading of §21 ("agol fails every time it is called") was stronger than Majkee's sentence
  ("has some issue, every time"); two October harvests had completed. The guides seat caught it from the record.
- 2026-12-08: a head that watches a file starts on the file, not on the pointer. lead.seswin had a watcher on its own
  RETURN path; my return landed, its turn began, and the pointer line I had typed a moment before was left unsent in the
  input row of a busy pane. I removed my own text with Ctrl-U — one press clears one visual row, so four presses for a
  four-row line, checked after each — instead of submitting a duplicate. For a head known to watch the path, write the
  file and send no line.
- 2026-12-08: the manager told Majkee twice, and one head once, that its November cold-start card in reposoma was
  uncommitted. It had been committed the same day by another seat. The claim rested on "it was untracked when I moved
  it" and was never looked at again, because the manager ran no Git in reposoma. A `delta` sent to commit it found the
  truth in its first command. A fact about a repository is checked in the repository, or stated as "not checked".
