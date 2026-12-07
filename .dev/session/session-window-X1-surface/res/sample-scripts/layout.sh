#!/usr/bin/env bash
# layout.sh              — makes the trial layout (routes 2, 3, 4) on the tmux test server (s17)
# layout.sh group <name> — gives a grouped session <name> of sandbox's group the same two status rows
#
# Written 2026-12-07 by trajectory for lead.seswin; NOT RUN by its author. Run only under Majkee's
# sandbox release, recorded in the bed's raw/. Undo with teardown.sh.
#
# Refuses unless: server `-L sandbox-server` answers and its socket is named sandbox-server; session
# =sandbox exists; window claude-sample holds exactly pane %1 and window codex-sample exactly %0;
# no earlier layout is on record (raw/layout.made). Every tmux call names the server.
#
# Makes only (each recorded in raw/layout.made before or right after it is made):
#   1. a relay pane under %1: split-window -v -l 3 -d (the CLI keeps focus), running relay-pane.sh
#   2. window options of sandbox:claude-sample and sandbox:codex-sample:
#        pane-border-status top · pane-border-format of the @seat_* fields (every value via q/h, so
#        a '#[' in a title or option is drawn as text, not read as a style — seen on tmux 3.7c)
#   3. session options of sandbox only: status 2 · status-format[0] = the effective row 0 (setting
#      [1] alone at session level blanks row 0 — seen on tmux 3.7c) · status-format[1] = last notice
#   4. allow-set-title on, window codex-sample only
# Nothing server-wide, nothing outside session sandbox (and, with `group`, the named grouped session).
# Session options do not travel to a grouped session (seen on tmux 3.7c): run `layout.sh group <name>`
# once per grouped terminal session, after Majkee has made it.
set -u

here=/home/hruzam/.cache/nablarva/session-window
made="$here/raw/layout.made"
SRV=sandbox-server
T() { tmux -L "$SRV" "$@"; }
refuse() { printf 'layout: REFUSED: %s\n' "$1" >&2; exit 1; }

PBF='#{pane_id} #{?#{@seat_state},#{q/h:@seat_state},-} #{q/h:@seat_sid} #{q/h:@seat_model}#{?#{@seat_ctx_used}, ctx #{q/h:@seat_ctx_used}% full #{q/h:@seat_ctx_full}%,} | #{q/h:pane_title}'
SF1="#[align=left]notice: #(bash $here/notice.sh --last)"

check_server() {
  T has-session -t '=sandbox' 2>/dev/null || refuse "no session =sandbox on -L $SRV"
  local sp; sp=$(T display-message -p -t '=sandbox:' '#{socket_path}' 2>/dev/null) || refuse "-L $SRV does not answer"
  [ "${sp##*/}" = "$SRV" ] || refuse "socket is $sp, not .../$SRV"
}

# opt <scope> <target> <name> <value> — record the earlier local value, then set.
# scope: session | window. Record: opt<TAB>scope<TAB>target<TAB>name<TAB>had<TAB>previous value
opt() {
  local scope=$1 target=$2 name=$3 value=$4 flag='' had=0 prev=''
  [ "$scope" = window ] && flag=-w
  if [ -n "$(T show-options $flag -t "$target" "$name" 2>/dev/null)" ]; then
    had=1; prev=$(T show-options $flag -v -t "$target" "$name")
  fi
  printf 'opt\t%s\t%s\t%s\t%s\t%s\n' "$scope" "$target" "$name" "$had" "$prev" >> "$made"
  T set-option $flag -t "$target" "$name" "$value" || refuse "set-option $flag -t $target $name failed (recorded; run teardown.sh)"
}

