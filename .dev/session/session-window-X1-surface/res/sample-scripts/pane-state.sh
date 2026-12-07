#!/usr/bin/env bash
# pane-state.sh <working|idle|waiting> — Claude hook command of the Claude sample (step 3).
# Wired in claude-sample*.settings.json: UserPromptSubmit -> working, Stop -> idle,
# PermissionRequest -> waiting. Sets the pane options @seat_state and @seat_state_at (epoch)
# on $TMUX_PANE and appends one JSON line to raw/state-events.jsonl.
# Acts ONLY when $TMUX names a socket whose basename is sandbox-server and $TMUX_PANE is set;
# otherwise does nothing. Talks to the socket named in $TMUX (tmux -S), never to -L.
# Prints NOTHING (a UserPromptSubmit hook's stdout enters the model's context) and always
# exits 0 (exit 2 would block the prompt or the stop).
exec >/dev/null 2>&1
set -u

here=${SWKIT_DIR:-/home/hruzam/.cache/nablarva/session-window}
state=${1:-}

# Drain the hook's JSON from stdin (never block when run by hand from a terminal).
input=''
[ -t 0 ] || input=$(timeout 2 cat)

case "$state" in working|idle|waiting) ;; *) exit 0 ;; esac
[ -n "${TMUX:-}" ] && [ -n "${TMUX_PANE:-}" ] || exit 0
sock=${TMUX%%,*}
[ "${sock##*/}" = sandbox-server ] || exit 0
case "$TMUX_PANE" in %[0-9]*) ;; *) exit 0 ;; esac

now=$(date +%s)
tmux -S "$sock" set-option -p -t "$TMUX_PANE" @seat_state "$state"
tmux -S "$sock" set-option -p -t "$TMUX_PANE" @seat_state_at "$now"

# Event record (private, scratch only): time, pane, state, the hook's event name and short id.
ev=$(printf '%s' "$input" | jq -r '.hook_event_name // empty' 2>/dev/null | tr -cd 'A-Za-z')
sid=$(printf '%s' "$input" | jq -r '.session_id // empty' 2>/dev/null | tr -cd '0-9a-fA-F-' | cut -c1-8)
mkdir -p "$here/raw"
jq -cn --argjson ts "$now" --arg pane "$TMUX_PANE" --arg state "$state" --arg ev "$ev" --arg sid "$sid" \
  '{ts: $ts, pane: $pane, state: $state, event: $ev, sid: $sid}' >> "$here/raw/state-events.jsonl"
exit 0
