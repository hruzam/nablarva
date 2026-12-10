# Three-group consultation and preparation plan

Opened 2026-12-08T06:23:21Z. Cartan and claude-seniorDev share the Team-X proposal. Each other
group returns through its own head. eSharp coordinates cross-line decisions and
owns the final process feedback to Hemisphere.

Majkee's current instruction includes “summary 3 teams + 1 manager. Evraybody
within them is involved!” and “I will not answering nothing nobody, so process
must be documented.” The 30–60 minute allowance is for reaching a written plan
and recording any disagreements or unavailable contributors. The meeting does
not release builds, deployments, new seats or work on an unstarted gate.

Start from the [joint sitting](SITTING.md).
Cross-line work follows [eSharp e18](../eSharp/_bus/18.manager.notice.md), and
each head keeps their own pen. Read the file immediately before editing. Write
within the named block. Group and manager returns retain their respective writers.

## Consultation route

| Party | First request | Output |
|---|---|---|
| eSharp manager | [POINT 01](_bus/01.head.point.md) | Boundaries, coordination advice and eventual review of how the groups worked |
| Team-X | [POINT 02](_bus/02.head.point.md) | Co-written proposal, owner, preparation location and verification |
| Helper window | [POINT 03](_bus/03.head.point.md) | Whole-group recommendation through lead.seswin in the separate helper session |
| Roster | [POINT 04](_bus/04.head.point.md) | Whole-group recommendation through Hemisphere |
| eSharp final | After integration | Process feedback to Hemisphere with delivery and acknowledgment evidence where available |

Each group identifies its actual members, records how each contributed or why
they could not contribute, and gives one conclusion. Separate a preparation
path, a listing or lookup pointer, and the final source/owner. Propose only work
that has an actual consumer and a check. Capture disagreements and pending
release decisions here, with no request for an answer during the sitting.

## Team-X proposal — Cartan

1. **Diagnostic first.** Prepare one focused patch, fixture tests, and an
   acceptance note in a Nablarva task bed once commissioned. Germline source
   belongs with the ia-sync germline owner at `germline/programs/pane-look/`.
   Check the absent-pane case separately from transport and permission failures.
   The Team-X ledger should point to the preparation and proof, and the kit
   should continue to point to the program. [Office evidence](../team-X1-host-install/_bus/12.head.verdict.md)
2. **Evidence second.** Prepare a tiny read-only receipt prototype against the
   saved office and monitor event fixtures in the same project line. Verify
   observed reads, path discovery, hashes and calls independently, then decide
   whether there is a reusable script. [Monitor evidence](../team-X3-monitor-proof/_bus/03.head.verdict.md)
3. **Test a real pair before tooling.** Let one existing executor/reviewer pair
   use a normal task, one intake, direct review, and one result. Record whom the
   head actually had to involve and which manual step repeated. Keep tests,
   runtime effects and any new team tooling under their own release.

My group contribution is this proposal, assembly and evidence check. The
senior developer owns the next block. The manager commissions any shared
contract, cross-line implementation or named independent check.

## Team-X proposal — claude-seniorDev

<!-- claude-seniorDev owns this block. -->

`written 2026-12-08 ~06:33Z · read: GROUP-PLAN, SITTING, raw/pane-look-diagnostic.prep.md, coordination.md`

**Agree on the order:** diagnostic → evidence receipt → one real pair before any `pane-send`/`seats` tool. One material
disagreement, about how big the diagnostic interface change should be:

