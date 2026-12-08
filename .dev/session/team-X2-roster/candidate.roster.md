---
title: Roster — choose and link the seats
scope: team-X2-roster
audience: operator + agent + builder
machine: both
verified: '2026-12-07'
status: CANDIDATE — prepared with Majkee; no guide adoption or execution release
author: hemisphere
written: '2026-12-07T10:26:48Z'
revised: '2026-12-07T10:30:10Z'
---

# Roster — choose and link the seats

Use this when choosing a team, bringing a seat into existing work, or changing who owns or accepts an output. Start from the work and its dependencies. Choose enough help to make progress while protecting the agents carrying navigation and integration.

This is a chapter candidate for discussion. Existing project grants and operation-specific rules continue to govern current work. Promotion into the RUNBOOK guide is a later reviewed change.

## Choose the shape

| Shape | What it provides |
|---|---|
| One agent + its subagents | One main context with bounded delegated work. Ordinary task ownership and result checks apply. |
| Pair: head + buddy | A second brain, honest opposition, execution or verification. Thinking effort and duties may be asymmetric; navigation ownership stays explicit. |
| Head + task groups | Groups work on parts of a shared outcome and conduct their own local loops. The head coordinates dependencies and integrates results. |
| Orchestrated multisession | Constituent sessions own their gates and STATUS files. The orchestrator coordinates interfaces and the combined outcome within its assigned authority. |

These are useful starting shapes, not a hierarchy every task must climb. Distinguish runtime grouping, STATUS ownership, task acceptance and integration acceptance. 

A subgroup lead earns its place through a coherent responsibility and decisions it can resolve locally. Add seats when their contribution is clear; reassess membership when that contribution ends. A shared specialist can remain owned elsewhere and join one bounded task. A consultation does not automatically recruit the colleague into the team.

## Choose whom to ask

- Work directly when the task is small and delegation would require as much explanation as execution.
- Use an existing subagent for a bounded task whose result can be checked from a compact return and evidence. Keep high-volume reading and routine execution out of the navigator's context when that helps.
- Consult a living colleague for another perspective, relevant context already held there, another vendor, or a separately granted responsibility or access route.
- Ask that colleague to supervise a particular child when its specialization or runtime belongs on that side. The colleague owns that child's supervision and returns the agreed result.
- Use a focused brief for a one-off specialization. A new persistent agent definition is a separate proposal after the task class recurs and existing roles plus a brief or skill prove insufficient.

Protecting the head's context and reducing total token use are separate aims. Count startup reading, duplicated investigation, coordination, verification and rework. Use existing evidence to choose model and effort; no universal token saving, team size or context-percentage threshold is assumed here.

## Declare the relationships

For each living member, make these answers reachable without loading the team's history:

| Information | What it establishes |
|---|---|
| Seat and runtime role | Who this incarnation is; vendor and configured instrument by reference where useful. |
| Work ownership and STATUS pen | Artifacts or task owned; the exact bed whose STATUS it may replace, or `none`. A living CLI does not automatically gain another STATUS. |
| Coordination contact | Who coordinates this seat's contribution and resolves dependencies. |
| Acceptance responsibility | Who verifies and accepts this output, and who accepts the combined result. These may differ from the coordinator and STATUS owner. |
| Assignment pointer | The RUNBOOK part, POINT or task card containing its scope, constraints, return destination and limits. |
| Delegation allowance | Whether it may use subagents or recruit living seats, by reference to the actual grant. |
| Current binding | Host, tmux server when applicable, pane, native session/thread and permitted carrier; include when and how checked. |
| Availability and reach | Separate dated checks for agreed availability and demonstrated delivery. |

These are information requirements, not a fixed table schema. Keep the roster short by pointing to assignments rather than copying them. `returns where` must resolve to the actual task's destination. An address or profile name alone grants no authority.

Preserve checkboxes with explicit meanings. An unchecked item means unconfirmed, not unavailable. A binding check establishes identity; a delivery check establishes that route at that time. Neither proves permission, current readiness, consumption or accepted work.

Temporary children stay under their parent in the task record and native runtime. Their output and verification remain traceable there; they need no living-seat directory row. When a child becomes an independently addressed continuing participant, record that changed relationship explicitly.

Assign one roster maintainer for the session; it need not be the navigator. Recruiters record bindings and assignment pointers in their existing task records; the maintainer reconciles those sources without a relay through the head. Seats report binding, availability and membership changes through the same arrangement. Shared or cross-session contacts should point to their owner's record where one exists. A global live directory and its owner remain undecided.

## Let bounded groups work

A task assignment names the executor, independent reviewer where required, write/effect scope, relevant interfaces, result destination and loop limit. It also names who checks the result against the grant. Use the existing POINT/card for this; no extra approval form is required.

