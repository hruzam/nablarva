---
line: relay
generation: X
kind: uncanonical line ledger — pointers only; STATUS.md owns doing-state and wins on conflict
read: stop at "## Solved" unless something strategic seems lost
update: at session open and session close, or on Majkee's direct request
authority: Majkee 2026-11-19 — shared provisional protocol and future communication/coordination line split ·
  Majkee 2026-11-21 — merge `vist-X.ledger.md` into this ledger
naming: relay-X{0,1,…}-<phase> for experimental coordination sessions; first session `relay-X0-carryover` opened 2026-11-21
attach: Delivery/coordination development; stridulatrix remains the named delivery organ under L13; no new organ adopted
absorbs: vist-X.ledger.md (VIST · line X) — merged 2026-11-21; tombstone kept at the old address
updated: 2026-12-02 later (after-the-close work, blocks 38–44, carried under Open) · 2026-12-02 (`relay-X3-tests` closed: its row under Solved, its carried items under Open, its tools and private data under Standing) · 2026-11-29 (`relay-X3-tests` opened on Majkee's key K1; the reserved chapters take the next free numbers) · 2026-11-27 (relay X2 closed on Majkee's GO; what opens next and the intervention count carried under Open) · 2026-11-26 (entry under the reserved `relay-X3-pty`, on Majkee's direct word in relay-X2-research — the idea it is kept for and its return conditions; written 2026-11-26 23:44 UTC) · 2026-11-22 (relay X0 closed on Majkee's GO, relay X1 `relay-X1-probes` opened by him; origin bed stopped and closed by Majkee — moved to Solved; C04 custody entry added by the exec desk on his direct word; whole-folder custody entry added by the engineer) · 2026-11-21 (VIST line ledger merged in; reshaped to Open / Standing / Solved; first relay session row added; one prospective rule dropped in that step was restored after cartan's check, relay-X0-carryover cycle 06)
by: nablarva.cartan (2026-11-19 text) · myShell (claude, home) — merge on Majkee's direct request 2026-11-21 ·
  engineer (trajectory, claude, home) — session-open row for relay-X0-carryover, 2026-11-21; origin-bed STOP row, 2026-11-22 ·
  exec desk's Astrobley child (codex, home) — C04 custody entry, 2026-11-21, on Majkee's direct word ·
  lead of relay-X2-research (flight, claude 689d87d0, home) — the `relay-X3-pty` entry under Standing, 2026-11-26, on Majkee's direct word;
  the session-close rows, 2026-11-27; the session-open row for `relay-X3-tests` and the number note under Standing, 2026-11-29 ·
  head of relay-X3-tests (flight, claude 4983b4d5, home) — the session-close rows for `relay-X3-tests`, 2026-12-02
---

# relay · line X · ledger

One ledger for communication/coordination mechanism development. VIST is carried here as the
observation approach (L20) and as the origin bed; it no longer has a separate line ledger.

## Open

- [ ] **Carried out of `relay-X3-tests` (closed 2026-12-02).** Each item points to its home; this entry releases none.
  - **Start here: the cold-start card** `~/reposoma/_cold-start/card/CS.relay-x-continuity.2026-12-02.md` and its six
    files in `relay-X3-tests/handoff/` (roster, carriers, forks, tasks, testing-line map, ledger-split draft; Majkee, block 46).
  - Not run there, in the [launcher](relay-X3-tests/RUNBOOK.md)'s order: T3 (T2 under Codex's automatic reviewer), T4 (the
    token cost of a routine exchange), T5 (a Claude recipient), **T6** (the reserved pty chapter's one small question,
    Standing below; still unanswered), and K3b (reading hcom's source).
  - Code: branch `relay-tests` (`toolbox/relaytest/`, pushed) is not merged into `core`; that is Majkee's word. Its README
    section on use from another group still says "sandbox" in its title; rename it with the next change there.
  - The development queue Q1–Q13 ([queue](relay-X3-tests/queue.md)): Q1 a same-code T0 check, Q8 the token reader, Q9 a
    host-wide lock around a live run (until then one group at a time, asked of Majkee); Q10–Q13 the gaps for another host
    (host identity as one setting, the host in each run row, a read-only preflight, one cap across hosts).
  - The test login home: proposal R1–R5 waits for Majkee ([proposal](relay-X3-tests/raw/proposal.sandbox-home.head.2026-12-01.md)).
  - Germline and ia-sync: pushed to `80dc5e3` (2026-12-02) and deployed on **home and monitor**: `pane-look`, the
    loader `/germline`, Majkee's build-thinking method, the instruction guard, the 200-line rule, the `~/.remote`
    retirement ([RETURN 80](relay-X3-tests/_bus/80.germline-lead.return.md), [RETURN 81](relay-X3-tests/_bus/81.codex-rag.return.md)).
    **Office not yet:** its ia-sync held Majkee's own unpushed commit `22dbf62` (the multihost skill). POINT 83: the
    germline engineer merges it into `main` (his rewrite as base), pushes, and hands office to codex-rag; results in
    [RETURN 83](relay-X3-tests/_bus/83.germline-lead.return.md) and `## Addendum 1 — office` of RETURN 81.
    By-hand installs and deploys, other hosts included, go to **codex-rag** (pane %114, `~/ia-sync`; Majkee, block 42). The link-check program is parked in ia-sync
    (`_staging/codex/germline-whole-design.2026-10-29/raw/LINK-CHECK.parked.2026-12-02.md`); its first user is
    `docs/test-places.md` (the eSharp side-quest's page). `panewake` moves to germline only after that layout is accepted.
  - Private data between hosts (Majkee, [decision block 15](relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md)):
    important private data has one copy, on home, above all the run evidence (Standing). Proposed: a small allowlist copy
    over tailscale, never through Git; check @ferry and ia-sync `SYNC_DISCIPLINE.md` first. No owner yet.
  - Private copy between hosts: `private-copy` is built on branch `private-sync` (`d2393dd`, Assay PASS), every registry
    row unapproved. **Not merged into core** (Majkee, [decision block 31](relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md)):
    harness-claude builds one shared engine in ia-sync for nablarva, reposoma and ia-sync
    ([RETURN 63](relay-X3-tests/_bus/63.harness-claude.return.md)); nablarva then keeps only its registry and skills.
    **L22′ gaveled and carried out, 2026-12-02** ([flag.md](flag.md)): `.majkee/` (reposoma) and `.hlm/` (nablarva) are open
    to the team and out of Git (reposoma `85db401`, nablarva `13c1be4`). They were collected from all three hosts
    (POINT 67) and merged by per-file three-way merge with home winning (POINTs 68–69): 0 conflicts, 0 unaccounted, 51
    unique files from office and monitor brought into home. Office and monitor were then erased and refilled from home's
    live vault and verified (POINT 71). Evidence, private: `~/.local/share/nablarva/majkee-collect/2026-12-02/`.
    **From now on, edit the vaults on home only.** No sync runs: edits on office or monitor stay there until
    `private-copy` (or a one-off SSH copy) drives home's vault out again.
  - Instructions (blocks 39–41): `~/AGENTS.md` removed on home (private backup in
    `~/.local/state/ia-sync/instruction-backups/`). The rule is now **200 lines combined** (Majkee: community-opinion
    research, rechecked). The guard `install-pkgs/maintenance/check-instructions.py` warns in every `deploy.sh --dry-run`.
    The multihost skill's errors were repaired after an OpenAI docs check; the 20 skills in `~/.agents/skills/` are the
    Codex app's (keep). **Still over 200:** Codex in ia-sync 313, Claude in ia-sync 232. Open for him: the cut, with the
    parking-point proposal in `~/ia-sync/_staging/codex/instruction-hygiene.2026-12-02/PARKING-POINT.proposal.md`.
    ASK A3 dropped (block 39).
  - `~/.remote` (the old task box): its wiring is retired on home and monitor (office follows POINT 83); the folder
    stays, nothing unpushed. Its harvest is off Majkee's hands (block 43): dev-trajectory leads, codex-rag copies the
    files worth keeping into `~/.local/share/remote-harvest/2026-12-02/` (private), nothing deleted. Result:
    [RETURN 82](relay-X3-tests/_bus/82.dev-trajectory.return.md), with the placements that need his word.
  - The scheduler guide (`~/reposoma/raw.guides/scheduler/GUIDE.md`, 2026-11-25) is out of date: `deploy.sh` now enables
    the timer on all three hosts.
  - decisionRag's private folders (`.dev/_experiences/`, the game bed's `raw/`): home only, modes 755/644; it proposes
    `chmod -R go-rwx` and, if wanted, a backup to office ([its answer](relay-X3-tests/_bus/77.head.explain.private-copy.md)).
    Majkee's word.
  - Arriving after the head's last commit, so uncommitted until a later batch: RETURN 82, RETURN 83 and
    `## Addendum 1 — office` of RETURN 81 (all in `relay-X3-tests/_bus/`). `~/.remote` is a private repository
    (`hruzam/remote-hub`): its file names stay out of public Git. RETURN 80's original table is kept privately in
    `~/.local/share/nablarva/private-returns/`; the harvest's per-file table goes to
    `~/.local/share/remote-harvest/2026-12-02/HARVEST.md`.
  - Private copy for the vaults: harness-claude's HELP (`.majkee/helpers/private-copy/HELP.md`) and pointer guide
    (`~/reposoma/raw.guides/private-copy/GUIDE.md`, untracked) exist. The engine cannot carry edited vault files
    (no overwrite), and it refuses the vault's 21 links. Proposed: `rsync` by hand for `.majkee`/`.hlm`
    ([RETURN 76](relay-X3-tests/_bus/76.harness-claude.return.md)). Still his: plain markdown with `rsync` or a
    "home wins" script extension; committing the engine; committing the pointer guide in reposoma.
  - Possibly lost (the crawl): the auditor's detached pane watches (c07…c26 `.watch.sh`) and `tracker.py`/`chain.py`;
    not found on home, and a handoff says "a copy is on office" (unchecked). `~/.local/bin/ctr` and `tcr` point to a file
    that no longer exists. Checking office is Majkee's word or his own look.
  - The sibling bed `session-window-X1-surface` keeps its start scripts in `~/.cache/nablarva/session-window/`, a cache
    folder outside Git; its owner moves them.
- [ ] **The count of the operator's interventions** (the verdict's falsifier; threshold accepted by Majkee 2026-11-26:
  three in fifty consecutive routine pointers). Rule: [poke log of X2](relay-X2-research/raw/pokes.log.md), the quoted
  block before p11. State at X2's closure: seven routine pointers (p11 to p17), none where he had to step in. State on 2026-11-29: ten —
  p18 of X2 and p01, p02 of `architecture-X2-goal-plan` added, none where he had to step in; that bed's
  [poke log](architecture-X2-goal-plan/raw/pokes.log.md) holds any later ones until `relay-X3-tests` takes the window over. The
  next bed of the line that pokes carries the field and the rule in its own log and continues the window; planned
  samples are skipped, a blank is unknown. State at the close of `relay-X3-tests`, 2026-12-02:
  `architecture-X2-goal-plan`'s log ends at p06 (routine pointer 13 of the window, none stepped in); the
  [poke log of relay-X3-tests](relay-X3-tests/raw/pokes.log.md) has p01–p110: yes 1 (p17), conditional 1 (p21), blank 2
  (p08, p11); p76–p110 (after the close) all no. p103 was not sent: the head stopped because Majkee was typing. The falsifier (more than two in fifty consecutive) is not reached. The next relay bed that pokes continues
  the window from that log.
