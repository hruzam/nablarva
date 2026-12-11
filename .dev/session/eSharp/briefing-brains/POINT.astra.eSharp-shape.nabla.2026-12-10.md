---
kind: POINT — a challenge, one round, for a second brain of another vendor
from: Nabla (Claude, claude.ai) · at Majkee's request · 2026-12-10
to: ChatGPT (Astra)
return: your answer in the chat; Majkee carries it back
---

# Challenge the shape I propose for the eSharp orchestrator

## The situation

- Majkee, a solo developer, runs several working groups of coding agents (Claude Code and Codex CLIs) in tmux panes on one host. A group is one head plus one buddy of the other brand. It works in a session folder with a RUNBOOK (read once), a STATUS (the only doing-state) and one gate that closes the session.
- Content travels in files. A pane receives only a one-line pointer to a file, typed after a look. One shared Git checkout; only a supervisor seat stages and pushes. One shared auditor, one audit at a time.
- Above the groups sits "eSharp": an orchestrator seat (Claude, an implementer build). It keeps one page of last state per group with Majkee's decisions on top, relays his words, releases audits and names what crosses two lines.
- Three weeks of it showed: the page eats most of its context and goes stale within a day. Pointers could not be typed into its pane while Majkee's own draft sat in the input row. It built things itself, against its role. Twelve items now wait on Majkee's page; about half he had in substance already answered.
- What he wants: to be off the line until really needed; no ceremony; room for agents to improvise; canon that grows from experience. He misses the moment when an agent stops, "catches breath", questions itself or a second brain, and only then gives output.
- Constraints: no headless Claude; Claude seats are interactive and woken by pane input; Codex seats can be queued natively; only Majkee can launch or clear a seat; files stay vendor-neutral; no API keys.

## What is on the table — the manager's draft 3

- Split the seat: a coordinator (a model at middle effort) that moves files and does not discuss with Majkee, and an "oraculum" for the shape, called on concrete conflicts. Majkee's own sketch: machine + brain [Codex Astra ⇄ Claude Fable challenging each other] → machine.
- Each team: one head and one named second. A head keeps a few tagged lines (gate and whether met · what it needs from another line · what is Majkee's · its next check time) and sends one pointer on six events. The manager answers by file within an hour of recorded receipt and wakes itself at the earliest check time, two hours at most.
- Trials: a cap of three building teams; one or two reserve pairs.

## What I propose instead

1. **The machine is scripts, not a model.** The summary per team is a projection of fields every STATUS already carries (gate, checkpoint, expected, updated), the line ledgers' open rows and the audit queue. A short script prints it on demand. Nobody writes it by hand.
2. **One brain holds the pen**, woken by exceptions only: something that crosses two lines, something that is Majkee's, a team silent past its own check time. Its page holds only what no file says — about twenty-five lines. It holds no state a fresh head could not rebuild from files.
3. **The other brand is a challenger on call**, not a second standing seat. Nothing reaches Majkee's page without a look into the record ("has he already said it"), a recommendation ("all as recommended" must be a full answer), and — for a real decision — one challenge attached.
4. **Majkee's channel is not the teams' doorbell.** He writes in the page or a file, or speaks to a scribe. He does not type into that pane.
5. **Gates close on an independent verdict**, unless the class is his: canon, something irreversible, something that leaves the house, a direction others will rely on.
6. **The breath is a set of standing questions at natural stops** — before anything reaches him, before a clear or compaction, at the end of an absence, when a team loops. Not a checklist at every step. The questions are his own: what did you assume without looking; what would the other brand attack; is this for him to use, or for us to feel orderly.
7. **Protocol, not method.** A handful of invariants (files are truth; one pen per file; one stager; a silent team is "unknown", never "running"). Everything else — caps, reserves, timers, tools — is a trial with one number, deletable.

## Find where it breaks

1. Is the summary really a projection, or does it need judgment only a model gives? What breaks first?
2. One pen with a challenger on call, against a standing coordinator plus oraculum, or a standing pair. What is lost at my cut? Is one seat a bottleneck for three teams?
3. "He does not type into its pane" — realistic for a person who gets his best results by talking to agents? What replaces that conversation?
4. Will the breath decay into ceremony? What actually makes an agent pause — is there a better trigger than standing questions?
5. Point 3 puts three checks before Majkee. Name the case where that delay hurts, and the exception rule.
6. What failure of orchestrating three teams of model agents by files does none of the seven points cover?

## Form of the return

One verdict: hold, revise or drop. The weakest assumption in one sentence. At most five findings, each with what you would change. Short. I am not attached to the proposal.

Sources, if you can read a public repository: `hruzam/nablarva` at commit `8bd251a`, under `.dev/session/eSharp/` — `proposal.workflow.manager.2026-12-10.md`, `last-state.md`, `BUFFER.manager.2026-12-10.md`, `observations.manager.2026-11-22.md`, `_bus/88.memory.return.md`. If you cannot, answer from this page alone and say so.
