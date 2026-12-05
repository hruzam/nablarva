#!/usr/bin/env bash
# One configured metadata watch; stdout/notice or an existing panewake hand-off.
set -u
umask 077
BED=${DOORBELL_BED:-$PWD}
FORK=${DOORBELL_FORK:-}
STATE=${DOORBELL_STATE:-}
MAX=${DOORBELL_MAX:-14400}
INTERVAL=${DOORBELL_INTERVAL:-2}
STABLE=${DOORBELL_STABLE:-3}
ACTION=${DOORBELL_ACTION:-notice}
NOTICE=${DOORBELL_NOTICE:-}
PANE=
SOCKET=
LINE='[doorbell] watched paths changed; check the notice'
FRESH=0
WATCH=()
EXCLUDE=('raw/pokes.log.md' '*/pokes.fork.log.md' '*.call.out')
CUSTOM_EXCLUDE=0

die() { printf 'doorbell: %s\n' "$1" >&2; exit 2; }
while [ "$#" -gt 0 ]; do
  case "$1" in
    fresh|--fresh) FRESH=1; shift ;;
    --help)
      printf '%s\n' 'doorbell.sh [fresh] [--bed DIR] [--watch PATH ...] [--fork DIR]' \
        '  [--exclude GLOB ...] [--interval SECONDS] [--stable SECONDS] [--timeout SECONDS]' \
        '  [--state FILE] [--action stdout|notice|panewake] [--notice FILE]' \
        '  [--pane %N] [--socket PATH] [--line TEXT]' \
        'Defaults and authorization: toolbox/doorbell/README.md'
      exit 0 ;;
    --bed|--watch|--fork|--exclude|--interval|--stable|--timeout|--state|--action|--notice|--pane|--socket|--line)
      [ "$#" -ge 2 ] || die "option needs a value: $1"
      case "$1" in
        --bed) BED=$2 ;; --watch) WATCH+=("$2") ;; --fork) FORK=$2 ;;
        --exclude)
          if [ "$CUSTOM_EXCLUDE" -eq 0 ]; then EXCLUDE=(); CUSTOM_EXCLUDE=1; fi
          EXCLUDE+=("$2") ;;
        --interval) INTERVAL=$2 ;; --stable) STABLE=$2 ;; --timeout) MAX=$2 ;;
        --state) STATE=$2 ;; --action) ACTION=$2 ;; --notice) NOTICE=$2 ;;
        --pane) PANE=$2 ;; --socket) SOCKET=$2 ;; --line) LINE=$2 ;;
      esac
      shift 2 ;;
    *) die "unknown argument: $1" ;;
  esac
done
[[ "$MAX" =~ ^[0-9]+$ ]] || die "--timeout must be nonnegative integer seconds"
MAX=$((10#$MAX))
[[ "$INTERVAL" =~ ^[0-9]+([.][0-9]+)?$ && "$INTERVAL" =~ [1-9] ]] || die "--interval must be positive seconds"
[[ "$STABLE" =~ ^[0-9]+([.][0-9]+)?$ ]] || die "--stable must be nonnegative seconds"
case "$ACTION" in stdout|notice|panewake) ;; *) die "unknown --action" ;; esac
if [ "$ACTION" = panewake ]; then
  [[ "$PANE" =~ ^%[0-9]+$ ]] || die "--action panewake requires --pane %N"
  here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P) || exit 2
  PANEWAKE=$here/../panewake/panewake.py
  [ -f "$PANEWAKE" ] || die "panewake helper is missing"
fi
BED=$(cd -- "$BED" && pwd -P) || die "--bed must be an existing directory"
if [ -z "$STATE" ]; then
  key=$(printf '%s' "$BED" | sha256sum | cut -c1-16)
  STATE=${XDG_STATE_HOME:-$HOME/.local/state}/nablarva/doorbell/$key/state
fi
case "$STATE" in /*) ;; *) STATE=$PWD/$STATE ;; esac
[ -n "$NOTICE" ] || NOTICE=${STATE%/*}/notice.txt
case "$NOTICE" in /*) ;; *) NOTICE=$PWD/$NOTICE ;; esac
[ "$NOTICE" != "$STATE" ] || die "--notice and --state must differ"
mkdir -p -- "${STATE%/*}" || exit 2
if [ "${#WATCH[@]}" -eq 0 ]; then WATCH=(_bus raw STATUS.md CACHE.lead.md); fi
[ -z "$FORK" ] || WATCH+=("$FORK")
for i in "${!WATCH[@]}"; do
  case "${WATCH[$i]}" in /*) ;; *) WATCH[$i]=$BED/${WATCH[$i]} ;; esac
done

snap() {
  find "${WATCH[@]}" -maxdepth 1 -type f -printf '%p|%s|%T@\n' 2>/dev/null \
    | while IFS= read -r row; do
        relative=${row#"$BED/"}
        name=${relative%%|*}
        skip=0
        for pattern in "${EXCLUDE[@]}"; do
          if [[ "$name" == $pattern ]]; then skip=1; break; fi
        done
        [ "$skip" -eq 1 ] || printf '%s\n' "$relative"
      done | sort
}

if [ "$FRESH" -eq 1 ] || [ ! -f "$STATE" ]; then snap > "$STATE" || exit 2; fi
deadline=$(( $(date +%s) + MAX ))
while :; do
  cur=$(snap)
  if [ "$cur" != "$(cat "$STATE")" ]; then
    sleep "$STABLE"
    [ "$cur" = "$(snap)" ] || continue
    new=$(diff <(cat "$STATE") <(printf '%s\n' "$cur") | sed -n 's/^> \([^|]*\)|.*/\1/p' | sort -u)
    old=$(diff <(cat "$STATE") <(printf '%s\n' "$cur") | sed -n 's/^< \([^|]*\)|.*/\1/p' | sort -u)
    gone=$(comm -23 <(printf '%s\n' "$old") <(printf '%s\n' "$new"))
    report=$(
      printf '[doorbell] %s UTC — changed since the baseline (names only):\n' "$(date -u '+%F %T')"
      [ -z "$new" ] || printf '%s\n' "$new" | sed 's/^/  new or changed: /'
      [ -z "$gone" ] || printf '%s\n' "$gone" | sed 's/^/  removed: /'
    )
    if [ "$ACTION" != stdout ]; then
      mkdir -p -- "${NOTICE%/*}" || exit 2
      printf '%s\n' "$report" > "$NOTICE" || exit 2
    fi
    # Persist before hand-off: an uncertain sender is never automatically retried.
    printf '%s\n' "$cur" > "$STATE" || exit 2
    printf '%s\n' "$report"
    if [ "$ACTION" = panewake ]; then
      command=(python3 "$PANEWAKE" --state-dir "${STATE%/*}/panewake"
        arm --pane "$PANE" --in 1s --line "$LINE")
      [ -z "$SOCKET" ] || command+=(--socket "$SOCKET")
      "${command[@]}" || exit 2
    fi
    exit 0
  fi
  if [ "$(date +%s)" -ge "$deadline" ]; then
    printf '[doorbell] %s UTC — gave up after %ss, nothing changed\n' "$(date -u '+%F %T')" "$MAX"
    exit 3
  fi
  sleep "$INTERVAL"
done
