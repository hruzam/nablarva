# Workflow · documentation-X2 normalisation (merged)

`claude-seniorDev + Cartan · 2026-12-10 · all of Cartan's in-place challenges accepted · provenance: raw/WORKFLOW.proposal.md`
`roster: raw/ROSTER.proposal.claude-seniorDev.md · cards: ~/reposoma/_cold-start/card/CS.docs-x2-normalisation-*.md · grants nothing until release`

## 0 · Release (Majkee, once)

**Head decided:** Claude Flight on Fable, with Codex Flight as buddy (executes, can carry the head's work) (`raw/decision.majkee.md` · `## 01`). Still to name: the **two named routes** (one live-bed route, one ledger route) and record the gate:

> Majkee records GO or STOP on the independently reviewed X2 packet. GO requires: both named routes reach the correct
> owner, evidence and first safe action; fewer measured project bytes across both routes in each tested runtime; a recorded
> disposition for each verified in-scope finding; and a reviewable disposition for K6.

A candidate that includes Majkee's drafts is scored separately from the live checkout. An open finding needs a named holder and an evidence pointer.

## 1 · Wake (~20 min)

- The head sets up RUNBOOK + STATUS from the two cards and publishes the bed's slug, the verbatim gate and the exact STATUS path in pulse
  (three router fields only, L9′).
- Both seats wake from those files and drain their own card after successful re-entry.
- Watches are receiver-owned, armed only for a real wait, on the expected file, with the original deadline.

### Bus tools (read these kit rows at wake; each is one locator, one call)

| Need | Kit row (read with `locate.sh '<locator>'` or `grep -n -F`) | One-line use |
|---|---|---|
| look at a pane before typing (scan) | `docs/team-kit.md · ## Germline programs · row "pane-look"` | `bash ~/.germline/programs/pane-look/scripts/look.sh %N` → then the checklist |
| send a line / queue to Codex | `docs/team-kit.md · ## How seats talk, and poke logs · row "carriers"` | Claude: one paste, exact read-back, one Enter · Codex: `codex queue --thread <name>` |
| report back when a file arrives | `docs/team-kit.md · ## Scripts and tools · row "doorbell"` | `bash toolbox/doorbell/doorbell.sh --bed <bed> --watch _bus --action stdout` (or `panewake` on **own** pane) |
| timer / reminder on own pane | `docs/team-kit.md · ## Scripts and tools · row "panewake"` | `python3 toolbox/panewake/panewake.py arm --pane %<own> --at HH:MM --line "[reminder] … <path>"` |
| watch another host's pane | `docs/team-kit.md · ## Scripts and tools · row "pane-view"` | `bash toolbox/pane-view/pane-view.sh --host office %N` (read only) |

Rules: wake only your **own** pane; arm a watch **before** you send the request; one send only; log typed sends in
`raw/pokes.log.md`. Worked examples: `team-X4-geo-docs/raw/pokes.log.md`, `team-X4-geo-docs/raw/SPEC.reminder.md`.

## 2 · Preflight A (~45 min)

- Fixed per before/after pair: prompts, host, runtime, fresh-seat conditions, byte-count method.
- Both routes are replayed per runtime. Record the project reads needed for the first safe action, including startup-loaded text where it can
  be observed, and disclose what is unmeasured.
- Buddy's receipt 1: a map of guide-owned vs project-owned changes, draft vs landed. Head: a recorded checkout baseline.

## 3 · Strategic check (~45 min, parallel)

- Q1: fresh `assay`, blind routes first, then each staleness catch → still true, fixed, superseded or unverified.
- K6: the signed patch stays as provenance (`git apply --check` fails at AGENTS.md today). Reconcile each hunk with current
  text and Majkee's notes → the smallest refreshed patch or an evidence-backed disposition, kept in `raw/` for Majkee.
- The ranked findings are frozen as an evidence receipt in `raw/`. STATUS points to it and holds checkpoint, in-flight work, holds and one
  next action. Ledger rows carry the surviving obligations.

## 4 · Cycles (~20–30 min each)

- **One bounded, independently checkable outcome per cycle.** Bundle coupled pointer and target edits; split independent owners.
  An evidence-only or already-fixed finding closes on its receipt.
- Edit (`delta` or the seat) → independent check (never the author; the same checker may take consecutive small changes; fresh
  eyes for contested or consequential results) → `locate.sh --check` on changed files (pinned candidate until installed), plus touched
  locators and table/prose references checked separately → git through the repo's supervisor → STATUS updated by the head.
- AGENTS.md and flag.md: draft only. Majkee applies and commits K6.
- Outside owners (guides keeper, germline-lead, bed heads) get a POINT; the owner watches for the POINT and X2 watches for the RETURN.
  A dependency on another owner is recorded as an explicit hold. Stuck: buffer → release within the existing grant.

## 5 · Gate (~30 min)

Matched replays and independent verification **first**, then Houston where the final diff touches a lock or authority boundary,
then Majkee's GO/STOP on the packet and his explicit apply-or-hold on K6. If K6 is held, it is carried with Majkee as holder, and the measured
result counts as candidate evidence.

## 6 · Close (runbook GUIDE · `## On gate closure`)

After the recorded decision:
- the actual outcome goes in the ledger, with a named holder per surviving duty;
- observations → `.dev/observations/`;
- one Carry line;
- STATUS closing snapshot;
- remove only X2's pulse row; the supervisor gets the exact paths plus that one pulse hunk;
- verify the closing commit receipt;
- one line to eSharp.

## Rhythm

About one working day, as a planning bound. A reminder only for an unresolved wait with an expected result. Messages to Majkee at 0, 5 and close, ≤ 15 lines.
