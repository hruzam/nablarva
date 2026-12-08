#!/usr/bin/env bash
# teardown.sh — undoes exactly what the run folder's kit.made lists, last line first. Tmux test server only.
#   pane     <relay> <window> <claude-pane> <seat>: kill-pane, only while that pane still exists, sits in the recorded
#            window, that window is still claude-sample of session sandbox, and it was started with relay.py <seat>
#   seatopt  <pane> <@seat_*> <had> <prev>: the pane option set back to what it was before the bind (start-claude.sh's,
#            or bind.sh's in window codex-sample),
#            or unset when the pane had none (kit fix: no @seat_* left behind)
#   paneopt  <pane> remain-on-exit <had> <prev>: the Claude pane's own remain-on-exit set back, or unset
#   bound    <seat> <pane>: nothing to undo (respawn.sh's record of which pane a seat was started in)
#   winsize  <window> <w> <h> <had> <prev>: when the window's size changed, resize-window back FIRST; then its own
#            window-size option set back or unset (kit fix: unsetting window-size alone does not resize a window with
#            no client, and resize-window itself sets window-size to manual)
# Every change is preceded by a fresh look at the server and the target. Never a session, never kill-server, nothing
# that is not on the record. When every line is undone the record is renamed kit.made.undone.<epoch>.
set -u
. "$(dirname "${BASH_SOURCE[0]}")/kitlib.sh"
[ $# -eq 0 ] || refuse 'usage: teardown.sh (no arguments; it reads the run folder record)'
[ -f "$MADE" ] || refuse "nothing on record ($MADE)"
check_server

fail=0
mapfile -t lines < <(grep -v '^#' "$MADE")
for (( i = ${#lines[@]} - 1; i >= 0; i-- )); do
  line=${lines[i]}
  [ -n "$line" ] || continue
  IFS=$US read -r kind a b c d e <<< "$line"
  check_server
  case "$kind" in
    pane)  # a relay pane, b window, c claude pane, d seat
      if ! pane_exists "$a"; then printf 'pane %s: already gone\n' "$a"; continue; fi
      in_win=$(T list-panes -t "$b" -F '#{pane_id}' 2>/dev/null | grep -cxF -- "$a")
      start=$(T display-message -p -t "$a" '#{pane_start_command}' 2>/dev/null)
      if [ "$in_win" = 1 ] && window_ours "$b" && [[ $start == *relay.py*" $d "* ]]; then
        T kill-pane -t "$a" && printf 'pane %s: closed\n' "$a" || { printf 'pane %s: kill-pane failed\n' "$a"; fail=1; }
      else
        printf 'pane %s: not the relay pane of %s in %s any more; left alone\n' "$a" "$d" "$b"; fail=1
      fi ;;
    bound) ;;
    seatopt|paneopt)  # a pane, b option, c had, d previous value
      case "$kind:$b" in seatopt:@seat_*|paneopt:remain-on-exit) ;;
        *) printf '%s %s: not an option the kit sets; left alone\n' "$kind" "$b"; fail=1; continue ;; esac
      if ! pane_exists "$a"; then printf 'pane %s %s: pane gone; nothing to undo\n' "$a" "$b"; continue; fi
      IFS=$US read -r _ _ pw _ <<< "$(pane_info "$a")"
      if ! { window_ours "$pw" || { [ "$kind" = seatopt ] && window_ours "$pw" "$KIT_CODEX_WINDOW"; }; }; then
        printf 'pane %s %s: not in %s or %s any more; left alone\n' "$a" "$b" "$KIT_WINDOW" "$KIT_CODEX_WINDOW"; fail=1; continue
      fi
      if [ "$c" = 1 ]; then
        T set-option -p -t "$a" "$b" "${d-}" && printf 'pane %s %s: set back\n' "$a" "$b" \
          || { printf 'pane %s %s: set back failed\n' "$a" "$b"; fail=1; }
      elif [ -n "$(T show-options -p -q -t "$a" "$b" 2>/dev/null)" ]; then
        T set-option -p -u -t "$a" "$b" && printf 'pane %s %s: unset\n' "$a" "$b" \
          || { printf 'pane %s %s: unset failed\n' "$a" "$b"; fail=1; }
      else
        printf 'pane %s %s: already unset\n' "$a" "$b"
      fi ;;
    winsize)  # a window, b width, c height, d had, e previous window-size
      if ! T list-windows -a -F '#{window_id}' 2>/dev/null | grep -qxF -- "$a"; then
        printf 'window %s: gone; nothing to undo\n' "$a"; continue
      fi
      if ! window_ours "$a"; then printf 'window %s: not %s any more; left alone\n' "$a" "$KIT_WINDOW"; fail=1; continue; fi
      IFS=$US read -r cw ch <<< "$(T display-message -p -t "$a" "#{window_width}${US}#{window_height}")"
      if [ "$cw" != "$b" ] || [ "$ch" != "$c" ]; then
        T resize-window -t "$a" -x "$b" -y "$c" && printf 'window %s: resized back to %sx%s\n' "$a" "$b" "$c" \
          || { printf 'window %s: resize-window failed\n' "$a"; fail=1; continue; }
      fi
      IFS=$US read -r nhad nprev <<< "$(local_opt -w "$a" window-size)"
      if [ "$d" = 1 ]; then
        [ "$nhad" = 1 ] && [ "${nprev-}" = "${e-}" ] || { T set-option -w -t "$a" window-size "${e-}" \
          && printf 'window %s window-size: set back\n' "$a" || { printf 'window %s window-size: set back failed\n' "$a"; fail=1; }; }
      elif [ "$nhad" = 1 ]; then
        T set-option -w -u -t "$a" window-size && printf 'window %s window-size: unset\n' "$a" \
          || { printf 'window %s window-size: unset failed\n' "$a"; fail=1; }
      fi ;;
    *) printf 'unknown record line: %s\n' "$line"; fail=1 ;;
  esac
done

if [ "$fail" = 0 ]; then
  mv "$MADE" "$MADE.undone.$(date +%s)" && printf 'teardown: done; record kept as %s.undone.*\n' "$MADE"
else
  printf 'teardown: some lines were not undone; record left in place: %s\n' "$MADE" >&2
  exit 1
fi
