#!/usr/bin/env bash
# start-claude.sh <seat> <pane> — binds a sample seat, then becomes its Claude CLI. Tmux test server only.
#
# Run INSIDE the target pane, as the pane's own process, so the CLI ends up as the pane's pane_pid:
#     exec bash <worktree>/toolbox/seatrec/kit/start-claude.sh <seat> <pane>
# In order:
#   1. stty sane (kit fix: a CLI ended by a signal leaves the terminal broken). Then the run folder, and the start
#      receipt in it: start-receipt.log, ordered lines "<UTC, ms> <seat> <pane> pid=<pid> <event>": begin → checks
#      passed → bind (its output, with the generation) → env (NO_COLOR unset for the CLI) → cli (the absolute path `command -v claude` resolves) →
#      version (that path's --version, at most 5 s; a failure is written, not fatal) → exec (the exact line). A
#      refusal is the block's last line.
#   2. Refuses unless $TMUX_PANE is <pane>, the pane is on the named server (-L sandbox-server, or
#      $SEATREC_TMUX_SOCKET), its WINDOW is claude-sample of session sandbox (kit fix: the window, by id, not the
#      session name, so grouped sessions do not matter), and this script is the pane's own process.
#   3. Renders the sample settings (claude.settings.template.json) into the private run folder, with this
#      worktree's absolute paths, refreshInterval = R ($SEATREC_KIT_REFRESH, default 5) and the status line's declared
#      --refresh = 2R (the producer's expected refresh includes its own jitter; the reader keeps no grace). When
#      $SEATREC_STATE_DIR is set, it is exported to the CLI and also written into every glue command, so the record
#      lands there whatever environment Claude hands its commands. $SEATREC_TEE_DIR (absolute), when set, is written
#      in the same way and routes the hooks through tee.py: every producer's raw stdin is teed there, then passed on.
#   4. Records "bound <seat> <pane>" (respawn.sh's check) and the pane's earlier @seat_name / @seat_generation in
#      kit.made (teardown.sh puts them back).
#   5. seatrec.py bind <seat> --socket <server> --pane <pane> --cli claude, while the CLI is not yet running.
#   6. exec claude --settings <rendered> --model sonnet --effort low --permission-mode <mode> (default manual).
# A refusal changes nothing. When this script is the pane's own process, a refusal ends in $SHELL so the pane stays.
# The owned part (task, carrier, …) is the roster maintainer's: this script never writes it.
if [ -t 0 ]; then stty sane 2>/dev/null; fi
set -u
. "$(dirname "${BASH_SOURCE[0]}")/kitlib.sh"

# The pane's own process (parent: the tmux server)? Then a refusal hands the pane back to a shell, never closes it.
own_process=0
case "$(cat "/proc/$PPID/comm" 2>/dev/null)" in tmux*) own_process=1 ;; esac
refuse() {
  receipt REFUSED "$1"
  printf 'start-claude: REFUSED: %s\n' "$1" >&2
  if [ "$own_process" = 1 ]; then
    printf 'start-claude: nothing started; this pane now runs %s\n' "${SHELL:-/bin/sh}" >&2
    umask "$KIT_CALLER_UMASK"
    exec "${SHELL:-/bin/sh}"
  fi
  exit 1
}

