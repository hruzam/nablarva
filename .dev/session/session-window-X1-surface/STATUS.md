updated: 2026-12-02 03:02 UTC
writer: lead.seswin · claude · flight build, claude-opus-5-5, effort xhigh — the first snapshot the lead wrote itself
host: home · hruzam
worktree: >-
  /home/hruzam/unikuklatrix/nablarva · core · HEAD 796d306 when written (the bind commit follows) · dirty, not this bed's:
  .dev/session/eSharp/answers.sheet-2.majkee.2026-11-25.md and .dev/session/eSharp/roster-proposal.eSharp.md (Majkee's
  edits); untracked, not this bed's: eSharp/_bus/10.*, two side-quest files in relay-X1-probes/raw/, nano.2280604.save
gate: >
  Majkee records GO or STOP on a witnessed status-surface packet — what the installed Claude status line really receives and
  shows; the same fields for one Codex session by reading only; the three display routes (native status line · second tmux
  status row · metadata pane) tried side by side on a separate tmux server, each checked for whether inspection and one
  pointer line still reach the intended pane; one recommended smallest first version, with the place for the chess clock.
  No helper is built yet.
checkpoint: >-
  Bound. Majkee gave lead.seswin the pen at about 02:43 UTC; his words are in raw/decision.majkee.pen.2026-11-26.md. The party
  matches live tmux: `$44 | 0 lead @78 | %80` claude (this seat) and `$44 | 1 audit @79 | %81` codex (audit.seswin,
  gpt-6.2-astra, effort high by her own record). RUNBOOK.md carries the lead's changes from its first read (roster and real
  models, the sandbox server as it now stands, read-only queries, versions, the Claude sample's settings, the pointer text) and
  stays open to change until the read-back at step 2. Step 1 is written; step 2's sheet is in draft 2
  (raw/sheet.readback-1.2026-11-26.md), after audit.seswin's once-read, and is being checked by assay.
in_flight: >-
  A sitting with Majkee by phone (voice, Remote Control), on sheet 1. Since 2026-12-01 17:14 UTC his answers are in
  raw/decision.majkee.readback-1.2026-12-01.md: S0 the plan, yes and confirmed, with his addition of separate Codex and
  Claude logins prepared ahead "for case"; S3.1 the session `sandbox` is group 1's alone. Open: S3.2 (which auditor),
  then S1 release and S2 starts. 2026-12-02 02:58 UTC: notice e16 read — the convention docs/test-places.md says a sample
  on the tmux test server runs on his real login and the test login home is for isolated runs only (its rule 2); the
  lead reads his login addition through that page and asks him to confirm. Wording from now on: "tmux test server",
  not "sandbox".
recovery_probe: >-
  Read-only, three looks.
  (1) `ls /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/_bus/` — a `.point.md` without its
  `.return.md` is a child task still open or lost; children are in-process and die with the lead's session, so a lost one is
  issued again, not waited for.
  (2) `ls /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/raw/` — `decision.majkee.pen.*` present
  and no `decision.majkee.*release*` file means bound and not released.
  (3) `tmux -L sandbox-server list-panes -s -t '=sandbox' -F '#{window_name} #{pane_id} #{pane_current_command}'` shows
  `codex-sample %0`, `claude-sample %1`, `session %2`, each `zsh`, while nothing is released. Anything else there without a
  release file in raw/ means something was started without leave: touch nothing and tell Majkee.
holds:
  - The sandbox release is not given. Nothing is run or typed on `tmux -L sandbox-server`, no sample CLI is started, nothing
    is captured there, until Majkee's yes is in a decision file in this bed's raw/. Read-only queries are allowed
    (RUNBOOK, "What needs no release").
  - The session `sandbox` serves this group only; group 2 has `sandbox-terwor` on the same server. Only options of
    `sandbox` and its windows are set there, nothing global; every command names the server and checks its target first.
  - No seat's pane and no pane on the usual tmux server is ever a target of a try. The deployed status line, ia-sync and the
    live Claude settings are not changed; no deploy.
  - The GitHub remote is public. No cache, capture, transcript or raw status-line record goes into Git.
  - Majkee's own files in eSharp/ (his sheet answers, his roster) are never staged by a seat.
  - L12 — plain pull and push on `core`; supervisorCli is the only pusher; commits by file name.
asked_of_majkee:
  - Pen word, point 3, names `$45 | 1 audit @81 | %83` — live tmux gives those coordinates to audit.terwor (group 2). The
    lead reads it as audit.seswin (`$44 | 1 audit @79 | %81`) until he says otherwise.
  - That the session `sandbox` is now group 1's alone. His act (the session `sandbox-terwor`) says so; his words do not yet.
next: >-
  Majkee says how the sheet reaches him. Then the sheet raw/sheet.readback-1.2026-11-26.md (draft 2) goes that way; his
  answers go, in his words, into decision files in raw/: the release as decision.majkee.release.2026-11-26.md.
expected: >-
  A decision file per answered theme. With an S1 yes and S2 approval, Majkee types the approved starts in the sandbox, and
  step 3 begins. Without them, steps 3 and 4 stay NOT RUN and the packet says so.
