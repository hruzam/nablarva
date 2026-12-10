# Decision loops with Majkee — exec's experience

Written 2026-12-02 by exec, Codex thread 01a1fefc-0356-7ea1-860c-783a66a91211, for decisionRag's ask 03.
Scope is my work as Majkee's decision desk in the relay carryover, probes and research sessions.
Evidence labels below distinguish files read today, conversation recollection, and my judgment.
Counts describe recorded prompts or themes. They do not reconstruct an exact total of conversational turns.

## What the sittings were about

We were arranging how Claude and Codex could pass Markdown tasks between sessions already running in tmux.
Majkee needed to decide the permissions for experiments, accept their evidence, preserve useful work, and direct later development.
I explained the lead's questions, asked one at a time, and returned his words with any interpretation he confirmed.
The decisions affected real sessions and private evidence. The larger question was how to automate coordination without making him carry every message.
My older [desk report](../session/relay-X1-probes/raw/runbook-input.decision-desk.exec.2026-11-22.md) records a failure of my own: I bundled two asks, and a push decision needed clarification.

## Five concrete loops

### 1. An approval mode was part of the thing being tested
The packet covered two message-delivery attempts. We asked whether to accept it and finish the observation.
Observed in the [G1–G3 record](../session/relay-X1-probes/raw/decision.majkee.gate-2.2026-11-23.md): “GO, but I prepared two different situation (approval modes), and this test did not count on approval message can happend.”
After a further gate prompt he said “ok, than `GO`”. Asked about stopping the tracker, he requested two more sends with a mode change between them.
Rounds: three recorded prompts, G1–G3, exposed acceptance of the existing evidence and the additional experiment he wanted.
What landed: concrete coverage boundaries and a continuation that tested his actual concern. The [later sender release](../session/relay-X1-probes/raw/decision.majkee.approval-series-go.2026-11-23.md) names the lead as sender.
Shorter route: show the approval-mode coverage and missing cases together before asking for the packet verdict or shutdown.

### 2. Accepting one packet did not finish the testing he wanted
The remaining tests could move to a successor, remain under the current session, or be parked.
Observed in [G9–G10](../session/relay-X1-probes/raw/decision.majkee.gate-2.2026-11-23.md): “B, because that is taking a lot of time, create new new runbooks for small steps, I would be glad if we make more testests inside one roof-umbrella although its little not canonical, but spare time and tokens for bureocracy - this is in fact still pain (record me this time verbatim, pls).”
Rounds: one choice and one closing confirmation in that record. The next packet repeated the lifecycle question.
Observed in [H2 and H5](../session/relay-X1-probes/raw/decision.majkee.gate-3.2026-11-23.md): he chose a further visible-approval test, then answered “of course keep, I suppose we are not done of are we?”
What landed locally: retaining the testing umbrella. The repeated lifecycle ask still imposed effort.
Shorter route: the head establishes which tests remain and proposes their lawful grouping before presenting the choice; carry forward his already stated continuation.

### 3. We asked the operator for a fact another seat could establish
Before the next approval test, I asked whether the old sample and tracker were off and whether the script and log had been preserved.
Observed in [H3](../session/relay-X1-probes/raw/decision.majkee.gate-3.2026-11-23.md): “yes all is switched of (asking myself, why I have to answer if f.e. `auditor` can be asked instead).”
Rounds: an initial shutdown question and a preservation follow-up are recorded. No exact count beyond those two is available.
What landed: the record distinguished his report that they were off from preservation that the auditor could verify.
Shorter route: obtain the auditor's evidence first. Bring Majkee the residual fact or permission that actually requires him.

### 4. Gate labels concealed the practical decision
The research verdict proposed keeping the larger relay/tracker program on hold while continuing the working file-pointer method.
Observed in his [walkthrough request](../session/relay-X2-research/raw/decision.majkee.exec-walk.2026-11-27.md): “for me are `D1`, `Lxyz` to far to chase if not in same document f.e.” and “Examples also invited.”
Conversation recollection: we then walked through GO, STOP and optional points. He asked what the research had bought and how many options he was being asked to choose.
Rounds: several exchanges, including a separate explanation of the option hierarchy; the full count was not audited.
What helped: a scene of Claude posting a task, Codex awaiting approval, and separate facts for queue acceptance and file reading. He asked for the Symmetry/Asymmetry source chain before continuing.
Shorter route: begin with the program's job, what already works, what the research adds, and tomorrow's consequences of each gate word. Expand each rule at the place it matters.

### 5. Routine planning had been pushed back to him
After examining the research, the question became where relay testing, terminal observation, consumers and hcom review should live and who should do them.
Observed in his [team assignment](../session/relay-X2-research/raw/decision.majkee.original-intent.2026-11-27.md): “I will not do any decission, because is not strategical part, not about prgraming, testing itself. This team is capable enoug, to provide all.”
He requested “GOAL, one plan file with checklist and reasoning understable” with work distribution and countersignatures.
Rounds: a breakdown, a confirmed interpretation, a source correction and the final assignment are remembered; no exact turn count is claimed.
What landed: [one handoff](../_backlog/blind-triangulation-programatic-approach/nablarva-original-intent.md) containing his prose and a team planning brief reached the lead. That establishes transmission, not implementation of the eventual plan.
Shorter route: read the sources and roster, assign the technical and continuity checks, and return a concrete plan with only decisions reserved to him.

## My judgment for a head preparing an ask

Bring the situation, the evidence you personally checked, the actual decision, why it is needed now, and one example of its consequence.
Give a recommendation with its basis and what evidence would change it. Name uncertainty and reversibility in ordinary words.
Check another source, sample or logical case when it could resolve a contradiction. Keep the conflicting evidence visible.
Verify routine facts through their owners. Resolve technical sequencing and file placement within the authority already given.
Ask one material question, preserve his exact answer, and check a consequential interpretation before acting on it.
Avoid presenting a guess about his preference as permission, or reopening an answered choice without new evidence.

## Limits

I have reread the linked records today. Those operator quotations are recovered from disk; the remaining explanations are mine.
Conversation recollections above come from this thread and have no independently checked transcript export.
These cases share one relay workflow. They support local lessons about decision support; they cannot establish his answer in another project.
