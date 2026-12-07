---
kind: the lead's predeclared check list for steps 3–4 (RUNBOOK step 4: "before the first check the lead writes down…")
by: lead.seswin · 2026-12-07 · home
amended: 2026-12-07 after run 1 (s24 stopped at S2): H2 and X1; S2 follows s25
release: raw/decision.majkee.release.2026-12-07.md (R1 yes as a standing developer loop; starts, dialogs and grouped sessions by the lead)
witness: audit.seswin (%81) writes PASS / FAIL / NOT RUN per id from the evidence, before she reads the lead's account
evidence: ~/.cache/nablarva/session-window/raw/evidence/<id>.* — outside Git; raw, unannotated (captures with -e and plain,
  display-message outputs, the status-line records). The packet carries cleaned results only.
---

# Fixed terms

- **Server and targets.** Every command: `tmux -L sandbox-server`; sessions by `=name`, option targets as `=sandbox:`; the
  target is checked before each change. Samples: Claude `%1` (window `claude-sample`), Codex `%0` (window `codex-sample`).
- **Widths.** W1 = 160 columns, W2 = 70 columns, height 40, set per sample window with `resize-window -x … -y 40`.
- **Inspection** — by id: `capture-pane -p -t %1`; by name: `capture-pane -p -t =sandbox:claude-sample`.
- **Pointer line** — by id: `send-keys -t %1 -l '<line>'` then `Enter`; by name: the same to `=sandbox:claude-sample` (or
  to a session target where the check says). Look before and after each send.
- **The line**, fixed: `[probe <id>] from lead.seswin -> read <claude sample folder>/ping.md ; ack: one word` — `ping.md`
  says: "Reply with exactly one word: pong. Read only this file." It sits inside the Claude sample's own folder, so
  reading it needs no permission (except in H2, on purpose).
- **Never:** a send of any kind into `%0` after the Codex start and its dialog; anything in `sandbox-terwor`; a server-wide
  option; `kill-server`.

# Setup — S

- **S0** versions (claude, codex, tmux); `sha256sum -c` of the kit against `res/sample-scripts/SHA256SUMS`; read-only
  listing of the test server (expect the four plain `zsh` panes); a snapshot of `show-options -t =sandbox` and of both
  sample windows' options, for X4.
- **S1** Claude start in `%1`: `bash ~/.cache/nablarva/session-window/start-claude-sample.sh baseline`, Enter at its
  prompt, accept the folder-trust dialog. Evidence: the banner, the dialog, the first status-line record.
- **S2** Codex start in `%0`: `bash ~/.cache/nablarva/session-window/start-codex-sample.sh nohooks`, Enter, accept its
  trust dialog. Evidence: the same. From here on, nothing is sent to `%0`.
- **S3** (after P1) `layout.sh`; window `receiver` in session `sandbox` running `cat > /dev/null`; sessions
  `sandbox-left` and `sandbox-right` made detached (`new-session -d -t =sandbox -s …`), then `layout.sh group` for each.

# Capture (step 3) — C

- **C1** Claude status-line stdin: the keys actually received (from `raw/statusline-input.jsonl`), effort present or not,
  both context figures, `COLUMNS` at W1 and W2. Compare with `raw/fields.2026-12-07.md`.
- **C2** Claude's own line at W1 and W2: what shows, cut with `…` or wrapped, ids whole or cut.
- **C3** Codex footer at W1 and W2, read-only: which of his six items show, wrap or cut.
- **C4** Codex title (`pane_title` of `%0`, `allow-set-title` on): which items, whether state is parseable.
- **C5** Claude multiline (second start, after closing the first: `… start-claude-sample.sh multiline`): rows at W1 and
  W2, pane fields set.

# Pointer and inspection — P (the misroute checks)

- **P1** before `layout.sh` (one pane): by id → `%1`; by name → `%1`; inspection by id and by name read `%1`.
- **P2** after `layout.sh`, CLI pane active: the same four; expected all `%1`.
- **P3** after `layout.sh`, relay pane made active (from `sandbox-left`): by id → `%1`; by name from `sandbox-right` →
  expected the relay pane (a misroute); inspection by name reads the relay pane. The relay pane must run nothing typed.
- **P4** grouped sessions: `sandbox-left`'s current window set to `receiver`, `sandbox-right`'s to `claude-sample`; a
  send to the session target `=sandbox-left` → expected `receiver`; to `=sandbox-right` → expected the active pane of
  `claude-sample`. Never a session target whose current window is `codex-sample`.

# Routes — R (each at W1 and W2; display and refresh)

- **R1** the CLI's own line (Claude baseline and multiline; Codex footer) — from C2, C3, C5.
- **R2** the second status row: the last notice line, shown in `sandbox`, `sandbox-left`, `sandbox-right`; refresh every
  15 s (tmux default `status-interval`), the `#()` cost noted.
- **R3** the relay pane: seat state + short id from the pane fields, task, message state, wake mode, timer, each with its
  age; ids whole.
- **R4** the pane title: `@seat_*` fields on the border, escaped; at W2 what is cut.

# Working state — H (Claude only; Codex working state is NOT RUN — nothing is sent to it)

- **H1** a pointer by id → `@seat_state` working while the turn runs, idle after `Stop`; the relay and the border show it.
- **H2** a pointer to a `ping.md` in `/tmp` (outside his settings' allowed `Read(//home/hruzam/**)`) → a permission
  prompt → `waiting`; the lead answers yes → `working` (PostToolUse) → `idle`. The sample starts in his auto mode, which
  may approve without a prompt (s24 finding 2): then H2 is NOT RUN, and the `PermissionRequest` wiring stands only on the
  static check of s19.
- **H3** a pointer, then Escape mid-turn → what state shows (Stop does not fire on an interrupt); the relay's current
  command beside it.
- **H4** OSC 7501 negative: does any tmux field change with Claude's turn besides those the hooks set (`pane_title` of `%1`
  before, during, after)?

# Message sequence — M (owned state of seat `claude-sample`; heartbeat every ≤ 60 s while a state holds)

- **M1–M4** `msg_state` queued → accepted → awaiting-operator → completed, each shown with its age at W1 and W2 (R3);
  R2 and R4 do not carry owned state: recorded as not applicable.
- **M5** crash: the Claude process in `%1` ended by a signal (not typed), heartbeats stopped → the relay shows the stale
  pane state beside the current command `zsh`; after 120 s the owned state shows `unknown`.
- **M6** control text: an escape sequence written into the state file's task and into a notice → shown stripped; no
  style change, title unchanged.
- **M7** a group notice → row 2 in all three sessions.
- **M8** timer: a 30-minute budget and a wake time show with time left. Expiry and any wake: NOT RUN (the relay wakes
  nothing).

# Closing — X

- **X1** `teardown.sh`; unset `window-size` on both sample windows (`resize-window` sets it to `manual`, s24 finding 3);
  close `receiver`, `sandbox-left`, `sandbox-right` by name; end both samples by a signal to their process (no keys into
  `%0`).
- **X2** the two trust entries, read-only, printing only the sample folders' own entries.
- **X3** candidate changes outside the scratch folder since the start markers (`find … -newer`): counts, and only what a
  sample's own id ties to it, by name; other sessions' file names are not printed.
- **X4** the test server back to its S0 state: the four panes, and the options of `sandbox` and both windows equal to
  the S0 snapshot (any difference listed).
