# Nablarva original intent

Operator input for the relay and terminal observation work. This is a planning handoff from exec to the relay lead. The live position of each existing session is in its STATUS.

## What Majkee wants to preserve

Keep Claude and Codex passing work in their existing sessions. The work lives in Markdown; a short pointer brings it to the recipient. Pokes and queue are useful now. Keep a manual fallback for definite delivery failures and carry forward the rule against retrying an uncertain submission. The longer-term direction is a common mailbox with an addressed header and receipts in files, plus a separate adapter per vendor. Both vendor features and hard-coded terminal behavior can change. The programmatic contract should outlast those changes.

Delivery, observation, and the phone view can advance separately. During a Laravel deployment, for example, Codex may need approval while a new task arrives. A queue acceptance, a real request for human action, and the recipient reading the task are three different facts. Use that example to plan repeatable checks across the approval modes that matter. Keep the routine intervention count separate from deliberately induced tests.

## Lead's planning assignment

Use the [roster](../../session/relay-X2-research/roster.md) to distribute the planning checks. Give the team one GOAL plan with a readable checklist, order and reasoning, responsible seats, worktree and file ownership, dependencies, evidence of completion, and the few countersignatures actually needed. Keep the live position in the owning STATUS. Resolve organization and sequencing within the team. Use a short review loop where a finding changes the plan, then carry out the approved plan under the applicable session and release gates.

1. **Record contradictions.** State what each source, sample or line of reasoning says and under which conditions. Keep the conflicting evidence visible until the team can explain the difference.
2. **Check another case when it can settle the difference.** Pick the smallest check that can tell the explanations apart. Read another source or existing sample, reason through a concrete case, or run an additional sample within the authorized test scope. Record the outcome and what remains unresolved.

- **Relay tests.** Decide whether these are tasks in an eligible existing session, a later chapter with its own outcome, or a separate line. Define the test role and its worktree boundary. Start with Claude and Codex in their existing session modes. Cover safe wake and receipt, manual approval and automatic review, the poke fallback, and the context cost of routine coordination. Decide how the intervention count and its rule reach the next owner.
- **Observation and consumers.** Decide where the floor work and follow-on consumer work belong. Check [termpanum's current STATUS](../../session/termpanum-X1-source-qualification/STATUS.md) first. It records partial synthetic source testing and an unresolved cleanup item. Majkee's point is that there is no usable UI, stream or maintenance surface for a consumer today. Design the smallest consumer and record interface that the research supports, including what comes from a terminal or vendor signal and what stays unknown. Keep the existing isolated source qualification within its own scope. Show how each test, measurement and report leads to the next one, with a path a fresh executor can follow.
- **hcom.** Give it a bounded review with an owner. Establish license and reuse terms before proposing adoption. Compare relevant pieces or tests against the working two-vendor baseline. Recommend where it belongs and whether it can run independently of the relay and observation scopes.
- **Continuity and production lines.** Map ownership and dependencies for each proposed line, including the boundary between testing and delivery. Ask a fresh reader to start at the intended project or line entry point and find the active owner, research, evidence, and first safe action. Capture broken routes and orphan risks. Consider a small local AGENTS.md routing change if the check finds an actual gap. For a seat low on context, propose a short support memory keyed to its tmux window, or ask the supervisor-relay seat for help after verifying the live roster. Use the authorized continuity surface.

The [Runbook Guide's one-gate rule](/home/hruzam/reposoma/raw.guides/runbook/GUIDE.md#the-rule-that-delimits-a-session) is the test for a new chapter. Its [closure clause](/home/hruzam/reposoma/raw.guides/runbook/GUIDE.md#on-gate-closure) and the [Bus file-poke carry-forward clause](/home/hruzam/reposoma/raw.guides/bus/res/file-poke.md#carry-forward-and-retirement) govern how the next executor finds surviving work. The [Bus cycle-economy clause](/home/hruzam/reposoma/raw.guides/bus/GUIDE.md#file-ownership-and-cycle-economy) supports one bounded exchange for a unit of work.

The [relay GO/STOP file](../../session/relay-X2-research/raw/decision.majkee.gate.2026-11-27.md) still holds the operator's gate word. Planning this follow-on does not write that word, open a chapter, or release tests or builds.

## Research in reading order

1. Relay. [Symmetry's brief](../first-blind-triangulation-relay/brief.symmetry.blind.relay-research.send-copy.2026-11-26.md), then [Asymmetry's blind review](../first-blind-triangulation-relay/blind-relay-triangulation-asymmetry-2026-11-26.md).
2. Observation. [Blind brief](brief.blind.session-telemetry-floor.2026-11-26.md), [blind review](asymmetry.session-telemetry-floor.blind-review.md), [open brief](brief.open.session-telemetry-floor.round-2.2026-11-26.md), then [round-two response and test proposals](asymmetry.session-telemetry-floor.round-2.md).
3. [Symmetry's master brief](../../session/relay-X2-research/raw/master.symmetry.relay-and-floor.collision.2026-11-26.md), which puts the relay and observation answers side by side. [Majkee's source pin](../../session/relay-X2-research/raw/decision.majkee.brief-and-check.2026-11-26.md#blind-triangulations-and-independent-researches).

## Majkee's instructions in his words

```text
0. please read first prompt, than source file(s), than act (important text for you is at the end).
1. we need test line or next chapter? I am not deciding, team must concider order, logic in line, new line, test role within worktree, write to documentation --> `$guide {runbook,bus}` or provide continuity.
2. same I prosing for `floor-line`, think where belongs, how you would as next executor want to find it adn if you will find it, test continuity and if not other work can be lost|orphaned,...even reconsider local `AGENTS.md`
3. I will not do any decission, because is not strategical part, not about prgraming, testing itself. This team is capable enoug, to provide all.
4. laboratory if you mean `termpanum` has no UI, no stram, no maintenance, is only on paper. I do not understand why consumer of content: somebody who use all these data can't have it when exactly knows from researches, what should track and how work with that records. That just should track what we +/- can expect from researches, and than in steps and reports, i should only know what is continuity between laboratory tests, measurements.
5.  If would poke as fall back + queue as one alternative -> need learn sessions, how do they work on with and not kill much context, again, team is big enough to take it in whole scope. all have subagent who can crawl, tema can make sequentional plan and run.
___

How team can work -> plan, sequences, distributing work
GOAL, one plan file with checklist and reasoning understable - like ours rules, what team would do, why and contrasignature keys for me. After checks - or if necessary questions small lops, like second buffer phase -smooth.
than provide acording final plan. Part of it is production lines design.

--- 
advices: Ask yourself as consument. When ctx going low: drop for sure small `CAHE<*(tmux)*#{window_name}>.md` (support memmory) or ask `$36 | 1 supervisor-relay @57 | %59`. 

---

> To `exec`: saying to you, because maybe you know me now best now: `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X2-research/roster.md` , roster can help with who will what. So please for passing mine prose on team via lead and provide. Thx.
```