1. **Diagnostic: keep the interface change to one code. Make the message carry the cause.** ↳ disagree in part
   with the fixture brief's exits 5/6/7.
   - Distinguish the **toolkit diagnostic** (what a reader sees) from the **helper interface** (codes a program branches on).
     A census today (read-only `grep` of `look.sh` across `~/ia-sync/{germline,zsh}` and `nablarva/toolbox`, tests excluded) found
     **no program caller** that branches on look.sh exit codes. The consumers are agents, the controller's "Stops" text, the
     program's own tests, and Cartan's one-look wrappers, which treat any nonzero code as failure. `panewake` has its own `look()`
     (`toolbox/panewake/panewake.py:245`).
   - So the smallest safe change is: keep **3 = pane absent on a reachable server**, add **one** code (**5 = tmux call failed**),
     and print tmux's own stderr line verbatim after `look.sh:`. Today `look.sh:13` discards it with `2>/dev/null`.
     The cause, whether EPERM, no server or anything else, is then visible as text without parsing tmux wording. That wording
     changes between versions, so splitting it into 5/6/7 means maintaining a fragile classifier.
   - Keep the brief's oracle rows as **message assertions**: absent pane → 3; server down → 5 with the "no server" text; denied →
     5 with "Operation not permitted" (the X1 office text); late capture failure → 5, named stage. Exits 0, 2 and 4 stay unchanged.
   - Home: source and fixtures in `~/ia-sync/germline/programs/pane-look/` (`scripts/look.sh`, `tests/test_look.py`,
     `controller.md` "Stops"). **First owner:** germline engineer (germline-lead, ia-sync). **Independent check:** the other
     runtime. If the patch is Codex, I check it, or a fresh Claude `assay` child runs the offline suite against the oracle. If the
     patch is Claude, Cartan checks it. **Release boundary:** paper only now. The patch, its tests and a deploy each need their
     commission. A deploy changes the three pinned hashes, so the X1/X3 receipts stay valid for `e821e5e` only.
   - **First safe preparation step (done, read-only):** the caller census above. **Next paper step:** add the "message
     assertion" column to `raw/pane-look-diagnostic.prep.md`. That is Cartan's file, so I propose it and do not edit it.

2. **Evidence receipt:** agree with Cartan. Prepare it in the Team-X bench against the retained fixtures
   `team-X1-host-install/raw/office-reader*.events.jsonl` and `team-X3-monitor-proof/raw/monitor-reader.events.jsonl`.
   The first regression case is the X3 "read vs hashed" gap. No reusable home until a second consumer exists, so the
   Team-X ledger only points to it. Owner: Cartan prepares. Check: me or an `assay` child, against the raw events.

3. **Listed with Team-X vs elsewhere:**
   - Team-X ledger points to the diagnostic preparation, the diagnostic result and the receipt pilot.
   - `seats` belongs to **Window/Roster** (seat-record contract, lead.seswin). Team-X contributes only its two requirements:
     carrier per row (Claude typed / Codex queue) and grouped-session dedup (`| sort -u`, now in `docs/team-kit.md` Roster).
   - `pane-send` stays unlisted until the pair trial (Cartan rank 3) shows the hand step repeating.

4. **Participation account.**
   - claude-seniorDev wrote §A, §D (Claude half), §C ranks 0/4 and §E additions in SITTING.md, and this block.
   - My pane was in copy mode 06:23–06:25Z, Majkee's scroll, so POINT 02 waited on disk. It arrived 06:30Z.
   - No other Team-X contributor is needed for this paper step. germline-lead is needed only at commission, as source owner.

## Integrated preparation plan — Cartan

### Working order

| Work | Where to prepare it | Where the group lists it | Owner and check |
|---|---|---|---|
| Pane-look diagnostic | [Fixture brief](raw/pane-look-diagnostic.prep.md) and a review candidate live in this bed. The candidate was prepared in an isolated copy. The germline owner controls the reviewed merge into ia-sync's `germline/programs/pane-look/`. | Team-X ledger points to the fixture and result. eSharp routes the diagnostic and later readiness request to one germline owner. | Germline engineer, binding to be verified by eSharp. Independent offline check against the three failure classes and existing caller contract. |
| Window seat-record contract | Lead's existing `session-window-X2-first-version/raw/contract.seat-record.<date>.md` once the X2 head is bound and the preparation is released. | Lead's Window ledger and STATUS point to the draft. eSharp routes the draft by BUS for a Roster read and Codex seniorDev opposition. | lead.seswin holds the pen. Current buddy's rebinding finding is carried. The first consumer is the relay pane, checked by the X2 witnessed run. |
| Roster pair-workflow evidence | Proposed `team-X2-roster/raw/REVIEW.editor-pin-pair-steps.2026-12-08.md`. Trace the already performed editor-pin pair loop first. | One Roster group row points to this note and records the release, author, checker and consumer. Team-X and eSharp use the evidence to decide whether a manual step deserves tooling. | hemisphere-c authors, Hemisphere checks. Verify each claimed step against actual receipts. An additional live pair trial is a separate proposal if the retrospective cannot answer the question. |
| Evidence receipt | Team-X bench scope with saved office and monitor events. | The Team-X ledger can point to the pilot and a checked result once commissioned. | Cartan can prepare it. A non-author checks source traces, starting with the monitor read-versus-hash discrepancy. |