- [ ] Open work carried out of relay X1 (handoff §2) — lines 8 to 19 of the X0 release menu and the U01 capture, never released;
  the cases X0-U01 … X0-U06; the parked exit race; the paper receiver contract. New from X1's packets, nothing tried: how long an
  accepted `codex queue` message is kept and what releases it (of two that did not arrive within their watch, one arrived
  two days later just after a manual turn, one is unresolved); a second message while an approval
  chooser stands, answered with approval; what a stored allow rule does later; a chooser across interrupt and resume. Belonging
  to the line is not a release.
- [ ] Standing development debt — retire the provisional file-poke: qualify the actual replacement, map its
  coverage, then repair/remove the provisional chapter/manifest and authoring/future-session references under
  the accepted scope. The qualifying head owns that proposal; unresolved pieces carry forward.
  Carried by `relay-X1-probes` until it closed on 2026-11-26 and by `relay-X2-research` until it closed on 2026-11-27 —
  that bed used the chapter for seventeen pointers and qualified nothing; from then by the line, for the next relay bed to take up
  (handoff §2); text in [G7](relay-X0-carryover/goals/G7.retire-file-poke.md).

## Standing (holds while the line lives)

- Origin: [VIST X0](vist-X0-helloWorld/STATUS.md), [agreed Cartan–Trajectory plan](vist-X0-helloWorld/raw/plan.runbook-and-team.cartan-trajectory.2026-11-14.md).
  X0 keeps its identity, documentary gate, frozen review packet and historical evidence; no retrospective
  rename or move. This ledger does not move or reopen it.
