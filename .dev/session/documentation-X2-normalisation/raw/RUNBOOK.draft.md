# RUNBOOK: documentation-X2-normalisation

`DRAFT · author: claude-seniorDev (assigned by Majkee to do the runbook; held as draft until he says it is final) ·
Cartan's five in-place notes merged 2026-12-10 · adopt as /home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X2-normalisation/RUNBOOK.md`

```yaml
goal: >-
  Nablarva's entry routes and documentation pointers reach owner, evidence and first safe action with less reading,
  and every verified in-scope finding has a disposition.
gate: >-
  Majkee records GO or STOP on the independently reviewed X2 packet. GO requires: both named routes reach the
  correct owner, evidence and first safe action; fewer measured project bytes across both routes in each tested
  runtime; a recorded disposition for each verified in-scope finding; and a reviewable disposition for K6.
participant_1: [flight, {brand: claude, model: fable, effort: high}, host: home, role: head and STATUS owner; orchestrates its subagents]
participant_2: [codex-flight, {brand: codex, model: sol, effort: high}, host: home, role: buddy; executes assigned cycles, takes the pen only on explicit handover or a recorded succession condition]
status_owner: flight
```

## Why this session exists

Team-X4 showed that a passage locator plus a narrow read lets both runtimes reach the right row, and that Nablarva's
front-door files still carry stale or uncheckable pointers. X1's discovery (GO 2026-12-10) left two items: the
navigation owner and the smallest organ-entry prototype. This session normalises the routes and pointers once, with
measured evidence, instead of growing more reading.

## Fixed facts

- Release: `raw/decision.majkee.md` · decisions 01 (roster) and 02 (GO X1, routes, gate, release).
- Named routes (frozen): (1) `AGENTS.md` → `.dev/session/pulse.md` → `.dev/session/architecture-X2-goal-plan/STATUS.md` → owner,
  evidence, first safe action; (2) `AGENTS.md` → `docs/team-kit.md` · `## Ledgers` → `.dev/session/documentation-X.ledger.md` → X2 row.
- Draft provenance: written against `74e6209` (core); the checkout already reported `d9ab2ba`. **The head records the actual
  replay baseline and its relevant dirty inputs at wake**, in the evidence receipt.
- Tool: doc-locate candidate `/home/hruzam/unikuklatrix/nablarva/.dev/session/team-X4-geo-docs/raw/doc-locate/scripts/locate.sh`
  (10 tests) until germline-lead lands it as `~/.germline/programs/doc-locate/`. Use the reviewed candidate revision.
- Static roster: `/home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X2-normalisation/raw/ROSTER.proposal.claude-seniorDev.md` —
  task roles the head maps to subagents before routing.

## prompt-0 — flight (head)

```text
You are Flight, head of documentation-X2-normalisation (Claude, model fable). Host: home. Root: /home/hruzam/unikuklatrix/nablarva.
Read once, fully: this RUNBOOK; /home/hruzam/reposoma/_cold-start/card/CS.docs-x2-normalisation-seniordev.2026-12-10.md (first-read
list); /home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X2-normalisation/raw/WORKFLOW.md;
/home/hruzam/unikuklatrix/nablarva/.dev/session/team-X4-geo-docs/MATRIX.today.md (context sources: products, locators, usage). Then work by locator only.
First action: record hostname, `git rev-parse HEAD` and the dirty inputs of AGENTS.md, flag.md, pulse.md and the X2 bed, and write them
to raw/evidence.baseline.md. Then write /home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X2-normalisation/STATUS.md
(writer: flight), and add one pulse line with slug, the verbatim gate and the STATUS path. You hold the STATUS pen.
Phase 2 is yours to orchestrate: the route replays and the checkout baseline. The buddy maps guide-owned vs project-owned changes.
Gates: AGENTS.md and flag.md are drafts only (K6, Majkee). Git goes through supervisor-nabl / supervisor-sync. Done when the gate holds.
Return: STATUS plus the frozen evidence receipts in raw/.
```

## prompt-1 — codex-flight (buddy)

```text
You are Codex Flight, buddy in documentation-X2-normalisation. Start: codex -C /home/hruzam/unikuklatrix/nablarva.
Read once: this RUNBOOK; /home/hruzam/reposoma/_cold-start/card/CS.docs-x2-normalisation-cartan.2026-12-10.md; WORKFLOW.md (same raw/).
First action: the ownership map, guide-owned (raw.guides, germline) vs project-owned (nablarva docs), draft vs landed,
to raw/map.ownership.md. Then run the cycles the head assigns: one checkable outcome each, an independent check, `locate.sh --check`
and `--pointers` on changed files, git through the repo supervisor. Do not edit STATUS. Take the pen only on an
explicit handover from flight, or if flight has stopped and Majkee records the succession in raw/decision.majkee.md.
Keep the matched candidate evidence and the live evidence separate, especially if Majkee holds K6.
```

## Known constraints + destructive holds

- AGENTS.md and flag.md: draft diffs only, kept in `raw/` for Majkee (K6). The signed K6 patch is provenance; `git apply --check`
  fails today, so reconcile each hunk.
- L9′: STATUS is the sole doing-state; pulse carries three router fields; the cache is optional orientation.
- Preserve Majkee's working notes in AGENTS.md, the signed GOAL (`architecture-X2-goal-plan` @320165a), scoped instruction files,
  guide manifests and organ homes. Owners outside the bed land their own files.
