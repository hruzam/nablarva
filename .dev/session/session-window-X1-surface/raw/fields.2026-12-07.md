---
kind: status-surface field list, v2 (14 rows: 7 carried from v1, 7 added; 2 v1 rows merged)
by: delta for lead.seswin
date: 2026-12-07
supersedes: raw/fields.2026-11-26.md (kept)
versions: Claude Code 2.1.337 · codex-cli 0.174.0 · tmux 3.7c
---

# Status-line field list — 2026-12-07

Every row is PROVISIONAL. No sample has run. A row is marked known only as far as a document or script in this bed says so, and a sample on the tmux test server must show, separately, that the field is received and that it is displayed (RUNBOOK:168-169).

Row count: 14. The v1 rows "clock and timers" and "alerts" are merged into the new rows "timer" and "group notice" (one row each). The seven v1 rows carried forward are model and effort, working directory, context left, session name, session id, transcript path, poke status. The seven added rows are working / idle / waiting, current task, message state, what is running, wake mode, timer, group notice.

Source keys: `01`, `02`, `03`, `07`, `cfg` keep the meaning given in v1 (`01` = 01.epoch-claude.return.md, `02` = 02.epoch-codex.return.md, `03` = 03.field-local.return.md, `07` = 07.audit.seswin.return.md, `cfg` = /home/hruzam/.codex/config.toml lines 23–27). New keys: `fc` = raw/facts.claude.2.1.337.2026-12-07.md; `ab` = _bus/15.audit.return.md (the buddy's return, points 1–5); `rb` = RUNBOOK.md. Numbers after a key are line numbers in that file. Findings from `07` and `ab` are read in Codex release source (DOC); nothing in `07` or `ab` is observed. `OWNED` means the value is a project-owned record, not a vendor field.

State is the union across both vendors. Per-vendor detail sits in the Claude and Codex cells.

## Fields

| field | Claude (key or "not documented") | Codex (status item, hook field or "not documented") | how fresh | state | source |
|---|---|---|---|---|---|
| model and effort | model: `model.display_name`, `model.id` (fc:11); effort: `effort.level` (low/medium/high/xhigh/max), present only when the model supports effort (fc:17-18); script reads both, effort falls back to settings `effortLevel` (03:11-15, 03:24). Fallback warning: the pane can show an effort the session never sent, because the script falls back to settings when none arrives; effort is read from the raw record, not the pane (fc:18-19; rb:181-182) | status items `model-with-reasoning` (model, effort and optional processing-tier label) and `reasoning` (effort alone), selectable independently; hook `model`; `model-with-reasoning` in cfg (02:14, 02:18, 02:30; 07:24, 07:25; cfg:27) | Claude: on new assistant message, `/compact`, permission-mode change, vim toggle, `command` change, `refreshInterval` tick; effort is session-set. Codex: footer recomputes on events (see Display) | DOC+SCRIPT+CONFIG | 01:13, 01:17, 01:21-22; 02:14, 02:18, 02:30; 03:11, 03:24; 07:9, 07:24, 07:25; cfg:27; fc:11, fc:17-19; rb:181-182 |
| working directory | `workspace.current_dir` (= `cwd`); `workspace.project_dir` = launch dir; script reads `.workspace.current_dir // .cwd`, `~` substituted (03:11-15, 03:22-31; fc:12) | status item `current-dir`; hook `cwd`; notify `cwd`; `current-dir` in cfg (02:17, 02:18, 02:31; 07:26; cfg:27) | Claude: as model row. Codex: footer recomputes on events; hook `cwd` arrives per hook event | DOC+SCRIPT+CONFIG | 01:13, 01:41, 01:21-22; 02:17, 02:18, 02:31; 03:11, 03:26; 07:11, 07:26; cfg:27; fc:12 |
| context left | `context_window.remaining_percentage` (may be null early) and `used_percentage`. Since v2.1.336 `used_percentage` is relative to the auto-compact window (fc:13-15). Full-window figure = `total_input_tokens * 100 / context_window_size` (fc:15). Script shows integer percent, "?" if absent (03:12, 03:22). Both figures are carried in the field list; which one the pane shows is not known until a sample (fc:15-16). Lags until the next API response (01:22) | status item `context-remaining` (footer and title); `/status` context usage; not in hooks or notify; `context-remaining` in cfg (both lists) (07:30; 02:12, 02:32; cfg:26-27) | Claude: from the most recent API response, so it lags until the next response. Codex: reflects the latest token report; idle footer may keep its last value (07:11) | DOC+SCRIPT+CONFIG | 01:14, 01:22, 01:43; 02:12, 02:32; 03:12, 03:22, 03:27; 07:11, 07:30; cfg:26-27; fc:13-16 |
| session name | `session_name` (custom or AI title; absent otherwise); script reads `.session_name // .session.name`, "-" if absent, re-read every render (03:13, 03:18, 03:28, 03:29) | `thread-name` (present only if a name exists; may disappear when unnamed); `thread-title` (alias `thread`; falls back to the ID); `/rename` sets the name; both in cfg (02:33; 07:43, 07:44; cfg:26-27) | Claude: as model row; re-read every render. Codex: recomputes on thread rename (see Display) | DOC+SCRIPT+CONFIG | 01:13, 01:14, 01:44; 02:33; 03:13, 03:18, 03:28, 03:29; 07:11, 07:43, 07:44, 07:59; cfg:26-27 |
| session id | `session_id`; script reads `.session_id`, dim colour (03:14, 03:30) | `thread-id` (UUID once assigned; alias `session-id`); hook `session_id`; notify `thread-id`; `/status` "chat ID"; `thread-id` in cfg (02:12, 02:17, 02:18; 07:40, 07:59; cfg:27) | Claude: as model row. Codex: hook fields arrive per hook event | DOC+SCRIPT+CONFIG | 01:13, 01:45; 02:12, 02:17, 02:18; 03:14, 03:30; 07:40, 07:59; cfg:27 |
| transcript path | `transcript_path`; script reads `.transcript_path`, dim, `~` substituted (03:15, 03:31) | hook `transcript_path` (string or null), a separate consumer (02:35, 07:9); `PreCompact` and `PostCompact` hook requests carry `transcript_path` (ab:17); the transcript format is explicitly unstable (ab:19); no status or title picker offers a transcript or rollout path (07:9) | Claude: as model row. Codex: per hook event | DOC+SCRIPT | 01:13, 01:46; 02:35; 03:15, 03:31; 07:9; ab:17, ab:19 |
| poke status | not documented | not documented; no project poke receipt item in either selector (07:13) | not documented | NOT KNOWN | 03:33-35 (no poke field in any file read); cfg:26-27 (no poke item); 07:13 |
| working / idle / waiting (PROVISIONAL) | hooks: `UserPromptSubmit` → working (fires every turn); `Stop` → idle (does not fire on a user interrupt); `PermissionRequest` (matcher = tool name) → waiting, not delayed (fc:36-39). A hook `command` can write a file or run `tmux select-pane -T` or set a tmux option (fc:39-40). Built-in OSC 7501 does not reach tmux 3.7c: no case in its OSC handler (fc:29-34; ab:9). Claude's own terminal-title and status reports are switched off by `CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1` (fc:31) | terminal title set by Codex from `run-state` (also `thread-name`, `context-remaining`), readable as tmux `pane_title` when `allow-set-title` permits it (ab:9); `allow-set-title` is on in the test session only (rb:149-150). Footer `thread.agent.state` has starting, ready, working, waiting, thinking; its "waiting" means waiting for a background terminal, and the snapshot alone cannot distinguish every approval wait (ab:11). OSC 7501 does not reach tmux 3.7c (ab:9). Footer recomputes on turn transitions (07:11) | Claude: per hook event. Codex: footer recomputes on turn transitions; title cadence is not known (see Not known) | PROVISIONAL; DOC (hooks, title, footer); no sample | fc:29-40; ab:9, ab:11; rb:149-150; 07:11 |
| current task (PROVISIONAL) | not known: no vendor field documented. OWNED: a per-seat record written at each transition, shown with its age (rb:137-141). A POINT without a RETURN is a hint only (ab:25-27) | not known: no vendor field; the MCP provider snapshot carries no project bus assignment (ab:15). OWNED as for Claude (rb:137-141) | OWNED records: written at each transition; every display shows age (rb:137-139) | OWNED; PROVISIONAL; not known from either vendor | rb:137-141; ab:15, ab:25-27 |
| message state (PROVISIONAL) | not known: no vendor field documented. OWNED: queued / accepted / awaiting operator / completed / unknown (rb:142-144) | not known: no vendor field documented. OWNED as for Claude (rb:142-144). A POINT without a RETURN can mean pending, accepted, blocked, superseded or lost (ab:25) | OWNED records: written at each transition (rb:137-139) | OWNED; PROVISIONAL; not known from either vendor | rb:137-144; ab:25 |
| what is running (PROVISIONAL) | not known: no vendor field documented. Process tree under the pane is the relay pane's input (rb:112-113) and is a hint only (ab:25-27) | not known: no vendor field documented. Persistent MCP servers and background work show in the process tree, with little evidence of which assignment they serve (ab:25-27) | not known | HINT ONLY; PROVISIONAL; not known from either vendor | rb:112-113; ab:25-27 |
| wake mode (PROVISIONAL) | not known: no vendor field documented. OWNED: reactive (doorbell armed on its own CLI) or manual (rb:114). Nothing in the owned record grants delivery from a display state (rb:140-141; ab:25-27) | not known: no vendor field documented. The MCP provider snapshot carries no wake policy (ab:15). OWNED as for Claude (rb:114) | OWNED record: written at each change | OWNED; PROVISIONAL; not known from either vendor | rb:114, rb:137-141; ab:15, ab:25-27 |
| timer (PROVISIONAL; merges v1 "clock and timers") | Budget or wake time with time left: OWNED, shown in the relay pane (rb:124-125; rb:137-141). Vendor timers from v1 stay in this row: `cost.total_duration_ms` (session running time); `rate_limits.*.resets_at` and `prompt_cache.expires_at` (epoch seconds); `refreshInterval` (min 1 s) (01:18, 01:22, 01:47, 01:48). Wall clock: not documented as a field (no wall-clock key; `date +%s` must come from the script) | Vendor timers: rate-limit polling at 60, 30, 15 or 5 seconds by consumption; rate-limit reset timestamps available to providers (07:11, 07:13). No timer or countdown in the MCP provider snapshot (ab:15) and no countdown item in either selector (07:13) | Claude: `refreshInterval` tick; also fires when a rate-limit `resets_at` or warm cache `expires_at` is reached (01:22). Budget and wake time: OWNED record | Vendor timers: DOC+NOT KNOWN. Budget or wake time: OWNED; PROVISIONAL | rb:124-125, rb:137-141; 01:18, 01:22, 01:47, 01:48; 03:33-35; 07:11, 07:13; ab:15 |
| group notice (PROVISIONAL; merges v1 "alerts") | not known: no built-in phone push. Scripted: the `Notification` hook (matchers `permission_prompt`, `idle_prompt`, `auth_success`, `elicitation_dialog`) can call a phone-push service; nothing is built in (fc:55-56). `preferredNotifChannel` alerts only in detected terminals (fc:54). Tmux desktop notices need `allow-passthrough`, and a pane in an unviewed window sends none (fc:57-58). v1 alert thresholds (green <70, yellow 70–89, red 90+) remain script-computed, not a field (01:19) | `tui.notifications`, `notification_method` (auto/osc9/bel), `notification_condition` (unfocused/always); `notify` fires on `agent-turn-complete` only (ab:21, ab:23); hook `systemMessage` shown as a UI warning; footer `workspace-headline` (Enterprise); title `activity` shows an action-required signal (02:17, 02:18, 02:19, 02:37; 07:55, 07:57). A permission hook could feed a phone service for the tool requests it covers (ab:21); its event coverage is not known (ab:23) | Shared notice: written per append, shown in the second tmux status row, which every grouped terminal sees; kept rare (rb:120-123). Claude `Notification` hook: per event (fc:38-39). Codex `notify`: completion only (ab:23) | Shared notice: OWNED file; PROVISIONAL; phone route not built | rb:120-123; fc:52-59; ab:21, ab:23; 01:19; 02:17, 02:18, 02:19, 02:37; 07:55, 07:57 |

## Display

Four routes, tried side by side per CLI pane, each checked alone (rb:109-111): (1) the CLI's own status line (Claude's line; the Codex footer); (2) a second tmux status row (the group notice); (3) a small read-only relay pane under the CLI (rb:112-116); (4) a one-line pane title (Claude: tmux options fed by Claude's data, never set by Claude directly, fc:61-65; Codex: terminal title read as `pane_title`, ab:9).

**Claude**
- Multiline: real. Each echoed line is a separate row (fc:22). Maximum row count: not known (01:25).
- Wider than pane: Claude passes `COLUMNS` and `LINES` (fc:22); a too-wide line is cut with `…`, so each line should be at least four columns narrower than `COLUMNS` (fc:22-23; 01:26). The cut is per line, at the terminal width; the deployed `statusline.sh` prints one line through a single `printf` with no `COLUMNS` logic (fc:24-25; 03:16, 03:18). Not sampled.
- Refresh: event-driven, plus optional `refreshInterval` (min 1 s); updates debounce at 300 ms, and a running script is cancelled when a new update arrives (fc:23; 01:22). Output shows only after exit code 0; otherwise a blank line (01:22). Idle sessions "can go quiet" and fields can be stale (01:22).
- Colour: ANSI escape codes and OSC 8 links. "Multi-line status lines with escape codes are more prone to rendering issues" (01:27).
- Notifications "share the row outside fullscreen rendering and move to a row below when they do not fit" (01:28).

**Codex** (DOC, from release source, 07; 0.174.0 per ab:5)
- Multiline: the footer joins its configured values in order into one logical line; if that exceeds the columns and several rows are available, it wraps (07:7). The composer shares a budget of up to four rows with hints; the upstream test expects four or three status rows in fullscreen and two or one inline, depending on the mode indicator (07:7).
- Wider than pane: with one row available, or with more content than the allotted rows can hold, the renderer truncates with an ellipsis (07:7).
- Refresh: the footer recomputes on selection changes, thread renames, turn transitions, completed Git lookups and rate-limit reports; an idle footer can keep its last value (07:11). Other schedules: rate-limit polling at 60, 30, 15 or 5 seconds by consumption; the workspace headline every five minutes when eligible (07:11).
- Placement: `tui.status_line` selects built-in items; an empty selection disables status content; TOML has no `null` literal (07:15). When unset, the footer defaults to `model-with-reasoning`, `current-dir`, `thread-name`, and the title to `activity`, `thread-name`, `project-name` (07:15). 02:12 gives a different footer default (`model-with-reasoning`, `context-remaining`, `current-dir`); this is unresolved.
- Configured IDs: all six footer IDs and all five title IDs in cfg:26-27 are canonical (07:9).

**Codex MCP status-line provider** (row-independent; a separate interface from `tui.status_line`)
- Codex 0.174.0 has an MCP status-line provider. Activation: enable Custom status line in `/experimental` on the connected app server, restart the TUI, then select the provider through `/statusline` (ab:13; 07:5). Whether a sample must change a setting first is not stated in 07:5.
- The snapshot carries thread ID and name, cwd, model, optional reasoning level, optional context figures and account limits, and has no rollout path (07:5). The account, app, config, thread, agent, model, approval, permissions, workspace and usage snapshot type definitions match between the bundled 0.172.0 and 0.174.0 schemas; UI output has grown to vertical columns, boxes, spacers, lists, badges, icons, code and text line limits (ab:13).
- It carries no project bus assignment, unanswered-pointer list, wake policy or timer (ab:15).
- Its loop takes a fresh snapshot per read, allows one second for the reply, waits one second after success, continues while idle, and stops on error or timeout until reselected (07:11; ab:15).
- A local program can supply it over stdio MCP and returns a JSON UI tree. A Claude-style shell command that prints a line is a different interface (07:5).
- Capability alone does not establish receipt in a sample (07:5). Narrow widths, idle CLI, provider failure and focus changes are the checks the buddy names (ab:15); none has run.

## Codex item ids

The canonical IDs that serve the rows. The full table is at 07, "Complete built-in item IDs" (07:17–59, DOC); it is not copied here.
- `model-with-reasoning` (footer and title): model, effort and optional processing-tier label (07:24).
- `reasoning` (footer and title): effort alone (07:25).
- `current-dir` (footer and title) (07:26).
- `context-remaining` (footer and title) (07:30).
- `thread-id` (footer and title): UUID once assigned; alias `session-id` (07:40, 07:59).
- `thread-name` (footer and title): absent when unnamed (07:43).
- `thread-title` (footer and title): alias `thread`; falls back to the ID (07:44, 07:59).
- `run-state` (footer and title): runtime state such as ready, working or thinking (07:29); the title state for the working / idle / waiting row (ab:9).
- `activity` (title only): spinner while working; action-required signal while blocked (07:57).
- `workspace-headline` (footer only; Enterprise) (07:55).
- `project-name` (footer and title) (07:27).
Transcript and rollout paths, clock, countdown and poke have no ID in either selector (07:9, 07:13).

## Resolved: the Claude line width question

The v1 question (docs promise multiline; the installed line cuts) is settled by the Claude facts file: multiline is real, and the cut is per line at the terminal width (fc:22-25). The Codex footer's wrap and ellipsis behaviour stands as documented (07:7). The resolution is a document reading; no sample has run.

## Not known

- Claude: maximum row count for multiline output (01:25).
- Claude: the version that introduced effort, `session_name`, multiline, and COLUMNS/LINES (01:34). fc:22 covers 2.1.337 only.
- Claude: whether COLUMNS is supplied at 2.1.332 (01:26, 01:34). fc:22 covers 2.1.337 only.
- Claude: which context number the pane should carry, the auto-compact-relative figure or the full-window figure (fc:15-16).
- Claude and Codex: poke status (03:33-35; 07:13 for Codex).
- Codex: whether any status line (built-in footer or MCP provider) is received and displayed in a sample; NOT RUN (07 header, 07:5).
- Codex: whether extra width brings `profile` back onto the preceding row; 07:7 gives this as a prediction for the width check, not a tested result.
- Codex: the unset footer default, given the conflict between 07:15 and 02:12.
- Codex: whether hooks can feed the status line (02:18).
- Codex: how often the terminal title refreshes; 07:11 covers the footer only, and ab:9 and ab:11 do not state a cadence.
- Codex: whether the footer or title is current or stale after a crash; ab:11 says a title or saved snapshot can survive a crash.
- Codex: whether the provider's footer fits the allotted rows at narrow width or with provider failure (ab:15 says this is not established).
- Claude and Codex: whether any vendor field tells the current task, message state, or wake mode; none is documented in the sources read (rb:137-144; ab:15).
- Claude and Codex: what is running, as an assignment; the process tree is a hint (ab:25-27).
- Claude: what an interrupted seat shows after the `Stop` hook does not fire (fc:37; rb:148).
- Claude and Codex: whether any phone push route is configured or delivers; nothing is built in (fc:55-57; ab:23).
- Codex: whether a permission hook covers question, authentication and startup dialogs (ab:23).
- Timer: time left for a budget or wake time from either vendor; the owned record supplies it (rb:124-125).
