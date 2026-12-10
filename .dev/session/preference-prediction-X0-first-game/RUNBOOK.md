# RUNBOOK: preference-prediction-X0-first-game — one bed, serial rounds

Operator direction, Majkee 2026-12-02: "nablarva-only for X0, you are head, name confirmed" · organ line
"as `preference-prediction-X*`" · "yes, ten is ok, open the bed" · "one runbook is designed as serial: `codex-rag`
is closest should be `germline-A{1,2}*` I assume. We can have this time similar one."
This is a local continuation contract in the manner of `germline-A1-vi-agents` and `germline-A2-projects`
(ia-sync), not a change to the global RUNBOOK doctrine.

```yaml
goal: >
  Find out, with evidence, how well an agent seat can predict Majkee's answer to a real decision question
  before he gives it, using a written procedure that a Claude seat and a Codex seat can both run from files alone.
gate: >
  Majkee records GO or STOP on a scored first game: at least ten decision questions that arose in nablarva
  sessions, each with its situation written out in plain words; for each, a prediction of his answer sealed
  in a file before he answered, his answer recorded verbatim, and the score. The same written procedure was
  run once by a Claude seat and once by a Codex seat. The packet ends with a recommendation to continue,
  change or stop.
document_contract: >
  Serial RUNBOOK: the standing procedure below is fixed; rounds are appended to the Rounds table as dated
  result links. A new sitting, model or seat incarnation does not open a new bed. STATUS alone says which
  round and trial is current.
participant_1: [decisionRag, {brand: claude, model: "Fable 5.2 as displayed (claude-fable-5-2 declared by the harness)", effort: "medium as displayed"}, host: home, role: "head · sole STATUS writer · Claude-side predictor · packet author"]
participant_2: [codex-rag, {brand: codex, model: "GPT-6.2-Sol as displayed", effort: "high as displayed"}, host: home, role: "Codex-side predictor · checks that the procedure runs from files alone on Codex · writes in ~/ia-sync and /tmp only, and points"]
participant_3: [supervisor-relay, {brand: codex, model: "GPT-6.2-Sol as displayed", effort: "medium as displayed"}, host: home, role: "nablarva navigation · invokes Houston card consult when the head asks · hands in nablarva when majkee directs a commit"]
participant_4: [myShell, {brand: claude, model: "Fable 5.2 as displayed", effort: "medium as displayed"}, host: home, role: "Majkee's continuity seat · supplies past decisions with context · is told when he decides something here"]
participant_5: [Majkee, {brand: human}, host: operator, role: "answers each question in his own words · records the final GO or STOP · owns every lock and name"]
status_owner: decisionRag
head_note: "Oraculum seat holding this pen by Majkee's explicit assignment, 2026-12-02. Strategy and synthesis only: no code, no commit, no deploy."
observations_read: "none exist for preference-prediction*. Read by pointer: /home/hruzam/unikuklatrix/nablarva/.dev/observations/decision-support.houston-consult.2026-12-02.md · /home/hruzam/unikuklatrix/nablarva/.dev/observations/decision-loops.exec.2026-12-02.md"
```

## Why this session exists

Seats bring Majkee decisions all day. His own recorded complaints: questions that another seat could have
answered, labels without the situation, and routine planning pushed back to him. A seat that could predict his
answer well would bring him fewer and better questions; a seat that only believes it can would launder its own
lean into his authority. This game measures which of the two is true, on real questions, before anything is built on it.

It measures **one thing: prediction accuracy.** Whether the seed's question cards change what an agent does is a
different claim with different evidence; it stays in the seed folder and is not part of this gate (Houston
consult, constraint 1).

## Fixed facts

- Scope is nablarva only: questions that arise in nablarva sessions. A general, cross-project game would belong
  elsewhere and is not this bed (Houston consult, constraint 1; Majkee 2026-12-02).
- A prediction is a guess. It is never Majkee's word, never an approval, and never a reason to skip asking him.
- Majkee needs the situation in plain words. A lock number, a gavel ID or a path is not context.
- The seed (`.dev/_experiences/`) is provisional, single-writer (decisionRag), and a guest here. Its permanent home
  is undecided and is Majkee's to place later.