seat=${1-} pane=${2-}
run_dir
open_receipt
receipt begin "start-claude.sh $(printf '%q ' "$@")"
[ $# -eq 2 ] || refuse 'usage: start-claude.sh <seat> <pane>'
valid_seat "$seat" || refuse "bad seat name '$seat' (a-z 0-9 . -)"
valid_pane "$pane" || refuse "'$pane' is not a pane id like %1"
[ -n "${TMUX:-}" ] || refuse 'not inside tmux ($TMUX is empty)'
[ "${TMUX_PANE:-}" = "$pane" ] || refuse "this is pane ${TMUX_PANE:-(none)}, not $pane"

check_server
[ "${TMUX%%,*}" = "$SERVER_SOCKET" ] || refuse "\$TMUX names ${TMUX%%,*}, not the named server $SERVER_SOCKET"
check_pane "$pane"
[ "$P_PID" = "$$" ] || refuse "this script is not pane $pane's own process; type: exec bash $KIT_DIR/start-claude.sh $seat $pane"
[ "$P_CMD" != claude ] || refuse "pane $pane already runs claude"

[ -n "$PYTHON" ] || refuse 'python3 is not on PATH'
command -v claude >/dev/null || refuse 'claude is not on PATH'
for f in "$WRITER" "$SEATREC" "$KIT_DIR/statusline.sh" "$KIT_DIR/tee.py" "$KIT_DIR/claude.settings.template.json"; do
  [ -r "$f" ] || refuse "missing: $f"
done
refresh=${SEATREC_KIT_REFRESH:-5}
[[ $refresh =~ ^[1-9][0-9]{0,2}$ ]] || refuse "SEATREC_KIT_REFRESH must be 1..999 seconds, got '$refresh'"

state_dir=
if [ -n "${SEATREC_STATE_DIR:-}" ]; then
  case "$SEATREC_STATE_DIR" in /*) ;; *) refuse "SEATREC_STATE_DIR must be an absolute path" ;; esac
  state_dir=$SEATREC_STATE_DIR
  export SEATREC_STATE_DIR
fi
tee_dir=
if [ -n "${SEATREC_TEE_DIR:-}" ]; then
  case "$SEATREC_TEE_DIR" in /*) ;; *) refuse "SEATREC_TEE_DIR must be an absolute path" ;; esac
  tee_dir=$SEATREC_TEE_DIR
fi
receipt "checks passed" "server $SERVER_SOCKET, pane $pane pid $P_PID in window $P_WIN ($KIT_WINDOW of $KIT_SESSION), command $P_CMD; R ${refresh}s, declared $((2 * refresh))s; state dir ${state_dir:-(default)}; tee dir ${tee_dir:-(none)}"

settings="$RUN_DIR/$seat.settings.json"
"$PYTHON" -I -B - "$KIT_DIR/claude.settings.template.json" "$settings.tmp" "$refresh" "$PYTHON" "$WRITER" \
  "$KIT_DIR/statusline.sh" "$state_dir" "$tee_dir" "$KIT_DIR/tee.py" <<'PY' || refuse "cannot render $settings"
import json, os, shlex, sys
tpl, out, refresh, python, writer, statusline, state_dir, tee_dir, tee = sys.argv[1:10]
q = shlex.quote
env = "".join("%s=%s " % (k, q(v)) for k, v in (("SEATREC_STATE_DIR", state_dir), ("SEATREC_TEE_DIR", tee_dir)) if v)
subs = {"@PYTHON@": q(python), "@WRITER@": q(writer),
        "@STATUSLINE@": q(statusline), "@DECLARED@": str(2 * int(refresh)),
        "@ENV@": ("env " + env) if env else "",
        "@HOOK@": ("%s -B %s hook hook" % (q(python), q(tee))) if tee_dir else ("%s -B %s hook" % (q(python), q(writer))),
        "@REFRESH@": refresh}

def fill(v):
    if v == "@REFRESH@":
        return int(refresh)  # refreshInterval: the same number as the status line's --refresh
    if isinstance(v, str):
        for k, s in subs.items():
            v = v.replace(k, s)
        return v
    if isinstance(v, dict):
        return {k: fill(x) for k, x in v.items() if not k.startswith("//")}
    if isinstance(v, list):
        return [fill(x) for x in v]
    return v

with open(tpl) as f:
    data = fill(json.load(f))
blob = json.dumps(data, indent=2) + "\n"
if any(k in blob for k in subs):
    sys.exit("a placeholder is left")
fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
with os.fdopen(fd, "w") as f:
    f.write(blob)
PY
mv -f "$settings.tmp" "$settings" || refuse "cannot write $settings"

# Before the change: the seat's pane, the pane's earlier seat options, then a fresh look that the target is still ours.
record bound "$seat" "$pane"
for opt in @seat_name @seat_generation; do
  IFS=$US read -r had prev <<< "$(local_opt -p "$pane" "$opt")"
  record seatopt "$pane" "$opt" "$had" "${prev-}"
done
check_server
check_pane "$pane"
[ "$P_PID" = "$$" ] || refuse "pane $pane changed its process"

bind_out=$("$PYTHON" -B "$SEATREC" bind "$seat" --socket "$SERVER_SOCKET" --pane "$pane" --cli claude 2>&1)
bind_rc=$?
printf '%s\n' "$bind_out"
bind_line=$(printf '%s' "$bind_out" | tr '\n' ' ')
[ "$bind_rc" = 0 ] || refuse "seatrec.py bind failed (rc $bind_rc): $bind_line; nothing started"
gen=$(printf '%s' "$bind_out" | sed -n 's/^bound .* generation \([0-9][0-9]*\) to pane .*/\1/p')
receipt bind "rc 0, generation ${gen:-?}: $bind_line"

printf 'start-claude: seat %s bound to pane %s on %s; starting claude with %s\n' "$seat" "$pane" "$SERVER_SOCKET" "$settings"
# The CLI's environment: NO_COLOR, if a server's inherited environment carries it, would strip the CLI's colours and
# blind pane-look (run 1). Unset for the CLI, said in the receipt. The caller's umask comes back too.
if [ -n "${NO_COLOR+x}" ]; then
  receipt env "NO_COLOR unset for the CLI (it was set to '$(printf '%s' "$NO_COLOR" | LC_ALL=C tr -cd '[:print:]' | cut -c1-40)')"
  unset NO_COLOR
else
  receipt env "NO_COLOR unset for the CLI (it was not set)"
fi
umask "$KIT_CALLER_UMASK"

# The CLI this exec will run, by path and version (a pane's rc can rewrite PATH). A failed look is written, not fatal.
cli_path=$(command -v claude)
receipt cli "${cli_path:-(not found)}"
if cli_ver=$(timeout 5 "$cli_path" --version </dev/null 2>&1); then
  receipt version "$(printf '%s' "$cli_ver" | tr '\n' ' ' | LC_ALL=C tr -cd '[:print:]' | cut -c1-200)"
else
  rc=$?
  receipt version "failed (rc $rc$([ "$rc" = 124 ] && printf ', no answer within 5 s')): $(printf '%s' "$cli_ver" | tr '\n' ' ' | LC_ALL=C tr -cd '[:print:]' | cut -c1-200)"
fi
perm_mode=${SEATREC_KIT_PERMISSION_MODE:-manual}
receipt permission "$perm_mode"
receipt exec "exec claude --settings $settings --model sonnet --effort low --permission-mode $perm_mode"
exec claude --settings "$settings" --model sonnet --effort low --permission-mode "$perm_mode"
