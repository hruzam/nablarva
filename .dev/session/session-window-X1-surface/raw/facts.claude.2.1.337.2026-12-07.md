---
kind: Claude-side facts for the status surface, Claude Code 2.1.337 — verified by a claude-code-guide child against the docs
by: lead.seswin · 2026-12-07 · home
sources: https://code.claude.com/docs/en/hooks.md · statusline.md · terminal-config.md · env-vars.md (read by the child 2026-12-07)
rule: every row is PROVISIONAL until a sample on the tmux test server shows it, as the RUNBOOK requires of step-1 rows. Two
  items marked ★ are both important and surprising; the sample must confirm them before the recommendation leans on them.
---

# What feeds the surface (statusLine command stdin)

- Identity/model: `model.id`, `model.display_name`; `session_id`; `version`; `agent.name`.
- Directory: `workspace.current_dir` (= `cwd`); `workspace.project_dir` (launch dir); `worktree.*`, `workspace.repo.*`.
- Context: `context_window.used_percentage`, `remaining_percentage`, `context_window_size`, `total_input_tokens`,
  `total_output_tokens`, `current_usage`. ★ `used_percentage` changed in **v2.1.336** to be relative to the auto-compact
  window, not the full window — for the full window compute `total_input_tokens * 100 / context_window_size`. We are on
  2.1.337, so the field list records the formula, and the sample shows which number the pane should carry.
- Effort: `effort.level` (low/medium/high/xhigh/max), present only when the model supports effort. (Still subject to the
  known fallback: the deployed statusline falls back to the settings' effort when none arrives, so the pane can show an
  effort the session never sent.)
- Transcript: `transcript_path`. Cost: `cost.total_cost_usd`, durations, lines added/removed. Also `output_style.name`,
  `vim.mode`, `rate_limits.*`, `prompt_id`.
- Multi-line IS supported: each echoed line is a row. Width: Claude passes `COLUMNS`/`LINES`; a too-wide line is cut with
  `…`, so keep each line ≥4 columns narrower than `COLUMNS`. Updates debounce at 300 ms; a running script is cancelled
  when a new update arrives. This resolves the old open conflict ("docs promise multiline, the installed line cuts"):
  multiline is real; the cut is per-line at the terminal width, and the deployed `statusline.sh` simply prints one line.

# Working / idle / waiting

- ★ **Built-in since 2.1.295: OSC 7501 "Program Status Protocol"** — Claude Code already reports working / waiting / done
  to the terminal. Inside tmux it checks tmux for support; `allow-passthrough` does not apply to it; off switch
  `CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1` (which also kills the tab-title and the status reports).
  **Correction, same day (buddy, `_bus/15.audit.return.md` point 1, source-cited):** tmux 3.7c's OSC handler has no case
  for 7501 — the record falls through as unknown, so it is not expected to reach any tmux field, for Claude or Codex. The
  lead's earlier hope ("Claude may already show it") is withdrawn; the sample only confirms the negative. Claude's
  working-state comes from the hooks below.
- If it does not surface readably, the hook route: `UserPromptSubmit` → working (fires every turn, reliable);
  `Stop` → idle (does NOT fire on a user interrupt — handle that, or an interrupted seat stays "working"; `StopFailure` on
  an API error); `PermissionRequest` (matcher = tool name) → waiting, not delayed. (`Notification`/`permission_prompt`
  also marks waiting but only after ~6 s; `Notification`/`idle_prompt` ~60 s after a response.) A hook `command` can write
  a file or run `tmux select-pane -T` / set a tmux option.

# Transcript save before compaction (parked feature, facts for later)

- `PreCompact` fires before every compaction; matcher `manual` (/compact) or `auto`; stdin adds `trigger`,
  `custom_instructions`, and carries `transcript_path`, `session_id`. Plain stdout becomes the compaction summary
  instructions (≤10,000 chars), not context.
- `SessionStart` fires again after compaction and on resume/clear/fork; `source` tells which; its plain stdout IS added to
  context — so a pointer to the saved transcript can be injected after autocompact. (`mcp_tool` hooks are skipped at
  launch; use a `command` hook.) This is the clean native answer to Majkee's "cache transcript so the agent is not
  confused after autocompact" — no watcher, no window.

# Group notice / phone

- Built-in alert: `preferredNotifChannel` (auto/terminal_bell/iterm2/kitty/ghostty) — alerts only in detected terminals.
- Scripted: the `Notification` hook (matchers permission_prompt, idle_prompt, auth_success, elicitation_dialog…); stdin
  has `message`, `title`, `notification_type`; a `command` hook can call a phone-push service. Nothing is built in for
  phone push. In tmux, desktop notifications need `set -g allow-passthrough on`, and a pane in a window you are not
  viewing sends none — which is why the group notice belongs in the tmux status row (every grouped terminal sees it), not
  in a per-pane alert.

# Pane title (route 4)

- No Claude Code setting sets a tmux pane title or pane-border text; it is tmux-side (`select-pane -T`,
  `pane-border-format`), driven by a hook `command` or the statusLine script. Claude sets the terminal/tab title itself
  (same off switch as above). So route 4 is built from tmux options fed by Claude's data, never by Claude directly.