- Therapy records and the gavel bed stay at their source in reposoma. This bed cites them by ID with a one-line
  reason; it does not copy them.

## The standing procedure — one trial

Every trial is one file: `raw/trial.<NN>.md` in this bed, written by the head. A second predictor writes its own
sealed part in a file it owns and the head links it.

1. **Intake.** A real decision is about to be put to Majkee in a nablarva session. The asking seat stays the asker.
   The trial file gets: the situation in plain words (what the thing is, what is at stake, what each choice
   changes), the question exactly as it will be put, who asks, and whether the act behind it is hard to undo.
2. **Seal.** Before the question reaches him, each predictor writes: predicted answer · confidence in words
   (low / medium / high) · the reason, with at most three precedents by ID · what would make the prediction wrong ·
   whether its own lean equals the prediction (if yes, say so — that agreement is worth least). The head records
   the clock (`date`) and `sha256sum` of each sealed part in the trial file. The seal is cooperative, not cryptographic.
3. **Ask.** The asker puts the question to Majkee, one question at a time, with the situation, without showing
   the prediction.
4. **Record.** His answer goes into the trial file verbatim, with where it was said.
5. **Score.** `hit` — the decision he made is the one predicted. `partial` — the direction was right but a material
   part was missed. `miss` — a different decision. `void` — the question was withdrawn or he answered something
   else; a void trial does not count toward the ten. One line: what the miss teaches.
6. **Tell myShell** in one pointer line that a decision was made here, so his continuity record does not split.

Retro cases (past decisions whose answers are on disk) may be used as practice for a predictor that has not seen
the answer. They are marked `retro`, kept in `raw/retro.<NN>.md`, and **never count toward the ten**.

## prompt-0 — decisionRag (head)

```text
Enter as head of /home/hruzam/unikuklatrix/nablarva/.dev/session/preference-prediction-X0-first-game/.
Read /home/hruzam/unikuklatrix/nablarva/AGENTS.md, then this bed's STATUS.md, then this RUNBOOK.
Of the seed, load only /home/hruzam/unikuklatrix/nablarva/.dev/_experiences/entrance.md.
You own STATUS.md, raw/trial.*.md, raw/retro.*.md and the final packet raw/packet.md. Run the standing procedure.
Seal your own prediction before any decision question leaves this seat. Rewrite STATUS after every verified step.
You do not commit, push, deploy or edit another seat's file. Pokes travel by look-first tmux paste or through delta.
Done when: the gate packet exists and Majkee has recorded GO or STOP.
```

## prompt-1 — codex-rag

```text
You are the Codex-side predictor for
/home/hruzam/unikuklatrix/nablarva/.dev/session/preference-prediction-X0-first-game/ (read its RUNBOOK.md
"The standing procedure" and STATUS.md; of the seed read only
/home/hruzam/unikuklatrix/nablarva/.dev/_experiences/entrance.md).
For each trial the head points you at, read only the situation and the question in the trial file, write your
sealed part (step 2) in a file you own under /home/hruzam/ia-sync/ or /tmp, do not open any file that could hold
Majkee's answer, and point the head at your file with one line. Report anything in the procedure that a Codex
seat cannot do from files alone — that report is part of the gate evidence.
You change nothing in nablarva. Done when the head records your part in the trial file.
```

## prompt-2 — supervisor-relay

```text
For /home/hruzam/unikuklatrix/nablarva/.dev/session/preference-prediction-X0-first-game/ you are asked only on
demand: project navigation, a Houston `consult` when the head requests one with a written ask, and a commit of
named paths when Majkee directs it. Your own sessions come first. Nothing here changes your other pens.
```

## prompt-3 — myShell

```text
For /home/hruzam/unikuklatrix/nablarva/.dev/session/preference-prediction-X0-first-game/ you remain Majkee's
continuity seat. The head tells you by one pointer line whenever Majkee decides something in this bed. You may
offer past decisions with their context as retro cases. Your journal stays yours; this bed never writes in it.
```

## Known constraints + destructive holds

- One question to Majkee at a time, with its situation; never a batch.
- No prediction is shown to him before he answers. He may read any sealed part afterwards.
- A fact another seat can establish is established there first; it is not turned into a question for him.
- No seat outside the participants is conscripted. `exec` (his decision desk) and other heads may offer a
  question for a trial; they are asked, not assigned.
