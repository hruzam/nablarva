---
brief: blind · research
to: Asymmetry (ChatGPT)
from: majkee — drafted by Symmetry; problem and constraints only, no Symmetry findings or conclusions
date: 2026-11-26
mode: BLIND — answer before reading any other seat's take on this topic
use: floor research for an observation lab — what can be known about a terminal session from below the program
relation: a second, separate brief. It does not replace the relay brief of 2026-11-26 and asks a different question.
---

# Research brief — observing an interactive terminal program from outside it

## Scope

The observable state of one interactive, full-screen program running in a pseudo-terminal,
as seen by an observer that is not the program and gets no help from it.

## Context

One operator on a Linux workstation runs several long-lived interactive programs, each in its
own PTY held by a terminal multiplexer. Each program alternates between computing, running
child processes, and waiting for a person to press a key. He wants a small set of discrete
states per session, derived mechanically. The constraint that matters: the observer must keep
working when the program changes version or is replaced by another program of the same kind.

## Constraints — the operator's, not up for judgment

- **Observation only.** The observer never writes input to the session.
- **No cooperation assumed.** The program is not modified, configured or extended for the
  observer's sake. Signals a program happens to emit anyway are in scope; say for each whether
  it depends on the program's goodwill.
- **Classify, never comprehend.** Reading the meaning of displayed text is out of scope.
  Reconstructing the rendered screen in order to match text on it counts as comprehension.
- **Same user, unprivileged first.** Mark every technique that needs root, a capability,
  a relaxed ptrace policy or a kernel feature that may be disabled.
- **The observer may receive a copy of the bytes the program writes to its terminal,**
  with timing, from the moment observation starts. It has no history from before that.

## The states asked about

computing · running a child process · waiting for free input · waiting on a blocking
question (the program will not proceed until answered) · quiet but alive · hung · exited
(and how: normal, signalled, killed).

## Questions

1. **Conventional name.** What is this problem called outside any one project? Give two or
   three established names or neighbouring fields — and say which community owns each.
2. **Solved.** For each layer below, what is the established practice for reading state from
   it, with typical defaults and documented failure modes:
   - process and kernel (process state, wait status, process groups and job control, file
     descriptors, resource counters);
   - the terminal device and its line discipline (modes, foreground group, what can be read
     from a second process);
   - the output byte stream as a timed signal (activity, silence, rate, periodicity);
   - in-band control sequences that carry something other than paint (standardized or
     de facto), and how long each has existed;
   - files the program touches and connections it holds, seen from outside.
3. **Open edges.** Where do practitioners still struggle? Look for complaints and
   workarounds, not answers. Split by users · developers · operations. Who hit it, and what
   did they do?
4. **Off-map.** Which of the listed states cannot be told apart by any signal that needs no
   cooperation from the program — and why not? Name the pairs. For each pair, what is the
   least cooperation that separates them?

## Objective function

Maximize dated, sourced evidence of established practice. Prefer practice that predates 2020
and is still in use, and say when something is newer. Do not design a system.

## Evidence set

Primary sources first: POSIX and Linux manual pages, kernel documentation and source,
ECMA-48 and terminal control-sequence references, multiplexer and recorder manuals and
source, long-lived tools' documentation. Secondary write-ups only when they point back to a
primary source.

## Blind spots to watch

- **Do not start from tools built for AI coding assistants.** If they are relevant, cite
  them last, as instances of an older pattern that you name first.
- A signal that works for one program today versus a property of the layer itself.
- "Readable" versus "readable without privilege, by a second process, continuously".
- Silence: absence of output is evidence of very little. Say exactly of what.
- Self-reports: a state the program declares about itself is not an observation of that state.

## Deliverable

1. **Signal table:** signal · layer · how it is read · privilege needed · push or pull ·
   typical latency · which of the listed states it bears on · what it cannot tell ·
   depends on the program's goodwill (yes/no) · evidence type (documented / observed /
   claimed) · date of the source.
2. **Per state:** the least-privileged combination of signals that establishes it, and the
   observation that would show the combination to be wrong.
3. **The residue:** the pairs of states from question 4, with the reason each is
   indistinguishable.
4. **In the shape:** (a) requirements to adopt · (b) risks to test · (c) questions only the
   operator can answer.

Your answer will be collided with an independent one; majkee gates the collision. Commit to
an answer — consensus with anyone else is not a goal.
