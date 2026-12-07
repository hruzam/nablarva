#!/usr/bin/env bash
# teardown.sh — undoes exactly what raw/layout.made lists, last line first (s17).
# Written 2026-12-07 by trajectory for lead.seswin; NOT RUN by its author.
#   pane  -> kill-pane, only if that pane still exists, sits in window sandbox:claude-sample and
#            was started with relay-pane.sh; otherwise reported and left alone
#   opt   -> the earlier local value is set back, or the local value is unset if there was none
#   arr   -> the session's own status-format array is unset (it had none before layout.sh)
# Never kill-server, never a session, nothing that is not on the record. Every tmux call names
# the server. (Existence is checked with list-panes: on tmux 3.7c display-message -t <missing pane>
# exits 0 with empty fields.) When every line is undone the record is renamed layout.made.undone.<epoch>.
set -u

here=/home/hruzam/.cache/nablarva/session-window
made="$here/raw/layout.made"
SRV=sandbox-server
T() { tmux -L "$SRV" "$@"; }
refuse() { printf 'teardown: REFUSED: %s\n' "$1" >&2; exit 1; }

[ -f "$made" ] || refuse "nothing on record ($made)"
sp=$(T display-message -p -t '=sandbox:' '#{socket_path}' 2>/dev/null) || refuse "-L $SRV has no session =sandbox"
[ "${sp##*/}" = "$SRV" ] || refuse "socket is $sp, not .../$SRV"

fail=0
mapfile -t lines < <(grep -v '^#' "$made")
for (( i = ${#lines[@]} - 1; i >= 0; i-- )); do
  IFS=$'\t' read -r kind a b c had prev <<< "${lines[i]}"
  case "$kind" in
    pane)  # a = pane id, b = window target
      if ! T list-panes -a -F '#{pane_id}' 2>/dev/null | grep -qx -- "$a"; then
        printf 'pane %s: already gone\n' "$a"; continue
      fi
      in_win=$(T list-panes -t "$b" -F '#{pane_id}' 2>/dev/null | grep -cx -- "$a")
      start=$(T display-message -p -t "$a" '#{pane_start_command}' 2>/dev/null)
      if [ "$in_win" = 1 ] && [[ $start == *relay-pane.sh* ]]; then
        T kill-pane -t "$a" && printf 'pane %s: closed\n' "$a" || { printf 'pane %s: kill-pane failed\n' "$a"; fail=1; }
      else
        printf 'pane %s: not the relay pane in %s any more; left alone\n' "$a" "$b"; fail=1
      fi ;;
    opt)   # a = scope, b = target, c = option name
      flag=''; [ "$a" = window ] && flag=-w
      if ! T list-panes -t "$b" -F x >/dev/null 2>&1; then
        printf 'opt %s on %s: target gone; nothing to undo\n' "$c" "$b"; continue
      fi
      if [ "$had" = 1 ]; then
        T set-option $flag -t "$b" "$c" "$prev" && printf 'opt %s on %s: set back\n' "$c" "$b" \
          || { printf 'opt %s on %s: set back failed\n' "$c" "$b"; fail=1; }
      else
        T set-option $flag -u -t "$b" "$c" && printf 'opt %s on %s: unset\n' "$c" "$b" \
          || { printf 'opt %s on %s: unset failed\n' "$c" "$b"; fail=1; }
      fi ;;
    arr)   # a = scope (session), b = target, c = array option name
      if ! T list-panes -t "$b" -F x >/dev/null 2>&1; then
        printf 'arr %s on %s: target gone; nothing to undo\n' "$c" "$b"; continue
      fi
      T set-option -u -t "$b" "$c" && printf 'arr %s on %s: unset\n' "$c" "$b" \
        || { printf 'arr %s on %s: unset failed\n' "$c" "$b"; fail=1; }
      ;;
    '') ;;
    *) printf 'unknown record line: %s\n' "${lines[i]}"; fail=1 ;;
  esac
done

if [ "$fail" = 0 ]; then
  mv "$made" "$made.undone.$(date +%s)" && printf 'teardown: done; record kept as %s.undone.*\n' "$made"
else
  printf 'teardown: some lines were not undone; record left in place: %s\n' "$made" >&2; exit 1
fi
