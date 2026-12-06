---
line: relay-X
kind: uncanonical line ledger; pointers only
custodian: current relay head; name the successor at handoff
authority: "Flag owns locks; pulse routes; each STATUS owns its gate's doing-state; this ledger holds obligations, property and past pointers."
upkeep: >-
  One pen, the relay head. Change a row only when its item, owner or address changes, or completion is evidenced.
  Check only taken-up rows at entry; account for that bed's carry at closure. Append closures to D; no daily refresh.
read: "A/B by default; stop at C. Search D only for a named historical question."
sectors:
  A: "## Open; obligations below; support in X3/handoff/03.forks.md and 04.tasks.md"
  B: "## Standing (holds while the line lives); contracts in toolbox/, ia-sync and relay-X.scripts.md"
  C: "<!-- STOP HERE -->"
  D: "## Solved; dated receipts and the former frontmatter chronology"
records: "X3/ means nablarva@2063f4b:.dev/session/relay-X3-tests/; use git show <commit>:<repository path>."
pins: "Pinned receipts are dated evidence; current obligations follow the head's supplied handoff. New rulings are recorded in D."
---

# relay · line X · ledger

## Open

<!-- A: one independent obligation per row; the ledger grants no execution authority. -->
| Open | What remains | Accountable owner / custodian | Gate or condition |
|---|---|---|---|
| [ ] R-fallback | A fallback wake when an expected return or poke does not arrive: doorbell timeout + panewake, vendor-aware (Codex queue / Claude typed), wakes the waiter only | Unassigned — a coder later; relay head custodian | Majkee 2026-12-06, request for later; design sketch in `X3/raw/decision.majkee.routes.2026-11-29.md` block 83. |
| [ ] G1-proof | Delayed fresh-remote tree/message proof for reposoma after the G1 cutover: fresh mirror clone in scratch, counts only, nothing pushed | Germline engineer (thread 01a18b45…), through the relay head | Due 2026-12-09 14:49:51 UTC; plan and evidence: `X3/_bus/134.germline-lead.return.md`; custody kept until it passes. Audit by audit2 to the owner; report to `X3/_bus/139.germline-lead.g1-proof.md` (POINT 09). |
| [ ] D1 | T3, T4, T5, T6 and K3b | Unassigned — needs an owner; relay head custodian | Majkee opens scope; a new live-code hash needs T0. `X3/RUNBOOK.md`. |
| [ ] D2 | Select and resolve Q1–Q13 | Unassigned — needs an owner; relay head custodian | Next released scope; `X3/queue.md`. |
| [ ] D3 | Rule on test-login proposal R1–R5 | Majkee | `X3/raw/proposal.sandbox-home.head.2026-12-01.md`. |
| [ ] D3 rebuild | Record test-login rebuild procedure | Unassigned — needs an owner | After R1–R5 ruling; same proposal. |
| [ ] A9 / B2 | Integrate nablarva with the shared private-copy engine | harness-claude | Branch private-sync stays unmerged until integration; block 31, `X3/handoff/03.forks.md`. |
| [ ] A10 | Approve eligible registry rows, per host and direction | Majkee | Each row separately; vault routes remain operator-only. |
| [ ] G7 promotion | Decide staging-engine promotion | Majkee; germline engineer custodian | A real copy job needs it; audit PASS alone does not release promotion. |
| [ ] C1 | Instruction-budget cuts | Germline engineer | Majkee gavels each move; old 313/232 totals unverified. `X3/_bus/97.audit2.return.md`. |
| [ ] C2 | Align multihost instruction twins | Germline engineer | Compare actual sources first; audit97 could not resolve the claimed pointer. |
| [ ] C3 | Correct scheduler guide's timer scope | Germline engineer | Check deploy truth; `~/reposoma/raw.guides/scheduler/GUIDE.md`. |
| [ ] D4 / carriers | Carry general look/send/watch/record/commit/privacy rules into the bus chapter | Relay head | Block 64 yes; seat IDs stay bed-local; `X3/handoff/04.tasks.md`, queue end 6. |
| [ ] Counter handoff | Carry the routine-pointer intervention field forward | Next relay head; current head custodian | Handoff with the owning log; no copied changing total. |
| [ ] G3 | X0-U01…U06, U01/exit race/receiver and X1 queue/approval questions | Unassigned — needs an owner; relay head custodian | Explicit next-scope release; `2063f4b:.dev/session/relay-X1-probes/raw/handoff.successor-stage.2026-11-26.md`. |
| [ ] G4 | Qualify a replacement and retire provisional file-poke references | Unassigned — needs an owner; relay head custodian | Carrier decision and an appointed qualifying head; `2063f4b:.dev/session/relay-X0-carryover/goals/G7.retire-file-poke.md`. |
| [ ] G5 parked | Link-check program | Relay head custodian | Previous trigger fired; next scope sets a new one. `X3/handoff/03.forks.md`, G5. |
| [ ] G6 | Decide any move of session-window launchers | Session-window bed's head | That bed's decision; custody is already protected. |
| [ ] G1 | Reposoma-only public-history cleanup | audit2 + germline engineer | Plan audit, then Majkee confirmation and fresh freeze inventory; nablarva excluded (block 65). |
| [ ] E1 guide | Locate and write the shared ledger guide/template | Relay head custodian; author unassigned | One-file shape chosen; shared-guide home remains to be chosen. |
| [ ] Interview | Record the end-of-run interview | Relay head + Majkee | Before preflight; blocks 55/60, `X3/handoff/04.tasks.md`. |
| [ ] Preflight | Draw next scope and roster | Relay head custodian | After interview; Majkee opens the bed. `X3/handoff/07.next-scope.draft.md`. |
| [ ] Record cost | Count per-step bookkeeping and cut redundant records | Relay head | Queue end 2; ledger upkeep is settled here, the wider review is not. |
| [ ] Office data | List and prepare the work data office needs | Relay head custodian; copy-job owner unassigned | Queue end 3; private-rsync/custody per authorized job, no automatic engine promotion. |
| [ ] Privacy card | General privacy-rule research/card | Epoch + a Codex seat, not yet named | Future task card; queue end 4. |
| [ ] POINT 117 | Custody, office/monitor .hlm removal, rsync-row removal | Germline engineer | Custody on home first; Majkee's own backup is not inspected. |
| [ ] Publication | Resolve the game bed's publication classification | decisionRag + Majkee | `X3/handoff/03.forks.md`, audit97 follow-up; stage named paths only. |