- A further communication/coordination mechanism session belongs on **relay**, not the VIST observation line. Its exact slug,
  gate, owner and release are set when the operator opens that session; none is activated here.
  (Rule of the 2026-11-19 text, `git show 97b261c:.dev/session/relay-X.ledger.md`; dropped when the first session row was added, restored 2026-11-21.)
- VIST retains its L20 observation principle and qualification questions. L20 keeps VIST observation separate
  from controller decisions and delivery; L21 requires operation-specific implementation/activation/delivery/transport
  release. The routing decision releases none of those operations.
- L14 names stay reserved: `relay-X2-research` → `relay-X3-pty` / `relay-X4-tracker` (or the next free X numbers at opening, in this order).
  Amended by Majkee 2026-11-23 from `relay-00-research` / `relay-01-pty` / `relay-02-tracker`, because X0 and X1 are taken on this line
  (first by myShell on his word, then renumbered to cover research, [decision](relay-X1-probes/raw/decision.majkee.l14-names.2026-11-23.md)).
  New experimental routing does not bypass that research/triangulation sequence when the work falls under it.
  **2026-11-29, Majkee's key K1:** the tests bed opened first and took number 3 — `relay-X3-tests`. The pty and the
  tracker chapter keep their order and take the next free X numbers when they open. Where this ledger or an older
  file says `relay-X3-pty` or `relay-X4-tracker`, read "the reserved pty chapter" and "the reserved tracker chapter".
  The existing stridulatrix organ name is unchanged.
  - **`relay-X3-pty` stays reserved and is not closed for good** (Majkee 2026-11-26, entered by the lead of
    `relay-X2-research` on his direct word; no bed is opened by this entry). The idea it is kept for: one uniform,
    vendor-neutral core in code — a mailbox whose header names sender and recipient, with a receipt coming back as a
    file — and one adapter per vendor, chosen by who the recipient is, possibly on both sides; code rings, no agent
    types into a foreign pane; the pointer stays a short text that names a file. Waking the recipient is the
    unsolved part.
    His words: [answer 6](relay-X2-research/raw/decision.majkee.brief-and-check.2026-11-26.md) ·
    Symmetry's side note, untested: [note](relay-X2-research/raw/note.symmetry.codex-submit-and-wake.2026-11-26.md).
    The one small question, if it ever opens (the note's §3): on Codex CLI 0.172.0 in tmux 3.7c — the versions
    installed on this host on 2026-11-26 — for which way of writing (plain keystrokes, bracketed paste) and which gap before Enter does a one-line
    pointer submit — counted over a named number of tries, with submission read from the rollout and not from the screen.
    It comes back when one of these holds ([verdict §10](relay-X2-research/research-verdict.md), and one more):
    the verdict's falsifier is observed — in routine use, not in planned samples, more than two of fifty consecutive
    pointers that the operator had to carry or repair because the sender could not tell from files whether the
    pointer had arrived or what state the recipient was in; counted from zero as of 2026-11-26 · tmux releases program status (OSC 7501) · Majkee decides the
    carrier (verdict §7) · Majkee's own word.
- Shared temporary practice: [BUS file-poke chapter](../../../../reposoma/raw.guides/bus/res/file-poke.md) —
  canonical location is `~/reposoma/raw.guides/bus/res/file-poke.md`; not owned by the one VIST bed. RUNBOOKs
  using it carry its retirement obligation. Preserve launched/frozen RUNBOOKs; retain a retired chapter pointer
  while surviving references need it.
- **Tools and private data left by `relay-X3-tests`** (2026-12-02; the private ones: keep, never delete, never push):
  - `pane-look`, a look before typing into a pane: global germline program, source `~/ia-sync/germline/programs/pane-look/`,
    installed per host in `~/.germline/programs/pane-look/`; `AGENTS.md` points to it. `panewake`, a finite wake for a
    seat's own pane: `toolbox/panewake/`. Both are in the bus chapter's section "Tools that help".
  - `relaytest`, isolated test runs: branch `relay-tests`, `toolbox/relaytest/`. Its README covers use from another group;
    the daily cap is shared host-wide; each group's witness rule is in its own RUNBOOK. The offline test loop is
    `python3 toolbox/relaytest/run.py --watch` in that checkout, restarted by hand.
  - Private, outside Git: the run evidence `~/.local/share/nablarva/relaytest/runs/` on home (18 run folders, the
    daily-cap file `live-runs.ledger` and one leftover lock; holds run secrets; `runs.md` and the audits rest on it).
    Custody copy on office since 2026-12-02: `~/.local/share/nablarva/custody/relay-X3-runs-2026-12-02/`, every
    checksum matched, `MANIFEST.sha256` inside (POINT 74, decision block 39). On home only: the CACHE builders `~/.local/share/nablarva/continuity/`
    (one-bed copies with this bed's ids). The test login home `~/.local/share/nablarva/sandbox-home/` is Majkee's; it
    never travels, and each host signs in on its own.
  - Rescued from the cache, 2026-12-02: `~/.local/share/nablarva/rescued-cache/2026-12-02/` is a dated private copy of
    `~/.cache/nablarva/` (relay-X1's doorbell, notice, sample starters, `build-cache.js` and a fork's bus record; the
    session-window line's start scripts), with a names-only `MANIFEST.md`. The originals are untouched; it is on home only.
    [The crawl](relay-X3-tests/_bus/65.zenith.crawl.return.md).
  - Disposable: the bed's `CACHE.*.md` cards and their backups (rebuilt from transcripts), and the head's scratchpad.
- No new session, component ownership, implementation or transport release is created by this ledger.
  No current next action or gate verdict lives here.

## Solved

- [x] relay X3 `relay-X3-tests` closed, 2026-12-02 (Majkee: "this work is Ok, we can close session from this side",
  [decision block 14](relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md)). T0, T1, T2 and both halves of T2b passed,
  witnessed ([runs](relay-X3-tests/runs.md); [corrections](relay-X3-tests/raw/corrections.packet.2026-12-01.md)); his GO on the
  packet is decision block 12 · [STATUS](relay-X3-tests/STATUS.md) ·
  [process record](../observations/relay-X3-tests.flight.2026-12-01.md) · closing commit after nablarva@48630fa
- [x] Routing split decided: future communication/coordination development follows relay; VIST keeps observation ·
  [decision](vist-X0-helloWorld/raw/decision.shared-file-poke-relay.majkee.2026-11-19.md) · nablarva@97b261c
- [x] Shared file-poke chapter/manifest and RUNBOOK guide/template carry-forward published · reposoma@ec1aae0
- [x] Origin bed `vist-X0-helloWorld` (VIST X0, not a relay session) — STOPPED by Majkee 2026-11-21; closed record, left in place;
  all its material and open cases carried to `relay-X0-carryover` ·
  [decision](vist-X0-helloWorld/raw/decision.majkee.stop-and-carry.2026-11-21.md) · [STATUS](vist-X0-helloWorld/STATUS.md)
- [x] relay X0 `relay-X0-carryover` closed on Majkee's GO, 2026-11-22 — export checked, door inventory on paper, U01's search of the
  trial captures MISSING, both capture folders in custody, handoff accepted ·
  [decision](relay-X0-carryover/raw/decision.majkee.walkthrough-3.2026-11-22.md) · [STATUS](relay-X0-carryover/STATUS.md)
- [x] First relay-line session opened: `relay-X0-carryover` (Majkee 2026-11-21) ·
  [decision](relay-X0-carryover/raw/decision.majkee.open-bed.2026-11-21.md) — replaces the former Open item "next session … not opened"
- [x] VIST line ledger merged into this one (Majkee 2026-11-21) · previous texts: `git show 97b261c:.dev/session/vist-X.ledger.md`
  and `git show 97b261c:.dev/session/relay-X.ledger.md`

- [x] C04 custody — Majkee T2, 2026-11-21, carried out by exec's Astrobley child on home (`hruzam`).
  [Verbatim decision](relay-X0-carryover/raw/decision.majkee.walkthrough.2026-11-21.md#t2--the-c04-inputs-in-tmp).
  Purpose is to preserve the eight packet-pinned inputs across loss of `/tmp`, with their source paths accounted for.
  Private root `/home/hruzam/.local/share/nablarva/custody/c04-2026-11-21/`; `MANIFEST.json` there maps originals to copies
  and records before/after sizes and SHA-256. All eight matched the frozen pins, totaling 35,090 bytes; directories 0700, files 0600.
  Original `/tmp` inputs remain in place. Content correctness and capture completeness remain unqualified.
  Historical path resolver `~/ia-sync/.dev/records/vist/2026-11-14/MANIFEST.json`; frozen pin source is recorded in the custody manifest.
  [Local custody tool](relay-X0-carryover/scripts/c04-custody.py) uses Python 3 stdlib. Run `python3 <tool> import <new-private-folder>`
  to harvest the original inputs, or `python3 <tool> export <custody-root> <new-private-restore-folder>` to restore the same relative
  paths. It checks frozen sizes/hashes, refuses existing destinations and Git worktrees, and writes a manifest last.
  Each restore creates another private copy under the operator's custody; captures and manifests stay host-local, outside Git.

- [x] Whole capture folders in custody — Majkee walkthrough 2, S2, 2026-11-22; copied by the controller (cartan) on home (`hruzam`)
  with a script written by the engineer and reviewed by him.
  [Decision](relay-X0-carryover/raw/decision.majkee.walkthrough-2.2026-11-22.md) · [check](relay-X0-carryover/_bus/15.engineer.verdict.md).
  Purpose is to keep the evidence under the U01 result (MISSING) and the C10 help frames across loss of `/tmp`.
  Private root `/home/hruzam/.local/share/nablarva/custody/vc08-full-2026-11-22/`; `MANIFEST.json` there lists every file with
  its size, SHA-256 before and after, and capture time. Both folders whole — 171 files, 264,228 bytes; folders 0700, files 0600;
  modification times kept. The eight pinned inputs in it are byte-equal to the C04 custody copy above.
  Original `/tmp` folders remain in place. Content correctness and completeness of the original capture remain unqualified.
  [Tool](relay-X0-carryover/scripts/capture-folders-custody.py) — `python3 <tool> <new-private-folder>`; it refuses an existing
  destination, a Git worktree and any symlink in a source. The U01 working files (helpers' crawl reports, the selector's table, the
  auditor's blind labels) are beside it in `custody/u01-2026-11-22/`, also private.
- [x] relay X1 `relay-X1-probes` closed on Majkee's word, 2026-11-26 — four witnessed probe packets, each with his GO:
  [packet 1](relay-X1-probes/packet.md) (A, B) · [packet 2](relay-X1-probes/packet-2.md) (C1, C2) ·
  [packet 3](relay-X1-probes/packet-3.md) (D1) · [packet 4](relay-X1-probes/packet-4.md) (E1, E2, E3). Every row stands as
  tried once; the packets qualify no door and adopt nothing. Closed for the record and left tracked: its files are read by path ·
  [decision](relay-X1-probes/raw/decision.majkee.close.2026-11-26.md) · [handoff](relay-X1-probes/raw/handoff.successor-stage.2026-11-26.md) ·
  [STATUS](relay-X1-probes/STATUS.md) · [process record](../observations/relay-X1-probes.flight.2026-11-26.md)
- [x] relay X2 `relay-X2-research` closed on Majkee's GO, 2026-11-27 — the L14 D4 research gate. Verdict accepted:
  **REFUSE** first (the relay program as scoped on 2026-09-30 does not open now), then ADOPT, then REINVENT; it locks no
  architecture and releases no build. `relay-X3-pty` stays reserved and not closed for good (Standing, above).
  [Verdict](relay-X2-research/research-verdict.md) with Erratum 1 — the version set against the blind answer is commit
  14e40b0 · [differences against the blind answer](relay-X2-research/raw/differences.verdict-vs-blind-answer.lead.2026-11-27.md) ·
  [decision](relay-X2-research/raw/decision.majkee.gate.2026-11-27.md) · [STATUS](relay-X2-research/STATUS.md) ·
  [process record](../observations/relay-X2-research.flight.2026-11-27.md). Closed for the record and left tracked: its
  files are read by path.
- [x] Private evidence of `relay-X1-probes` on two hosts — Majkee, gate 2 (G6) and gate 3 (H4), 2026-11-23; copied by the
  controller (cartan) from home (`hruzam`) to office (`hruzam-120922`) over the tailnet by SSH.
  [Gate 2](relay-X1-probes/raw/decision.majkee.gate-2.2026-11-23.md) · [gate 3](relay-X1-probes/raw/decision.majkee.gate-3.2026-11-23.md) ·
  [snapshot](relay-X1-probes/raw/sidequest.controller.custody-copy-office.return.2026-11-23.md) · [last pass](relay-X1-probes/_bus/16.controller.return.md).
  Private root on both hosts `/home/hruzam/.local/share/nablarva/custody/x1-probes-2026-11-22/` — the observer's notes, watches and
  captures of observations A, B, C1 and C2, the receipt copies, the lead's call outputs, the tracker's script and logs. 250 files,
  1,350,078 bytes on each host; every SHA-256 equal at the last pass (2026-11-23, about 19:05 UTC, the controller's check); folders
  0700, files 0600; outside Git. It is the evidence under [packet 1](relay-X1-probes/packet.md) and
  [packet 2](relay-X1-probes/packet-2.md); the packets qualify nothing.
- [x] Private evidence of the chooser tests of `relay-X1-probes` on two hosts — Majkee, gate 3 (H4) and his GO on the fourth
  packet, 2026-11-23; copied by the controller (cartan) from home (`hruzam`) to office (`hruzam-120922`) over the tailnet by SSH.
  [Gate 3](relay-X1-probes/raw/decision.majkee.gate-3.2026-11-23.md) · [gate 5](relay-X1-probes/raw/decision.majkee.gate-5.2026-11-23.md) ·
  [the copy](relay-X1-probes/_bus/28.controller.return.md) · [second pass, 2026-11-26](relay-X1-probes/raw/sidequest.controller.custody-copy-office-2.return.2026-11-26.md).
  Private root on both hosts `/home/hruzam/.local/share/nablarva/custody/x1-chooser-2026-11-23/` — the observer's notes, watches and
  captures of rows D1, E1, E2 and E3, the receipt copies, the lead's call outputs, the tracker's folder; since 2026-11-26 also `tracker-sample2-2026-11-26.rsztjnz1/`, nine files
  of a later tracker run that the lead did not order and has not read — outside the packets. 169 files, 5,538,087 bytes
  on each host; every SHA-256 equal at the second pass (2026-11-26, the controller's check, on myShell's request and Majkee's word); folders 0700, files 0600;
  outside Git. It is the evidence under [packet 3](relay-X1-probes/packet-3.md) and [packet 4](relay-X1-probes/packet-4.md); the
  packets qualify nothing.