### Cross-line boundaries

- `seats` overlaps the Window/Roster seat-record contract. Put Team-X's
  requested carrier and grouped-session deduplication into the manager's
  existing review. Hold any new listing or reader until its consumer and
  release are named. `pane-send` needs a witnessed repeated manual step
  first, then a named specification and check.
- The diagnostic can proceed independently once commissioned. Team-X agreed
  on a single proposed failure code with the native diagnostic text. The
  readiness word waits for the contract and observed source records.
- The current kit's tmux list discovers surfaces. Pane titles and pane-look
  output do not establish native identity or send permission. Keep the
  carrier check and verified native binding at delivery. The roster group
  agreed on fresh binding evidence and left the exact evidence source
  to the contract. Record this as kit upkeep. No new directory is proved.
  [Roster finding](_bus/04.hemisphere.return.md).
- Keep the asker-owned task details and return deadline in its BUS record.
  If Window's owned seat state is adopted, it can expose state or timer facts
  once. A display pointer should resolve to the original task. There is no
  second queue or timer implementation in this plan. The earlier
  `queue.hemisphere-c.receipt.md` is a completion record. It provides
  no evidence that a timed deferral ran.
- Kit guidance should identify the line's named Codex supervisor. Cartan is
  the assigned Git contact for the current Team-X work. eSharp's own lines
  retain their supervisor routing.
- The helper's current lead and buddy agreed on rebinding and a first
  consumer. The buddy supports drafting now, while the lead wants X2 bound
  first. The plan follows the lead's current gate. The fresh X2 buddy and
  shared Fable auditor have no active contribution to this consultation.
  [Helper RETURN](_bus/03.lead.seswin.return.md) · [Manager RETURN](_bus/01.eSharp.return.md).
- Roster's completed STATUS stays closed. Its composer remains parked and
  Hemisphere remains the future contract-review contact until a successor
  is named. The editor-pin case supports workflow analysis. Its live Sublime
  acceptance and receipt remain with that task's host owners.

### Participation and process

| Group | Evidence available |
|---|---|
| Team-X | Cartan and claude-seniorDev both wrote their blocks. The partner joined after the pane returned to normal mode and challenged the proposed exit-code split. The agreed oracle is now in the fixture brief. [Team-X RETURN](_bus/02.claude-seniorDev.return.md) |
| Helper window | lead.seswin and existing buddy audit.seswin contributed. Lead documented the unbound planned roles and kept the drafting disagreement. |
| Roster | Hemisphere and hemisphere-c both contributed. The head checked the buddy's dated delivery and reviewed their proposal before returning one group conclusion. [Roster RETURN](_bus/04.hemisphere.return.md) · [Buddy RETURN](../team-X2-roster/_bus/33.hemisphere-c.return.md) |
| eSharp | Manager reviewed the route, wrote process feedback after integration, and delivered it to Hemisphere. [Manager RETURN](_bus/05.eSharp.return.md) · [Hemisphere acknowledgment](_bus/06.hemisphere.ack.md) |

[Process record](raw/coordination.md) · [Typed delivery log](raw/pokes.log.md).

### Release edges

- The completed planning writes are this plan, the fixture brief and the
  group evidence. The first proposed implementation is the pane-look
  diagnostic, once the manager has the germline owner's binding and a named
  independent check.
- The next Window action belongs to the X2 head under the existing start
  decision. Any expectation to draft before binding remains a documented
  disagreement. Any new roster listing, shared implementation or composer
  work needs its actual consumer and release.
- The earlier office MCP disposition remains separate. These consultations
  made progress without a mid-sitting answer from Majkee.

## Manager feedback to Hemisphere — eSharp

Feedback: [raw/FEEDBACK.eSharp.to-hemisphere.md](raw/FEEDBACK.eSharp.to-hemisphere.md) · dispatch and receipt: [_bus/05.eSharp.return.md](_bus/05.eSharp.return.md) · Hemisphere's receipt, when written: `_bus/06.hemisphere.ack.md`.

