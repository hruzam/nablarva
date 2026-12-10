#!/usr/bin/env bash
# eSharp hotfix (Majkee 2026-12-10, decisions §30): a read-only look for stale beds and open boxes.
# Prints; changes nothing; pokes nobody. Run from anywhere: bash .dev/session/eSharp/raw/crawl.sh
# If it proves itself, a coder rebuilds it properly; if not, delete it.
set -u
S="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$S" || exit 2
now=$(date +%s); age(){ echo $(( (now - $(stat -c %Y "$1")) / 86400 )); }
echo "== beds on the router (pulse.md): STATUS age in days, in_flight"
grep -o -E '^- `[^`]+`' pulse.md | sed -E 's/`//g; s/^- //' | while read -r b; do
  f="$b/STATUS.md"; [ -f "$f" ] || { printf '%-42s NO STATUS\n' "$b"; continue; }
  printf '%-42s %3sd  %s\n' "$b" "$(age "$f")" "$(grep -m1 -E '^in_flight:' "$f" | cut -c12-60)"
done
echo "== ledgers: open boxes, age in days, lines naming the manager or the auditor"
for l in *.ledger.md; do
  printf '%-42s open=%-3s %3sd  tagged=%s\n' "$l" "$(grep -c -E '^\s*- \[ \]' "$l")" "$(age "$l")" \
    "$(grep -c -i -E 'esharp|orchestrator|the manager|auditor' "$l")"
done
echo "== the manager's own open boxes (last-state.md)"; grep -c -E '^- \[ \]' eSharp/last-state.md
echo "== inbox: files in the manager's bus newer than the marker (shown is not read; --ack moves the marker)"
M="$HOME/.cache/nablarva/eSharp/inbox.marker"; [ -f "$M" ] || { mkdir -p "$(dirname "$M")"; touch -d '1 day ago' "$M"; }
find eSharp/_bus -type f -newer "$M" -printf '%TH:%TM  %f\n' | sort
[ "${1:-}" = "--ack" ] && { touch "$M"; echo "(marker moved to now)"; }
