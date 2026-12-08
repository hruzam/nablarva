updated: 2026-12-08 17:16 UTC
writer: lead.seswin · claude (fresh mind, session e15e9ec3) · Flight, work posture
host: home · hruzam
worktree: >-
  Shared checkout /home/hruzam/unikuklatrix/nablarva · core · this line's last commit 36572ac (x2-14 B, pushed, 0 0).
  The build's tree: development worktree ~/unikuklatrix/nablarva.wt/seatrec, local branch seatrec — piece 1 at
  deff84d (x2-14 A, not pushed). Not this line's: other seats' rows in pulse.md and their files. Cold-start cards in
  ~/reposoma stay uncommitted (e55: nobody commits there; on Majkee's list).
gate: >
  Majkee records GO or STOP on promoting the seat-status glue into ia-sync, on a witnessed first version: the
  seat-record contract agreed through the eSharp manager (read by the roster line, opposed by an independent reader);
  the source and the relay pane under Claude built in nablarva's toolbox/ against it, with tests, from a development
  worktree; a run from a run worktree on the tmux test server whose every check a non-author witness judged from raw
  evidence; the glue (the pane-field block of the status-line script and the state hooks) written as an ia-sync merge
  candidate, not deployed.
bindings: >-
  Checked 2026-12-08 11:21 UTC by `tmux list-panes -a` on the default server and a read of each pane's footer (no
  input). lead.seswin %80 (seswin $44, window 0 lead @78, claude, this session e15e9ec3). audit.seswin %81 (seswin $44,
  window 1 audit @79, codex, fresh thread 01a2555f, 88% context, idle "standing by for the head's POINTs").
  supervisor-nabl %59 (window @57, codex, thread 01a253d3, 50% context, idle). supervisor-sync %60 (@58, codex).
  eSharp manager %77 (@75, claude). auditor.shared %66 (@64, claude) — released by the manager only (e57).
  Test server `tmux -L sandbox-server`: sandbox %0 codex-sample, %1 claude-sample, %2 session (plain zsh, 80x24);
  sandbox-terwor %4 is group 2's. Versions today: Claude Code 2.1.339, codex-cli 0.174.0, tmux 3.7c.
checkpoint: >-
  Bound for the build (about 11:22 UTC); committed and pushed as 72aa950 (x2-12 RETURN, 0 0). The development worktree
  ~/unikuklatrix/nablarva.wt/seatrec exists on local branch seatrec at 72aa950. The tool's name is `seatrec` (sweep about
  11:22 UTC: 0 files across nablarva, ia-sync, ~/.germline, ~/.claude agents/skills/hooks/commands, ~/.config/zsh,
  reposoma raw.guides and raw.canon; nothing on PATH; `seat-record`, 83 files as the contract's own term, set aside).
  Piece 1's brief raw/TASK.seatrec-1-source.2026-12-08.md was opposed by the buddy (_bus/13 RETURN, REVISE, 8 points,
  all taken: bind before the CLI starts plus pane_pid ancestry, owned checked-binding fields, no reader grace, reject a
  conflicting id whole and latch, bounded waits, invariant tests, the deployed copy named, the handoff path granted).
in_flight: >-
  Piece 2 assay PASS (raw/ASSAY.seatrec-2-relay.md, 31 items, piece 1's Revisions 2–3 included; 71 tests OK). One more
  kit line with the piece-2 builder since 17:16 UTC — the start receipt records the CLI it resolved (path and version).
  Then: commit the worktree and the bed, and the run worktree seatrec-run at that commit (x2-16). The runner's brief is
  drafted: raw/TASK.run-1.2026-12-08.md (<RW> and <COMMIT> filled at the commit).
recovery_probe: >-
  (1) `git -C ~/unikuklatrix/nablarva.wt/seatrec log --oneline -3` — deff84d is piece 1; a later commit means piece 2
  was committed. (2) `git -C ~/unikuklatrix/nablarva.wt/seatrec status --porcelain` — untracked relay.py or kit/ means
  piece 2 is built or building. (3) `ls raw/HANDOFF.seatrec-2-relay.md raw/ASSAY.seatrec-2-*.md` in this bed.
holds:
  - The RUNBOOK's "Known constraints + destructive holds" — all of them.
  - Every code change happens in the development worktree, never in the shared core checkout; witnessed runs only
    from a run worktree at a named commit.
  - The buddy audit.seswin %81 writes none of the build's code, so it can witness the run as a non-author (RUNBOOK
    step 3). Its trust-entry duty stands until X2's run (ledger).
  - The shared auditor %66 is asked for only through the manager, one file in this bed and one pointer line (e57).
  - The test server's session `sandbox` stays a group of one (X1 packet, "Not restored").
