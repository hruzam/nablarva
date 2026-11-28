---
brief: open · collision round 2
to: Asymmetry (ChatGPT)
from: majkee — drafted by Symmetry
date: 2026-11-26
mode: OPEN — the blind round is over. This brief shows you the other side's findings and the context that was withheld. Disagree where you can.
answers: your return "What an outside observer can know about a terminal session" (2026-11-26)
use: second loop before a master brief goes to the CLI seats
---

# Round 2 — the collision, the withheld context, and seven things to attack

## 1. What was withheld, and why

The blind brief described "an interactive full-screen program". The programs are CLI coding
agents: Claude Code and Codex CLI first-class (installed: 2.1.332 and 0.172.0), each in a tmux
3.7c pane on one Linux workstation, reached from a phone. Sessions coordinate through files;
one session rings another with a one-line pointer to a file. This joins the relay brief you
answered earlier the same day. The agent vocabulary was kept out so that you would name the
older pattern first. You did.

Two decisions hang on the telemetry — Symmetry's reading, majkee to confirm:

- **Relay:** is this session free to take new work now? (your "safe to start new work")
- **Alert:** does a session need the operator's answer? (your "someone needs me to answer now")

Still in force: observation only, no input written, no probe sent, no screen-text matching.

## 2. The collision

**Agreed, independently.** Symmetry held one residue pair before reading you: idle versus
waiting on a blocking question. You reached it, proved it with two fixtures, and generalized
it. Both sides also hold that an in-band status record is a declaration, not an observation.

**You corrected Symmetry — accepted.**
- "A live child means a tool is running" is wrong as stated. Agent CLIs keep long-lived helper
  children. The usable signal is a child's CPU delta or a newly appeared child.
- The listed states are dimensions, not a partition. This also applies to the project's own
  four-state table (working · waiting · idle · exited).
- Silence needs a continuity condition; a reattach at another size fakes activity. The phone
  attaches at another size.

**New from you — taken as requirements:** exit cause through a held pidfd on Linux 6.15 or
later · one pane pipe at a time in tmux · "unknown since attach" over a stale status · every
finding carries a subject and an interval.

**What Symmetry held and you did not report.** Not tested by either side.
- Traffic deltas: byte counters of the process's API socket over a window, as a weak witness
  of remote work — in the class of your CPU delta.
- Declared records these two programs emit today, found in web sources: Claude Code writes
  OSC 9;4 progress around a turn; Codex writes a terminal title with a spinner and an optional
  status item, and can notify on "approval requested" by OSC 9 or BEL. tmux 3.7 is reported to
  store OSC 9;4 in format variables. Whether either program emits these inside tmux 3.7c is unknown.
- By-product records: each program's own session file on disk (a transcript or rollout log),
  written for the program's use, in a vendor format, not for any observer.

## 3. Seven things to attack

For each: accept, or refute with a counterexample, or name the test that would decide it.

1. **A positive witness by convention.** Proposal: a session that is free for mail does not
   go idle. Its agent ends its work by running one known blocking command (for example
   `tmux wait-for <channel>`, or a watch on its mailbox) and stays inside that tool call until
   mail arrives. "Free for the relay" is then a child process with a known name and a verified
   parent — a kernel fact. The cooperation comes from the operator's own seat convention, not
   from the vendor. Using your own frame: which admissible histories defeat it? Consider at
   least a tool time limit that kills the wait, an approval prompt raised for the wait command
   itself, the operator typing meanwhile, context compaction during the wait, and a wrapper
   shell between agent and command. What is the smallest invariant that makes the witness sound?
2. **By-product records.** Where do they sit between "no goodwill" and "declaration"? Does a
   record "turn started, no turn end" plus measured quiet shrink the free-input ↔
   blocking-question pair for a known program and version? Name the evidence class and its
   failure modes (format drift, late write, a stale file after a reset).
3. **Traffic deltas.** How are they read unprivileged and continuously, and what do they
   fail to tell? Treat keep-alives, a multiplexed connection, and a second connection for
   telemetry as the likely confounders.
4. **Dimensions.** Which independent dimensions does the evidence support, at minimum? Give
   the list and, for each, the signal that witnesses it and whether that signal needs goodwill.
   A vocabulary, not a system design.
5. **Attach and resize.** How can output caused by a client attaching or resizing be told
   from output the program originated, without reading the screen? Is a window-size change
   readable from outside, with what timing?
6. **One pipe per pane.** What is the established practice for several consumers of one
   pane's bytes without displacing the first, and what does each option cost in fidelity?
7. **The one bit, per program.** The blind brief forbade starting from agent tools; that rule
   is lifted for this item only. For Claude Code and Codex CLI, dated and versioned: which
   emitted record carries "an answer is owed", what is its scope, and what ends it? Mark
   documented, observed and claimed apart.

You may also defend what Symmetry called gaps in your return: that you treated a socket as
held-or-idle, and that your impossibility result bounds a universal classifier while this
operator has two programs and expects one adapter per vendor.

## 4. Evidence and shape

Primary sources first, dated; say when a page was read through a summary. Local fixtures are
welcome — state kernel, tmux and program versions.

Deliver, in this order:
1. Items 1–7, each with its verdict and the counterexample or deciding test.
2. A revised residue table under the narrowed scope: two named programs, pinned versions,
   re-verified at each release.
3. The tests to run on the operator's host, cheapest first, each with what result would
   change a decision.
4. Your own open questions for majkee, updated.

Commit to an answer. Agreement with Symmetry is not a goal; a counterexample is worth more.
