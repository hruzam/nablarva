# Observations · relay line continuity after relay-X3-tests · @Flight (successor head) · 2026-12-02

`status: DRAFT for the interview with Majkee (block 55). Append-only after the interview. Started 2026-12-02 12:40 UTC.`
`seat: flight · claude a30fc53a · pane %78 · MANNED until block 53, then holding the rail while Majkee sleeps`

## What worked

- **One file at a time** (the card's rule) kept attention on the step at hand; each file was acted on before the next.
- **The second-brand audit paid twice.** B1 (Claude-built): the Codex auditor found real ids in a test and a
  commit block that failed open (RETURN 94). G7 (Claude-built engine): a `//` link target bypassed a mandatory deny
  (RETURN 102). Both were invisible to the builder and to the head.
- **The controller's scan stopped the head's own batch** on two vault helper paths that the head had accepted from a
  peer's "harmless" judgment (RETURN 92 → POINT 99). The rule held where the head's judgment did not.
- **Watching the return file, not the pane**, never lost an answer.

## Where the head slipped (fresh evidence each)

1. **An unchecked fact in a task file:** POINT 101 named `~/reposoma/.dev/_experiences/`; the folder is nablarva's.
   harness-claude caught it. The card's lesson, repeated by the head that carried the card.
2. **A claim before reading:** told Majkee A3 "may be the germline engineer's" before file 04 said harness-claude.
3. **Time from a separate command** for block 48 (rule: the same command).
4. **Accepted a peer's privacy judgment** (RETURN 92, the vault helper paths) instead of applying the written rule; the
   controller's scan applied it.

5. **Published before the question was ruled:** the head filled three "thread unknown" roster rows with full Codex
   thread ids and they went public in `cd0310b`, while the head itself had asked Majkee whether thread ids are private
   (fork T, still open). decisionRag's "safe now?" test (nothing new becomes public) would have kept them out.

- **Beds share one `core`, so their pushes are coupled.** POINT 111's commit `66dab7b` landed on top of the
  session-window bed's unpushed `f237f58`; pushing ours would have published theirs. The controller held the push on its
  own (their STATUS gives the push to supervisorCli), and the head left it with a note to that bed (p145). A shared
  branch with per-bed pushers needs a word on who pushes when, or each bed commits on its own branch.

## On predicting Majkee (decisionRag, RETURN 103)

- decisionRag's own warning: its notes on Majkee predicted no better than a seat without them (twelve decisions, scored
  by a neutral seat). Confidence must not open a gate by itself.
- Its **"safe now?"** test worked as the head's rail: (1) the goal is already recorded, (2) the step is reversible and a
  deletion has a copy first, (3) nothing new becomes public and no other seat's authority is touched.

## Tool and carrier lessons

- `pgrep -af <pattern>` matched the head's own shell: use `ps … | grep '[p]attern'`.
- **pane-look:** one `settled: yes` during a pause in streaming output read a busy pane's output row as "someone typing".
  A second look 20 s later showed `settled: NO`. Two looks before judging a STOP.
