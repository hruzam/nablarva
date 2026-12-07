---
kind: Majkee's word at the gate, verbatim as it reached the lead's pane
recorded_by: lead.seswin (flight · claude-opus-5-5) · 2026-12-07 about 20:35 UTC
gate: RUNBOOK gate (expanded 2026-12-07) — GO or STOP on the witnessed packet
packet: packet.status-surface.2026-12-07.md (witness s26/s27; real audit s28 "ready with changes", re-check s29 "ready")
rule: his words in the quote block, unchanged; "Lead's reading" is the lead's.
---

> GO, helper code in toolbox - but ask yourself if not in contradiction with deploy via `~/ia-sync`.

# Lead's reading

- **GO.** The packet is accepted; the next build starts from its recommendation. The build is a new session (seam page,
  eSharp/seam.window-roster.2026-12-07.md, section 6).
- **The helper's code lives in the project's `toolbox/`** (beside `doorbell` and `panewake`).
- **His question, answered by the lead — no contradiction, if the code is split by what loads it.** Checked read-only at
  20:35 UTC: the deployed Claude config (`~/ia-sync/claude/settings.json`) runs its status line as
  `bash ~/.claude/hooks/statusline.sh`, a deployed copy, and has no hooks; nothing in the deployed Claude config points
  into a project checkout (only the zsh layer knows project paths, by per-host config).
  - **toolbox/** holds the helper's code that sessions and launchers call by path: the relay pane, the owned-state tools,
    the notice, layout and teardown — versioned and tested with the project (run worktree, docs/test-places.md).
  - **ia-sync** holds the thin glue his everyday CLIs load: the guarded block that writes the pane fields inside the
    status-line script, and the state hooks in `settings.json`. It reaches the machines only by a reviewed merge into
    `~/ia-sync/` and `deploy.sh` (AGENTS.md, standing rules: never auto-deploy).
  - **The one way to contradict it:** deployed config that points into `~/unikuklatrix/nablarva/toolbox/`. Then every
    nablarva commit would change his live sessions without the reviewed merge, and a host without that checkout would
    break. The rule for the build: deployed config calls deployed copies only.
- **Not decided by this word:** where the "is it ready to talk" reader lives (pane-look is the germline engineer's; the
  germline is also deployed through ia-sync); whether a roster listing is wanted (seam page, section 7).
