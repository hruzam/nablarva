---
kind: the shared auditor's queue — one audit at a time. A tracked file since 2026-12-10 05:01 UTC; before that it lived in the manager's private cache.
rule: Majkee — decisions §25, §27, §29, §30. A team's head or the manager releases. **Whoever releases appends a row here first**, then sends the auditor its POINT. A row marked RUNNING means: wait, or ask the manager.
keeper: eSharp manager (pane %77) — keeps the rows true; does not have to be asked.
---

# Audit queue — the shared global auditor (session helloWorld, window auditor, pane %66)

| # | Asked by | What | Released (UTC) · by · POINT | Returned · outcome | State |
|---|---|---|---|---|---|
| 1 | window helper (lead.seswin) | the seat record's first version | 2026-12-08 · manager · `eSharp/_bus/68.manager.point.md` | 2026-12-08 20:06 · fail, narrow | closed |
| 2 | window helper (lead.seswin) | the fix, second look | 2026-12-08 · manager · `eSharp/_bus/72.manager.point.md` | 2026-12-08 20:23 · pass | closed |
| 3 | germline engineer | the G1 delayed proof (reposoma's cleaned public history) | 2026-12-09 17:53 · manager · `eSharp/_bus/77.manager.point.md` | 2026-12-09 17:58 · pass | closed |
| 4 | germline engineer | the `push-gate` candidate — the one push route | 2026-12-10 04:26 · manager · `eSharp/_bus/82.manager.point.md` | round 1: 2026-12-10 04:33 · revise (`eSharp/_bus/in.germline.2.auditor.return.md`) · round 2: released 2026-12-10 04:54 by the engineer on Majkee's direct word (`eSharp/_bus/in.germline.4.point.md`); in progress at 05:03, expected at `eSharp/_bus/in.germline.4.auditor.return.md` | **RUNNING** — engineer and auditor loop one to one (§29); closes on their line to the manager |

## How to release (a head, or the manager)

1. Read the last row. RUNNING → wait, or ask the manager to fit you between rounds.
2. Append your row (asked by, what, time from `date -u`, your POINT's path).
3. Send the auditor one POINT: what to read, what to check, the limits, where its RETURN goes.
4. When the RETURN is in, fill "Returned · outcome" and set the state to closed.

For a build, a logic rail, or a phase whose checks nobody outside the team has looked at. Not for a loop of a few steps.
