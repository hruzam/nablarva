---
line: relay-X
kind: DRAFT comparison; pointers only; not adopted
authority: "Majkee decision blocks 46–47/53; adopt or migrate only on his word"
source: "nablarva@f237f585:.dev/session/relay-X.ledger.md; SHA-256 in D"
drafted_utc: "2026-12-02T13:03:23Z"
update: "at session open/close or Majkee request; STATUS owns doing-state"
read: "first ~80 lines; A for carry, B for property; stop at C unless past needed"
sectors:
  A: "rg -n '^- \\[ \\]' one-file.md"
  B: "sed -n '/^## B/,/^## C/p' one-file.md"
  C: "rg -n '^<!-- STOP HERE -->$' one-file.md"
  D: "sed -n '/^## D/,$p' one-file.md"
  inventory: "../relay-X.scripts.md"
  files: "rg --files ../relay-X3-tests/handoff"
search_cwd: "directory containing this candidate; recipes below are navigation, not automation"
---

# relay · line X · candidate

Draft only. The live [ledger](../relay-X.ledger.md) and its address remain unchanged. Choose one shape, never adopt both.
Locks: [flag](../flag.md); routing: [pulse](../pulse.md); doing-state: each bed's STATUS. A is carry, not dispatch.

## A · Open — carried obligations and decisions

These are pointers into the owning records, not another doing-state; STATUS wins. A named role below is carried responsibility, not a new
assignment.
- [ ] **A01 · Next testing scope:** T3, T4, T5, T6 and K3b remain unrun; scope/opening belongs to Majkee.
  [D1 / launcher](../relay-X3-tests/RUNBOOK.md), [testing map](../relay-X3-tests/handoff/05.testing-line-map.md).
- [ ] **A02 · Development queue:** Q1–Q13, including same-code T0, token reader, run lock and multihost gaps.
  [Queue](../relay-X3-tests/queue.md); next released scope owns selection.
- [ ] **A03 · Test login:** R1–R5 and the missing rebuild procedure await Majkee.
  [Proposal](../relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md).
- [ ] **A04 · Private-copy integration:** A9/B2 and per-row/host approval A10 remain distinct from vault rsync; no standing approval inferred.
  [Forks A/B](../relay-X3-tests/handoff/03.forks.md), [engine review](../relay-X3-tests/_bus/106.germline-lead.return.md);
  harness-claude / Majkee.
- [ ] **A05 · Instruction budget:** C1 cuts remain Majkee's gavel; the old 313/232 totals were not reproduced by audit2.
  [Audit §1](../relay-X3-tests/_bus/97.audit2.return.md); germline engineer.
- [ ] **A06 · Multihost instructions:** C2's claimed twin mismatch has an unverified source pointer; resolve from source before editing.
  [Forks C2](../relay-X3-tests/handoff/03.forks.md), [audit](../relay-X3-tests/_bus/97.audit2.return.md); germline engineer.
- [ ] **A07 · Scheduler guide:** C3 says the guide's office-only timer claim is stale. [Forks C3](../relay-X3-tests/handoff/03.forks.md);
  germline engineer, source is reposoma's scheduler guide.
- [ ] **A08 · File-watch documentation:** D4 asks for one bus-chapter pointer to the finite RETURN watch; adoption still needs its recorded
  word. [Forks D4](../relay-X3-tests/handoff/03.forks.md), [recipe](../../observations/relay-X3-tests.flight.2026-12-01.md).
- [ ] **A09 · Intervention counter:** the next relay head carries the field and the counting rule from the
  [poke log](../relay-X3-tests/raw/pokes.log.md); a blank stays unknown, planned samples stay excluded. See B for the threshold, D for the
  old checkpoint.
- [ ] **A10 · X1 remainder:** carried by the head into the next scope (G3), never released merely by belonging to the line.
  [Handoff §2](../relay-X1-probes/raw/handoff.successor-stage.2026-11-26.md), [forks G3](../relay-X3-tests/handoff/03.forks.md).
