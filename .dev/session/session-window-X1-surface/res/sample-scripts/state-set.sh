#!/usr/bin/env bash
# state-set.sh <seat> [key=value ...] — writes the OWNED state of one sample seat (s17).
# The lead writes each transition by hand during the trial; every display renders this file
# with its age and never infers it. File: state/<seat>.state, plain key=value lines.
#
#   settable keys   task=<text>          (printable, no control characters, at most 120 chars)
#                   msg_state=queued|accepted|awaiting-operator|completed|unknown
#                   wake_mode=reactive|manual
#                   timer_kind=budget|wake|none
#                   timer_until=<epoch>|+<N>m|+<N>s     (+N: from now)
#   written by it   seat, updated_at (every call), msg_state_at (task or msg_state set),
#                   wake_mode_at, timer_at (timer_kind or timer_until set)
#
# No key=value at all refreshes updated_at only (a heartbeat: the relay pane shows "unknown"
# once updated_at is older than 120 s). All arguments are checked before anything is written;
# one bad argument writes nothing. The write is atomic: temp file in the same folder, then mv.
set -u

here=${SWKIT_DIR:-/home/hruzam/.cache/nablarva/session-window}
die() { printf 'state-set: %s\n' "$1" >&2; exit 2; }

[ $# -ge 1 ] || die 'usage: state-set.sh <seat> [key=value ...]'
seat=$1; shift
[[ $seat =~ ^[a-z0-9][a-z0-9-]{0,31}$ ]] || die "bad seat name '$seat' (a-z 0-9 -, at most 32)"

dir="$here/state"
file="$dir/$seat.state"
now=$(date +%s)

declare -A v=( [seat]="$seat" [task]='' [msg_state]=unknown [wake_mode]=manual [timer_kind]=none
               [timer_until]=0 [updated_at]=0 [msg_state_at]=0 [wake_mode_at]=0 [timer_at]=0 )
order=(seat task msg_state wake_mode timer_kind timer_until updated_at msg_state_at wake_mode_at timer_at)

# Load the current file, keeping known keys only.
if [ -f "$file" ]; then
  while IFS= read -r line || [ -n "$line" ]; do
    k=${line%%=*}; [ "$k" != "$line" ] || continue
    [[ $k =~ ^[a-z_]{1,20}$ ]] || continue
    [[ -v "v[$k]" ]] && v[$k]=${line#*=}
  done < "$file"
fi
v[seat]=$seat

# Validate every argument first.
declare -A new=()
for arg in "$@"; do
  [[ $arg == *=* ]] || die "not key=value: '$arg'"
  k=${arg%%=*}; val=${arg#*=}
  case "$k" in
    task)
      [[ $val =~ [[:cntrl:]] ]] && die 'task: control characters are not allowed'
      [ ${#val} -le 120 ] || die 'task: longer than 120 characters' ;;
    msg_state)
      case "$val" in queued|accepted|awaiting-operator|completed|unknown) ;;
        *) die "msg_state: '$val' is not queued|accepted|awaiting-operator|completed|unknown" ;; esac ;;
    wake_mode)
      case "$val" in reactive|manual) ;; *) die "wake_mode: '$val' is not reactive|manual" ;; esac ;;
    timer_kind)
      case "$val" in budget|wake|none) ;; *) die "timer_kind: '$val' is not budget|wake|none" ;; esac ;;
    timer_until)
      if [[ $val =~ ^\+([0-9]{1,5})m$ ]]; then val=$(( now + 10#${BASH_REMATCH[1]} * 60 ))
      elif [[ $val =~ ^\+([0-9]{1,6})s$ ]]; then val=$(( now + 10#${BASH_REMATCH[1]} ))
      elif [[ $val =~ ^[0-9]{1,12}$ ]]; then :
      else die "timer_until: '$val' is not an epoch, +<N>m or +<N>s"; fi ;;
    *) die "unknown key '$k' (settable: task msg_state wake_mode timer_kind timer_until)" ;;
  esac
  new[$k]=$val
done

for k in "${!new[@]}"; do v[$k]=${new[$k]}; done
[[ -v "new[task]" || -v "new[msg_state]" ]]       && v[msg_state_at]=$now
[[ -v "new[wake_mode]" ]]                         && v[wake_mode_at]=$now
[[ -v "new[timer_kind]" || -v "new[timer_until]" ]] && v[timer_at]=$now
v[updated_at]=$now

mkdir -p "$dir" || die "cannot create $dir"
tmp=$(mktemp "$dir/.$seat.state.XXXXXX") || die 'cannot make a temp file'
for k in "${order[@]}"; do printf '%s=%s\n' "$k" "${v[$k]}"; done > "$tmp" || { rm -f "$tmp"; die 'write failed'; }
chmod 644 "$tmp"
mv -f "$tmp" "$file" || { rm -f "$tmp"; die 'mv failed'; }
printf 'state-set: %s  msg_state=%s wake_mode=%s timer_kind=%s timer_until=%s  updated_at=%s\n' \
  "$file" "${v[msg_state]}" "${v[wake_mode]}" "${v[timer_kind]}" "${v[timer_until]}" "$now"