## Standing (holds while the line lives)

<!-- B: purpose; authoritative address; maintainer; one indispensable restriction. -->
- **Scripts:** inventory at [relay-X.scripts.md](relay-X.scripts.md); relay head maintains the pointer; private-only entries stay kind/count.
- **Pane look:** read-only pane inspection, `~/ia-sync/germline/programs/pane-look/controller.md`; germline engineer; inspection never authorizes typing.
- **Panewake:** finite wake, [tool contract](../../toolbox/panewake/README.md); maintainer not named, relay head custodian; stays in toolbox (G9).
- **Relaytest:** isolated trials, [README](../../toolbox/relaytest/README.md), [HOSTS](../../toolbox/relaytest/HOSTS.md), [test-place convention](../../docs/test-places.md);
  dev-cartan/dev-trajectory file ownership is in the README; live runs require the owning RUNBOOK's release; the daily cap is shared host-wide across groups.
  Majkee's test-login home never travels; each host signs in on its own.
- **Offline loop:** `relaytest-watch.service` in the relay-run worktree; dev-trajectory; transient, not reboot-persistent.
  See/status/stop/restart contract: `X3/_bus/100.dev-trajectory.return.md`; no runtime state is copied here.
- **Instructions:** source `~/ia-sync/`, guard `install-pkgs/maintenance/check-instructions.py`; germline engineer; combined limit 200, cuts need gavel and app-owned skills stay.
- **Private custody:** `~/.local/share/nablarva/` holds run evidence, custody, rescued cache and continuity builders;
  operator custody, relay head pointers; keep, never delete, never push. Run evidence holds run secrets: home has the working copy, office a custody copy.
  CACHE cards/backups are disposable reconstructions, not the retained builders/evidence.
- **Private-rsync:** `~/ia-sync/germline/programs/private-rsync/controller.md`; germline engineer; fresh explicit copy contract, vaults are edited on home only.
- **Write-once engine:** `~/ia-sync/_staging/private-copy/README.md`; harness-claude/germline engineer; staging is not deployment.
- **Continuity:** `~/reposoma/_cold-start/card/CS.relay-x-continuity.2026-12-02.md`; relay head; support files one at a time.
- **Provisional protocol:** `~/reposoma/raw.guides/bus/res/file-poke.md`; relay head custodian; frozen RUNBOOKs retain their retirement obligation.
- **Intervention rule:** >2 operator interventions in 50 consecutive routine pointers; next relay head; planned samples excluded, blank unknown.
  Rule/log: `2063f4b:.dev/session/relay-X2-research/raw/pokes.log.md` before p11; last owning log `X3/raw/pokes.log.md`.
