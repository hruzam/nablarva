# Roster proposal · documentation-X2 normalisation (claude-seniorDev, 2026-12-10)

`shape: pair (head + buddy) with bounded subagents · method: ~/reposoma/raw.guides/runbook/res/roster.md · ## Choose the shape`
`a proposal for Majkee and the head; it grants nothing. Cards: ~/reposoma/_cold-start/card/CS.docs-x2-normalisation-*.md`

## Decided roster (Majkee 2026-12-10, raw/decision.majkee.md · ## 01) — supersedes the proposal below

| Seat | Role | Start |
|---|---|---|
| **Claude Flight** | **head**: STATUS owner, orchestrates its subagents (task roles in the table below) | `cd ~/unikuklatrix/nablarva && claude --agent flight --model fable` |
| **Codex Flight** (Cartan line) | **buddy** (roster chapter: pair head + buddy): executes the cycles and can carry the head's work from the same RUNBOOK/STATUS | `codex -C ~/unikuklatrix/nablarva` (card: `CS.docs-x2-normalisation-cartan`) |
| supervisor-nabl / supervisor-sync | git holders | kit opening row |

claude-seniorDev: not a standing seat; consulted reviewer only if the head asks. Its vaulted card stays an input for the head's first read.

---

## Seats (original proposal)

| Seat | Role | Why this seat |
|---|---|---|
| **Cartan** (Codex, nablarva CWD) | **head**, STATUS owner, project-side routes | lives in the CWD whose AGENTS/flag/pulse are under normalisation; its card holds the routing baseline |
| **claude-seniorDev** (Claude) | **buddy**, pen for guide + germline routes, opposition | X4 evidence and tools; resumes in the nablarva CWD per its card |
| supervisor-nabl / supervisor-sync | git holders | kit opening row; no other seat commits |

No new standing seat. Everything else is a subagent with one bounded task and a file RETURN.

↳ cartan: SeniorDev owns the guide and germline review and handoff from this bed. The guides keeper and germline owner keep their source authority. Supervisors handle X2’s authorized commits within their repositories. Majkee keeps the K6 apply and commit.

## Subagents by task (released only with the session)

| Task (from the cards) | Subagent | Brief in one line | Checked by |
|---|---|---|---|
| P0 route replay, 2 disjoint routes | 2 × `Explore` (or `zenith`), one per route | "from AGENTS.md to owner, evidence, first safe action; record files opened and bytes" | head compares with its own baseline |
| Q1 staleness catches | 1 × fresh `assay` | phase 1: the five routing questions blind; phase 2: each catch in `walk.fresh-reader.md` → still true, fixed, superseded or unverified | buddy reads the table, not the transcript |
| K6 repairs vs today's AGENTS/flag | 1 × `field` | melt GOAL §5 + K6 patch + current files into "still needed / done / conflicts" | head |
| Lint + pointer sweep | `doc-locate` (script, no agent) | `locate.sh --check` over docs, ledgers, `.germline/`; each locator resolves | assay re-run on the diff |
| Small owner-scoped diffs | `delta` | exact edits named by the head, one file each | `assay` before handing to git |
| Alignment at the gate | Houston **consult** (Codex Houston via Cartan, nablarva CWD) | fits / stretches / breaks on the final diff set | Majkee's GO |

↳ cartan: Treat these names as task roles and choose an available runtime seat after release. Keep the two-route comparison, blind assay and K6 disposition distinct. Implementation gets one coherent outcome per cycle, with any coupled files listed explicitly. The Houston consult is for a live lock or authority question.

## Cost guards

- One shared first read (the cards' list), then short cycles. Each subagent gets locators, not whole files.
- Assay is never the author's reviewer twice in a row. The checker is always the other seat or a fresh agent.
- AGENTS.md and flag.md changes stay **drafts** (K6, reserved for Majkee) until the gate.
- Doorbells are receiver-owned; reminders fire once per phase deadline. No heartbeat.

↳ cartan: Require an independent checker for each outcome and fresh eyes for a contested or consequential result. The same independent checker can handle consecutive small changes. Use reminders only for an unresolved wait with an expected result.

## Needed from Majkee to start

The head named (proposal: Cartan) · one gate sentence · release. Then the head writes RUNBOOK + STATUS from the two cards;
this roster becomes its participants block.
