#!/usr/bin/env bash
# bind.sh <seat> <pane> --cli codex|claude — binds a seat the kit does not start itself (the Codex sample), from the
# operator's or the head's shell, BEFORE its CLI starts in <pane>. Tmux test server only.
#
# Refuses unless: the named server answers (-L sandbox-server, or $SEATREC_TMUX_SOCKET) with session sandbox; <pane>
# sits in the CLI's sample window of session sandbox (codex → codex-sample, claude → claude-sample; by window id, so
# grouped sessions do not matter; never sandbox-terwor); the pane does not already run the CLI.
# Then, in the run folder (0600 files): "bound <seat> <pane>" and the pane's earlier @seat_name / @seat_generation in
# kit.made (teardown.sh puts them back, whether the CLI still runs or not); python -B seatrec.py bind <seat>
# --socket <server> --pane <pane> --cli <cli>; one receipt line in start-receipt.log with bind's result, or the refusal.
# It starts nothing and writes no owned-part field beyond bind's own (the roster maintainer's state-set does).
set -u
. "$(dirname "${BASH_SOURCE[0]}")/kitlib.sh"

seat=${1-} pane=${2-}
run_dir
open_receipt
refuse() { receipt REFUSED "bind.sh: $1"; printf 'bind: REFUSED: %s\n' "$1" >&2; exit 1; }

[ $# -eq 4 ] && [ "$3" = --cli ] || refuse 'usage: bind.sh <seat> <pane> --cli codex|claude'
cli=$4
case "$cli" in
  codex) want=$KIT_CODEX_WINDOW ;;
  claude) want=$KIT_WINDOW ;;
  *) refuse "--cli must be codex or claude, got '$cli'" ;;
esac
valid_seat "$seat" || refuse "bad seat name '$seat'"
valid_pane "$pane" || refuse "'$pane' is not a pane id like %0"
[ -n "$PYTHON" ] || refuse 'python3 is not on PATH'
[ -r "$SEATREC" ] || refuse "missing: $SEATREC"

check_server
check_pane "$pane" "$want"
[ "$P_CMD" != "$cli" ] || refuse "pane $pane already runs $cli; bind before the CLI starts"

# Before the change: the seat's pane and the pane's earlier seat options, then a fresh look at the target.
record bound "$seat" "$pane"
for opt in @seat_name @seat_generation; do
  IFS=$US read -r had prev <<< "$(local_opt -p "$pane" "$opt")"
  record seatopt "$pane" "$opt" "$had" "${prev-}"
done
check_server
check_pane "$pane" "$want"
[ "$P_CMD" != "$cli" ] || refuse "pane $pane started $cli meanwhile; not bound"

bind_out=$("$PYTHON" -B "$SEATREC" bind "$seat" --socket "$SERVER_SOCKET" --pane "$pane" --cli "$cli" 2>&1)
bind_rc=$?
printf '%s\n' "$bind_out"
bind_line=$(printf '%s' "$bind_out" | tr '\n' ' ')
[ "$bind_rc" = 0 ] || refuse "seatrec.py bind failed (rc $bind_rc): $bind_line"
gen=$(printf '%s' "$bind_out" | sed -n 's/^bound .* generation \([0-9][0-9]*\) to pane .*/\1/p')
receipt bind.sh "rc 0, generation ${gen:-?}, cli $cli, pane $pane pid $P_PID in window $P_WIN ($want of $KIT_SESSION): $bind_line"