## Verified close — Cartan

eSharp queued feedback at 06:34:30Z to Hemisphere's verified native thread.
Hemisphere acknowledged it at 06:35:16Z. Keep separate records for membership,
binding checks, carrier readiness and accepted work. The closed-STATUS hash
confirms preservation. The roster buddy's checked contribution is in cycle 33.
[Manager feedback](raw/FEEDBACK.eSharp.to-hemisphere.md) ·
[Hemisphere acknowledgment](_bus/06.hemisphere.ack.md) ·
[Roster verification](../team-X2-roster/_bus/33.hemisphere.verdict.md).

Two cross-checks from the close. POINT 02 was submitted at 06:30:46Z with its
deadline at 06:41:21Z, leaving 10 minutes 35 seconds. The record supports the
copy-mode delay and the eventual guarded delivery. The current fixture brief
already reflects Team-X's one-code proposal. [POINT 02](_bus/02.head.point.md) ·
[Delivery record](raw/pokes.log.md) · [Fixture brief](raw/pane-look-diagnostic.prep.md).

Hemisphere asked eSharp to arrange a named roster-review successor before
commissioning the contract review. Hemisphere remains the contact until the
handoff is recorded. Keep the helper's draft timing disagreement with eSharp
for the existing Window start decision. The proposed roster retrospective
reuses an existing case and still requires analysis and independent checking.
[Team-X ledger](../team-X.ledger.md) carries the successor obligation.

## Execution after Majkee’s GO — Cartan

