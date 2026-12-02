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