The executor and reviewer exchange findings directly inside that grant. Related groups can resolve an agreed interface directly when their current rules permit it. Their existing specific routing restrictions still apply. New work, priorities or authority for another group require its responsible owner's authorization.

Involve the head when scope, authority, ownership, interface or acceptance criteria must change; when dependencies or priorities conflict; or when the pair cannot resolve a disagreement or reaches its limit. A stale fact that a fresh read safely resolves can be corrected within the existing grant and reported with the result.

The reviewer compares the grant with actual artifacts and effects. A committer's named-path check is an additional check for committed work; uncommitted and non-Git effects still need appropriate evidence. Written limits and retrospective review are not mechanical containment.

The group returns a compact result when complete or blocked: outcome, verified evidence, decision needed and remaining uncertainty. Significant findings live in files. The head integrates outcomes and arranges the checks required by its gate. Where independent acceptance is required, name who checks the navigator's own integration and gate claims; the buddy may do so when independent of that work. Acceptance stays with the declared owner. STATUS remains that gate's sole doing-state; the roster carries membership, responsibilities and routes.

## Recruit within an allowance

Agree recruitment authority once where suitable: who may recruit, allowed task/roles, hosts and carriers, awake-seat or other practical resource limit, further-delegation allowance, and when the grant ends. Choose limits that matter to the task. State whether a cap covers the whole group and its descendants so repeated delegation cannot silently multiply it.

Within that allowance, recruit and update membership without another per-seat confirmation round. A new member's binding and assignment must be identifiable before substantive work. Recruitment cannot mint authority; a specialist's separate grant remains its own. Exceeding the allowance or using another owner's resources returns to the responsible decision-maker.

When a contribution ends, record release from this assignment and resolve outstanding obligations. Stopping a CLI or shared seat requires the applicable lifecycle authority; removal from one roster does not terminate someone else's work. When a coordinator, acceptor or maintainer changes, name the successor, transfer open obligations and refresh affected live relationships and binding checks before the next dependent assignment. Historical BUS files retain their original writers and content.

## Give each seat enough context

Everyone needs the goal, applicable constraints, its own assignment and contact/escalation route. The head needs the full responsibility and dependency map. A subgroup lead needs its group and neighboring interfaces. An executor needs its assignment and collaborators. A committer needs the authorized request, exact paths, owners and holds.

Keep the wider map discoverable. Read other parts when an operation needs them. Preserve independent review by supplying the task and evidence without unnecessarily supplying the author's preferred conclusion.

## Machinery and later work

Candidate direction: enumerate declared agent definitions deterministically on demand; use the resulting view to help select a team. Keep declared specialization, effective runtime capabilities, task authority and demonstrated operations distinct. Any cache must be regenerable and carry provenance. No additional hand-maintained capability registry is selected.

A possible CLI-first composition flow is: discover candidates → propose team → create/start through authorized mechanisms → observe actual bindings → render roster. A UI could use the same plan. A tmux session per active team is a useful organizational candidate; grouped views of that session, agent context, filesystem authority and separate tmux servers are distinct concerns.

The session-window team's active status-surface work is a potential reuse seam for seat/state facts. Recheck its current accepted artifacts before choosing integration fields. This candidate assigns no mechanism to that team or the unestablished second group, and starts no launcher build.

Before guide promotion, reconcile this task-shaped account with carriers §7's four-role group wording, the ungaveled token-economy draft and cSharp's historical manual-relay advice. Preserve the cSharp posture's meaning; terminology changes belong to that later reviewed work.

Future exploration: swarm methods · composite agents (multiple CLIs/agents presenting one entity with unified output) · long agent chains (including linear swarm-like chains).

## Sources and proof limit

Prepared from Majkee's discussion in this sitting and the checked consultations [01](./_bus/01.hemisphere.verdict.md), [02](./_bus/02.hemisphere.verdict.md) and [03](./_bus/03.hemisphere.verdict.md).

- Historical examples: [eSharp proposal](../eSharp/roster-proposal.eSharp.md) and [relay roster](../relay-X3-tests/handoff/01.roster.md).
- Operator interview: [parts 1–3 and destination table](../../observations/relay-x-continuity.flight.2026-12-02.md).
- Existing contracts: [RUNBOOK](/home/hruzam/reposoma/raw.guides/runbook/GUIDE.md), [BUS](/home/hruzam/reposoma/raw.guides/bus/GUIDE.md), [carriers](/home/hruzam/reposoma/raw.guides/bus/res/carriers.md), [cSharp posture](/home/hruzam/reposoma/raw.guides/runbook/res/csharp-head-protocol.md).

Source review establishes the existing contracts and historical problems. The proposed minimum roster and recruitment procedure still need a small operational trial; this draft claims no live qualification or guide adoption.
