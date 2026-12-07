#!/usr/bin/env bash
# start-codex-sample.sh [nohooks|plain] — starts the Codex sample session. Default: nohooks.
#   nohooks: codex --no-daemon --disable hooks   (own embedded server; your config otherwise, footer included)
#   plain:   codex                   (your config as is, hooks included)
# Run by hand only, from the shell in window codex-sample of session sandbox on
# tmux server sandbox-server. Refuses anywhere else.
set -u

here=/home/hruzam/.cache/nablarva/session-window
want_socket=sandbox-server
want_target=sandbox:codex-sample
want_pane=%0    # pane id of codex-sample on sandbox-server (RUNBOOK, Fixed facts)
workdir="$here/sample-codex"

mode=${1:-nohooks}
case "$mode" in
  nohooks) cmd=(codex --no-daemon --disable hooks) ;;
  plain)   cmd=(codex) ;;
  *) printf 'REFUSED: unknown mode "%s" (use nohooks or plain)\n' "$mode" >&2; exit 2 ;;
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

command -v codex >/dev/null || refuse 'codex is not on PATH'

mkdir -p "$workdir" "$here/raw" || refuse "cannot create $workdir"
cd "$workdir" || refuse "cannot cd to $workdir"

cat <<MSG
This starts ONE interactive Codex session (the Codex sample, mode: $mode).
  command:   ${cmd[*]}
  where:     tmux server $want_socket, $want_target, pane $want_pane, working directory $workdir
  config:    your own ~/.codex/config.toml and global AGENTS.md; no profile requested.
MSG
if [ "$mode" = nohooks ]; then
  cat <<MSG
  hooks:     OFF for this session (--disable hooks), own server (--no-daemon). The footer config is unchanged.
MSG
else
  cat <<MSG
  hooks:     ON. Effect outside the scratch folder: the global SessionStart hook
             attempts a git pull in ~/.remote and can read a task file from there
             into the session, before anything is typed.
MSG
fi
cat <<MSG
  DO NOT TYPE ANYTHING INTO IT. The group sends it zero input.
             A folder-trust prompt is possible here and is yours to answer;
             quitting is also an answer.
  to stop:   press Ctrl+C (twice if it asks), or Ctrl+D.
MSG
# Confirm by hand. Ctrl+C ends the script here (SIGINT); EOF exits 1. No marker, no exec.
read -r -p 'Enter to start, Ctrl+C to cancel: ' _ || { printf '\nCancelled: nothing started.\n' >&2; exit 1; }
# marker for afterwards: find ~/.codex -newer this file (candidates only, see README)
touch "$here/raw/codex-sample.$mode.started"
printf 'Checks passed (server %s, %s, pane %s). Starting in %s ...\n' "$want_socket" "$got" "$TMUX_PANE" "$PWD"
exec "${cmd[@]}"
