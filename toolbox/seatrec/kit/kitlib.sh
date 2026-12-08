# kitlib.sh — sourced by start-claude.sh, layout.sh and teardown.sh. Not run on its own.
#
# The kit works on the tmux test server only: `tmux -L sandbox-server`, or `tmux -S "$SEATREC_TMUX_SOCKET"` when that
# is set (the tests' private servers). Every tmux call goes through T, so every call names its server. The kit acts
# only in session `sandbox`, window `claude-sample` (docs/test-places.md); never `sandbox-terwor`, never server-wide.
#
# Run folder (private, outside Git): $SEATREC_KIT_RUN, else ${XDG_CACHE_HOME:-~/.cache}/nablarva/seatrec-kit.
# Its record `kit.made` lists, one tab-separated line each, what the kit made; teardown.sh undoes it, last line first.

KIT_SERVER=sandbox-server
KIT_SESSION=sandbox
KIT_WINDOW=claude-sample
KIT_FOREIGN_SESSION=sandbox-terwor
KIT_CODEX_WINDOW=codex-sample   # bind.sh --cli codex only: the Codex sample the kit binds but never starts

# Every file the kit writes is 0600 and every folder 0700 (start-claude.sh puts the caller's umask back before exec).
KIT_CALLER_UMASK=$(umask)
umask 077

KIT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
TOOL_DIR=$(dirname "$KIT_DIR")
WRITER="$TOOL_DIR/seatrec_write.py"
SEATREC="$TOOL_DIR/seatrec.py"
RELAY="$TOOL_DIR/relay.py"
RUN_DIR=${SEATREC_KIT_RUN:-${XDG_CACHE_HOME:-$HOME/.cache}/nablarva/seatrec-kit}
MADE="$RUN_DIR/kit.made"
US=$'\t'

if [ -n "${SEATREC_TMUX_SOCKET:-}" ]; then
  KIT_SRV_DESC="-S $SEATREC_TMUX_SOCKET"
  T() { tmux -S "$SEATREC_TMUX_SOCKET" "$@"; }
else
  KIT_SRV_DESC="-L $KIT_SERVER"
  T() { tmux -L "$KIT_SERVER" "$@"; }
fi

kit_name=${0##*/}
kit_name=${kit_name%.sh}
refuse() { printf '%s: REFUSED: %s\n' "$kit_name" "$1" >&2; exit 1; }

# check_server — the named server answers, it is the one we mean, and session sandbox exists. Sets SERVER_SOCKET.
check_server() {
  if [ -n "${SEATREC_TMUX_SOCKET:-}" ]; then
    case "$SEATREC_TMUX_SOCKET" in /*) ;; *) refuse "SEATREC_TMUX_SOCKET must be an absolute path" ;; esac
    [ "${SEATREC_TMUX_SOCKET##*/}" != default ] || refuse "SEATREC_TMUX_SOCKET names a 'default' socket; never the default server"
  fi
  SERVER_SOCKET=$(T display-message -p -t "=$KIT_SESSION:" '#{socket_path}' 2>/dev/null) \
    || refuse "no session =$KIT_SESSION on tmux $KIT_SRV_DESC"
  [ -n "$SERVER_SOCKET" ] || refuse "tmux $KIT_SRV_DESC gave no socket path"
  if [ -n "${SEATREC_TMUX_SOCKET:-}" ]; then
    [ "$SERVER_SOCKET" = "$SEATREC_TMUX_SOCKET" ] || refuse "server socket is $SERVER_SOCKET, not $SEATREC_TMUX_SOCKET"
  else
    [ "${SERVER_SOCKET##*/}" = "$KIT_SERVER" ] || refuse "server socket is $SERVER_SOCKET, not .../$KIT_SERVER"
  fi
}

valid_seat() { [[ $1 =~ ^[a-z0-9][a-z0-9.-]{0,63}$ ]]; }
valid_pane() { [[ $1 =~ ^%[0-9]{1,9}$ ]]; }

