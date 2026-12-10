---
file: brief.freehand-harness-thinning.2026-12-10.md
kind: decision-brief
status: proposed — awaiting majkee veto
author: Symmetry
trigger: Freehand paper (arXiv 2612.02442, Microsoft Research, 2026-12-01)
reading-depth: abstract + project page + press coverage; full PDF NOT read
tags: [harness, bend, germline, token-economics, tiering]
---

# Harness thinning after Freehand

## 0. Axioms (strike any that misread)

1. **A1 — Scope.** Freehand measures one agent on one benchmark task at a time. It does not measure coordination between seats, continuity across sessions, or human-gated authority.
2. **A2 — Mechanism.** The gain comes from handing decisions (strategy, execution, memory) back to the model, not from having fewer tools. Evidence: a bash-only baseline that still fixed workflow and timeouts also lost to Freehand.
3. **A3 — Tier dependence.** Presets help lower-tier models; first-party harnesses beat Freehand there. The reversal is part of the result, not noise.
4. **A4 — Canon is protocol, not method.** flag/pulse, BUS/STATUS/RUNBOOK/PAD and decisions files are contracts *between* seats and majkee. They do not tell a seat how to solve its task.
5. **A5 — Bend cards are mixed.** The current germline bend cards contain some method prescriptions (how to approach work, fixed sequences). *Unverified; needs a read-through.*
6. **A6 — Gates are authority.** CapCom, approval-gated shell (LARVA) and permissions are not crutches. They stay at every tier.
7. **A7 — Two layers, one lever.** Thinning the bend only thins *your* layer. The Claude Code and Codex first-party harness underneath stays, and that underlying harness is what the paper actually beat.
8. **A8 — Meter changes behaviour.** Showing frontier seats their tokens, cost and time changes how they work in your setting. *Testable.*
9. **A9 — Self-managed memory.** A transcript the model edits itself can replace threshold compaction for Claude seats. This matches your habit of keeping Claude sessions short to avoid autocompact. *Testable.*
10. **A10 — Transfer is unproven.** An average of +5.1 points on five public benchmarks may not carry over to your tasks. Replicate once before restructuring anything.

## 1. What the paper establishes

- Freehand: ~200-word prompt, one bash tool, a transcript the model can edit, and a one-line meter showing tokens, cost and time.
- 5 benchmarks × {GPT-6 Astra, Claude Opus 5.5, Gemini 4 Carbon} = 11 settings. Beat the first-party harness in all 11: +5.1 points on average, 49% lower cost, and the other harnesses took 17–62% longer in a controlled rerun.
- Also beat OpenCode, Pi and DeepSeek Harness.
- Lower-tier models: the first-party harnesses win again.
- Not verified: the "91% fewer input tokens" claim from the social post.

## 2. Proposed decisions (kick-to-bend — veto any)

**D1 — Split each bend into three strata.**

| Stratum | Content | Frontier thinking seats | Lower-tier / local seats |
|---|---|---|---|
| identity | personality, role, voice | keep | keep |
| protocol | canon contracts, BUS/STATUS shape, gates | keep | keep |
| method | approach recipes, fixed sequences, timeouts, compaction rules | **strip** | keep |

The method stratum becomes conditional on tier. Identity and protocol do not vary with tier.

**D2 — Add a meter line to frontier seats.** One line each turn, showing tokens, cost and elapsed time. Cheap, sovereign, and part of the token-economics discipline.

**D3 — Count before building.** Run the experiment in §4 before touching germline structure or defining the KUKLA `tier` field.

## 3. Rejected options

- **R1 — Strip every seat to Freehand-thin.** Rejected because of A3: Zenith/Haiku and the local Ollama/Gemma/Devstral seats are exactly where presets win.
- **R2 — Ignore the paper.** Rejected: the results run in one direction across 11 settings and three vendors, and they fit your existing thin-bend drift.
- **R3 — Move all seats to the Freehand runtime.** Rejected for now: you would lose vendor gates and permissions, and its effect on coordination is unmeasured (A1, A6). It stays open as an outcome of §4 for specific seats.

## 4. Experiment (one pass, three arms)

**Tasks:** 3 real ones: one repo implementation task, one research task, and one coordination turn that has to write STATUS and BUS correctly.

**Arms (same model throughout):**

- **A** — Claude Code + current bend
- **B** — Claude Code + bend without its method stratum + meter line *(isolates your layer)*
- **C** — Freehand *(removes the vendor layer as well)*

**Measure:** majkee's pass/fail verdict, cost, wall time, how many times the gate had to step in, and **protocol adherence** (were canon contracts honoured?). Protocol adherence is the axis the paper does not measure.

**Read-out:**

- B ≈ C > A → apply D1 and D2; the vendor layer is not the problem.
- C ≫ B → consider the Freehand runtime for selected frontier seats, with gates re-attached on the sovereign side.
- A ≥ B → the paper does not transfer to your workload; record that and drop it.
- C wins on score but breaks protocol → evidence for A4; keep the canon and take only the meter and self-managed memory ideas.

## 5. DO-NOT-BUILD

- No tier dispatcher before §4 has run.
- No Freehand fork or wrapper.
- No changes to canon files. This brief touches only bend cards.

## 6. Open threads (underlined)

- __Audit bend cards for method content (verifies A5).__
- __Read the full PDF: per-domain variance, compaction details, how the meter is phrased.__
- __Decide where Freehand's editable transcript sits on the sovereignty gradient (likely generated-and-gitignored).__
- __Compare with LARVA: model-managed transcript vs LARVA's shared .md memory.__
- __Blind triangulation with Asymmetry before adopting D1.__

## Sources

- Paper: https://arxiv.org/abs/2612.02442
- Code: https://github.com/microsoft/FreeHand
- Project page: https://microsoft.github.io/FreeHand/