- **Claude seats stop on a `git push` permission dialog** (eSharp's F1); Majkee's block 54 routes pushes to Codex seats.
- The handoff's counters were stale on arrival (bus 85 → really 88; pokes p114 → p117): re-count before numbering.

## Open for the interview

- Did holding the rail while Majkee slept keep the right line between "reversible, predicted" and "his word"?
- Is a head that verifies others but not its own task text the G-50 pattern again?

## Interview, part 1 (2026-12-04, decision blocks 57–64)

**How the coordination should run.** Majkee saw the sequential work hold, and asked whether another coordination fits
(block 57). His idea (block 60): each card holds its own team (executor ↔ auditor), the head only navigates; a light
attention gate; or many groups stay eSharp's field. The head's answer, which he accepted (block 62):

- **The head's pain was not chaotic input.** Returns are files and nobody pokes the head, so the bus stayed calm.
  The pains were:
  - **bookkeeping:** dropping three stashes took six records;
  - **relayed failures:** each FAIL → fix → recheck (B1, G7) passed through the head, three POINTs each;
  - **typing into Claude panes:** the look, the guard, approval dialogs;
  - **compaction:** every Claude seat lost its working memory at once (block 57).
- **The picture:**
  - one small group per bed: head, executor, an auditor of the other brand, controller;
  - shared seats by POINT only; one-shot work to subagents;
  - the card names executor and auditor, who loop on their own and return once (PASS, or a stop after three FAILs);
  - one record per step (the POINT/RETURN pair); STATUS one line per wave;
  - sequence inside a pair, parallel between pairs when their files do not overlap.
- **Applied at once:** the poke log is for Claude ↔ Claude only (block 62, `02.carriers.md` §4).

**A blind check overturned an anchored one.** The E1 draft that saw Majkee's lean recommended a folder. The auditor,
kept away from that lean, recommended one file and shorter prose (RETURN 115). Lesson: a seat that is handed the
operator's lean tends to return it confirmed; ask blind when the question is "was this only my idea?" (block 57).

**The head's plan sheet hid the real cost.** Sheet 08 described G1 as seven easy steps. The survey (RETURN 116) found
23 stashes, mail clones still tracking the vault, 571 files citing commit ids that would change, and a tracked
`.majkee/` root in nablarva holding the same four files as the old `.hlm/`. Majkee ruled on the sheet before the
survey existed. Lesson: survey first, then ask for the gavel; a sheet is not a plan.

## Interview, part 2 (2026-12-04, after G1)

Questions (head): Q1 the G1 chain of gates, right control or too much ceremony; Q2 a one-screen checklist up front
or step-by-step asks; Q3 stop on any surprise, or one retry first.

Majkee, verbatim:

> A1 - G1, look, this is not complaint, because I am not able to say honestly if not sending signals, which looking like I like ceremonies. Two similar cases can have their own consequences when nobody cares, but at least, I'd like left part of this competences on you - best team ever :) 
> Breakdown: But in context when somebody another is able to let build web page on few prompts, that can look to much disipative. I build richer team to you can have support and can delegate work per partes as 'director' to managers and they can on their subagents - this is rough example not verbatim. Because part of mine collaboration with you is find way how to make development and possibly mine ideas realisable, in fact copying some company mid-flat stucture, maybe is not good approach and be honest, I exhausted all my pockets with ideas, how to do better for you.  
>
> A2 - I would be glad if you could consult with me strategic deccissions, at least to show me the plan. Such plan can be checklist with work, which I realy need| have to do by hand, or you considering crucial. But sometimes have feeling, that more instructions I put to process, you are less spontaneous. I give you an example. I researched from many angles, how to provide at least some easy way how to comunication across brands can work. First wall almost every time was, that association with intent (use case) turn build to juggling with vendors features. I am not their enemy who needs reinventing wheel, on the other way, I would rather not depend on. Of course I made a lot of mistakes like putting on table big scheme with tools - which is almost every time need some smooth phases. One day I sat in train and because forgot book, jumped to termux on mobile phone waked up codex (it is not aboud brands and their capabilities, just describing process) agent, navigate him to old 'hello word' folder where was file describing VIST philosophy and ask for say hello to another codex and to claude. And suddenly we had poke within few attempts, primitive, but working. So although I am still crying about burreocracy, maybe is source in me, so I tried to delegate this my possible kind of signal on somebody who will not -> `decisionRag`, to test if real problem is me in the loop like somebody who is on the touch to confirm each small step.
> Checklist and some line looking at the end as quite fine final working shape - that was your proposal few lopps back.
>
> A3 - in case, that can come with solution, may ask for approval, not me, but f.e. you, or shared advisor () or crawl by subagent if some contradiction is not only question of one stale information which can be explained with fresher stapt.  if not wall go ahead immediately in same loop and only infor what and why was changed. I have no problem if you and some of your colleagues need smooth actualise something, people do themselves also. But set some universal general rule is in my oppinion impossible. good fallback is just "ask yourself what is logical next step, logical not feed formal ceremonies".

What the head takes from it (honest):
- **G1's weight was earned in two places only:** the public delete (no undo) and the switch to public. The rest
  (fresh ACK rounds from 20 seats, a stop for a stale line in a card, a stop for a one-second GitHub hiccup)
  was ceremony by default, not by need. Weigh a gate by how hard the step is to undo, not by how important the work feels.
- **The train poke is the lesson:** a small working thing in a few tries beats a big scheme with phases.
  Structure is help when it carries work; when it only carries confirmation, it is drag. The source is not only
  Majkee: seats (this head included) add gates to look safe.
- **Majkee in the loop:** show him the plan for strategic moves as a short checklist (what only he can do, what is
  crucial); everything else runs without asking him.
- **Surprise rule (no universal rule; a fallback):** a stale fact that a fresher read explains is fixed in the same
  loop and reported after (what, why). A real wall goes to a peer, the head or an advisor first; Majkee only for
  his own decisions. Ask "what is the logical next step", not "which form is due".

## Interview, part 3 (2026-12-06, closing flight's run) — Majkee answers under each "Your word"

**Q1 · The greenfield bed.** wake-X0-saddle ran plan → build → test → close in about a day, with two blind fresh
seats and a sealed answer. Did that pace and shape feel right, or still too much ceremony somewhere? Where?

Your word: haven't meet, but have vider experience f.e. with `/home/hruzam/ia-sync/.dev/session/germline-A1-vi-agents/raw/003-shuttle/` group, but not about ceremony like push anough on team work together from start to end. Your later briefing two other temleader was helpful more than I was able to navigate over files - process, but this is fine we catched. Good observation opening way how to solve. Mayby in mentioned case is more problem not tipical nablarva. But similar situation -> `team-X*` groups. Your navigation its leader was very helpfull. So my lesson from this: maybe I am not able to navigate without support.

**Q2 · Me as head.** Over this run I delegated almost everything, asked you mostly at real gates, and twice got corrected (the reinvented RUNBOOK; the kit put in the relay line). What should the next head keep from how I worked, and what should it drop?

Your word: This is biggest question as you can see from my before answer. So `.majkee` is weaker model than `Luna|Haiku` :)