- **Line constraints:** [flag](flag.md) L14 D4/D7: research sweep → PTY research → tracker draft, blind triangulation before a relay-architecture lock;
  Majkee owns canon. New routing bypasses neither; L20 separates observation, L21 requires each operation's release.
  Reserved PTY/tracker chapters keep their order and take the next free X numbers; VIST origin and stridulatrix naming are preserved.

<!-- STOP HERE -->
<!-- C: normal reading ends here; D is searched only for a named past question. -->

## Solved

<!-- D: dated closure/disposition pointers; append only after this reshape. -->
### Preserved receipts

Full pre-reshape text, every original Solved detail and private-custody resolver:
`nablarva@2063f4b:.dev/session/relay-X.ledger.md`. Private payload names are not reproduced here.

- **2026-11-19:** coordination development routed to relay; VIST remains observation/origin; `97b261c:.dev/session/vist-X0-helloWorld/raw/decision.shared-file-poke-relay.majkee.2026-11-19.md`.
- **2026-11-21:** VIST ledger absorbed; previous texts at `97b261c:.dev/session/{vist-X,relay-X}.ledger.md`; old VIST address retains its tombstone.
- **2026-11-21:** origin bed STOPPED; files/frozen gate retained, carry to X0; `2063f4b:.dev/session/vist-X0-helloWorld/STATUS.md`.
- **2026-11-21–22:** first relay X0 opened, then closed on GO; U01 capture search MISSING, export/door inventory/custody handed over;
  `2063f4b:.dev/session/relay-X0-carryover/STATUS.md`.
- **2026-11-21:** C04's eight packet-pinned inputs copied (35,090 bytes); pins matched; correctness/completeness unqualified;
  `2063f4b:.dev/session/relay-X0-carryover/scripts/c04-custody.py`; private manifest retains path/hash resolver.
- **2026-11-22:** whole capture folders copied (171 files, 264,228 bytes); eight pins agree; U01 working evidence retained, original completeness unqualified;
  `2063f4b:.dev/session/relay-X0-carryover/_bus/15.engineer.verdict.md`.
- **2026-11-23 / 26:** X1 evidence on home+office: first custody 250 files/1,350,078 bytes; chooser custody 169/5,538,087, including nine later tracker files outside packets;
  `2063f4b:.dev/session/relay-X1-probes/_bus/16.controller.return.md` and `raw/sidequest.controller.custody-copy-office-2.return.2026-11-26.md` in that same pinned bed.
- **2026-11-26:** X1 closed, four witnessed packets tried once, no door qualified/adopted; `2063f4b:.dev/session/relay-X1-probes/STATUS.md`.
- **2026-11-27:** X2 closed on GO: REFUSE → ADOPT → REINVENT; no architecture/build release; verdict with Erratum 1 at `2063f4b:.dev/session/relay-X2-research/research-verdict.md`.
- **2026-12-02:** X3 closed on GO (blocks 12/14); T0/T1/T2/both T2b passed, witnessed, corrections retained;
  `X3/STATUS.md`, `X3/runs.md`, `X3/raw/corrections.packet.2026-12-01.md`.
- **2026-12-04 preservation:** shared file-poke chapter/manifest and RUNBOOK carry-forward were already published, reposoma@ec1aae0; receipt in the pinned pre-reshape ledger above.
- **2026-12-02:** B1/F1 and late files landed (08787ff, 4c32979, cd0310b), including the terminology correction; `X3/_bus/100.dev-trajectory.return.md`.
- **2026-12-02:** office's blocking commit merged as-is (ia-sync@5ea7bea); germline deployment/old-task-box retirement completed on three hosts; harvest retained privately, P1–P3 dropped;
  `X3/_bus/81.codex-rag.return.md` Addendum 1, `X3/_bus/82.dev-trajectory.return.md`, `X3/_bus/83.germline-lead.return.md`.
- **2026-12-02:** run evidence has office custody (POINT 74); cache/continuity/sibling launchers then protected as 84 payload files; `X3/_bus/95.germline-lead.return.md`.
- **2026-12-02:** vaults collected/merged without unaccounted paths; 51 remote-only leaf paths retained, other hosts refilled from live home after tip untracking (reposoma@85db401 / 13c1be4);
  [flag L22′](flag.md) and the pre-reshape ledger preserve the migration receipt; historical state, not today's .hlm placement.
