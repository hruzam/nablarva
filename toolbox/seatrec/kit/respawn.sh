#!/usr/bin/env bash
# respawn.sh <seat> <pane> — gives a dead Claude pane its shell back, for a restart in the same pane. Test server only.
#
# Refuses unless: the named server answers (-L sandbox-server, or $SEATREC_TMUX_SOCKET) with session sandbox; <pane>
# sits in window claude-sample of session sandbox; the run folder's kit.made has "bound <seat> <pane>" (start-claude.sh
# writes it); and the pane is dead (pane_dead = 1 — kept by layout.sh's remain-on-exit after Claude exited).
# Then respawn-pane -t <pane> with the shell, and nothing else: no bind, no CLI. The start is typed again after it:
#     exec bash <kit>/start-claude.sh <seat> <pane>
# The shell: the pane's own start command when it had none (the shell it was made with); otherwise the server's
# default-shell, read and named explicitly. Nothing is recorded: the pane is the operator's, its options untouched.
set -u
. "$(dirname "${BASH_SOURCE[0]}")/kitlib.sh"

[ $# -eq 2 ] || refuse 'usage: respawn.sh <seat> <pane>'
seat=$1 pane=$2
valid_seat "$seat" || refuse "bad seat name '$seat'"
valid_pane "$pane" || refuse "'$pane' is not a pane id like %1"

check_server
check_pane "$pane"
[ -f "$MADE" ] && grep -qxF "bound${US}${seat}${US}${pane}" "$MADE" \
  || refuse "pane $pane is not the pane the run folder recorded for seat $seat ($MADE)"
dead=$(T display-message -p -t "$pane" '#{pane_dead}') || refuse "cannot read pane_dead of $pane"
[ "$dead" = 1 ] || refuse "pane $pane is not dead (its CLI still runs); respawn only a pane whose CLI has exited"

start=$(T display-message -p -t "$pane" '#{pane_start_command}') || refuse "cannot read the start command of $pane"
if [ -z "$start" ]; then
  T respawn-pane -t "$pane" || refuse "respawn-pane failed"
else
  shell=$(T show-options -gv default-shell) && [ -n "$shell" ] || refuse 'cannot read the server default-shell'
  T respawn-pane -t "$pane" "$shell" || refuse "respawn-pane failed"
fi
printf 'respawn: pane %s runs a shell again (pid %s). Next, typed in it:\n  exec bash %s/start-claude.sh %s %s\n' \
  "$pane" "$(T display-message -p -t "$pane" '#{pane_pid}')" "$KIT_DIR" "$seat" "$pane"
