#!/usr/bin/env bash
# locate.sh — resolve a passage locator to exactly that passage, or lint a document's anchors. Read only.
#
#   locate.sh '<path> · ## <exact H2> · row "<bold row label>"'     one string, as written in briefs (an H1 intro '# …' also works)
#   locate.sh <path> '## <exact H2>' ['<row label>']                 the same, as arguments
#   locate.sh --check <path>                                         lint: duplicate H2s, duplicate row labels per H2
#   locate.sh --pointers <path>                                      every `path · ## H2 [· row "label"]` written in <path> resolves
#                                                                    (paths relative to <path>'s repo root, or ~; spans with <…> are skipped)
#
# A section runs from its H2 to the next H1/H2. A row is a list item whose bold lead is the label
# (`- **label** …`) and runs to the next list item, heading or blank line.
# Exit: 0 found/clean · 2 usage · 3 anchor or row missing or not unique (nothing printed) · 4 lint or pointer problems found.
set -uo pipefail
usage() { echo 'usage: locate.sh "<path> · ## <H2> · row \"<label>\"" | locate.sh <path> "## <H2>" [label] | locate.sh --check <path>' >&2; exit 2; }

lint() {
  local f="$1" rc=0
  [ -f "$f" ] || { echo "locate.sh: no such file: $f" >&2; exit 2; }
  local dup
  dup=$(awk '/^```/{c=!c} !c && /^## /' "$f" | sort | uniq -d)
  [ -n "$dup" ] && { printf 'duplicate H2: %s\n' "$dup"; rc=4; }
  dup=$(awk '/^```/{c=!c; next} c{next} /^(# |## )/{h=$0; next}
             match($0,/^- \*\*[^*]+\*\*/){print h " :: " substr($0,5,RLENGTH-6)}' "$f" | sort | uniq -d)
  [ -n "$dup" ] && { printf 'duplicate row label in %s\n' "$dup"; rc=4; }
  [ $rc -eq 0 ] && echo "clean: $f"
  exit $rc
}

pointers() {
  local f="$1" root n=0 bad=0 span loc
  [ -f "$f" ] || { echo "locate.sh: no such file: $f" >&2; exit 2; }
  root=$(git -C "$(dirname "$f")" rev-parse --show-toplevel 2>/dev/null) || root=$(dirname "$f")
  while IFS= read -r span; do
    loc="${span:1:${#span}-2}"
    [[ $loc == *'<'* ]] && continue
    n=$((n+1))
    if ( cd "$root" && bash "$0" "$loc" >/dev/null 2>&1 ); then echo "ok    $loc"; else echo "MISS  $loc"; bad=$((bad+1)); fi
  done < <(grep -oE '`[^`]* · #{1,2} [^`]*`' "$f")
  echo "pointers: $n checked, $bad missing ($f)"
  [ $bad -eq 0 ] && exit 0 || exit 4
}

[ $# -ge 1 ] || usage
if [ "$1" = "--check" ]; then [ $# -eq 2 ] || usage; lint "$2"; fi
if [ "$1" = "--pointers" ]; then [ $# -eq 2 ] || usage; pointers "$2"; fi

if [ $# -eq 1 ]; then   # one-string form: path · ## H2 [· row "label"]
  s="$1"
  file="${s%% · *}"; rest="${s#* · }"
  [ "$file" != "$s" ] || usage
  if [[ $rest == *' · row "'*'"' ]]; then
    h2="${rest%% · row \"*}"; label="${rest#* · row \"}"; label="${label%\"}"
  else
    h2="$rest"; label=""
  fi
else
  file="$1"; h2="${2:-}"; label="${3:-}"; [ $# -le 3 ] || usage
fi
file="${file/#\~/$HOME}"
[[ $h2 == '## '* || $h2 == '# '* ]] || usage     # an H2 section, or the H1 introduction (navigation.md)
[ -f "$file" ] || { echo "locate.sh: no such file: $file" >&2; exit 3; }

n=$(awk '/^```/{c=!c} !c' "$file" | grep -c -x -F -- "$h2")
[ "$n" = 1 ] || { echo "locate.sh: anchor '$h2' found $n times in $file; nothing printed" >&2; exit 3; }

section=$(awk -v h="$h2" '/^```/{c=!c} !c && $0==h {f=1; print; next} f && !c && /^(# |## )/ {exit} f' "$file")   # H1 runs to the first H2
if [ -z "$label" ]; then printf '%s\n' "$section"; exit 0; fi

lead="- **$label**"
n=$(printf '%s\n' "$section" | awk -v l="$lead" '/^```/{c=!c; next} !c && index($0,l)==1{n++} END{print n+0}')
[ "$n" = 1 ] || { echo "locate.sh: row \"$label\" found $n times under '$h2'; nothing printed" >&2; exit 3; }
printf '%s\n' "$section" | awk -v l="$lead" '/^```/{c=!c; if(f) exit; next} !c && index($0,l)==1 {f=1; print; next} f && (/^- / || /^#/ || /^$/) {exit} f'