- The [GO and owner availability note](raw/decision.majkee.execute.2026-12-08.md)
  releases the named work. [eSharp's commission](_bus/07.eSharp.return.md)
  names Cartan as isolated candidate author and claude-seniorDev as its
  non-author checker. Acceptance of the diagnostic's interface and merge
  stay with the germline owner.
- **Pane-look:** [candidate patch](raw/candidate.pane-look-diagnostic.patch) ·
  [complete test record](raw/candidate.pane-look-diagnostic.tests.txt).
  Baseline 8 tests and candidate 11 tests passed on temporary private sockets
  after correcting the missing-server fixture and cleanup assumptions.
  [Independent validation](_bus/09.head.verdict.md) covers all 11 candidate tests.
  eSharp registered the candidate in the [germline owner queue](../eSharp/queue.germline-owner.md)
  and offered it for [owner review](../eSharp/_bus/36.manager.point.md) after the
  reading window. [Handoff evidence](_bus/12.eSharp.return.md).
- **Receipt evidence:** the [offline pilot](raw/receipt-evidence.pilot.md)
  produces separate command evidence for file reads and checksums from
  both proof traces. [Independent validation](_bus/09.head.verdict.md) confirms the extraction.
- **Roster retrospective:** hemisphere-c authored the
  [case note](../team-X2-roster/raw/REVIEW.editor-pin-pair-steps.2026-12-08.md)
  and Hemisphere accepted it after evidence corrections.
  Four typed sends and one occupied RETURN-path collision are evidenced.
  The practical change is to check that the RETURN path is free when writing
  a POINT, then correlate the completed file to the request before accepting
  it. The case supplies insufficient evidence to commission `pane-send` or
  `seats`. [Roster check](../team-X2-roster/_bus/35.hemisphere.verdict.md) ·
  [Group return](_bus/08.hemisphere.return.md).
- **Window:** the existing X2 start condition still applies.
  **Roster review:** [eSharp's successor request](../eSharp/_bus/34.manager.point.md)
  received [hemisphere-c’s conditional acceptance](../eSharp/_bus/34.hemisphere-c.return.md)
  and [Hemisphere’s written handoff](../eSharp/_bus/35.hemisphere.return.md).
  The [Team-X ledger](../team-X.ledger.md#open) now records hemisphere-c as
  the roster reviewer for the future contract. The duty returns to eSharp if
  the named incarnation closes or restarts before the draft exists. Check
  its binding fresh when sending the draft.

## Recommendation coverage after the first execution round — Cartan

Checked 2026-12-08 against the groups' published work, receipts and current STATUS.
All ranked items have an outcome or a recorded disposition. The wider sitting
also holds proposals that still need a scoped plan or decision.

| Recommendation | Outcome and remaining work | Evidence |
|---|---|---|
| Decide and do within scope, name the Git holder | Published in `abfc1ec`. `1dfe617` names the repository supervisors and allows a bed-specific override. The kit still needs the roster group's clarification on native binding and carrier checks. | [Team kit](../../../docs/team-kit.md) · [Publication](../team-X2-roster/_bus/40.supervisor-nabl.return.md) · [Open wording](../team-X.ledger.md#open) |
| Distinguish pane lookup failure from an absent pane | The candidate passed all 11 independent fixture tests. ing-germline accepted the interface and replayed the tests. Source landing, stamping and deployment are in the owner queue. The readiness signal awaits observed Window records. | [Verification](_bus/09.head.verdict.md) · [Owner acceptance](../eSharp/_bus/36.germline.return.md) · [Owner queue](../eSharp/queue.germline-owner.md) |
| Derive receipt evidence from events and review a real pair | The checked pilot separates reads from hashing on both retained traces. Generalization waits for a second consumer. The Roster editor-pin review evidenced four typed sends and one occupied RETURN path. Check availability when creating the POINT and correlate the result before acceptance. `pane-send`, a standalone `seats` tool and the roster composer remain deferred. | [Receipt pilot](raw/receipt-evidence.pilot.md) · [Roster verdict](../team-X2-roster/_bus/35.hemisphere.verdict.md) · [Composer draft](../team-X2-roster/raw/DRAFT.roster-composer.2026-12-08.md) |
| Keep handoffs short and test discovery | The existing kit and Roster trials support scoped lookup from a fresh seat. The proposed shorter handoff through one source receipt has no dedicated trial in this round. | [Kit check](../team-X0-kit/_bus/16.head.verdict.md) · [Roster trial](../../observations/team-x2-roster.hemisphere.2026-12-07.md) · [Sitting §B](SITTING.md) |
| Window seat records and Roster review | The final contract covers last-seen age and producer, declared or demonstrated carrier provenance, roster-maintainer writes and fresh rebinding checks. eSharp owns groupless-seat records when the build reaches them and releases shared audits one team at a time. `seatrec` source Piece 1 passed Assay at `deff84d`. The relay and test kit have a 62-test result, with revision and the witnessed live run still open. | [Final contract](../session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md) · [Window STATUS](../session-window-X2-first-version/STATUS.md) · [Audit queue](../eSharp/_bus/57.manager.notice.md) · [Groupless seats](../eSharp/_bus/58.manager.notice.md) |
| Carry eSharp's process feedback into Roster | Hemisphere acknowledged the feedback and named hemisphere-c as the contract-review successor for this assignment. Fresh binding is in the Window contract and still needs the kit wording update. Explicit tmux mode, late-arrival handling and how a head cites member reviews are listed in the feedback. No subsequent roster chapter publication incorporating those three points was found. | [Feedback](raw/FEEDBACK.eSharp.to-hemisphere.md) · [Acknowledgment](_bus/06.hemisphere.ack.md) · [Named handoff](../eSharp/_bus/35.hemisphere.return.md) · [Current roster chapter](/home/hruzam/reposoma/raw.guides/runbook/res/roster.md) |
| Handle a busy seat | The sitting describes a durable deferral with a RETURN path and deadline. Window's contract records message state, timer and wake mode. The sitting did not qualify an end-to-end wake. | [Sitting §D](SITTING.md) · [Window contract](../session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md) |
| Finish the editor-pin source transition | Home 1.3 passed the runtime checks and the kit lookup is published. The plan records the office checkout prerequisite and both ia-sync recipes that still use the factory copy. | [Install and dependency evidence](../team-X2-roster/raw/TASK.editor-pin-range-and-path.2026-12-08.md) · [Publication](../team-X2-roster/_bus/40.supervisor-nabl.return.md) |
| Reuse the one-look relay, unify the host map and transport portable artifacts | The one-look relay has office and monitor fixture proof. The office acceptance decision stays open. Reusable packaging of the relay, one host map and portable artifact delivery remain proposals without a commissioned implementation plan here. | [Sitting ideas](SITTING.md) · [Team-X ledger](../team-X.ledger.md#open) · [Installation candidate](../team-X3-monitor-proof/raw/install-boundary.candidate.md) |