Includes X0 release-menu rows 8–19/U01, X0-U01…U06, the parked exit race, paper receiver contract, queue retention/release, a second message
at approval, stored allow rules, and interrupt/resume.
- [ ] **A11 · Provisional file-poke retirement debt:** the practice stays until a carrier is decided (head's G4 record); qualification,
  coverage and surviving references still need an appointed qualifying head. [G7 debt](../relay-X0-carryover/goals/G7.retire-file-poke.md),
  [forks G4](../relay-X3-tests/handoff/03.forks.md).
- [ ] **A12 · Link-check program [parked]:** its test-places trigger fired; the head re-parked it, not Majkee. A new trigger belongs to the
  next scope. [Forks G5](../relay-X3-tests/handoff/03.forks.md); no program authorized here.
- [ ] **A13 · Sibling launchers:** protection is complete; any move belongs to the session-window bed's head (G6), not this line's register.
  [Forks G6](../relay-X3-tests/handoff/03.forks.md), [custody](../relay-X3-tests/_bus/95.germline-lead.return.md).
- [ ] **A14 · Vault public history:** G1's count is evidence only; acceptance or rewriting belongs to Majkee.
  [Forks G1](../relay-X3-tests/handoff/03.forks.md), [audit §3](../relay-X3-tests/_bus/97.audit2.return.md). No history rewrite is
  proposed as an automatic cleanup.
- [ ] **A15 · Old core stashes:** G10 allows a list, not a drop; any disposition belongs to Majkee.
  [Forks G10](../relay-X3-tests/handoff/03.forks.md).
- [ ] **A16 · Public naming:** G11 and thread/session-identifier publication await Majkee; private helper paths and withheld values remain
  redacted meanwhile. [Forks G11](../relay-X3-tests/handoff/03.forks.md),
  [prediction limits](../relay-X3-tests/_bus/103.decisionRag.return.md).
- [ ] **A17 · Engine promotion:** G7's bounded audit passed after a fix; a staging commit is not deployment or approval to promote.
  [Review](../relay-X3-tests/_bus/106.germline-lead.return.md); Majkee.
- [ ] **A18 · Ledger adoption and guide location:** this E1 comparison is a draft; adopting a shape, migration, and any shared guide/template
  change await Majkee. [Comparison](README.md).

## B · Line property — signposts, not copied contracts

**B1 · Scripts first:** [scripts register](../relay-X.scripts.md) is the inventory of purposes, homes and dispositions.
It is a dated inventory; later facts supersede its snapshot: the two converter aliases were removed after a saved listing ([RETURN
109](../relay-X3-tests/_bus/109.germline-lead.return.md)). Do not edit that historical conclusion here.

**B2 · Tools:** pane-look is sourced in `~/ia-sync/germline/programs/pane-look/`, deployed in `~/.germline/programs/pane-look/`; read its
controller before a pane action.
`toolbox/panewake/` stays in toolbox (head's G9 record); `toolbox/relaytest/` is on core after B1.
[Current use](../../../toolbox/relaytest/README.md), [host setup](../../../toolbox/relaytest/HOSTS.md),
[test-place convention](../../../docs/test-places.md).

**B3 · Offline loop:** home, `relay-run` worktree, transient user unit `relaytest-watch.service`, owner dev-trajectory.
[RETURN 100](../relay-X3-tests/_bus/100.dev-trajectory.return.md) holds see/stop/restart commands and limitations; it replaces the old “dev
checkout, restarted by hand” ledger line.
Checked during this draft: service active/running, transient=yes, working directory `~/unikuklatrix/nablarva.wt/relay-run`. This is a dated
observation, not current authority.
The loop watches that checkout only, survives a pane/logout, not reboot; a new live-code hash still needs its own T0. No run is released by
this entry.

**B4 · Private custody:** keep, never delete, never push. Home run evidence has an office custody copy (POINT 74); per-file manifests stay
private.
Rescued cache, continuity builders and sibling launchers also have office copies: 84 payload files checked in
[RETURN 95](../relay-X3-tests/_bus/95.germline-lead.return.md). “Home only” is historical.
The eight watches and four tracker/chain pairs exist on home and office ([register](../relay-X.scripts.md),
[RETURN 89](../relay-X3-tests/_bus/89.codex-rag.return.md) ); the shallow crawl's “possibly lost” is superseded.
Test-login auth stays host-local; it never travels. CACHE cards/backups are disposable reconstructions; their bed-bound builders and run
evidence are private property, not disposable caches.

**B5 · Private transport:** L22′ in [flag](../flag.md) governs both vaults: out of Git at the tip, canonical edits on home; private copies
are not continuous sync.
Vault rsync is an operator-owned route, distinct from the allowlisted engine;
[release and deployment receipt](../relay-X3-tests/_bus/105.germline-lead.return.md), source controller
`~/ia-sync/germline/programs/private-rsync/controller.md`.
Registry approvals, host scope and engine promotion remain in A; a successful custody copy approves no future transfer. Pointer guide:
`~/reposoma/raw.guides/private-copy/GUIDE.md`; private filenames/helper paths are withheld.

**B6 · Instruction/deployment property:** ia-sync is the source; deployed germline is runtime. Its marker is provenance, not proof of byte
equality.
The instruction guard is `~/ia-sync/install-pkgs/maintenance/check-instructions.py`; combined limit 200 is in the recorded decision, not a
fresh measurement here. Keep the Codex app's installed skills.
[Audit 97](../relay-X3-tests/_bus/97.audit2.return.md) records the stale counts/marker caveat;
[office deploy receipt](../relay-X3-tests/_bus/81.codex-rag.return.md) Addendum 1 supersedes “office not yet”. No host work is assigned by
this wrapper.

**B7 · Continuity:** [handoff index](../relay-X3-tests/handoff/01.roster.md) and
`~/reposoma/_cold-start/card/CS.relay-x-continuity.2026-12-02.md` are entry/support pointers.
[Flag L9/L9′/L16](../flag.md) owns locks and homes; [pulse](../pulse.md) routes; an owning bed's STATUS is the sole doing-state. Closed
[X3 STATUS](../relay-X3-tests/STATUS.md) stays a closed record; this draft opens no bed.

**B8 · Line and protocol:** communication/coordination development follows relay; VIST remains the origin/observation approach under L20.
Implementation/activation/delivery/transport each require their own L21 release.
L14's reserved pty then tracker chapters retain order and take the next free X numbers; X3 was used by tests. Existing stridulatrix naming is
unchanged. [Naming decision](../relay-X1-probes/raw/decision.majkee.l14-names.2026-11-23.md).
Experimental routing does not bypass [flag L14 D4/D7](../flag.md): research sweep → PTY research → tracker draft;
blind triangulation precedes any relay-architecture lock. These preserve existing obligations, not new release gates.
The reserved pty idea is a vendor-neutral mailbox core plus vendor adapters and receipts; waking is unsolved. Its narrow key/paste/Enter
question is a historical 0.172.0/tmux 3.7c proposal, not a current version claim.
[Original answer](../relay-X2-research/raw/decision.majkee.brief-and-check.2026-11-26.md),
[untried side note §3](../relay-X2-research/raw/note.symmetry.codex-submit-and-wake.2026-11-26.md),
[verdict §7/§10 + Erratum 1](../relay-X2-research/research-verdict.md).
Return triggers remain: the routine-pointer falsifier (>2 interventions in 50, zeroed 2026-11-26), tmux program-status support, Majkee's
carrier decision, or his own word. This ledger records the existing rule; it measures none of those now.
Shared provisional practice lives in `~/reposoma/raw.guides/bus/res/file-poke.md`; frozen RUNBOOKs stay intact and carry retirement
obligations. A ledger entry never qualifies a door or authorizes typing.

**B9 · Custody tools and origin:** [C04 tool](../relay-X0-carryover/scripts/c04-custody.py),
[whole-folder tool](../relay-X0-carryover/scripts/capture-folders-custody.py); purposes/pins/limits stay in those contracts and D's
receipts.
[VIST origin](../vist-X0-helloWorld/STATUS.md) and
[agreed plan](../vist-X0-helloWorld/raw/plan.runbook-and-team.cartan-trajectory.2026-11-14.md) retain identity, frozen evidence and
documentary gate. No retrospective rename, move or reopening.
This wrapper owns no new session, component, transport, next action or gate verdict.

## C · Stop here

<!-- STOP HERE -->

## D · History — dated receipts, never a current queue

Draft import from the original ledger at `nablarva@f237f5859dff7ae5a094746689518c5962594f48:.dev/session/relay-X.ledger.md`.
Source SHA-256 `1f32210edea63b622893070651732949f70cb570b8812a39f3b830e4f3c2b5c8`; 254 logical lines (POINT 110 said 252).
The original Solved entries below are retained with rebased links and one private folder name redacted; no qualification is widened.
If adopted, append later completions here; do not rewrite old receipts as current facts.

### Post-close completions that were still Open in the original

- [x] **B1/F1:** relaytest merge `08787ff` and late files `cd0310b` landed on core; the test-place convention `4c32979` is promoted.
  [RETURN 100](../relay-X3-tests/_bus/100.dev-trajectory.return.md), [forks B1/F1](../relay-X3-tests/handoff/03.forks.md).
- [x] **Loop property corrected:** the offline loop is a transient user unit in relay-run, owner dev-trajectory; its initial 377-test results
  and limits are in [RETURN 100](../relay-X3-tests/_bus/100.dev-trajectory.return.md). The old dev-checkout/restarted-by-hand wording is
  superseded, not erased from old receipts.
- [x] **Germline office block resolved:** Majkee's office commit `22dbf62` was merged as-is into ia-sync `5ea7bea`; the old “office not yet”
  row is history. [RETURN 81 Addendum 1](../relay-X3-tests/_bus/81.codex-rag.return.md),
  [RETURN 83](../relay-X3-tests/_bus/83.germline-lead.return.md).
- [x] **Private protection:** run evidence copied to office (POINT 74); rescued cache/continuity/sibling launchers then copied as 84 payload
  files, all checksums OK. [RETURN 95](../relay-X3-tests/_bus/95.germline-lead.return.md). A standing transport mechanism remains separate.
- [x] **L22′ migration:** three hosts collected, per-file merge with home winning, 0 conflicts/unaccounted and 51 remote-only leaf paths
  retained; home live vaults refilled office/monitor after untracking at the tip (reposoma `85db401`, nablarva `13c1be4` ).
  [Flag L22′](../flag.md); private evidence stays outside Git. Public history is still A14.
- [x] **A1/A4–A8/A11:** rsync controller released/deployed to three hosts (`328953c`); differences list kept private; link/registry
  alternatives moot for vaults; both vault rows operator-only; decisionRag's two assigned folders tightened and copied to office.
  [RETURN 105](../relay-X3-tests/_bus/105.germline-lead.return.md). No engine promotion.
- [x] **A2/A3/G7:** pointer guide committed (`e3794c7`); staging engine committed (`d31dfc6`), then audit fix rechecked PASS and staged at
  `6073f8e`. [Forks A2/A3](../relay-X3-tests/handoff/03.forks.md), [RETURN 106](../relay-X3-tests/_bus/106.germline-lead.return.md).
  Promotion remains A17.
- [x] **Old task box:** wiring retired on all three hosts; folder/harvest kept private; harvest placements P1–P3 dropped for Majkee to sort.
  [RETURN 82](../relay-X3-tests/_bus/82.dev-trajectory.return.md), [forks Done/Dropped](../relay-X3-tests/handoff/03.forks.md).
- [x] **Instructions:** home-root AGENTS removed; 200 combined-line rule recorded; ASK A3 dropped. The old 313/232 measurements were not
  reproduced; C1/C2/C3 remain A05–A07. [Audit 97](../relay-X3-tests/_bus/97.audit2.return.md).
- [x] **Samplers recovered:** today's register/office check found all eight watches and four tracker/chain variants on both hosts.
  [Register](../relay-X.scripts.md), [RETURN 89](../relay-X3-tests/_bus/89.codex-rag.return.md). “Possibly lost” was a shallow-search
  result.
- [x] **G2:** the two flagged strings are synthetic test identifiers; no run value was found in that return and nothing was rotated.
  [Author's RETURN 108](../relay-X3-tests/_bus/108.dev-trajectory.return.md); no value reproduced here.
- [x] **G8:** two dangling converter aliases saved as a private two-line listing, then removed; target contents were never deleted.
  [RETURN 109](../relay-X3-tests/_bus/109.germline-lead.return.md). Register rows 47–48 remain the earlier inventory.
- [x] **Head's administrative carry decisions, not new gavels:** G3 next-scope carry; G4 provisional practice stays; G5 trigger
  fired/re-parked; G6 sibling owner pointer; G9 panewake stays in toolbox. [Forks G](../relay-X3-tests/handoff/03.forks.md). The underlying
  open obligations remain in A where applicable.
- [x] **Old counter checkpoint only:** X2 closed at 7 routine pointers/no intervention; 2026-11-29 reached 10; the architecture bed reached 13
  at p06. The original ledger counted X3 through p110: yes 1 (p17), conditional 1 (p21), blank 2 (p08/p11); p76–p110 all no; p103 was not
  sent. The falsifier was not reached at that checkpoint. [Source log](../relay-X3-tests/raw/pokes.log.md); A09 carries future counting.
- [x] **Late commit wording retired from property:** the old ledger's “untracked/uncommitted” batch was a dated work list. Later commit
  receipts and the owning STATUS carry each batch, not a standing ledger claim. No new pending file list is asserted here.

### Original completed history

- [x] relay X3 `relay-X3-tests` closed, 2026-12-02 (Majkee: "this work is Ok, we can close session from this side",
[decision block 14](../relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md) ). T0, T1, T2 and both halves of T2b passed,
witnessed ([runs](../relay-X3-tests/runs.md); [corrections](../relay-X3-tests/raw/corrections.packet.2026-12-01.md) ); his GO on the
packet is decision block 12 · [STATUS](../relay-X3-tests/STATUS.md) ·
[process record](../../observations/relay-X3-tests.flight.2026-12-01.md) · closing commit after nablarva@48630fa
- [x] Routing split decided: future communication/coordination development follows relay; VIST keeps observation ·
[decision](../vist-X0-helloWorld/raw/decision.shared-file-poke-relay.majkee.2026-11-19.md) · nablarva@97b261c
- [x] Shared file-poke chapter/manifest and RUNBOOK guide/template carry-forward published · reposoma@ec1aae0
- [x] Origin bed `vist-X0-helloWorld` (VIST X0, not a relay session) — STOPPED by Majkee 2026-11-21; closed record, left in place;
all its material and open cases carried to `relay-X0-carryover` ·
[decision](../vist-X0-helloWorld/raw/decision.majkee.stop-and-carry.2026-11-21.md) · [STATUS](../vist-X0-helloWorld/STATUS.md)
- [x] relay X0 `relay-X0-carryover` closed on Majkee's GO, 2026-11-22 — export checked, door inventory on paper, U01's search of the
trial captures MISSING, both capture folders in custody, handoff accepted ·
[decision](../relay-X0-carryover/raw/decision.majkee.walkthrough-3.2026-11-22.md) · [STATUS](../relay-X0-carryover/STATUS.md)
- [x] First relay-line session opened: `relay-X0-carryover` (Majkee 2026-11-21) ·
[decision](../relay-X0-carryover/raw/decision.majkee.open-bed.2026-11-21.md) — replaces the former Open item "next session … not opened"
- [x] VIST line ledger merged into this one (Majkee 2026-11-21) · previous texts: `git show 97b261c:.dev/session/vist-X.ledger.md`
and `git show 97b261c:.dev/session/relay-X.ledger.md`

- [x] C04 custody — Majkee T2, 2026-11-21, carried out by exec's Astrobley child on home (`hruzam`).
[Verbatim decision](../relay-X0-carryover/raw/decision.majkee.walkthrough.2026-11-21.md#t2--the-c04-inputs-in-tmp).
Purpose is to preserve the eight packet-pinned inputs across loss of `/tmp`, with their source paths accounted for.
Private root `/home/hruzam/.local/share/nablarva/custody/c04-2026-11-21/`; `MANIFEST.json` there maps originals to copies
and records before/after sizes and SHA-256. All eight matched the frozen pins, totaling 35,090 bytes; directories 0700, files 0600.
Original `/tmp` inputs remain in place. Content correctness and capture completeness remain unqualified.
Historical path resolver `~/ia-sync/.dev/records/vist/2026-11-14/MANIFEST.json`; frozen pin source is recorded in the custody manifest.
[Local custody tool](../relay-X0-carryover/scripts/c04-custody.py) uses Python 3 stdlib. Run `python3 <tool> import <new-private-folder>`
to harvest the original inputs, or `python3 <tool> export <custody-root> <new-private-restore-folder>` to restore the same relative
paths. It checks frozen sizes/hashes, refuses existing destinations and Git worktrees, and writes a manifest last.
Each restore creates another private copy under the operator's custody; captures and manifests stay host-local, outside Git.

- [x] Whole capture folders in custody — Majkee walkthrough 2, S2, 2026-11-22; copied by the controller (cartan) on home (`hruzam`)
with a script written by the engineer and reviewed by him.
[Decision](../relay-X0-carryover/raw/decision.majkee.walkthrough-2.2026-11-22.md) ·
[check](../relay-X0-carryover/_bus/15.engineer.verdict.md).
Purpose is to keep the evidence under the U01 result (MISSING) and the C10 help frames across loss of `/tmp`.
Private root `/home/hruzam/.local/share/nablarva/custody/vc08-full-2026-11-22/`; `MANIFEST.json` there lists every file with
its size, SHA-256 before and after, and capture time. Both folders whole — 171 files, 264,228 bytes; folders 0700, files 0600;
modification times kept. The eight pinned inputs in it are byte-equal to the C04 custody copy above.
Original `/tmp` folders remain in place. Content correctness and completeness of the original capture remain unqualified.
[Tool](../relay-X0-carryover/scripts/capture-folders-custody.py) — `python3 <tool> <new-private-folder>`; it refuses an existing
destination, a Git worktree and any symlink in a source. The U01 working files (helpers' crawl reports, the selector's table, the
auditor's blind labels) are beside it in `custody/u01-2026-11-22/`, also private.
- [x] relay X1 `relay-X1-probes` closed on Majkee's word, 2026-11-26 — four witnessed probe packets, each with his GO:
[packet 1](../relay-X1-probes/packet.md) (A, B) · [packet 2](../relay-X1-probes/packet-2.md) (C1, C2) ·
[packet 3](../relay-X1-probes/packet-3.md) (D1) · [packet 4](../relay-X1-probes/packet-4.md) (E1, E2, E3). Every row stands as
tried once; the packets qualify no door and adopt nothing. Closed for the record and left tracked: its files are read by path ·
[decision](../relay-X1-probes/raw/decision.majkee.close.2026-11-26.md) ·
[handoff](../relay-X1-probes/raw/handoff.successor-stage.2026-11-26.md) ·
[STATUS](../relay-X1-probes/STATUS.md) · [process record](../../observations/relay-X1-probes.flight.2026-11-26.md)
- [x] relay X2 `relay-X2-research` closed on Majkee's GO, 2026-11-27 — the L14 D4 research gate. Verdict accepted:
**REFUSE** first (the relay program as scoped on 2026-09-30 does not open now), then ADOPT, then REINVENT; it locks no
architecture and releases no build. `relay-X3-pty` stays reserved and not closed for good (Standing, above).
[Verdict](../relay-X2-research/research-verdict.md) with Erratum 1 — the version set against the blind answer is commit
14e40b0 · [differences against the blind answer](../relay-X2-research/raw/differences.verdict-vs-blind-answer.lead.2026-11-27.md) ·
[decision](../relay-X2-research/raw/decision.majkee.gate.2026-11-27.md) · [STATUS](../relay-X2-research/STATUS.md) ·
[process record](../../observations/relay-X2-research.flight.2026-11-27.md). Closed for the record and left tracked: its
files are read by path.
- [x] Private evidence of `relay-X1-probes` on two hosts — Majkee, gate 2 (G6) and gate 3 (H4), 2026-11-23; copied by the
controller (cartan) from home (`hruzam`) to office (`hruzam-120922`) over the tailnet by SSH.
[Gate 2](../relay-X1-probes/raw/decision.majkee.gate-2.2026-11-23.md) ·
[gate 3](../relay-X1-probes/raw/decision.majkee.gate-3.2026-11-23.md) ·
[snapshot](../relay-X1-probes/raw/sidequest.controller.custody-copy-office.return.2026-11-23.md) ·
[last pass](../relay-X1-probes/_bus/16.controller.return.md).
Private root on both hosts `/home/hruzam/.local/share/nablarva/custody/x1-probes-2026-11-22/` — the observer's notes, watches and
captures of observations A, B, C1 and C2, the receipt copies, the lead's call outputs, the tracker's script and logs. 250 files,
1,350,078 bytes on each host; every SHA-256 equal at the last pass (2026-11-23, about 19:05 UTC, the controller's check); folders
0700, files 0600; outside Git. It is the evidence under [packet 1](../relay-X1-probes/packet.md) and
[packet 2](../relay-X1-probes/packet-2.md); the packets qualify nothing.
- [x] Private evidence of the chooser tests of `relay-X1-probes` on two hosts — Majkee, gate 3 (H4) and his GO on the fourth
packet, 2026-11-23; copied by the controller (cartan) from home (`hruzam`) to office (`hruzam-120922`) over the tailnet by SSH.
[Gate 3](../relay-X1-probes/raw/decision.majkee.gate-3.2026-11-23.md) ·
[gate 5](../relay-X1-probes/raw/decision.majkee.gate-5.2026-11-23.md) ·
[the copy](../relay-X1-probes/_bus/28.controller.return.md) ·
[second pass, 2026-11-26](../relay-X1-probes/raw/sidequest.controller.custody-copy-office-2.return.2026-11-26.md).
Private root on both hosts `/home/hruzam/.local/share/nablarva/custody/x1-chooser-2026-11-23/` — the observer's notes, watches and
captures of rows D1, E1, E2 and E3, the receipt copies, the lead's call outputs, the tracker's folder; since 2026-11-26 also a private tracker
folder (see its custody manifest), nine files
of a later tracker run that the lead did not order and has not read — outside the packets. 169 files, 5,538,087 bytes
on each host; every SHA-256 equal at the second pass (2026-11-26, the controller's check, on myShell's request and Majkee's word); folders
0700, files 0600;
outside Git. It is the evidence under [packet 3](../relay-X1-probes/packet-3.md) and [packet 4](../relay-X1-probes/packet-4.md); the
packets qualify nothing.
