---
kind: PROPOSAL — how the manager navigates the teams. Not canon. Asked by Majkee 2026-12-10 (decisions §31).
by: eSharp manager (session helloWorld, window eSharp, pane %77) · 2026-12-10 05:25 UTC
basis: three weeks of this seat — `eSharp/observations.manager.2026-11-22.md`, `eSharp/BUFFER.manager.2026-12-10.md`
state: DRAFT 3 — tools section added after a consult of the window head and the `memory` seat (`eSharp/_bus/98.lead.return.md`, `98.memory.return.md`). Before it: DRAFT 2 — revised after one challenge by the `memory` seat (`eSharp/_bus/88.memory.return.md`, verdict revise; all five findings taken). Waits for Majkee.
---

# Proposal — the workflow across teams

## For Majkee — three choices, and my lean

- [ ] **Split the seat in two — yes, but the cut is not clean.** A coordinator (trajectory, Fable, middle effort) that moves files and does not discuss with you; an oraculum for the shape. The coordinator **keeps bounded judgment** — is a seam small, do two decisions contradict, are two teams building one thing — and calls the oraculum on a concrete conflict, with the sources. Middle effort is a **trial**, watched on two numbers: seams missed, and time from a head's pointer to my answer.
- [ ] **Reserve pairs — I withdrew half of my challenge.** Nothing shows that idle windows caused the overload. One unassigned pair with a fresh brief is fine; two is your call. What I keep: a reserve seat is briefed at the moment it is used, not when it is opened.
- [ ] **Three building teams at once — as a reversible trial, not a law.** What bottlenecks is not the count of teams but the shared things: one auditor, one Git index per repository, your decisions. The page will show those three backlogs; the cap moves when they say so.

## The rule in one paragraph

Each team has **one head who answers to the manager, and one named second** the manager may contact only when the head is lost. A head keeps a few tagged lines true and sends one pointer line on six events. The manager reads by crawl and checks each team at the time the team itself named. Everything that matters to Majkee is in one file, on top; the chat is a doorbell.

## What a head owes the manager

- **Tagged lines** for the manager: its gate and whether it is met · what it needs from another line · what is Majkee's · **its next check time** · **its second**. Only while it has an open obligation. *Where these lines live is not decided here:* a new section in STATUS is a change to a shared convention and goes to the guides seat for review first; until then a head may answer in a file in the manager's bus.
- **One pointer line**, on six events: the gate is reached · a gate STOP · blocked for more than an hour · it needs something from another line · something is Majkee's to decide · **it is about to be compacted, cleared or handed over**.
- **Its own audit release**, with a row in `eSharp/audit-queue.md`.

## What the manager owes a head

- **A frame to start from**, and what other lines hold that it must not rebuild.
- **An answer by file within one hour of recorded receipt** — the hour starts when the manager writes "received" beside the pointer, and the longest time a pointer may lie unseen is stated below.
- **Silence otherwise.** No message to a team's members, except the second, in recovery.

## Recovery — when a head goes silent

1. A check time passes with no change → the page marks the team **unknown**, not "running". A pane's footer is an observation, not proof of progress.
2. One question to the head, by file and pointer.
3. No answer by the next check → the manager contacts **the second**, once.
4. Still nothing, or the team has looped → the manager releases an audit of that phase (your word, decisions §30) and puts one line on your list.

## The manager's own debts

One list, in `eSharp/last-state.md` · `## The manager itself`: what the manager owes, to whom, pointing at the original task. Services and closed lines have no live STATUS; their open items are carried there too, as pointers. Closed snapshots are not edited.

## The teams, one line each

- **Window team** (pair; head = lead, second = audit): next session from its ledger's "Open"; waits on your deploy. Your new need — a pane that shows each seat's context and whether it waits — is this team's product; the manager is its first user.
- **Guides** (one seat, no bed, no second): a service. Reports only when a shared rule changes. Lost → your call.
- **Documentation team** (`documentation-X2-normalisation`; head = the Claude Flight on Fable, second = the Codex Flight): each change to a page every line reads is announced through the manager before it lands.
- **Shared-terminal team:** parked; starts under the trial cap, with a head and a second.
- **Supervisors** (two, one per repository): services; a POINT in, a RETURN out.
- **Germline agent:** a service with a queue file; its builds go to the auditor directly.
- **Auditor:** one at a time, by the queue file.

