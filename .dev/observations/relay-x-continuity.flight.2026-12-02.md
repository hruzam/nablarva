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
