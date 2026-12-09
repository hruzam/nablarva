#!/usr/bin/env bash
# pane-view.sh — watch ONE tmux pane live, read only, locally or over an existing SSH route.
#
#   pane-view.sh --host <ssh-alias> [-S <socket>] [-i <seconds>] %N
#   pane-view.sh --local            [-S <socket>] [-i <seconds>] %N
#
# Why not `tmux attach -r`: a read-only attach shows the whole session, including neighbouring panes, and follows
# the session's current window. This viewer shows exactly one pane, chosen by its id, and nothing else.
#
# Read only: on the target host it runs `tmux display` and `tmux capture-pane`, nothing else. It never sends keys,
# attaches a client, or changes a session, window, size or option. The viewer's keyboard is not forwarded
# (ssh -n); typed keys go nowhere. It writes no file on either side. Output goes only to this terminal.
# SSH: BatchMode=yes and StrictHostKeyChecking=yes for this call only. An unknown or changed host key fails;
# your ssh config is not edited.
#
# Stop: Ctrl-C. The watched pane keeps running; run the command again to reconnect.
# Exit: 0 stopped by you · 2 usage · 3 pane not found or gone · 5 tmux or ssh failed (its stderr is shown).
set -uo pipefail

usage() { echo "usage: pane-view.sh (--host <ssh-alias> | --local) [-S socket] [-i seconds] %N" >&2; exit 2; }

HOST=""; LOCAL=0; SOCK=""; INTERVAL="0.5"
while [ $# -gt 0 ]; do
  case "$1" in
    --host)  [ $# -ge 2 ] || usage; HOST="$2"; shift 2 ;;
    --local) LOCAL=1; shift ;;
    -S)      [ $# -ge 2 ] || usage; SOCK="$2"; shift 2 ;;
    -i)      [ $# -ge 2 ] || usage; INTERVAL="$2"; shift 2 ;;
    -h|--help) usage ;;
    %*)      break ;;
    *)       usage ;;
  esac
done
[ $# -eq 1 ] || usage
PANE="$1"
[[ $PANE =~ ^%[0-9]+$ ]] || usage                         # an id only: names resolve by pattern (pane-look rule)
{ [ -n "$HOST" ] && [ "$LOCAL" = 0 ]; } || { [ -z "$HOST" ] && [ "$LOCAL" = 1 ]; } || usage   # exactly one of the two
[[ -z $HOST || $HOST =~ ^[A-Za-z0-9._@-]+$ ]] || usage   # an ssh alias, never options
[[ -z $SOCK || $SOCK =~ ^/[A-Za-z0-9._/-]+$ ]] || usage  # absolute, plain characters
[[ $INTERVAL =~ ^[0-9]+(\.[0-9]+)?$ ]] || usage

# The part that runs where the pane lives. Arguments: pane, socket (or ""), interval, label.
read -r -d '' REMOTE <<'EOS'
set -u
P="$1"; SOCK="$2"; I="$3"; LABEL="$4"
S=(); [ -n "$SOCK" ] && S=(-S "$SOCK")
t() { tmux "${S[@]}" "$@"; }
id=$(t display -p -t "$P" '#{pane_id}') || { echo "pane-view: tmux lookup failed for $P${SOCK:+ on $SOCK}" >&2; exit 5; }
[ "$id" = "$P" ] || { echo "pane-view: pane $P not found${SOCK:+ on $SOCK}" >&2; exit 3; }
trap 'exit 0' PIPE
printf '\033[2J'
while :; do
  frame=$(t capture-pane -p -e -t "$P" 2>/dev/null) || { printf '\033[0m\r\n' ; echo "pane-view: pane $P is gone" >&2; exit 3; }
  head=$(t display -p -t "$P" "#{window_name} #{pane_id} #{pane_current_command} #{pane_width}x#{pane_height}" 2>/dev/null)
  { printf '\033[H\033[0;7m view %s · %s · read only · Ctrl-C stops \033[0m\033[K\r\n' "$LABEL" "$head"
    printf '%s\n' "$frame" | sed 's/$/\x1b[0m\x1b[K\r/'
    printf '\033[J'; } || exit 0
  sleep "$I"
done
EOS

restore() { [ -t 0 ] && stty "$SAVED" 2>/dev/null; printf '\033[0m\n' >&2; }
SAVED=""; if [ -t 0 ]; then SAVED=$(stty -g); stty -echo -icanon; fi
trap 'restore; exit 0' INT TERM
trap restore EXIT

if [ "$LOCAL" = 1 ]; then
  bash -c "$REMOTE" pane-view "$PANE" "$SOCK" "$INTERVAL" "local" </dev/null
  rc=$?
else
  # The remote part travels as base64 (charset [A-Za-z0-9+/=]); the four arguments passed the checks above and
  # contain no quotes, so this one command line is the same under the remote login shell (bash or zsh).
  b64=$(printf '%s' "$REMOTE" | base64 -w0)
  ssh -n -T -o BatchMode=yes -o StrictHostKeyChecking=yes "$HOST" \
    "bash -c \"\$(printf %s $b64 | base64 -d)\" pane-view '$PANE' '$SOCK' '$INTERVAL' '$HOST'"
  rc=$?
  [ $rc -eq 255 ] && { echo "pane-view: ssh to $HOST failed (exit 255; see its message above)" >&2; rc=5; }
fi
exit $rc
