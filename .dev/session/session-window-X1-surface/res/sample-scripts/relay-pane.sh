#!/usr/bin/env bash
# relay-pane.sh <cli-pane-id> <state-file> — the read-only renderer of route 3 (s17).
# Runs in a small pane under a sample CLI (layout.sh makes it). Never a shell, never takes
# input: stdin is /dev/null and nothing typed is read. Every 2 s it draws at most 3 rows:
#   1  task <task>  | <msg_state> <age> | cli <@seat_state> <age>
#   2  <seat> <short id>  | wake <wake_mode> <age> | cmd <CLI pane's current command>
#   3  timer <kind> <time left> until <HH:MM local> | <age>
# Owned state comes from <state-file> (state-set.sh writes it); @seat_state, @seat_state_at and
# @seat_sid come from the CLI pane's options. Every value read is stripped of escape sequences
# and control characters before it is drawn. The owned rows show "unknown" when the file is
# missing or its updated_at is older than 120 s (the last value stays visible in brackets).
# Ids (task, seat, short id) are drawn whole and wrap; other text is cut with … at the width. A wrapped
# id pushes the lowest row (timer) out rather than scrolling the pane.
# Exits by itself when the CLI pane is gone. Wakes nothing in this version.
# Guard: only inside tmux on a socket whose basename is sandbox-server; talks to that socket.
exec </dev/null
set -u
if locale -a 2>/dev/null | grep -qix 'c.utf8'; then export LC_ALL=C.UTF-8; fi

stale_after=120
interval=2