- **2026-12-02:** rsync page deployed, A4 private lists retained, A11 private modes and office custody completed; `X3/_bus/105.germline-lead.return.md`.
- **2026-12-02:** A2 guide/A3 staging committed; G7 fix rechecked PASS (ia-sync@6073f8e), no promotion; `X3/_bus/106.germline-lead.return.md`.
- **2026-12-02:** root AGENTS removed, rule 200 recorded, ASK A3 dropped; old measured totals not reproduced; `X3/_bus/97.audit2.return.md`.
- **2026-12-02:** eight watches/four tracker pairs found on home+office; G2 values synthetic; G8 aliases saved then removed;
  `X3/_bus/89.codex-rag.return.md`, `X3/_bus/108.dev-trajectory.return.md`, `X3/_bus/109.germline-lead.return.md`.
- **2026-12-02:** head's G3/G4 carry, G5 re-park (trigger fired), G6 sibling owner and G9 toolbox disposition recorded; `X3/handoff/03.forks.md`; not new gavels.
- **2026-12-04:** three stashes privately backed up/checked, then dropped, none left; `X3/_bus/113.controller.return.md`.
- **2026-12-04:** relay-tests fast-forwarded/pushed to 127d158; 377 offline tests OK, loop green at that check; `X3/_bus/114.controller.return.md`.
- **2026-12-04:** G11/T naming/privacy ruling settled (block 60); general research remains open; `X3/raw/decision.majkee.routes.2026-11-29.md`.
- **2026-12-04:** Majkee block 65 chooses one file, keeps nablarva's tracked .majkee public and excludes nablarva from G1.
  This new ruling is recorded from the head's current handoff/POINT 120, not attributed to the older X3 snapshot.
  Rejected shape comparison is preserved at `nablarva@66dab7b:.dev/session/relay-X.ledger.draft/`; its five files leave the working tree.

### Reserved question and counter preservation

The mailbox core/vendor-adapter/receipt idea and the untried Codex 0.172.0/tmux 3.7c key/paste/Enter question are historical proposals, not current version claims:
`2063f4b:.dev/session/relay-X2-research/raw/note.symmetry.codex-submit-and-wake.2026-11-26.md`, §3.
Return conditions remain the routine-pointer falsifier, tmux program-status support, Majkee's carrier decision, or his word; verdict §7/§10 above.
The pre-reshape ledger preserves the old X2/architecture/X3-through-p110 counter checkpoints; future totals remain only in the owning log.

### Ledger chronology (moved from frontmatter)

```yaml
updated: 2026-12-02 later (after-the-close work, blocks 38–44, carried under Open) · 2026-12-02 (`relay-X3-tests` closed: its row under Solved, its carried items under Open, its tools and private data under Standing) · 2026-11-29 (`relay-X3-tests` opened on Majkee's key K1; the reserved chapters take the next free numbers) · 2026-11-27 (relay X2 closed on Majkee's GO; what opens next and the intervention count carried under Open) · 2026-11-26 (entry under the reserved `relay-X3-pty`, on Majkee's direct word in relay-X2-research — the idea it is kept for and its return conditions; written 2026-11-26 23:44 UTC) · 2026-11-22 (relay X0 closed on Majkee's GO, relay X1 `relay-X1-probes` opened by him; origin bed stopped and closed by Majkee — moved to Solved; C04 custody entry added by the exec desk on his direct word; whole-folder custody entry added by the engineer) · 2026-11-21 (VIST line ledger merged in; reshaped to Open / Standing / Solved; first relay session row added; one prospective rule dropped in that step was restored after cartan's check, relay-X0-carryover cycle 06)
by: nablarva.cartan (2026-11-19 text) · myShell (claude, home) — merge on Majkee's direct request 2026-11-21 ·
  engineer (trajectory, claude, home) — session-open row for relay-X0-carryover, 2026-11-21; origin-bed STOP row, 2026-11-22 ·
  exec desk's Astrobley child (codex, home) — C04 custody entry, 2026-11-21, on Majkee's direct word ·
  lead of relay-X2-research (flight, claude 689d87d0, home) — the `relay-X3-pty` entry under Standing, 2026-11-26, on Majkee's direct word;
  the session-close rows, 2026-11-27; the session-open row for `relay-X3-tests` and the number note under Standing, 2026-11-29 ·
  head of relay-X3-tests (flight, claude 4983b4d5, home) — the session-close rows for `relay-X3-tests`, 2026-12-02
```