open_points:
  - The kit does not refuse a start in a Git work tree: the test panes sit in the shared core checkout, so the run cds
    into X1's sample folders first (raw/CHECKS.run-1, rules). A guard in start-claude.sh is a follow-up for the kit,
    not the promoted glue.
  - Majkee released, for X2's run only, beyond sheet 2's R1: a tool-calling prompt and its permission answer, `/clear`,
    `/exit` and a restart by the kit with a new binding — Claude sample %1 only, each send after pane-look
    (raw/decision.majkee.run-release.2026-12-08.md). The Codex sample stays start-and-trust only.
  - Contract §6b's gap is answered (e58, eSharp decisions §27) — the manager keeps the owned parts of groupless seats
    (her own, the supervisors, the global auditor); the guides seat keeps its own. Nothing for the first version; the
    build takes it in when it first writes an owned part for a seat outside this group.
  - The resize finding (e55): a finished resize command is not a finished resize. The run's checks read the pane's own
    size back before each capture at a new width — no sleeps.
  - Who commits in ~/reposoma: nobody named; on Majkee's list (e55).
  - Rail slip, recorded: the piece-1 assay ran one probe `bind` without SEATREC_STATE_DIR and wrote seat `probe` into
    the real ~/.local/state/nablarva/seats/ (about 11:43 UTC). It removed the three files itself; the head checked at
    11:44 UTC — the directory is empty (only the directory remains, at the product's own path). No seat's record was
    touched. The next assay's rail says it in words: every command under test runs with SEATREC_STATE_DIR set.
  - Rail slip, recorded (assay of piece 2): one of its probes started the REAL claude on its private tmux server — a
    pane shell's rc rewrote PATH past the stand-in. It stopped at the folder-trust dialog and was killed unanswered;
    it used the assay's temp settings. docs/test-places.md rule 2 (real login only on the test server) was broken once.
    The head checked at 17:15 UTC: no project entry or transcript folder from it (the two /tmp project keys in
    ~/.claude.json date from 11-13 and 12-02); the real seats dir untouched (the assay's byte-identical listing). The
    kit's receipt now records the resolved CLI. Majkee is told.
  - Live risk for the run's first check: the glue accepts a write only from a process under the pane's bound
    pane_pid; if the real Claude starts its status-line command or hooks outside that ancestry, every publication is
    refused and the seat reads `glue silent`. Stand-ins passed; only the real CLI on the test server can show it.
  - A Codex pane reports `codex` as its current command on this host (live tmux, 11:21 UTC, three panes) — the
    builder's contrary claim was withdrawn.
  - The glue has one more file than the RUNBOOK's split names: the self-contained runtime writer seatrec_write.py,
    which the status-line block and the hooks call as a deployed copy. The ia-sync candidate names it, its deployed
    path and its dependencies (python3 stdlib, tmux) explicitly, and Majkee hears it at the gate (buddy, x2-13 point 7).
next: >-
  On Revision 2: the assay (rail SEATREC_STATE_DIR always set); on PASS, commit the worktree and the bed through
  supervisor-nabl, then commission the run worktree at that commit.
expected: >-
  relay.py and kit/ in the worktree with passing tests, and the handoff with the run's exact steps.
