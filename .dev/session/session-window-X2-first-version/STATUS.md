updated: 2026-12-08 20:18 UTC — closing snapshot
writer: lead.seswin · claude (fresh mind, session e15e9ec3) · Flight, work posture
host: home · hruzam
worktree: >-
  Shared checkout /home/hruzam/unikuklatrix/nablarva · core · this line's last commit b1130a1 (x2-18 B, pushed, 0 0).
  Development worktree ~/unikuklatrix/nablarva.wt/seatrec, local branch seatrec at 84f3f11 — the first version with
  the fixes after run 2 (assays PASS: deff84d piece 1, 3aa71f0 piece 2, 84f3f11 fixes; not pushed). Run worktree
  ~/unikuklatrix/nablarva.wt/seatrec-run at 84f3f11. Not this line's: other seats' rows in pulse.md and their files.
  Staging in the shared index only when it was just seen empty, and the POINT sent right after the count (x2-18: a
  collision with the manager's e64 stopped her commit once; the lead withdrew its paths).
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
  CLOSED at the gate, 20:18 UTC. Majkee: "GO, refresh A" (raw/decision.majkee.gate.2026-12-08.md). The seat record's
  first version: toolbox/seatrec/ on branch seatrec at 191487f (two pieces, six revisions, five assays PASS, 81 tests),
  merged into core at closing (x2-28). Four runs witnessed by audit.seswin from raw evidence (raw/WITNESS.run-2|3|4.md).
  The glue in ia-sync: d9fb725 (the merge) and 4ef69cd (the shared audit's F1/F3 fix), both pushed by supervisor-sync,
  **not deployed**. The review behind the "reviewed merge" (L6, no reviewer named anywhere): this line's assays, witness
  and the shared audit (e68, narrow fail, answered), then supervisor-sync's commit. The gate sheet carries a dated
  correction (F4, F5). Deploy, the Codex side, the runs' open rows and the clean-up are ledger rows
  (.dev/session/session-window-X.ledger.md). The process record: .dev/observations/session-window-X2-first-version.flight.2026-12-08.md.
in_flight: >-
  None for this bed. Outside it: the shared auditor's second look (raw/REQUEST.audit-2.2026-12-08.md, through the
  manager, x2-29) answers the line's next head.
recovery_probe: >-
  (1) `tmux -L sandbox-server list-panes -s -t '=sandbox' -F '#{pane_id} #{window_name} #{pane_current_command}'` — a
  claude or codex command, or a third pane in claude-sample, means the run is live or not torn down. (2) `ls
  ~/.cache/nablarva/seswin/run-1/evidence/` — which checks have evidence. (3) `ls raw/ACCOUNT.run-1.md
  raw/WITNESS.run-1.md` in this bed — the account, then the witness's rows.
holds:
  - The RUNBOOK's "Known constraints + destructive holds" — all of them.
  - Every code change happens in the development worktree, never in the shared core checkout; witnessed runs only
    from a run worktree at a named commit.
  - The buddy audit.seswin %81 writes none of the build's code, so it can witness the run as a non-author (RUNBOOK
    step 3). Its trust-entry duty stands until X2's run (ledger).
  - The shared auditor %66 is asked for only through the manager, one file in this bed and one pointer line (e57).
  - The test server's session `sandbox` stays a group of one (X1 packet, "Not restored").
open_points:
  - **The shared audit (20:08 UTC, _bus/audit.shared.return.md): fail, narrow.** The record's code passes. Before any
    deploy: F1 the gate's tmux bound is not a bound (a hung server blocks every hook in every tmux session); F2 deploy.sh
    would drop the live `autoMode` block that ia-sync's settings.json lacks (Majkee's call: carry it in, or accept and
    re-add); F3 the gate can exit non-zero (blocking for prompt, stop, permission). Fix-1 ready (20:15 UTC): raw/candidate.ia-sync.2026-12-08/glue-fix-1.patch against ia-sync
    d9fb725, seatrec-glue.sh only (bounded by read -t 1; exit 0 always); verify.sh 29 PASS twice incl. a paused server and
    an unreadable writer; NOTE.md "Fix 1" gives F2's two routes (autoMode: live true, ia-sync false — keys only; deploy.sh
    keeps a same-day .bak, so the backup can predate his last edit). Waits for the hold; then supervisor-sync, and the
    auditor's second look through the manager (e57). F4: the head's gate-sheet sentence on C11 was wrong — corrected beside it (dated);
    F5: 191487f never run live. For the ledger: one live run on the final revision with refreshInterval 30; the
    interrupt and crash rows; the /clear cost (quit and relaunch to rebind); the §5 word for an existing pane that is not
    the seat's; binding.native_id without binding.checked_at is not refused.
  - Launcher rule, from the Revision 5 assay (raw/ASSAY.seatrec-4-nested.md): a seat is bound only when its launcher
    execs the CLI as the pane's own process (the kit does); a bound CLI started as a shell's child publishes nothing and
    reads `glue silent` — fail-safe, stated at the gate and in the candidate's NOTE, not changed in code. Residual: a
    nested CLI that does not name itself `claude` (a `node …/cli.js` install) still latches the parent seat.
  - **The Codex side — Majkee 19:47 UTC: "do not forget on codex side".** The gate note gives it its own section:
    witnessed — a Codex seat is owned-only (C13 runs 3–4: no runtime file, `runtime unavailable`, liveness from the
    process `codex`, the carrier `codex-queue` with the whole thread id and `carrier.checked_at`); not built — a Codex
    runtime producer (its terminal title or the status-line provider, each after its own check), a relay pane under
    Codex, a demonstrated (not declared) Codex carrier; nothing for Codex in the ia-sync candidate, said in its NOTE.
    A ledger row names the Codex increment and its holder at closing. On the test server the Codex sample from run 3
    is still running in %0, for Majkee.
  - Left on the test server and around it after run 2, for cleanup or Majkee's word at the gate: `%0` keeps the
    `@seat_*` options C13's bind set (teardown does not undo a bind it did not record); the Codex sample in `%0` is left
    running for Majkee; an untracked __pycache__ in the run worktree (the kit's own python runs); ~/.claude.json was
    rewritten at the sample's final /exit with both trust entries unchanged; two new Claude transcripts for the
    sample folder.
  - Kit follow-ups from run 1 (not the promoted glue): start-claude.sh should unset NO_COLOR for the CLI (a server's
    inherited env can blind pane-look); kit.made is written 0644 (the rest of the run folder is 0600); the toolbox has
    no .gitignore for __pycache__ (CT left two in the run worktree).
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
  - Who commits in ~/reposoma: the seat's own delta, for its own files only (Majkee, decisions §28, e63); this head's card is committed at hand-over or close, after checking whether it already is.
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
  Nothing in this bed. The line's next work is in the ledger's "Open" rows.
expected: >-
  The bed stays; its row is off pulse.md.
