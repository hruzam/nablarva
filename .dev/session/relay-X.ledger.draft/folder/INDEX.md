---
line: relay-X
kind: DRAFT comparison; pointers only; not adopted
authority: "Majkee decision blocks 46–47/53; adopt or migrate only on his word"
source: "nablarva@f237f585:.dev/session/relay-X.ledger.md; SHA-256 in D"
drafted_utc: "2026-12-02T13:03:23Z"
update: "at session open/close or Majkee request; STATUS owns doing-state"
read: "first ~80 lines; A for carry, B for property; stop at C unless past needed"
sectors:
  A: "rg -n '^- \\[ \\]' INDEX.md"
  B: "sed -n '/^## B/,$p' property.md"
  C: "rg -n '^<!-- STOP HERE -->$' INDEX.md"
  D: "sed -n '/^## D/,$p' history.md"
  inventory: "../../relay-X.scripts.md"
  files: "rg --files ."
search_cwd: "directory containing this candidate; recipes below are navigation, not automation"
---

# relay · line X · candidate

Draft only. The live [ledger](../../relay-X.ledger.md) and its address remain unchanged. Choose one shape, never adopt both.
Locks: [flag](../../flag.md); routing: [pulse](../../pulse.md); doing-state: each bed's STATUS. A is carry, not dispatch.

## A · Open — carried obligations and decisions

These are pointers into the owning records, not another doing-state; STATUS wins. A named role below is carried responsibility, not a new
assignment.
- [ ] **A01 · Next testing scope:** T3, T4, T5, T6 and K3b remain unrun; scope/opening belongs to Majkee.
  [D1 / launcher](../../relay-X3-tests/RUNBOOK.md), [testing map](../../relay-X3-tests/handoff/05.testing-line-map.md).
- [ ] **A02 · Development queue:** Q1–Q13, including same-code T0, token reader, run lock and multihost gaps.
  [Queue](../../relay-X3-tests/queue.md); next released scope owns selection.
- [ ] **A03 · Test login:** R1–R5 and the missing rebuild procedure await Majkee.
  [Proposal](../../relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md).
- [ ] **A04 · Private-copy integration:** A9/B2 and per-row/host approval A10 remain distinct from vault rsync; no standing approval inferred.
  [Forks A/B](../../relay-X3-tests/handoff/03.forks.md), [engine review](../../relay-X3-tests/_bus/106.germline-lead.return.md);
  harness-claude / Majkee.
- [ ] **A05 · Instruction budget:** C1 cuts remain Majkee's gavel; the old 313/232 totals were not reproduced by audit2.
  [Audit §1](../../relay-X3-tests/_bus/97.audit2.return.md); germline engineer.
- [ ] **A06 · Multihost instructions:** C2's claimed twin mismatch has an unverified source pointer; resolve from source before editing.
  [Forks C2](../../relay-X3-tests/handoff/03.forks.md), [audit](../../relay-X3-tests/_bus/97.audit2.return.md); germline engineer.
- [ ] **A07 · Scheduler guide:** C3 says the guide's office-only timer claim is stale. [Forks C3](../../relay-X3-tests/handoff/03.forks.md);
  germline engineer, source is reposoma's scheduler guide.
- [ ] **A08 · File-watch documentation:** D4 asks for one bus-chapter pointer to the finite RETURN watch; adoption still needs its recorded
  word. [Forks D4](../../relay-X3-tests/handoff/03.forks.md), [recipe](../../../observations/relay-X3-tests.flight.2026-12-01.md).
- [ ] **A09 · Intervention counter:** the next relay head carries the field and the counting rule from the
  [poke log](../../relay-X3-tests/raw/pokes.log.md); a blank stays unknown, planned samples stay excluded. See B for the threshold, D for the
  old checkpoint.
- [ ] **A10 · X1 remainder:** carried by the head into the next scope (G3), never released merely by belonging to the line.
  [Handoff §2](../../relay-X1-probes/raw/handoff.successor-stage.2026-11-26.md), [forks G3](../../relay-X3-tests/handoff/03.forks.md).
Includes X0 release-menu rows 8–19/U01, X0-U01…U06, the parked exit race, paper receiver contract, queue retention/release, a second message
at approval, stored allow rules, and interrupt/resume.
- [ ] **A11 · Provisional file-poke retirement debt:** the practice stays until a carrier is decided (head's G4 record); qualification,
  coverage and surviving references still need an appointed qualifying head. [G7 debt](../../relay-X0-carryover/goals/G7.retire-file-poke.md),
  [forks G4](../../relay-X3-tests/handoff/03.forks.md).
- [ ] **A12 · Link-check program [parked]:** its test-places trigger fired; the head re-parked it, not Majkee. A new trigger belongs to the
  next scope. [Forks G5](../../relay-X3-tests/handoff/03.forks.md); no program authorized here.
- [ ] **A13 · Sibling launchers:** protection is complete; any move belongs to the session-window bed's head (G6), not this line's register.
  [Forks G6](../../relay-X3-tests/handoff/03.forks.md), [custody](../../relay-X3-tests/_bus/95.germline-lead.return.md).
- [ ] **A14 · Vault public history:** G1's count is evidence only; acceptance or rewriting belongs to Majkee.
  [Forks G1](../../relay-X3-tests/handoff/03.forks.md), [audit §3](../../relay-X3-tests/_bus/97.audit2.return.md). No history rewrite is
  proposed as an automatic cleanup.
- [ ] **A15 · Old core stashes:** G10 allows a list, not a drop; any disposition belongs to Majkee.
  [Forks G10](../../relay-X3-tests/handoff/03.forks.md).
- [ ] **A16 · Public naming:** G11 and thread/session-identifier publication await Majkee; private helper paths and withheld values remain
  redacted meanwhile. [Forks G11](../../relay-X3-tests/handoff/03.forks.md),
  [prediction limits](../../relay-X3-tests/_bus/103.decisionRag.return.md).
- [ ] **A17 · Engine promotion:** G7's bounded audit passed after a fix; a staging commit is not deployment or approval to promote.
  [Review](../../relay-X3-tests/_bus/106.germline-lead.return.md); Majkee.
- [ ] **A18 · Ledger adoption and guide location:** this E1 comparison is a draft; adopting a shape, migration, and any shared guide/template
  change await Majkee. [Comparison](../README.md).

## B · Line property — entry only

Read [property.md](property.md) for B; its first pointer is the [scripts register](../../relay-X.scripts.md).
No property fact is maintained twice in this folder.

## C · Stop here

<!-- STOP HERE -->

## D · History

Only when a named question needs the past: [history.md](history.md).