## Majkee and the manager — files, not chat

- **Manager → Majkee:** `eSharp/last-state.md`, top section; each version appended to his scratchpad. A chat reply is the change and the pointer.
- **Majkee → manager:** his words land in the decisions record by script. A head relays what he told it about another line.
- **Oraculum ↔ coordinator:** a concrete conflict with its sources up; a proposal file down; his gavel between.

## Rhythm

- On a pointer line: write "received" and the time; handle it; rewrite the page if a group changed.
- **The self-wake is set to the earliest open check time among the teams**, never later than two hours while he is away — so a pointer lies unseen for two hours at most. After a restart of the manager, the first act is to re-arm it from the page.
- No timer pokes into teams.

## Two cases walked through

- **A head runs out of context at 03:00 without a word.** Its check time, say 04:00, passes → unknown at the manager's next wake (04:00, because the wake was set to it) → question → at the next check the second is contacted → the second reports the head is compacted and takes the pen or says who does. Worst delay to knowing: one check interval. *Hole:* a team with no second (guides, germline) ends at step 2 and goes to your list.
- **Your draft sits in the manager's input row; a head's "blocked" pointer cannot be typed.** The head's file is in the bus. The manager sees it only at its next wake — up to two hours. The hour then runs from that receipt. *Hole, not closed here:* the manager's pane as a doorbell. A file watch on the bus would close it; that is a build for a coder, and the doorbell team-X4 qualified is the candidate.

## Tools for the seat — after two independent consults (2026-12-10 06:58 UTC)

**The line between a tool and a cage** (both seats, in their own words): a tool is read **at a decision**; a cage runs between turns and causes a model turn without a changed obligation or a due decision. Nothing below polls.

- **Clock — no build.** `date -u` inside the same command that writes the time. Both seats: a habit, not a tool.
- **Inbox — a listing, not a waker.** Built as a hotfix: `bash eSharp/raw/crawl.sh` now lists files in the manager's bus newer than a marker; `--ack` moves the marker, so showing a file never counts as having read it. *What it does not close:* a pointer blocked by a draft in the input row — a file watch would not close it either (memory: the doorbell records a change before delivery and proves no receipt). Next form, only if the listing earns it: receipts per file and the other teams' buses the manager is named in.
- **Open obligations — one list, readable after a restart.** Memory's addition, and the real gap: who owes what, source, next check, disposition — the manager's and the services' included. It lives in `eSharp/last-state.md` · `## The manager itself`; no second board.
- **Commit hand-over — a script of about 30 lines, for a coder.** Refuses unless the shared index is empty; lists the manager's changed paths by name for review; writes the POINT. Being in the manager's folder never means the manager may stage it.
- **His words — a small extractor, for a coder.** One selected message from the session transcript, verbatim, with its stamp; a duplicate check; the reading kept apart.
- **Seats at a glance — the window line's product, not the manager's.** `seatrec read` gives alive, state (a hint) and context — for a Claude seat a launcher has bound. **No real seat is bound yet: the deployed glue is inert until that line builds a binding launcher** (its next session). A one-line-per-seat listing is item B4 on the page: Majkee's word first. Until then the manager greps footers, and says so.
- **Send — nothing of the manager's.** It belongs to `pane-look`'s owner (the readiness word, a guarded send). From the window head, for whoever builds it: a read-back of a Claude input box must take the rows between its two rules and compare without the wrap.
- **His view — only if the page proves too costly to read.** A read-only projection of the page with its age on top; it never overwrites his lines in the source.

**Build order, when Majkee has gone through it:** 1 the obligations list (mine, in the page) · 2 the commit hand-over script and the extractor (one coder, one brief) · 3 nothing else until the window line's launcher exists.

**A deadlock found by the consult, now broken:** the audit asked for one word of the seat-record contract to be settled ("pane absent" is printed for a pane that exists but is not the seat's). The window head waited for the manager, the manager for the window head. The manager's ruling: **add a word, do not stretch the old one** — a reader must tell "nothing is there" from "something else is there". The contract's holder picks the word in the line's next session; then the readiness word goes to the germline owner.

## What this does not solve

- No load experiment stands behind any number here.
- Nothing is checked on office or monitor.
- Whether middle effort is enough is unmeasured; so is what a reserve pair costs.
