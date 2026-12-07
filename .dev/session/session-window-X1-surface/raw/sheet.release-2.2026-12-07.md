---
kind: release-and-starts sheet 2 — only what is Majkee's own: his release, his hands, his dialogs
by: lead.seswin (flight, pen of session-window-X1-surface) · 2026-12-07 · home
for: Majkee, taken one question at a time in the lead's pane (his choice of 2026-12-07: sequences, no ceremony)
status: DRAFT 1 — before the buddy's once-read and an assay
replaces: sheet 1's S1 and S2 (sheet 1's S0 and S3 are answered: raw/decision.majkee.readback-1.2026-12-01.md)
rule: this sheet decides nothing by itself. Each answer goes, in his words, into a decision file in raw/ — the release into
  raw/decision.majkee.release.2026-12-07.md. A start is typed only when R1 covers it and R2 names it.
plan: RUNBOOK.md, gate and section "2026-12-07 — the sitting expanded the design"; field list raw/fields.2026-12-07.md
kit: ~/.cache/nablarva/session-window/ (outside Git); its checked copy res/sample-scripts/ with SHA256SUMS
---

# Why this is short

On 2026-12-07 you said bureaucracy has your instant yes, and running tests needs you only where a tool limit or your own
hand requires it. Four things on this trial still need you: your release on the test server (L20, L21), starting the two
sample CLIs on your real login (docs/test-places.md, rule 2), their trust dialogs, and one choice about the Codex provider.

# R1 — the release on the tmux test server

**What it would cover, and no more** — `tmux -L sandbox-server`, the session `sandbox`, and grouped sessions made from
it for this trial (names `sandbox-g…`), with the kit's scripts:
- options of those sessions and of their windows and panes — never a server-wide option;
- making and closing the group's own panes there: the small relay pane under the Claude sample, and a disposable shell
  that only receives (so a pointer line is never run as a command); making and closing the grouped sessions;
- `layout.sh` and `teardown.sh` (teardown undoes only what layout recorded it made);
- writing the trial's own state files and group notices in the scratch folder;
- changing focus and the two fixed widths, and sending the fixed pointer line into the Claude sample or the disposable
  shell — never into the Codex sample;
- every command names the server and checks its target first.

**Outside it:** typing into the Codex sample, `sandbox-terwor` and group 2, any server-wide option, `kill-server`, the
usual tmux server and every seat's pane, your everyday settings files.

**Ask:** "yes", in your own words — or "no", or what to leave out.

# R2 — the starts, your hands, at home

Three commands, typed by you in the test server's windows when the lead says it's ready:
1. window `claude-sample`: `bash ~/.cache/nablarva/session-window/start-claude-sample.sh baseline`
2. later, same window, after you close the first: the same with `multiline`
3. window `codex-sample`, once: `bash ~/.cache/nablarva/session-window/start-codex-sample.sh nohooks`
   (`nohooks` starts `codex --disable hooks`, so your SessionStart `git pull` in `~/.remote` does not run; the footer is
   your everyday one. The lead's view: `nohooks`. `plain` is the other choice.)

Each script asks for Enter before it starts anything; Ctrl+C there starts nothing.

**Ask:** "yes" to the three as listed — or which to change.

# R3 — the trust dialogs

The Claude sample's state hooks only run once its folder is trusted: Claude holds back hooks from every settings file
until the folder-trust dialog is accepted (`_bus/17.trajectory-kit.return.md`). Accepting writes one entry for that folder
into `~/.claude.json`. Codex may ask the same for its folder (an entry in `~/.codex/config.toml`). At closing, the lead
lists such entries, and you decide whether they stay.

**Ask:** accept both dialogs when they appear — "yes", or "no" (then the working/idle row stays NOT RUN for Claude).

# R4 — the Codex status-line provider: now or later

The buddy recommends trying Codex's own provider before relying on another pane (`_bus/15.audit.return.md` point 5). It
needs your hands in the Codex sample (`/experimental`, a restart, `/statusline`) and a small provider program the group
would still have to write and check. Without it, Codex is shown through its title and footer only.

**Ask:** "later" (the lead's view: a run of its own, so this one stays small) — or "now".
