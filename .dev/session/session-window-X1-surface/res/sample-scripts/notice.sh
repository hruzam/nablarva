#!/usr/bin/env bash
# notice.sh [-w <who>] "<text>"   — appends one group-notice line (s17)
# notice.sh --last                 — prints the last line for the tmux status row (layout.sh)
#
# File: state/group-notice.log, one line each: <UTC time> <who> <text>. Kept rare — "I am stuck
# on you", "something broke", never "I finished". <who> defaults to $SWKIT_WHO, else "?".
# Escape sequences and control characters are stripped from who and text; text is cut at 300.
# --last also doubles every '#', so tmux draws the text and never reads it as a format or style.
set -u

here=${SWKIT_DIR:-/home/hruzam/.cache/nablarva/session-window}
log="$here/state/group-notice.log"

clean() {
  LC_ALL=C perl -pe '
    s/\e\[[0-?]*[ -\/]*[@-~]//g;
    s/\e\][^\a\e]*(?:\a|\e\\)?//g;
    s/\e[PX^_][^\e]*(?:\e\\)?//g;
    s/\e.?//g;
    s/\xc2[\x80-\x9f]//g;
    s/[\x00-\x1f\x7f]/ /g;'
}

if [ "${1-}" = --last ]; then
  [ -r "$log" ] || { printf -- '-'; exit 0; }
  last=$(tail -n 1 "$log" | tr -d '\n' | clean)
  printf '%s' "${last//#/##}"
  exit 0
fi

who=${SWKIT_WHO:-?}
if [ "${1-}" = -w ]; then
  [ $# -ge 2 ] || { printf 'notice: -w needs a name\n' >&2; exit 2; }
  who=$2; shift 2
fi
[ $# -eq 1 ] && [ -n "$1" ] || { printf 'usage: notice.sh [-w <who>] "<text>"  |  notice.sh --last\n' >&2; exit 2; }

who=$(printf '%s' "$who" | clean | tr -s ' ' | tr ' ' '_' | cut -c1-32)
text=$(printf '%s' "$1" | clean | tr -s ' ' | sed 's/^ //; s/ $//')
text=${text:0:300}
[ -n "${text// /}" ] || { printf 'notice: text is empty after cleaning\n' >&2; exit 2; }

mkdir -p "$here/state"
printf '%s %s %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "${who:-?}" "$text" >> "$log"
printf 'notice: appended to %s\n' "$log"