**Q3 · The team size.** Today about twenty seats were awake; the work needed six. Should a session start with a minimal roster and wake others on need, or keep a standing bench?

Your word: roster is partly function of task and its own challenge. I see as little harder in general:
1. convince head or whoever to interact - better to say delegate enoug work to rest of team. But there can be gap, when you need orchestrate bigger group, where is richer competence splited over more agents and when is line one head including subagents, head + buddy : roughly equal colleague which can be second brain|second executor|honest oposer or only auditing final work. But yes bigger team has sense when is one orchestrating agent, delagating work as much as possible to more than one heads which should hold pens but keeping flat structure within own team OR there is pyramide subordination. Maybe we can try to make optimal roster profile, we have a lot of fine substrates. 
2. I do not know how long should be roster (limit), if should be one central, or delegated more to tasks->subtask possibly including some subagents where its playing significant role as same as token economy. But protect the top of pyramid or one who holds pen on smaller session (smaller team) to not kill to much ctx by initial reading - I know I am repetitve and even thinking that is compromise.
3. To be honest I'd like this thing at least "bite into" with you because you are holding knowledge. 

**Q4 · Anything you want the next head to know** that none of the files says.

Your word: similar like above, this time I preffere obligatory "ask yourself: what worked, what not, what help you go ahead and what blocked or confused you most. ANd if we can meet some blocking stale or unclear bottelnecks on the road"

**Head's reading (flight), with "goes to":**
- **Q1.** The briefs to other team leaders helped more than files did. I read this differently from "I can't
  navigate": our files are written for agents (many, long, cross-linked); a human needs a one-screen view, and a
  head-to-head brief is that view for another team. → **goes to:** the flight identity (003-shuttle): "brief other
  heads directly, in a short file + one pointer; give Majkee a one-screen map, not paths".
- **Q2.** I don't accept the joke: Majkee caught both of my real errors (the reinvented RUNBOOK; the kit in the relay
  line) after two vendors' audits had passed them. Keep: delegate the work; ask only at real gates; record his words
  verbatim; blind checks with a sealed answer; survey before proposing. Drop: appending to a closed bed's file;
  proposing before checking what exists; long chat reports; confirmation rounds that carry no work. → **goes to:**
  the flight identity (003-shuttle).
- **Q3.** A roster is a function of the gate. Three shapes to try: (a) **head + buddy** (one other-vendor peer as
  second brain / opposer / auditor; executive work by subagents); (b) **flat team** (one orchestrator, 2–4 pen-holding
  peers each with their own subagents, one other-vendor auditor); (c) **pyramid** only when several gates run in
  parallel. Start minimal, wake on need; every awake seat names its pen or sleeps; protect the pen-holder's context
  (small wake). Missing piece seen today: a live seat directory. → **goes to:** a roster chapter in the runbook guide
  (draft with Majkee: "bite into it" together).
- **Q4.** The closing question becomes obligatory: "ask yourself: what worked, what didn't, what helped you go ahead,
  what blocked or confused you most — and which stale or unclear bottlenecks we can remove on the road". → **goes to:**
  runbook guide §On gate closure (the observations promotion) and the flight identity.

### Where interview answers go (held for Majkee, 2026-12-06)

Every answer ends with a "goes to" line; the edit happens in the same loop, audited by the other vendor; this file
stays the receipt.

| Answer is about | Goes to |
|---|---|
| how a head should work | the head's agent card (`~/.claude/agents/flight.md`; the Codex counterpart once it exists) |
| how sessions are shaped (roster size, ceremony) | `~/reposoma/raw.guides/runbook/GUIDE.md` or its RUNBOOK template |
| this project's spirit (genius loci) | `AGENTS.md` (short) or `PROJECT-DESIGN.md` (longer) — open question: or a germline spirit file |
| team habits across projects | germline (`~/.germline/README.md` or an agent identity file) |
| one line's history | its ledger or observations; never loaded at wake |