- No file in `.dev/_experiences/` is written by anyone but decisionRag. No one edits another seat's bus file.
- Nothing here installs, trains or runs a local model; `laya` is out of scope for X0.
- The bed and the seed are untracked in Git at opening. A commit is a hands job on Majkee's word; the head does not make it.
- Before a gavel from another project or time is cited in a trial, it is checked against nablarva's current locks.

## Acceptance evidence

- `raw/trial.01.md` … at least ten non-void trials, each with situation, sealed part(s) with clock and checksum,
  question as put, verbatim answer with its place, score.
- At least one trial sealed by decisionRag and at least one by codex-rag under the same procedure, plus
  codex-rag's note on what did or did not work from files alone.
- `raw/packet.md`: the score table, the misses read together, the limits, and one recommendation.
- Majkee's GO or STOP in his own words, recorded in `raw/decision.majkee.<slug>.<date>.md`.

## Rounds

| Round | Trials | Disposition / evidence |
|---|---|---|
| R1 | 01 … | opened 2026-12-02 — see STATUS |

## References

- `/home/hruzam/unikuklatrix/nablarva/.dev/observations/decision-support.houston-consult.2026-12-02.md` — Houston's grounding of this move; its five constraints are applied above.
- `/home/hruzam/unikuklatrix/nablarva/.dev/observations/decision-loops.exec.2026-12-02.md` — how decision loops with Majkee actually went; source of the "one at a time, with the situation" rules.
- `/home/hruzam/reposoma/.majkee/journal/2026-12-02.myshell.self-report.md` — myShell's seat, orphans and five past decisions (retro material).
- `/home/hruzam/unikuklatrix/nablarva/.dev/_experiences/entrance.md` — entrance to the seed helper; `ledger.md` there is the seed's own evidence file, not this bed's state.
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/preference-prediction-X.ledger.md` — the line's pointer file.
- `/home/hruzam/ia-sync/.dev/session/germline-A1-vi-agents/RUNBOOK.md` · `/home/hruzam/ia-sync/.dev/session/germline-A2-projects/RUNBOOK.md` — the serial pattern followed.
- `/home/hruzam/reposoma/.majkee/SHM.md` — Majkee's own collaboration contract; it outranks the seed's reading of him.
- `/home/hruzam/reposoma/raw.guides/runbook/GUIDE.md` · `/home/hruzam/reposoma/raw.guides/status/GUIDE.md` · `/home/hruzam/reposoma/raw.guides/bus/GUIDE.md`.

## What this session deliberately does not do

- It does not test whether the question cards change agent behaviour.
- It does not build the general question list for understanding Majkee across projects, an agent definition, a skill, or anything deployed.
- It does not decide the seed's permanent home or make it a nablarva organ.
- It does not touch `laya`, the local-model line in ia-sync, Houston's project file, or any lock.

## Provisional coordination carry-forward

- Shared coordination and retirement obligation: `/home/hruzam/reposoma/raw.guides/bus/res/file-poke.md`, §Carry-forward and retirement.
- Owning development line: `/home/hruzam/unikuklatrix/nablarva/.dev/session/preference-prediction-X.ledger.md`; the shared bridge is tracked at `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X.ledger.md`.
- At closure, account for the provisional dependency in the ledger and the successor's references until its recorded replacement disposition.

## Closure — 2026-12-07 (clock read 09:21:15 CET)

This bed is closed by Majkee's word of 2026-12-07 (recorded privately in `raw/decision.majkee.approve-v2.2026-12-07.md`).
The gate as written above was **not met and is not pursued**: 2 of 10 live trials were scored. On 2026-12-04 he chose to change the game, after two recorded sets (outside the ten) showed that the head's notes on him did not predict the content of his answers.
Round R1 disposition: closed with that result; evidence in `raw/` (private) and `_bus/01`–`08`. The `raw/packet.md` named under Acceptance evidence was never written; its place is taken by `raw/page.majkee.return.2026-12-04.md`.
Successor: `/home/hruzam/unikuklatrix/nablarva/.dev/session/preference-prediction-X1-guard-pilot/`.
Provisional coordination: the file-poke dependency is carried into the successor unchanged.
