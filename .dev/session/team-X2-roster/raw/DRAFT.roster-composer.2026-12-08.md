---
kind: draft
status: DRAFT — idea preserved; no implementation release
written: '2026-12-08T01:12:39Z'
author: hemisphere
scope: CLI-first task-to-team composition experiment
---

# Roster composer — draft idea

Saved at Majkee’s request from the current discussion. The manual roster procedure is complete; this is a possible separate experiment, not an extension of the released implementation scope.

## Purpose

Help prepare a team for a concrete task: choose suitable existing seats or profiles, explain the choice, expose missing ownership/interfaces, and produce an ordinary editable roster. Keep the mechanism optional and proportional to the work.

## Proposed flow

```text
task + constraints ─┐
                   ├─ composer → reviewable team proposal → Markdown roster / helper view
candidate catalogue┘                                  └─ optional launcher later
```

## Responsibilities

- **Catalogue reader:** gather declared profiles, specializations, main/child routes and source pointers from portable definitions in `~/ia-sync/`, deployed germline and the applicable project layer. Preserve provenance and unknowns. Declared capabilities are not proof of actual tools, permission, availability or demonstrated operation. Any catalogue is derived and regenerable, not another hand-maintained authority.
- **Composer:** use judgment to propose a task-shaped team—people or profiles, models/tools, ownership, buddies, acceptance responsibilities and delegation limits—with reasons and alternatives. It can reuse a suitable already-running seat rather than suggest another launch. Assignments remain within existing authority.
- **Renderer:** print the reviewed plan as a usable Markdown roster and, where useful, a helper view. Avoid independently maintained copies of the same plan.
- **Optional launcher, later:** consume the same reviewed plan through existing session/window/pane creation mechanisms. Reuse the other streams’ mechanisms; verify actual incarnation bindings and permitted carriers. A plan or launch receipt alone does not establish readiness or accepted work.

Exact schema, catalogue coverage, source resolution and implementation home are not selected here. The existing seat-record contract and shared work owners must be respected. STATUS retains the session’s doing-state; neither the catalogue nor the proposed plan replaces it.

## Small first experiment

Use the upcoming window/terminal challenge and Majkee’s resource constraints. Ask for two plausible compositions and one editable roster draft. Compare with preparing the roster manually:

- Does it save meaningful preparation?
- Does it expose missing ownership or interfaces?
- Does the coordination cost outweigh the saved work?

Measure the actual preparation effort and corrections rather than assuming token savings. Start with a bounded source set on one host. Defer automatic tmux creation until drafting demonstrates useful value.

## Avoiding a ceremonial cage

Every task need not use the composer. It must remain easy to edit or reject its proposed team, proceed by hand and leave facts unknown. Do not require exhaustive capability registration, a rigid class taxonomy or a launcher before the first useful draft.

## Possible follow-on mission

A bounded composition prototype would be a concrete reason to continue or reopen the roster line as a third working group. The manual-method mission remains complete. This draft appoints no group, starts no runtime and commissions no cross-line implementation. Any shared mechanism is coordinated through the orchestrator and its actual owners.

## Related work

- Published manual method: `/home/hruzam/reposoma/raw.guides/runbook/res/roster.md`.
- Fresh-team working brief: `TEAM.fresh-start.2026-12-07.md` in this raw folder.
- Competence-caption proposal: `PROPOSAL.competence-captions.2026-12-08.md` in this raw folder; caption agreement is recorded in this bed’s cycle23.
- Window/roster interface: `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/seam.window-roster.2026-12-07.md`.

This file is a local, uncommitted draft. No code, publication, deployment or new architecture lock follows from saving it.