# pane_exists <pane> — list-panes, not display-message (tmux 3.7c answers display-message -t <gone> with exit 0).
pane_exists() { T list-panes -a -F '#{pane_id}' 2>/dev/null | grep -qxF -- "$1"; }

# window_ours <window_id> [name] — the window is named <name> (default claude-sample) and is a window of session
# sandbox (by id, so a grouped session's own name never matters — kit fix), and session sandbox-terwor does not hold it.
window_ours() {
  local wid=$1 want=${2:-$KIT_WINDOW} name
  T list-windows -t "=$KIT_SESSION" -F '#{window_id}' 2>/dev/null | grep -qxF -- "$wid" || return 1
  if T has-session -t "=$KIT_FOREIGN_SESSION" 2>/dev/null; then
    T list-windows -t "=$KIT_FOREIGN_SESSION" -F '#{window_id}' 2>/dev/null | grep -qxF -- "$wid" && return 1
  fi
  name=$(T display-message -p -t "$wid" '#{window_name}' 2>/dev/null) || return 1
  [ "$name" = "$want" ]
}

# pane_info <pane> — "pane_id<TAB>pane_pid<TAB>window_id<TAB>pane_current_command" or fails.
pane_info() {
  local out
  pane_exists "$1" || return 1
  out=$(T display-message -p -t "$1" "#{pane_id}${US}#{pane_pid}${US}#{window_id}${US}#{pane_current_command}" 2>/dev/null) \
    || return 1
  [ "${out%%"$US"*}" = "$1" ] || return 1
  printf '%s\n' "$out"
}

# check_pane <pane> [window name] — the pane exists on the named server and sits in our window (default
# claude-sample). Sets P_PID, P_WIN, P_CMD.
check_pane() {
  local info want=${2:-$KIT_WINDOW}
  info=$(pane_info "$1") || refuse "no pane $1 on tmux $KIT_SRV_DESC"
  IFS=$US read -r _ P_PID P_WIN P_CMD <<< "$info"
  window_ours "$P_WIN" "$want" || refuse "pane $1 is in window $P_WIN, not window $want of session $KIT_SESSION"
}

# run_dir — the private run folder, made 0700, refused inside a Git work tree.
run_dir() {
  mkdir -p "$RUN_DIR" && chmod 700 "$RUN_DIR" || refuse "cannot make the run folder $RUN_DIR"
  if command -v git >/dev/null && git -C "$RUN_DIR" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    refuse "the run folder $RUN_DIR is inside a Git work tree; set SEATREC_KIT_RUN outside Git"
  fi
}

# record <kind> <fields...> — one tab-separated line in kit.made (0600).
record() {
  local IFS=$US
  printf '%s\n' "$*" >> "$MADE" && chmod 600 "$MADE" || refuse "cannot write the record $MADE"
}

# receipt <event> <detail> — one timed line in the run folder's start-receipt.log (0600), once RECEIPT is set:
# "<UTC, ms> <seat> <pane> pid=<pid> <event>: <detail>". start-claude.sh and bind.sh write it.
RECEIPT=
receipt() {
  [ -n "$RECEIPT" ] || return 0
  printf '%s %s %s pid=%s %s: %s\n' "$(date -u +%Y-%m-%dT%H:%M:%S.%3NZ)" "${seat:--}" "${pane:--}" "$$" "$1" "$2" \
    >> "$RECEIPT" 2>/dev/null
}
open_receipt() {
  RECEIPT="$RUN_DIR/start-receipt.log"
  : >> "$RECEIPT" && chmod 600 "$RECEIPT" || refuse "cannot write the receipt $RECEIPT"
}

# local_opt <flag> <target> <name> — "1<TAB>value" when the option is set at that level, "0<TAB>" when not.
local_opt() {
  local v
  if v=$(T show-options $1 -v -t "$2" "$3" 2>/dev/null) && [ -n "$(T show-options $1 -t "$2" "$3" 2>/dev/null)" ]; then
    printf '1%s%s\n' "$US" "$v"
  else
    printf '0%s\n' "$US"
  fi
}

PYTHON=$(command -v python3 || true)
