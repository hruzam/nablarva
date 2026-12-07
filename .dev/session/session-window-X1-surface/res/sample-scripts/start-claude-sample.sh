#!/usr/bin/env bash
# start-claude-sample.sh [baseline|multiline] — starts the Claude sample session.
# Run by hand only, from the shell in window claude-sample of session sandbox on
# tmux server sandbox-server. Refuses anywhere else.
set -u

here=/home/hruzam/.cache/nablarva/session-window
want_socket=sandbox-server
want_target=sandbox:claude-sample
want_pane=%1    # pane id of claude-sample on sandbox-server (RUNBOOK, Fixed facts)
workdir="$here/sample-claude"
model=sonnet    # cheapest alias that reports a reasoning effort (see README)
effort=low

mode=${1:-baseline}
case "$mode" in
  baseline)  settings="$here/claude-sample.settings.json";           sl="$here/statusline-tee.sh" ;;
  multiline) settings="$here/claude-sample.multiline.settings.json"; sl="$here/statusline-multiline.sh" ;;
  *) printf 'REFUSED: unknown mode "%s" (use baseline or multiline)\n' "$mode" >&2; exit 2 ;;
esac

refuse() { printf 'REFUSED: %s\n' "$1" >&2; exit 1; }

[ -n "${TMUX:-}" ]      || refuse 'not inside tmux ($TMUX is empty)'
[ -n "${TMUX_PANE:-}" ] || refuse '$TMUX_PANE is empty'
[ "$TMUX_PANE" = "$want_pane" ] || refuse "this is pane $TMUX_PANE, not $want_pane (the original pane of $want_target)"
sock=${TMUX%%,*}
[ "${sock##*/}" = "$want_socket" ] || refuse "\$TMUX names socket '${sock##*/}', not '$want_socket'"

got_sock=$(tmux -L "$want_socket" display-message -p -t "$TMUX_PANE" '#{socket_path}' 2>/dev/null) \
  || refuse "tmux -L $want_socket cannot see pane $TMUX_PANE"
[ "$got_sock" = "$sock" ] || refuse "tmux -L $want_socket is $got_sock, but \$TMUX is $sock"

got=$(tmux -L "$want_socket" display-message -p -t "$TMUX_PANE" '#{session_name}:#{window_name}' 2>/dev/null) \
  || refuse "tmux -L $want_socket cannot see pane $TMUX_PANE"
[ "$got" = "$want_target" ] || refuse "this pane is in '$got', not '$want_target'"

command -v claude >/dev/null || refuse 'claude is not on PATH'
[ -r "$settings" ] || refuse "settings file missing: $settings"
[ -r "$sl" ]       || refuse "status-line script missing: $sl"
[ -r "$here/pane-state.sh" ] || refuse "hook script missing: $here/pane-state.sh"

mkdir -p "$workdir" "$here/raw" || refuse "cannot create $workdir"
cd "$workdir" || refuse "cannot cd to $workdir"

cat <<MSG
This starts ONE interactive Claude Code session (the Claude sample, mode: $mode).
  command:   claude --settings $settings --model $model --effort $effort
  where:     tmux server $want_socket, $want_target, pane $want_pane, working directory $workdir
  status:    every status-line render is appended to $here/raw/statusline-input.jsonl
  hooks:     prompt in -> working, stop -> idle, permission prompt -> waiting: pane-state.sh sets
             @seat_state on this pane (log: $here/raw/state-events.jsonl). Claude holds these
             hooks back until the folder-trust dialog is accepted.
  not set:   no --permission-mode, no --setting-sources, no --strict-mcp-config:
             your settings layers, plugins and connectors load as every day.
  to stop:   type /exit, or press Ctrl+C twice (Ctrl+D on an empty prompt also ends it).
             A trust or permission dialog is yours to answer.
MSG

# Confirm by hand. Ctrl+C ends the script here (SIGINT); EOF exits 1. No marker, no exec.
read -r -p 'Enter to start, Ctrl+C to cancel: ' _ || { printf '\nCancelled: nothing started.\n' >&2; exit 1; }
# marker for afterwards: find ~/.claude ~/.claude.json -newer this file
touch "$here/raw/claude-sample.$mode.started"
printf 'Checks passed (server %s, %s, pane %s). Starting in %s ...\n' "$want_socket" "$got" "$TMUX_PANE" "$PWD"
exec claude --settings "$settings" --model "$model" --effort "$effort"