refuse() { printf 'relay-pane: REFUSED: %s\n' "$1" >&2; exit 1; }
[ $# -eq 2 ] || refuse 'usage: relay-pane.sh <cli-pane-id> <state-file>'
cli=$1; sfile=$2
[[ $cli =~ ^%[0-9]+$ ]] || refuse "'$cli' is not a pane id like %1"
[ -n "${TMUX:-}" ] || refuse 'not inside tmux'
sock=${TMUX%%,*}
[ "${sock##*/}" = sandbox-server ] || refuse "\$TMUX names socket '${sock##*/}', not 'sandbox-server'"
T() { tmux -S "$sock" "$@"; }

# Strip escape sequences (CSI, OSC, DCS/PM/APC/SOS, two-byte ESC), UTF-8 C1 controls and all
# remaining C0 controls and DEL. Newlines are kept so a file can be cleaned in one pass.
clean() {
  LC_ALL=C perl -pe '
    s/\e\[[0-?]*[ -\/]*[@-~]//g;
    s/\e\][^\a\e]*(?:\a|\e\\)?//g;
    s/\e[PX^_][^\e]*(?:\e\\)?//g;
    s/\e.?//g;
    s/\xc2[\x80-\x9f]//g;
    s/[\x00-\x09\x0b-\x1f\x7f]//g;'
}

age() {  # seconds -> 12s | 3m | 1h05m ; "-" when unknown
  local s=$1
  [[ $s =~ ^-?[0-9]+$ ]] || { printf -- '-'; return; }
  (( s < 0 )) && s=0
  if   (( s < 60 ));   then printf '%ds' "$s"
  elif (( s < 3600 )); then printf '%dm' $(( s / 60 ))
  else printf '%dh%02dm' $(( s / 3600 )) $(( s % 3600 / 60 )); fi
}

left() {  # seconds -> MM:SS left | H:MM:SS left | over by MM:SS
  local s=$1 tag=left
  (( s < 0 )) && { s=$(( -s )); tag=over; }
  local out
  if (( s >= 3600 )); then out=$(printf '%d:%02d:%02d' $(( s / 3600 )) $(( s % 3600 / 60 )) $(( s % 60 )))
  else out=$(printf '%02d:%02d' $(( s / 60 )) $(( s % 60 ))); fi
  [ "$tag" = left ] && printf '%s left' "$out" || printf 'over by %s' "$out"
}

row() {  # row <ids> <text> <cols> — ids whole (they wrap), text cut with … to fit
  local ids=$1 text=$2 cols=$3 out
  if (( ${#ids} + ${#text} <= cols )); then out=$ids$text
  elif (( cols - ${#ids} >= 2 )); then out=$ids${text:0:cols-${#ids}-1}…
  else out=$ids; fi
  printf '%s\e[K' "$out"
}

num() { [[ ${1-} =~ ^[0-9]+$ ]] && printf '%s' "$1" || printf ''; }

while :; do
  # The CLI pane: gone -> exit. One query, fields split on a unit separator, then each cleaned.
  US=$'\037'
  fmt="#{pane_id}${US}#{?#{pane_dead},dead,live}${US}#{@seat_state}${US}#{@seat_state_at}${US}#{@seat_sid}${US}#{pane_current_command}"
  info=$(T display-message -p -t "$cli" "$fmt" 2>/dev/null) || exit 0
  [ -n "$info" ] || exit 0
  IFS=$US read -r p_id p_live s_state s_at s_sid p_cmd <<< "$info"
  [ "${p_id-}" = "$cli" ] || exit 0
  s_state=$(printf '%s' "${s_state-}" | clean); s_sid=$(printf '%s' "${s_sid-}" | clean)
  s_at=$(printf '%s' "${s_at-}" | clean);       p_cmd=$(printf '%s' "${p_cmd-}" | clean)

  read -r cols rows_max < <(T display-message -p -t "${TMUX_PANE:-$cli}" '#{pane_width} #{pane_height}' 2>/dev/null)
  [[ ${cols-} =~ ^[0-9]+$ ]] && (( cols > 0 )) || cols=${COLUMNS:-80}
  [[ ${rows_max-} =~ ^[0-9]+$ ]] && (( rows_max > 0 )) || rows_max=3
  (( rows_max > 3 )) && rows_max=3
  now=$(date +%s)

  # Owned state.
  declare -A v=( [seat]='' [task]='' [msg_state]='' [wake_mode]='' [timer_kind]='' [timer_until]=''
                 [updated_at]='' [msg_state_at]='' [wake_mode_at]='' [timer_at]='' )
  have=0
  if [ -r "$sfile" ]; then
    have=1
    while IFS= read -r line || [ -n "$line" ]; do
      k=${line%%=*}; [ "$k" != "$line" ] || continue
      [[ $k =~ ^[a-z_]{1,20}$ ]] || continue
      [[ -v "v[$k]" ]] && v[$k]=${line#*=}
    done < <(clean < "$sfile")
    upd=$(num "${v[updated_at]}")
    [ -n "$upd" ] || upd=$(stat -c %Y "$sfile" 2>/dev/null || echo 0)
    fage=$(( now - upd ))
  fi

  task=${v[task]:--}
  seat=${v[seat]:-?}
  ma=$(num "${v[msg_state_at]}"); wa=$(num "${v[wake_mode_at]}"); ta=$(num "${v[timer_at]}")
  m_age=$([ -n "$ma" ] && age $(( now - ma )) || printf -- '-')
  w_age=$([ -n "$wa" ] && age $(( now - wa )) || printf -- '-')
  t_age=$([ -n "$ta" ] && age $(( now - ta )) || printf -- '-')

  tu=$(num "${v[timer_until]}")
  case "${v[timer_kind]}" in
    budget|wake) if [ -n "$tu" ] && (( tu > 0 )); then
                   timer="${v[timer_kind]} $(left $(( tu - now ))) until $(date -d "@$tu" +%H:%M)"
                 else timer="${v[timer_kind]} (no time set)"; fi ;;
    none)        timer='none' ;;
    *)           timer='?' ;;
  esac
  msg=${v[msg_state]:-?}; wake=${v[wake_mode]:-?}

  if (( have == 0 )); then
    msg='unknown (no state file)'; wake='unknown'; timer='unknown'; m_age=-; w_age=-; t_age=-
  elif (( fage > stale_after )); then
    stale="stale $(age "$fage")"
    msg="unknown [last ${msg}, ${stale}]"; wake="unknown [last ${wake}]"; timer="unknown [last ${timer}]"
  fi

  sa=$(num "${s_at-}")
  s_age=$([ -n "$sa" ] && age $(( now - sa )) || printf -- '-')
  cli_state=${s_state:--}
  [ "${p_live-}" = dead ] && cli_state="$cli_state (pane dead)"

  # A whole id longer than the width wraps onto more screen lines; rows are then dropped from the
  # bottom (timer first) so the pane never scrolls and the first rows stay readable.
  out=''; used=0
  for r in "$(row "task $task" " | $msg $m_age | cli $cli_state $s_age" "$cols")" \
           "$(row "$seat ${s_sid:--}" " | wake $wake $w_age | cmd ${p_cmd:--}" "$cols")" \
           "$(row '' "timer $timer | $t_age" "$cols")"; do
    plain=${r%$'\e[K'}
    need=$(( (${#plain} + cols - 1) / cols )); (( need < 1 )) && need=1
    (( used + need <= rows_max )) || break
    [ -n "$out" ] && out+=$'\n'
    out+=$r; used=$(( used + need ))
  done
  printf '\e[H%s\e[J' "$out"
  sleep "$interval"
done
