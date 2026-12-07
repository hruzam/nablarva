---
kind: release-and-starts sheet 2 — only what is Majkee's own: his release, his hands, his dialogs
by: lead.seswin (flight, pen of session-window-X1-surface) · 2026-12-07 · home
for: Majkee, taken one question at a time in the lead's pane (his choice of 2026-12-07: sequences, no ceremony)
status: >-
  READY (draft 2 + two notes of the assay). The buddy read draft 1 once: "send with changes", five points, all taken (_bus/20.audit.return.md): the provider
  is no longer a question (it can't run under this release); the grouped sessions are named as the kit names them, and who
  closes what is stated; the trial's limits are stated; the startup facts are on the sheet; the kit README's scope line and
  the heartbeat are corrected in the kit and the RUNBOOK. Assay s21: PASS 8 of 8 (_bus/21.assay-sheet2.return.md); its note
  (a) was checked and is not a problem (R2 item 2 now says why); its note (b) is taken in R1's first bullet.
replaces: sheet 1's S1 and S2 (sheet 1's S0 and S3 are answered: raw/decision.majkee.readback-1.2026-12-01.md)
rule: this sheet decides nothing by itself. Each answer goes, in his words, into a decision file in raw/ — the release into
  raw/decision.majkee.release.2026-12-07.md. A start is typed only when R1 covers it and R2 names it.
plan: RUNBOOK.md, gate and section "2026-12-07 — the sitting expanded the design"; field list raw/fields.2026-12-07.md
kit: ~/.cache/nablarva/session-window/ (outside Git); its checked copy res/sample-scripts/ with SHA256SUMS
---

# Why this is short

On 2026-12-07 you said bureaucracy has your instant yes, and running tests needs you only where a tool limit or your own
hand requires it. Three things on this trial still need you: your release on the test server (L20, L21), your hands
(starting the two sample CLIs on your real login, docs/test-places.md rule 2, and opening two grouped terminals), and the
samples' trust dialogs.

# What this trial covers, and what it doesn't

- **Covered:** the four routes for the Claude sample (its own status line, the second status row, the relay pane, the pane
  title); for the Codex sample, reading only, its footer, the second status row and its title; two widths; two grouped
  terminals; the message sequence (queued, accepted, waiting for you, done, then a crash).
- **Not covered — the packet will say NOT RUN:** a relay pane under Codex; any wake (the relay pane wakes nothing in this
  trial; a timer is checked as display only); the Codex status-line provider, which is a run of its own with its own plan
  and approval if you want it.

# R1 — the release on the tmux test server

**What it would cover, and no more** — `tmux -L sandbox-server`: the session `sandbox`, and the two grouped sessions
`sandbox-left` and `sandbox-right` that you open for this trial, with the kit's scripts:
- options of those three sessions and of their windows and panes — never a server-wide option — including the status
  row running `notice.sh --last`, and the samples' own hooks setting pane fields (`@seat_*`) on their panes;
- `layout.sh` (relay pane under the Claude sample, pane borders, the second status row, the title option on window
  `codex-sample` only) and `layout.sh group sandbox-left` / `sandbox-right`;
- a window `receiver` in session `sandbox` that only receives (`cat > /dev/null`), so a pointer line is never run as a
  command;
- writing the trial's own state files, heartbeats and group notices in the scratch folder;
- changing focus and the two fixed widths, and sending the fixed pointer line into the Claude sample or `receiver` — never
  into the Codex sample;
- every command names the server and checks its target first.

**Closing, and by whom:** `teardown.sh` undoes what `layout.sh` recorded (options, the relay pane). The lead closes the
`receiver` window and the two grouped sessions, by name. You close the two samples. Nothing else is removed.

**Outside it:** typing into the Codex sample, `sandbox-terwor` and group 2, any server-wide option, `kill-server`, the
usual tmux server and every seat's pane, your everyday settings files.

**Ask:** "yes", in your own words — or "no", or what to leave out.

# R2 — your hands, at home

When the lead says it's ready, you type, in the test server's windows:
1. window `claude-sample`: `bash ~/.cache/nablarva/session-window/start-claude-sample.sh baseline`
2. later, same window, after you close the first: the same with `multiline` (when Claude closes, the pane goes back to
   its shell prompt — the script's `exec` replaces only the `bash` you started — so the pane stays the same `%1`)
3. window `codex-sample`, once: `bash ~/.cache/nablarva/session-window/start-codex-sample.sh nohooks`

and in two fresh terminals, one command each:
- `tmux -L sandbox-server new-session -t '=sandbox' -s sandbox-left`
- `tmux -L sandbox-server new-session -t '=sandbox' -s sandbox-right`

Each start script asks for Enter first; Ctrl+C there starts nothing.

**What the samples carry, plainly:**
- The Claude sample runs `--model sonnet --effort low`, the cheapest setting that should report an effort.
- Both samples load your everyday instructions, plugins and connectors, and write their normal session state in their own
  homes, outside the scratch folder. At closing the lead lists the candidate changes; only what a sample's own id ties to
  it is attributed to it.
- `nohooks` starts `codex --disable hooks`: your footer as every day, your SessionStart hook off. The other choice, `plain`,
  runs that hook — a `git pull` in `~/.remote` that can read the task file there into the sample. The lead's view: `nohooks`.

**Ask:** "yes" to the starts and the two terminals as listed — or which to change.

# R3 — the trust dialogs

The Claude sample's state hooks only run once its folder is trusted: Claude holds back hooks from every settings file
until the folder-trust dialog is accepted (`_bus/17.trajectory-kit.return.md`). Accepting writes one entry for that folder
into `~/.claude.json`. Codex may ask the same for its folder (an entry in `~/.codex/config.toml`). At closing, the lead
lists such entries, and you decide whether they stay. If a dialog is declined, or a CLI exits on it, that CLI's remaining
checks stay NOT RUN.

**Ask:** accept both dialogs when they appear — "yes", or "no".