# status_rows <session> — status 2, and the status-format array made local with row 0 kept.
status_rows() {
  local s=$1 tgt="=$1:" row0
  [ -z "$(T show-options -t "$tgt" status-format 2>/dev/null)" ] \
    || refuse "session $s already has its own status-format; not touched"
  row0=$(T show-options -A -t "$tgt" -v 'status-format[0]') || refuse "cannot read status-format[0] of $s"
  printf 'arr\tsession\t%s\tstatus-format\t0\t\n' "$tgt" >> "$made"
  T set-option -t "$tgt" 'status-format[0]' "$row0" \; set-option -t "$tgt" 'status-format[1]' "$SF1" \
    || refuse "status-format on $s failed (recorded; run teardown.sh)"
  opt session "$tgt" status 2
}

if [ "${1-}" = group ]; then
  [ $# -eq 2 ] || refuse 'usage: layout.sh group <grouped-session-name>'
  g=$2
  [[ $g =~ ^[A-Za-z0-9_-]+$ ]] || refuse "bad session name '$g'"
  [ "$g" != sandbox ] || refuse 'sandbox itself is done by layout.sh without arguments'
  check_server
  [ -f "$made" ] || refuse "no layout on record ($made); run layout.sh first"
  T has-session -t "=$g" 2>/dev/null || refuse "no session =$g"
  [ "$(T display-message -p -t "=$g:" '#{session_grouped}:#{session_group}')" = '1:sandbox' ] \
    || refuse "session $g is not in the group of sandbox"
  grep -qF "$(printf '\t=%s:\t' "$g")" "$made" && refuse "session $g is already on record"
  status_rows "$g"
  printf 'layout: session %s now shows the two status rows (recorded in %s)\n' "$g" "$made"
  exit 0
fi
[ $# -eq 0 ] || refuse 'usage: layout.sh | layout.sh group <name>'

check_server
[ ! -e "$made" ] || refuse "a layout is already on record: $made (teardown.sh first)"
[ "$(T list-panes -t '=sandbox:=claude-sample' -F '#{pane_id}' 2>/dev/null)" = '%1' ] \
  || refuse 'window sandbox:claude-sample does not hold exactly pane %1'
[ "$(T list-panes -t '=sandbox:=codex-sample' -F '#{pane_id}' 2>/dev/null)" = '%0' ] \
  || refuse 'window sandbox:codex-sample does not hold exactly pane %0'
[ -x "$here/relay-pane.sh" ] || refuse "relay-pane.sh missing or not executable"

mkdir -p "$here/raw" "$here/state"
printf '# layout.made — written by layout.sh %s; teardown.sh undoes exactly these lines\n' \
  "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$made"

# 1. relay pane under %1 (-d: %1 stays the active pane)
rp=$(T split-window -v -l 3 -d -t '%1' -c "$here" -P -F '#{pane_id}' \
       "exec bash $here/relay-pane.sh %1 $here/state/claude-sample.state") \
  || refuse 'split-window failed (nothing made)'
printf 'pane\t%s\t=sandbox:=claude-sample\n' "$rp" >> "$made"

# 2. pane borders, both sample windows
for w in claude-sample codex-sample; do
  opt window "=sandbox:=$w" pane-border-status top
  opt window "=sandbox:=$w" pane-border-format "$PBF"
done

# 3. two status rows, session sandbox only
status_rows sandbox

# 4. Codex may set its title (route 4 reads pane_title)
opt window '=sandbox:=codex-sample' allow-set-title on

cat <<MSG
layout: made on -L $SRV, session sandbox: relay pane $rp under %1; borders on claude-sample and
codex-sample; status 2 with the notice row; allow-set-title on codex-sample. Record: $made

Grouped terminals — Majkee types these, one per fresh terminal (not run by this script):
  tmux -L sandbox-server new-session -t '=sandbox' -s sandbox-left
  tmux -L sandbox-server new-session -t '=sandbox' -s sandbox-right
Then, so both show the notice row (session options do not travel to a grouped session):
  bash $here/layout.sh group sandbox-left
  bash $here/layout.sh group sandbox-right
MSG