- **Pointer rule (passage locators):** write each as one backticked span, `` `<path> · ## <H2> · row "<label>"` ``. After writing,
  run `--pointers <file>` and **check that the checked count is the number you intended**, since zero checked also passes. Cite table
  rows, prose and other targets the checker cannot cover by their nearest heading.

## Acceptance evidence

- Matched before/after route replays per runtime (fixed prompts, host, runtime, byte method), with reads to the first safe action
  and unmeasured parts disclosed.
- Each replay receipt also saves: route prompt, checkout, runtime/model, measurement boundary, project bytes, correctness;
  startup bytes where observable; tokens, cost and wall time kept separately when available. This makes the receipts reusable by
  the Freehand brief's experiment (§4) without widening X2's gate (`raw/OPINION.cartan.freehand.md`).
- The ranked finding receipt in `raw/` with a disposition per verified finding; the Q1 assay table; the K6 reconciliation.
- Independent verification of each landed outcome; Houston consult only where a lock or authority boundary is touched.

## Example scripts (illustrative, not fixed procedure)

- **Consultation → Codex:** the head writes `_bus/NN.flight.point.md` ("consult: <question>, sources by locator").
  Codex Flight runs its Codex Houston (consult card, nablarva CWD) and freezes `_bus/NN.codex-flight.return.md`. The head
  arms its watch on that path **before** queueing the line (`codex queue --thread <buddy>`).
- **Head subagents that buffer:** each subagent gets one bounded task and writes its result as `raw/BUFFER.<role>.md`
  (findings, evidence pointers, open questions). It returns no chat summary. The head merges the buffers into the ranked
  finding receipt and records one release POINT for the cycles. Native subagents use their own return channel; the buffer
  file is what outlives a compaction.
- **Locator read:** `locate.sh '<path> · ## <H2> · row "<label>"'` prints one row; `--check` lints anchors; `--pointers` proves the written ones.

## Only when independently running seats exchange files (not solo, not native subagents)

| Need | Kit row | One-line use |
|---|---|---|
| look at a pane before typing | `docs/team-kit.md · ## Germline programs · row "pane-look"` | `look.sh %N`, then the checklist |
| send / queue | `docs/team-kit.md · ## How seats talk, and poke logs · row "carriers"` | Claude: paste, exact read-back, one Enter · Codex: `codex queue --thread <name>` |
| report back when a file arrives | `docs/team-kit.md · ## Scripts and tools · row "doorbell"` | the receiver watches for the POINT, the sender for its RETURN; only an expected file, only a real wait |
| own-pane reminder | `docs/team-kit.md · ## Scripts and tools · row "panewake"` | once at a deadline while an expected result is unresolved; own pane only |
| watch another host's pane | `docs/team-kit.md · ## Scripts and tools · row "pane-view"` | read only |

One send per POINT; typed sends are logged in `raw/pokes.log.md`.

## Carried from the team-X4 conversation (lessons)

- Arm the watch before sending the request; delivery has stages (prepared → sent → frozen RETURN → verified). Never re-send on doubt.
- Each seat keeps a seat file for compaction (live obligations, routing, scars) and reads it first after a compaction.
  Examples: `team-X4-geo-docs/SEAT.claude-seniorDev.md`, `team-X4-geo-docs/raw/AUTOCOMPACT.cartan.md`.
- Decide and do inside your scope; route questions and per-file pokes cost the most time.

## References

- `/home/hruzam/unikuklatrix/nablarva/.dev/session/team-X4-geo-docs/MATRIX.today.md` — context sources: what Team-X built, where each product is indexed, and each tool in use along the loop.
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X2-normalisation/raw/WORKFLOW.md` — merged flow (Cartan + seniorDev).
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X2-normalisation/raw/SUBSTRATE.normalisation.md` — inputs and candidate work.
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X2-normalisation/raw/ALIGN.houston-codex.md` — constraints (stretches).
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/architecture-X2-goal-plan/raw/walk.fresh-reader.md` — staleness catches (Q1).
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X1-organ-discovery/discovery.md` — the X1 carried items.

## What this session deliberately does not do

- Apply the Freehand brief's D1 (bend-card strata) or D2 (meter): a separate, later bend review. X2 only lists the A5 bend-card
  method audit as a future finding (`raw/brief.freehand-harness-thinning.2026-12-10.md`, `raw/OPINION.cartan.freehand.md`).
- Apply or commit AGENTS.md / flag.md changes (Majkee); open recurring automation or a lint cadence (L16.7); build new seats or tools
  beyond the doc-locate landing that germline-lead owns; edit other beds' live STATUS.

## At closure

- The last phase: `/home/hruzam/reposoma/raw.guides/runbook/GUIDE.md`, §On gate closure — six steps, in order. Remove only X2's pulse
  line; give the supervisor exact paths and that one pulse hunk.

## Provisional coordination carry-forward

- Shared coordination and retirement obligation: `/home/hruzam/reposoma/raw.guides/bus/res/file-poke.md`, §Carry-forward and retirement.
- Owning development line: `/home/hruzam/unikuklatrix/nablarva/.dev/session/documentation-X.ledger.md`; the shared bridge is tracked at `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X.ledger.md`.
- At closure, account for the provisional dependency in the ledger and the successor's references until its recorded replacement disposition.
