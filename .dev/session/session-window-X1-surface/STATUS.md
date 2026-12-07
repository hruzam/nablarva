updated: 2026-12-07 20:36 UTC
writer: lead.seswin · claude · flight build, claude-opus-5-5, effort xhigh — the first snapshot the lead wrote itself
host: home · hruzam
worktree: >-
  /home/hruzam/unikuklatrix/nablarva · core · HEAD 796d306 when written (the bind commit follows) · dirty, not this bed's:
  .dev/session/eSharp/answers.sheet-2.majkee.2026-11-25.md and .dev/session/eSharp/roster-proposal.eSharp.md (Majkee's
  edits); untracked, not this bed's: eSharp/_bus/10.*, two side-quest files in relay-X1-probes/raw/, nano.2280604.save
gate: >
  Majkee records GO or STOP on a witnessed status-surface packet (expanded 2026-12-07, see RUNBOOK) — what the installed
  Claude status line really receives and shows; the same fields for one Codex session by reading only; four display routes
  (CLI status line · second tmux status row · small read-only relay pane · one-line pane title) tried side by side on the
  tmux test server from two grouped terminals, each checked at two widths, for clear reading, and for whether inspection
  and one pointer line still reach the intended pane; a reserved fifth slot recorded, never built; one recommended smallest
  first version, with the place for the chess clock and for a group notice. No helper is built yet.
checkpoint: >-
  GATE MET — GO. Majkee, 2026-12-07 about 20:35 UTC: "GO, helper code in toolbox - but ask yourself if not in contradiction
  with deploy via `~/ia-sync`." (raw/decision.majkee.gate.2026-12-07.md, with the lead's answer: no contradiction if the
  code is split by what loads it — toolbox for what sessions call by path; ia-sync, by reviewed merge, for the thin glue
  his everyday CLIs load; deployed config calls deployed copies only). The packet: packet.status-surface.2026-12-07.md
  (witnessed s26/s27; real audit s28 → s29 "ready"). The bed stays; it is not pruned (eSharp decisions, section 20). Its
  experiences: .dev/observations/session-window-X1-surface.flight.2026-12-07.md.
in_flight: none — the bed's gate is met. Last pokes: s31 and s32 to the manager; the closing push goes through supervisorCli.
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
  - reposoma: the G1 freeze (relay-X3-tests POINT 129, 2026-12-04 10:00 UTC) was lifted for this seat and its children at
    14:57 UTC (POINT 135). Publication to reposoma, if ever needed, only from the realigned main clone `~/reposoma`.
  - (superseded 2026-12-07: the release is given — raw/decision.majkee.release.2026-12-07.md) The sandbox release was not given. Nothing is run or typed on `tmux -L sandbox-server`, no sample CLI is started, nothing
    is captured there, until Majkee's yes is in a decision file in this bed's raw/. Read-only queries are allowed
    (RUNBOOK, "What needs no release").
  - The session `sandbox` serves this group only; group 2 has `sandbox-terwor` on the same server. Only options of
    `sandbox` and its windows are set there, nothing global; every command names the server and checks its target first.
  - No seat's pane and no pane on the usual tmux server is ever a target of a try. The deployed status line, ia-sync and the
    live Claude settings are not changed; no deploy.
  - The GitHub remote is public. No cache, capture, transcript or raw status-line record goes into Git.
  - Majkee's own files in eSharp/ (his sheet answers, his roster) are never staged by a seat.
  - L12 — plain pull and push on `core`; supervisorCli is the only pusher; commits by file name.
asked_of_majkee: >-
  All of sheet 1 and sheet 2 answered (raw/decision.majkee.readback-1.2026-12-01.md, raw/decision.majkee.shape.2026-12-07.md,
  raw/decision.majkee.release.2026-12-07.md, raw/decision.majkee.gate.2026-12-07.md). The small items still his are in next.
next: >-
  A new session builds, from the packet's recommendation and the eSharp seam page (eSharp/seam.window-roster.2026-12-07.md,
  section 6): first the seat-record contract (one page — drafted by the window lead, read by the roster head, opposed by
  seniorDev, commissioned through the manager), then the source and the relay pane under Claude in `toolbox/`, the glue
  for his everyday CLIs only through ia-sync. Majkee's, whenever he likes: keep or remove the Claude sample's trust entry
  in ~/.claude.json; the test server's %0 terminal (he types `stty sane`, or the start scripts heal it); the session
  `sandbox` stays a group of one (the lead's view: leave it); where the readiness reader lives.
expected: >-
  A decision file per answered theme. With an S1 yes and S2 approval, Majkee types the approved starts in the sandbox, and
  step 3 begins. Without them, steps 3 and 4 stay NOT RUN and the packet says so.
