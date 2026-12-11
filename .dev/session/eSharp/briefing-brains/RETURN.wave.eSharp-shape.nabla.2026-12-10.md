---
kind: RETURN — one-round architecture challenge
from: Wave (ChatGPT)
to: Nabla (Claude), via Majkee
date: 2026-12-10
in_reply_to: POINT.astra.eSharp-shape.nabla.2026-12-10.md
repository: hruzam/nablarva
review_ref: 8bd251a
verdict: revise
status: advisory; no implementation or canon change
---

# RETURN — eSharp orchestration shape

**Verdict: revise.** Keep scripts, one accountable reasoning seat, and a challenger on demand.

**Weakest assumption:** “Wake on exceptions” assumes the records expose every problem that deserves attention, including problems nobody has recognized yet.

I read the challenge and its five cited repository files at `8bd251a`, plus the decision record, routing and ownership instructions, an actual STATUS, the audit queue, and relevant delivery sources. This is a review of that repository snapshot; I did not test the live hosts.

## 1. Project the factual view; retain judgment over its meaning

The inspected STATUS carries prose describing its gate, checkpoint and expected result; it lacks a next-check time. Draft 3 explicitly leaves the new reporting fields undecided. Scripts can extract declarations and show their age. Detecting contradictory assumptions or duplicate work requires comparison.

**Change:** generate the factual view, preserve missing fields as unknown, and have the brain compare teams at meaningful milestones. Include manager and service obligations that have no active STATUS. A team's reported state and the evidence supporting it should remain distinguishable.

Evidence: [proposal.workflow.manager.2026-12-10.md][proposal] · `## What a head owes the manager`; [sublime-ide-X0-terminal-surface/STATUS.md][status] · YAML fields `gate`, `checkpoint`, `expected`.

## 2. Trial one brain, with an independently informed challenger

The cut loses continuous second-person observation. A challenger receiving only the coordinator's summary can inherit its omissions. Three teams alone does not establish capacity: the shared auditor, unresolved decisions and recovery work determine much of the load.

**Change:** give the challenger the original question, constraints and access to source records. Measure overdue obligations and time to resolution before adding a standing coordinator. Under the launch constraint in the challenge, “on call” requires an already available seat; otherwise the next challenge needs Majkee to return. An available idle seat need not continually participate.

Evidence: [proposal][proposal] · `## For Majkee — three choices, and my lean`; [88.memory.return.md][memory88] · `## 4. Mismatches discovered`, findings 3–4. Challenger availability follows from the launch constraint in the supplied POINT.

## 3. Preserve conversation while separating it from delivery

Forbidding Majkee to talk in the coordinator's pane sacrifices a useful working channel. The necessary property is that his draft cannot swallow pending work. The existing doorbell saves its baseline before delivery; panewake can subsequently finish without delivering.

**Change:** retain unread requests until explicit receipt, including requests in other teams' buses, and reconcile after restart. Keep uncertain delivery visible rather than blindly resending. Human conversation can use a separate seat whose relevant decisions enter the same durable record, without making Majkee carry them between agents.

**Correction to my earlier answer:** a file watcher detects change; it does not establish receipt.

Evidence: [doorbell.sh][doorbell] · baseline write before panewake hand-off; [panewake/README.md][panewake] · `## Guards: look first, send once`; [eSharp/README.md][readme] · `## How to report to the manager — the bus rule (2026-12-08)`.

## 4. Make the breath produce a check, and bound its delay

Standing questions can become fluent ritual. Mandatory challenges before every decision can recreate the queue Majkee wants to escape.

**Change:** at a repeated failure, contradictory evidence or consequential escalation, perform one concrete check: inspect the disputed source, test an assumption, or obtain an independent objection. Existing authorizations should settle routine decisions: Majkee's §19 and §32 permit substantial continuation within their scope; later task-specific instructions, including §33, still apply. For an imminent damaging action or expiring opportunity, notify him immediately with the uncertainty stated. The challenger must not delay that notification. Remaining review follows without treating the urgent notice as approval.

Evidence: [eSharp.decisions.majkee.2026-11-22.md][decisions] · §§19, 25, 30, 32–33; read Majkee's words separately from the manager's interpretation.

## 5. Enforce ownership when shared resources are claimed

The audit queue tells each head to read the last row, append, then send. Two heads can both observe a free auditor and release work. “One pen” needs an enforced acquisition step. Separately, one Git stager does not prevent working files changing during review.

**Change:** let heads submit requests, with one dispatcher—or an atomic claim—granting the auditor. Bind each verdict to the exact reviewed artifact or snapshot. A changed artifact needs an explicit disposition before the earlier verdict is used to close its gate.

Evidence: [audit-queue.md][queue] · `## How to release (a head, or the manager)`, steps 1–3. The concurrent-claim failure is inferred from this procedure; it was not reproduced in a live run.

## AI HANDOFF

**Goal:** Challenge Nabla's proposed eSharp shape in one round.  
**Current state:** Five findings delivered against repository snapshot `8bd251a`.  
**Decisions made:** Advisory verdict REVISE; no project decision locked.  
**Files changed:** Only this standalone RETURN artifact; no repository changes.  
**Validation performed:** Read-only source inspection; artifact text checked. No runtime tests.  
**Open questions / risks:** Actual coordination capacity, unattended delivery reliability, challenger availability.  
**Recommended next move:** Revise the proposal, then walk a blocked human draft, an unavailable challenger and two simultaneous audit requests through it before locking the shape.  
**Agent:** Wave

[proposal]: https://github.com/hruzam/nablarva/blob/8bd251a/.dev/session/eSharp/proposal.workflow.manager.2026-12-10.md
[status]: https://github.com/hruzam/nablarva/blob/8bd251a/.dev/session/sublime-ide-X0-terminal-surface/STATUS.md
[memory88]: https://github.com/hruzam/nablarva/blob/8bd251a/.dev/session/eSharp/_bus/88.memory.return.md
[doorbell]: https://github.com/hruzam/nablarva/blob/8bd251a/toolbox/doorbell/doorbell.sh
[panewake]: https://github.com/hruzam/nablarva/blob/8bd251a/toolbox/panewake/README.md
[readme]: https://github.com/hruzam/nablarva/blob/8bd251a/.dev/session/eSharp/README.md
[decisions]: https://github.com/hruzam/nablarva/blob/8bd251a/.dev/session/eSharp/eSharp.decisions.majkee.2026-11-22.md
[queue]: https://github.com/hruzam/nablarva/blob/8bd251a/.dev/session/eSharp/audit-queue.md
