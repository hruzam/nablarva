#!/usr/bin/env bash
# layout.sh <seat> <claude-pane> — a relay pane of three rows under the seat's Claude pane. Tmux test server only.
#
# Refuses unless: the named server answers (-L sandbox-server, or $SEATREC_TMUX_SOCKET) with session sandbox; the
# pane sits in window claude-sample of session sandbox, runs claude and carries @seat_name <seat>; the reader finds
# <seat> on that very pane at the pane's own @seat_generation; no relay pane for this pane is on record yet.
# Then, each line recorded in the run folder's kit.made (teardown.sh undoes them, last first):
#   winsize  the window's size and its own window-size option, BEFORE anything changes (a restore point: teardown
#            resizes back first and only then puts window-size back — kit fix: a resize comes before the unset)
#   paneopt  the Claude pane's own remain-on-exit, then set to on: when Claude exits (/exit) the pane is kept dead, so
#            respawn.sh can give it back its shell for a restart in the same pane (teardown.sh restores the option)
#   pane     split-window -v -l 3 -d under the Claude pane (the CLI keeps focus), running
#            relay.py <seat> --expect-gen <current generation> with stdin /dev/null
# No window is resized here and window-size is not touched. Nothing server-wide, no other session.
set -u
. "$(dirname "${BASH_SOURCE[0]}")/kitlib.sh"

[ $# -eq 2 ] || refuse 'usage: layout.sh <seat> <claude-pane>'
seat=$1 pane=$2
valid_seat "$seat" || refuse "bad seat name '$seat'"
valid_pane "$pane" || refuse "'$pane' is not a pane id like %1"
[ -n "$PYTHON" ] || refuse 'python3 is not on PATH'
[ -r "$RELAY" ] || refuse "missing: $RELAY"

check_server
check_pane "$pane"
[ "$P_CMD" = claude ] || refuse "pane $pane runs '$P_CMD', not claude; start it with start-claude.sh first"
name=$(T display-message -p -t "$pane" '#{@seat_name}') || refuse "cannot read @seat_name of $pane"
[ "$name" = "$seat" ] || refuse "pane $pane carries @seat_name '$name', not '$seat'"
pgen=$(T display-message -p -t "$pane" '#{@seat_generation}') || refuse "cannot read @seat_generation of $pane"

# The record, by name: its pane must be this pane and its generation the pane's own.
read_json=$("$PYTHON" -B "$SEATREC" read "$seat" --json)
rc=$?
[ "$rc" = 0 ] || [ "$rc" = 1 ] || refuse "seatrec.py read $seat exited $rc (rebound or unreadable); not laid out"
IFS=$US read -r rgen rpane <<< "$(printf '%s' "$read_json" | "$PYTHON" -I -B -c '
import json, sys
r = json.load(sys.stdin)
print("%s\t%s" % (r.get("generation"), (r.get("process") or {}).get("pane")))')"
[ "$rpane" = "$pane" ] || refuse "the record of $seat names pane '$rpane', not $pane"
[[ $rgen =~ ^[0-9]+$ ]] && [ "$rgen" = "$pgen" ] \
  || refuse "the record of $seat is at generation '$rgen', the pane carries '$pgen'"

run_dir
if [ -f "$MADE" ]; then
  while IFS=$US read -r kind a b c _; do
    [ "$kind" = pane ] && [ "$c" = "$pane" ] && pane_exists "$a" \
      && refuse "relay pane $a under $pane is already on record ($MADE); teardown.sh first"
  done < "$MADE"
fi

# Restore point, before the change.
IFS=$US read -r ww wh <<< "$(T display-message -p -t "$P_WIN" "#{window_width}${US}#{window_height}")"
IFS=$US read -r had prev <<< "$(local_opt -w "$P_WIN" window-size)"
record winsize "$P_WIN" "$ww" "$wh" "$had" "${prev-}"

# A fresh look at the target right before the change.
check_server
check_pane "$pane"
[ "$P_CMD" = claude ] || refuse "pane $pane stopped running claude"

IFS=$US read -r had prev <<< "$(local_opt -p "$pane" remain-on-exit)"
record paneopt "$pane" remain-on-exit "$had" "${prev-}"
T set-option -p -t "$pane" remain-on-exit on || refuse "set-option remain-on-exit on $pane failed (recorded; run teardown.sh)"

env_args=()
[ -n "${SEATREC_STATE_DIR:-}" ] && env_args=(-e "SEATREC_STATE_DIR=$SEATREC_STATE_DIR")
cmd="exec $(printf '%q' "$PYTHON") -B $(printf '%q' "$RELAY") $(printf '%q' "$seat") --expect-gen $rgen </dev/null"
rp=$(T split-window -v -l 3 -d -t "$pane" -c "$RUN_DIR" "${env_args[@]}" -P -F '#{pane_id}' "$cmd") \
  || refuse 'split-window failed (nothing made)'
record pane "$rp" "$P_WIN" "$pane" "$seat"
h=$(T display-message -p -t "$rp" '#{pane_height}')
if [ "$h" != 3 ]; then
  T resize-pane -t "$rp" -y 3 || printf 'layout: relay pane %s is %s rows, resize-pane failed\n' "$rp" "$h" >&2
fi

printf 'layout: relay pane %s under %s (seat %s, generation %s) on %s. Record: %s\n' \
  "$rp" "$pane" "$seat" "$rgen" "$SERVER_SOCKET" "$MADE"
