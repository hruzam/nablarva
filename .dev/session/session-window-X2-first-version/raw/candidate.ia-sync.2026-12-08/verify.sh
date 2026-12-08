#!/usr/bin/env bash
# verify.sh — proves glue.patch and glue-fix-1.patch on copies, in a temp dir only; prints PASS/FAIL per item; exit 0
# only when all pass.
#
# It reads (never writes) ia-sync and nablarva through `git show`. Everything else happens in one mktemp dir that it
# removes at the end (KEEP=1 keeps it): a throwaway Git repo with ia-sync's statusline.sh and settings.json, the
# patches applied there (glue.patch, then glue-fix-1.patch on top), a fake HOME whose .claude/ holds the patched
# files, SEATREC_STATE_DIR inside the temp dir, and private tmux servers (-S a socket in a temp dir, -f /dev/null,
# started under env -i; one of them paused with SIGSTOP for item h). The pane's CLI is a stand-in named claude
# (absolute path, and first on PATH); no real claude or codex ever runs.
#
#   bash verify.sh   env: IA_SYNC (default ~/ia-sync)  IA_REV (glue.patch's base, default 07af74b)
#                         MERGE_REV (glue.patch as merged, default d9fb725)  SEATREC_REV (default 191487f)
#                         NABLARVA (default: this file's repo)  VERIFY_N (timing runs, default 15)  KEEP=1
#
# Items: patch (applies; four paths; writer sha; settings and status line change nothing else; glue.patch gives
#        exactly the merge MERGE_REV; glue-fix-1.patch applies on top and touches only seatrec-glue.sh)
#        (a) outside tmux · (b) private pane, no @seat_name · (c) private pane, bound, stand-in CLI
#        (d) the four hooks in (a) (b) (c) · (e) the times of (a)-(c)
#        (f) a nested stand-in CLI (argv[0] claude) under the bound pane's stand-in fires a hook with another session id:
#            nothing written, no latch; and its control, the same hook from a nested process NOT named claude, which
#            the plain ancestry rule judges: it latches identity_conflict (the stated residual; run after the timings)
#        (g) a hook input carrying agent_id (a subagent's event) and another session id, from the bound pane's own
#            stand-in CLI: nothing written, no latch
#        (h) a paused tmux server (SIGSTOP) named by $TMUX: the status line and a hook each return 0 within about 1 s,
#            print nothing new, write nothing, leave no tmux client; control: the gate as merged blocks (killed at 3 s)
#        (i) the writer present but unreadable, in the bound pane: a hook and the status line exit 0 and print nothing
#            new; control: the gate as merged returns non-zero
set -u
# EPOCHREALTIME carries the locale's decimal separator (a comma in some); every time strips both . and ,
umask 077
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
PATCH=$HERE/glue.patch
FIX=$HERE/glue-fix-1.patch
IA_SYNC=${IA_SYNC:-$HOME/ia-sync}
IA_REV=${IA_REV:-07af74b}
MERGE_REV=${MERGE_REV:-d9fb725}
SEATREC_REV=${SEATREC_REV:-191487f}
NABLARVA=${NABLARVA:-$(git -C "$HERE" rev-parse --show-toplevel)}
N=${VERIFY_N:-15}
WRITER_SHA=8dc07f7d2dc1c2f52d3496bb7774b6e8ba80678292807877847855ba7edfbc60
PATCH_BASE=07af74b162eed0b362676a247dacbe54d7597f82
SEAT=verify-seat
SID=0f0f0f0f-1111-4222-8333-944444444444
SID2=1e1e1e1e-2222-4333-8444-955555555555   # a nested CLI's own session id
SID3=2d2d2d2d-3333-4444-8555-966666666666   # a subagent hook event's session id (with agent_id)

T=$(mktemp -d "${TMPDIR:-/tmp}/seatrec-verify.XXXXXX") || exit 2
SD=$T  # the private server's socket lives here; a unix socket path must stay under ~104 bytes
[ ${#T} -gt 90 ] && { SD=$(mktemp -d /tmp/seatrec-v.XXXXXX) || exit 2; }
SOCK=$SD/tmux.sock
cleanup() {
  [ -S "$SOCK" ] && env -i PATH=/usr/bin:/bin tmux -S "$SOCK" kill-server >/dev/null 2>&1
  if [ -n "${PAUSED_PID-}" ]; then  # resume the paused server first, so its waiting clients finish, then end it
    kill -CONT "$PAUSED_PID" 2>/dev/null
    env -i PATH=/usr/bin:/bin tmux -S "$SOCK2" kill-server >/dev/null 2>&1
  fi
  [ "$SD" != "$T" ] && rm -rf "$SD"
  if [ "${KEEP-}" = 1 ]; then echo "kept: $T"; else rm -rf "$T"; fi
}
trap cleanup EXIT

FAILS=0
report() { # report <item> <ok 0|1> <detail>
  if [ "$2" = 0 ]; then printf 'PASS  %-28s %s\n' "$1" "$3"; else printf 'FAIL  %-28s %s\n' "$1" "$3"; FAILS=$((FAILS+1)); fi
}
g() { env GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null git "$@"; }

# ------------------------------------------------------------------ the copies and the patch
IA_COMMIT=$(git -C "$IA_SYNC" rev-parse --verify -q "$IA_REV^{commit}") || { echo "no ia-sync commit $IA_REV"; exit 2; }
echo "ia-sync $IA_COMMIT (patch written against $PATCH_BASE) · nablarva seatrec $SEATREC_REV · temp $T"
R=$T/repo; mkdir -p "$R/claude/hooks"
git -C "$IA_SYNC" show "$IA_COMMIT:claude/hooks/statusline.sh" > "$R/claude/hooks/statusline.sh" &&
git -C "$IA_SYNC" show "$IA_COMMIT:claude/settings.json" > "$R/claude/settings.json" || { echo "git show failed"; exit 2; }
chmod 755 "$R/claude/hooks/statusline.sh"; chmod 644 "$R/claude/settings.json"
g -C "$R" init -q && g -C "$R" add -A && g -C "$R" -c user.name=verify -c user.email=verify@example.invalid commit -qm base
chk=$(g -C "$R" apply --check "$PATCH" 2>&1); rc=$?
report "patch applies (--check)" $rc "${chk:-against $IA_COMMIT}"
[ $rc = 0 ] || exit 1
g -C "$R" apply "$PATCH"; g -C "$R" add -A
paths=$(g -C "$R" diff --cached --name-only | tr '\n' ' ')
want="claude/hooks/seatrec-glue.sh claude/hooks/seatrec_write.py claude/hooks/statusline.sh claude/settings.json "
[ "$paths" = "$want" ]; report "patch: the four paths" $? "$paths"
src_sha=$(git -C "$NABLARVA" show "$SEATREC_REV:toolbox/seatrec/seatrec_write.py" | sha256sum | cut -d' ' -f1)
got_sha=$(sha256sum "$R/claude/hooks/seatrec_write.py" | cut -d' ' -f1)
[ "$got_sha" = "$WRITER_SHA" ] && [ "$src_sha" = "$WRITER_SHA" ]
report "writer = byte copy" $? "sha256 ${got_sha:0:16}… (toolbox $SEATREC_REV ${src_sha:0:16}…)"
dels=$(g -C "$R" diff --cached --numstat claude/hooks/statusline.sh | cut -f2)
[ "$dels" = 0 ]; report "statusline.sh: one added block" $? "lines deleted: $dels"
same=$(jq -n --slurpfile a <(git -C "$IA_SYNC" show "$IA_COMMIT:claude/settings.json") --slurpfile b "$R/claude/settings.json" \
  '($b[0] | del(.hooks) | del(.statusLine.refreshInterval)) == $a[0] and ($a[0] | has("hooks") | not)')
[ "$same" = true ]; report "settings: nothing else" $? "minus hooks and refreshInterval, equal to $IA_REV: $same"
if MERGE_COMMIT=$(git -C "$IA_SYNC" rev-parse --verify -q "$MERGE_REV^{commit}"); then
  bad=""
  for f in claude/hooks/seatrec-glue.sh claude/hooks/seatrec_write.py claude/hooks/statusline.sh claude/settings.json; do
    git -C "$IA_SYNC" show "$MERGE_COMMIT:$f" | cmp -s - "$R/$f" || bad+=" $f"
  done
  [ -z "$bad" ]; report "glue.patch = merge $MERGE_REV" $? "${bad:+differs:$bad}${bad:-the four files byte-equal to $MERGE_COMMIT}"
else
  report "glue.patch = merge $MERGE_REV" 1 "no such commit in $IA_SYNC"
fi
mkdir -p "$T/old"; cp -p "$R/claude/hooks/seatrec-glue.sh" "$T/old/seatrec-glue.sh"  # the gate as merged: the controls
chk=$(g -C "$R" apply --check "$FIX" 2>&1); rc=$?
fpaths=$(g -C "$R" apply --numstat "$FIX" 2>/dev/null | cut -f3 | tr '\n' ' ')
[ $rc = 0 ] && [ "$fpaths" = "claude/hooks/seatrec-glue.sh " ]
report "fix-1 applies on top" $? "${chk:-touches only: $fpaths}"
[ $rc = 0 ] || exit 1
g -C "$R" apply "$FIX"; g -C "$R" add -A

# ------------------------------------------------------------------ fake HOME, stand-ins, samples, runner
H=$T/home; ST=$T/state; mkdir -p "$H/.claude/hooks" "$T/base" "$T/tool" "$T/bin" "$T/s" "$T/res"
cp -p "$R/claude/hooks/statusline.sh" "$R/claude/hooks/seatrec-glue.sh" "$R/claude/hooks/seatrec_write.py" "$H/.claude/hooks/"
cp -p "$R/claude/settings.json" "$H/.claude/settings.json"
git -C "$IA_SYNC" show "$IA_COMMIT:claude/hooks/statusline.sh" > "$T/base/statusline.sh"
for f in seatrec.py seatrec_write.py; do git -C "$NABLARVA" show "$SEATREC_REV:toolbox/seatrec/$f" > "$T/tool/$f"; done
jq -r '.statusLine.command' "$H/.claude/settings.json" > "$T/s/cmd.statusline"
for e in UserPromptSubmit Stop PermissionRequest PostToolUse; do
  jq -r --arg e "$e" '.hooks[$e][0].hooks[0].command' "$H/.claude/settings.json" > "$T/s/cmd.$e"
done

cat > "$T/bin/claude" <<'EOF'
#!/bin/bash
# Stand-in for the claude CLI (argv[0] claude, so tmux's pane_current_command reads claude). Never the real one.
if [ "${STANDIN_ARGV0-}" != claude ]; then export STANDIN_ARGV0=claude; exec -a claude /bin/bash "$0" "$@"; fi
[ "${1-}" = --version ] && { echo "0.0.0 (stand-in)"; exit 0; }
bash "$VERIFY_DIR/runner.sh" c            # a foreground child: the glue descends from this pane_pid
for _ in $(seq 600); do [ -e "$VERIFY_DIR/stop" ] && exit 0; sleep 0.1; done
EOF
printf '#!/bin/sh\necho "stand-in codex: refused" >&2\nexit 1\n' > "$T/bin/codex"
cat > "$T/bin/nested-claude" <<'EOF'
#!/bin/bash
# A nested stand-in CLI (argv[0] claude, like `claude -p` from a seat's Bash tool): fires one hook as the settings name it.
if [ "${NESTED_ARGV0-}" != claude ]; then export NESTED_ARGV0=claude; exec -a claude /bin/bash "$0" "$@"; fi
sh -c "$(cat "$1")" < "$2"
EOF
chmod 755 "$T/bin/claude" "$T/bin/codex" "$T/bin/nested-claude"

cat > "$T/pane.sh" <<'EOF'
#!/bin/bash
# The private pane's own process: condition (b) unbound, then waits for the bind, then becomes the stand-in CLI.
bash "$VERIFY_DIR/runner.sh" b
for _ in $(seq 1200); do [ -e "$VERIFY_DIR/go-c" ] && exec "$VERIFY_DIR/bin/claude"; sleep 0.05; done
EOF

# Synthetic inputs. s1 full, s2 minimal (no effort: the settings fallback), s3 not JSON.
printf '{"hook_event_name":"Status","session_id":"%s","session_name":"synthetic-seat","transcript_path":"%s/.claude/projects/-srv-synthetic/%s.jsonl","cwd":"%s/work/synthetic","model":{"id":"claude-synthetic-1","display_name":"Synthetic"},"workspace":{"current_dir":"%s/work/synthetic","project_dir":"%s/work/synthetic"},"version":"0.0.0","effort":{"level":"low"},"context_window":{"total_input_tokens":42000,"context_window_size":200000,"used_percentage":21,"remaining_percentage":79.4}}\n' \
  "$SID" "$H" "$SID" "$H" "$H" "$H" > "$T/s/sl.1"
printf '{"session_id":"%s","model":{"display_name":"Synthetic"},"cwd":"/srv/synthetic"}' "$SID" > "$T/s/sl.2"
printf 'not json {\n\n' > "$T/s/sl.3"
for e in UserPromptSubmit Stop PermissionRequest PostToolUse; do
  printf '{"session_id":"%s","transcript_path":"%s/t.jsonl","cwd":"/srv/synthetic","hook_event_name":"%s","prompt":"synthetic","tool_name":"Bash","tool_input":{"command":"true"},"tool_response":{"stdout":""}}' \
    "$SID" "$H" "$e" > "$T/s/hook.$e"
done
printf '{"session_id":"%s","transcript_path":"%s/t2.jsonl","cwd":"/srv/synthetic","hook_event_name":"UserPromptSubmit","prompt":"synthetic"}' \
  "$SID2" "$H" > "$T/s/hook.nested"
printf '{"session_id":"%s","agent_id":"synthetic-agent-1","agent_type":"general-purpose","transcript_path":"%s/t.jsonl","cwd":"/srv/synthetic","hook_event_name":"PostToolUse","tool_name":"Bash","tool_input":{"command":"true"},"tool_response":{"stdout":""}}' \
  "$SID3" "$H" > "$T/s/hook.agent"

cat > "$T/runner.sh" <<'EOF'
#!/bin/bash
# runner.sh <cond>: runs the unpatched and the patched status line on the three samples, the four hooks as the
# patched settings name them, and the timings; results under $VERIFY_DIR/res/<cond>/. Writes nowhere else.
c=$1; V=$VERIFY_DIR; o=$V/res/$c; mkdir -p "$o"
statefield() { python3 -I -B -c 'import json,sys
try: print(json.load(open(sys.argv[1]))["fields"]["state"]["value"])
except Exception: print("-")' "$SEATREC_STATE_DIR/verify-seat.runtime"; }
for i in 1 2 3; do
  bash "$V/base/statusline.sh" < "$V/s/sl.$i" > "$o/base.$i.out" 2> "$o/base.$i.err"; echo $? > "$o/base.$i.rc"
  sh -c "$(cat "$V/s/cmd.statusline")" < "$V/s/sl.$i" > "$o/new.$i.out" 2> "$o/new.$i.err"; echo $? > "$o/new.$i.rc"
done
[ -f "$SEATREC_STATE_DIR/verify-seat.runtime" ] && cp "$SEATREC_STATE_DIR/verify-seat.runtime" "$o/after-statusline.json"
for e in UserPromptSubmit PermissionRequest PostToolUse Stop; do
  sh -c "$(cat "$V/s/cmd.$e")" < "$V/s/hook.$e" > "$o/hook.$e.out" 2> "$o/hook.$e.err"; echo $? > "$o/hook.$e.rc"
  statefield > "$o/hook.$e.state"
done
[ -f "$SEATREC_STATE_DIR/verify-seat.runtime" ] && cp "$SEATREC_STATE_DIR/verify-seat.runtime" "$o/after-hooks.json"
us() { local s=${EPOCHREALTIME//[.,]/} ; "$@" ; local e=${EPOCHREALTIME//[.,]/}; echo $((e - s)); }
rt=$SEATREC_STATE_DIR/verify-seat.runtime
if [ "$c" = c ]; then  # (f) a nested CLI named claude, under the bound pane's own stand-in CLI
  cp -p "$rt" "$o/before-nested.json"
  "$V/bin/nested-claude" "$V/s/cmd.UserPromptSubmit" "$V/s/hook.nested" > "$o/nested.out" 2> "$o/nested.err"
  echo $? > "$o/nested.rc"
  cp -p "$rt" "$o/after-nested.json"
  # (g) a subagent's tool event (agent_id set, another session id), from the bound pane's own stand-in CLI
  sh -c "$(cat "$V/s/cmd.PostToolUse")" < "$V/s/hook.agent" > "$o/agent.out" 2> "$o/agent.err"
  echo $? > "$o/agent.rc"
  cp -p "$rt" "$o/after-agent.json"
  # (i) the writer present but unreadable: the fixed gate exits 0, prints nothing; control: the gate as merged
  w=$HOME/.claude/hooks/seatrec_write.py; chmod 000 "$w"
  sh -c "$(cat "$V/s/cmd.UserPromptSubmit")" < "$V/s/hook.UserPromptSubmit" > "$o/unread.hook.out" 2> "$o/unread.hook.err"
  echo $? > "$o/unread.hook.rc"
  sh -c "$(cat "$V/s/cmd.statusline")" < "$V/s/sl.1" > "$o/unread.sl.out" 2> "$o/unread.sl.err"; echo $? > "$o/unread.sl.rc"
  bash "$V/old/seatrec-glue.sh" hook working < "$V/s/hook.UserPromptSubmit" > /dev/null 2>&1; echo $? > "$o/unread.old.rc"
  chmod 644 "$w"
  cp -p "$rt" "$o/after-unread.json"
fi
for _ in $(seq "$VERIFY_N"); do
  us bash -c 'bash "$1/base/statusline.sh" < "$1/s/sl.1" >/dev/null 2>&1' _ "$V" >> "$o/t.base"
  us bash -c 'sh -c "$(cat "$1/s/cmd.statusline")" < "$1/s/sl.1" >/dev/null 2>&1' _ "$V" >> "$o/t.new"
  us bash -c 'sh -c "$(cat "$1/s/cmd.PostToolUse")" < "$1/s/hook.PostToolUse" >/dev/null 2>&1' _ "$V" >> "$o/t.hook"
done
if [ "$c" = c ]; then  # (f) control, after the timings: the same hook from this runner (argv[0] bash), not named claude
  sh -c "$(cat "$V/s/cmd.UserPromptSubmit")" < "$V/s/hook.nested" > "$o/control.out" 2> "$o/control.err"
  echo $? > "$o/control.rc"
  cp -p "$rt" "$o/after-control.json"
fi
touch "$o/done"
EOF

P=$T/bin:/usr/local/bin:/usr/bin:/bin
ENVI=(env -i "HOME=$H" "PATH=$P" SHELL=/bin/sh TERM=xterm-256color LANG=C.UTF-8 "SEATREC_STATE_DIR=$ST"
      "VERIFY_DIR=$T" "VERIFY_N=$N")

# ------------------------------------------------------------------ checks per condition
nothing_new() { # files under the fake HOME or the state dir newer than the marker, minus the expected ones
  find "$H" "$ST" -newer "$T/marker" ! -type d 2>/dev/null | grep -v -E "^$ST/$SEAT\.(runtime|owned|lock)\$"
}
check_statusline() { # check_statusline <cond>
  local c=$1 i bad=""
  for i in 1 2 3; do
    cmp -s "$T/res/$c/base.$i.out" "$T/res/$c/new.$i.out" || bad+=" s$i:stdout"
    cmp -s "$T/res/$c/base.$i.err" "$T/res/$c/new.$i.err" || bad+=" s$i:stderr"
    cmp -s "$T/res/$c/base.$i.rc" "$T/res/$c/new.$i.rc" || bad+=" s$i:rc"
  done
  [ -z "$bad" ]; report "($c) status line identical" $? "${bad:-3 samples, stdout+stderr+rc byte-equal ($(wc -c < "$T/res/$c/new.1.out") B on s1)}"
}
check_hooks() { # check_hooks <cond> <expect states: 0 none | 1 bound>
  local c=$1 e bad="" st sts=""
  for e in UserPromptSubmit PermissionRequest PostToolUse Stop; do
    [ "$(cat "$T/res/$c/hook.$e.rc")" = 0 ] || bad+=" $e:rc"
    [ -s "$T/res/$c/hook.$e.out" ] && bad+=" $e:stdout"
    [ -s "$T/res/$c/hook.$e.err" ] && bad+=" $e:stderr"
    st=$(cat "$T/res/$c/hook.$e.state"); sts+=" $e=$st"
  done
  if [ "$2" = 1 ]; then
    [ "$sts" = " UserPromptSubmit=working PermissionRequest=waiting PostToolUse=working Stop=idle" ] || bad+=" states"
  else
    [ "$sts" = " UserPromptSubmit=- PermissionRequest=- PostToolUse=- Stop=-" ] || bad+=" states"
  fi
  [ -z "$bad" ]; report "(d) hooks in ($c)" $? "${bad:+FAILED:$bad · }rc 0, silent;$sts"
}
median_ms() { sort -n "$1" | awk '{a[NR]=$1} END{m=(NR%2)?a[(NR+1)/2]:(a[NR/2]+a[NR/2+1])/2; printf "%.1f", m/1000}'; }

# (a) outside tmux
touch "$T/marker"
"${ENVI[@]}" bash "$T/runner.sh" a
check_statusline a
check_hooks a 0
new=$(nothing_new); [ -z "$new" ] && [ ! -e "$ST" ]; report "(a) nothing written" $? "${new:-state dir absent, fake HOME unchanged}"

# (b) private tmux pane, no @seat_name
touch "$T/marker"
PANE=$("${ENVI[@]}" tmux -S "$SOCK" -f /dev/null new-session -d -P -F '#{pane_id}' -s verify -x 160 -y 40 "bash $(printf %q "$T/pane.sh")") ||
  { report "(b) private server" 1 "new-session failed"; exit 1; }
for _ in $(seq 1200); do [ -e "$T/res/b/done" ] && break; sleep 0.05; done
[ -e "$T/res/b/done" ] || { report "(b) runner" 1 "timed out"; exit 1; }
name=$(env -i PATH=$P tmux -S "$SOCK" display-message -p -t "$PANE" '#{@seat_name}')
[ -z "$name" ]; report "(b) pane unbound" $? "pane $PANE @seat_name='${name}'"
check_statusline b
check_hooks b 0
new=$(nothing_new); [ -z "$new" ] && [ ! -e "$ST" ]; report "(b) nothing written" $? "${new:-state dir absent, fake HOME unchanged}"

# (c) the same pane, bound by the toolbox's seatrec.py bind before the stand-in CLI starts
touch "$T/marker"
bout=$("${ENVI[@]}" python3 -B "$T/tool/seatrec.py" bind "$SEAT" --socket "$SOCK" --pane "$PANE" --cli claude 2>&1); rc=$?
report "(c) bind" $rc "$bout"
touch "$T/go-c"
for _ in $(seq 1200); do [ -e "$T/res/c/done" ] && break; sleep 0.05; done
[ -e "$T/res/c/done" ] || { report "(c) runner" 1 "timed out"; exit 1; }
cmd=$(env -i PATH=$P tmux -S "$SOCK" display-message -p -t "$PANE" '#{pane_current_command}')
[ "$cmd" = claude ]; report "(c) pane runs the stand-in" $? "pane_current_command=$cmd"
check_statusline c
rec=$(jq -r --arg sid "$SID" '[.fields.native_id.value == $sid, .fields.model.value == "Synthetic",
  .fields.effort.value == "low", .fields.ctx_full.value == 21, .producers.statusline.refresh == 60,
  .identity_conflict == null] | all' "$T/res/c/after-statusline.json" 2>/dev/null)
[ "$rec" = true ]; report "(c) runtime record written" $? "$(jq -c '{gen: .generation, native_id: .fields.native_id.value, model: .fields.model.value, effort: .fields.effort.value, ctx_full: .fields.ctx_full.value, producers: (.producers|map_values(.refresh))}' "$T/res/c/after-statusline.json" 2>/dev/null)"
check_hooks c 1
rec=$(jq -r '[.producers.hook.refresh == "event", .fields.state.source == "hook:Stop", .identity_conflict == null] | all' \
  "$T/res/c/after-hooks.json" 2>/dev/null)
[ "$rec" = true ]; report "(c) hook fields" $? "state $(jq -c '.fields.state|{value,source}' "$T/res/c/after-hooks.json" 2>/dev/null), hook refresh event"
new=$(nothing_new); [ -z "$new" ]; report "(c) nothing else written" $? "${new:-only $SEAT.runtime/.owned/.lock in the temp state dir; no bytecode}"
rd=$("${ENVI[@]}" python3 -B "$T/tool/seatrec.py" read "$SEAT" 2>&1); rrc=$?
nb=""
[ "$(cat "$T/res/c/nested.rc" 2>/dev/null)" = 0 ] || nb+=" rc"
[ -s "$T/res/c/nested.out" ] && nb+=" stdout"; [ -s "$T/res/c/nested.err" ] && nb+=" stderr"
cmp -s "$T/res/c/before-nested.json" "$T/res/c/after-nested.json" || nb+=" record-changed"
[ "$(jq -r '.identity_conflict' "$T/res/c/after-nested.json" 2>/dev/null)" = null ] || nb+=" latched"
[ "$(jq -r '.fields.state.value' "$T/res/c/after-nested.json" 2>/dev/null)" = idle ] || nb+=" state"
[ -z "$nb" ]; report "(f) nested claude refused" $? "${nb:+FAILED:$nb · }rc 0, silent; runtime part byte-identical, no latch, state stays idle"
ab=""
[ "$(cat "$T/res/c/agent.rc" 2>/dev/null)" = 0 ] || ab+=" rc"
[ -s "$T/res/c/agent.out" ] && ab+=" stdout"; [ -s "$T/res/c/agent.err" ] && ab+=" stderr"
cmp -s "$T/res/c/after-nested.json" "$T/res/c/after-agent.json" || ab+=" record-changed"
[ "$(jq -r '.identity_conflict' "$T/res/c/after-agent.json" 2>/dev/null)" = null ] || ab+=" latched"
[ "$(jq -r '.fields.state.value' "$T/res/c/after-agent.json" 2>/dev/null)" = idle ] || ab+=" state"
[ -z "$ab" ]; report "(g) agent_id hook ignored" $? "${ab:+FAILED:$ab · }rc 0, silent; runtime part byte-identical, no latch, state stays idle"
lv=$(jq -r '.identity_conflict.value // "none"' "$T/res/c/after-control.json" 2>/dev/null)
[ "$lv" = "$SID2" ] && [ "$(cat "$T/res/c/control.rc")" = 0 ]
report "(f) control: not named claude" $? "latched identity_conflict=$lv (the plain ancestry rule; the stated residual)"
ub=""; u=$T/res/c
[ "$(cat "$u/unread.hook.rc" 2>/dev/null)" = 0 ] || ub+=" hook-rc"
[ -s "$u/unread.hook.out" ] && ub+=" hook-stdout"; [ -s "$u/unread.hook.err" ] && ub+=" hook-stderr"
[ "$(cat "$u/unread.sl.rc" 2>/dev/null)" = 0 ] || ub+=" statusline-rc"
cmp -s "$u/base.1.out" "$u/unread.sl.out" || ub+=" statusline-stdout"; [ -s "$u/unread.sl.err" ] && ub+=" statusline-stderr"
cmp -s "$u/after-agent.json" "$u/after-unread.json" || ub+=" record-changed"
[ -z "$ub" ]; report "(i) writer unreadable" $? "${ub:+FAILED:$ub · }hook and status line rc 0, nothing printed beyond today's line, record unchanged"
orc=$(cat "$u/unread.old.rc" 2>/dev/null)
[ -n "$orc" ] && [ "$orc" != 0 ]; report "(i) control: gate as merged" $? "the merged gate (exec python3) returned $orc"
echo "      seatrec.py read $SEAT (rc $rrc, information only; read after the control latched the seat):"; printf '%s\n' "$rd" | sed 's/^/        /'

# (h) a paused private server, named by $TMUX as the pane's own: the fixed gate is bounded; the gate as merged is not
SOCK2=$SD/paused.sock
"${ENVI[@]}" tmux -S "$SOCK2" -f /dev/null new-session -d -s paused "sleep 300"
PAUSED_PID=$(env -i PATH=$P tmux -S "$SOCK2" display-message -p '#{pid}')
PANE2=$(env -i PATH=$P tmux -S "$SOCK2" display-message -p '#{pane_id}')
kill -STOP "$PAUSED_PID"
TENV=("${ENVI[@]}" "TMUX=$SOCK2,$PAUSED_PID,0" "TMUX_PANE=$PANE2")
touch "$T/marker"; cp -p "$ST/$SEAT.runtime" "$T/res/before-paused.json"
s0=${EPOCHREALTIME//[.,]/}
timeout -s KILL 10 "${TENV[@]}" sh -c "$(cat "$T/s/cmd.statusline")" < "$T/s/sl.1" > "$T/res/paused.sl.out" 2> "$T/res/paused.sl.err"
slrc=$?; slms=$(( (${EPOCHREALTIME//[.,]/} - s0) / 1000 ))
s0=${EPOCHREALTIME//[.,]/}
timeout -s KILL 10 "${TENV[@]}" sh -c "$(cat "$T/s/cmd.Stop")" < "$T/s/hook.Stop" > "$T/res/paused.hook.out" 2> "$T/res/paused.hook.err"
hkrc=$?; hkms=$(( (${EPOCHREALTIME//[.,]/} - s0) / 1000 ))
sleep 1
left=$(pgrep -f "tmux -S $SOCK2 display-message" | wc -l)
pb=""
[ "$slrc" = 0 ] && [ "$slms" -lt 1500 ] || pb+=" statusline-rc/time"
cmp -s "$T/res/a/base.1.out" "$T/res/paused.sl.out" || pb+=" statusline-stdout"; [ -s "$T/res/paused.sl.err" ] && pb+=" statusline-stderr"
[ "$hkrc" = 0 ] && [ "$hkms" -lt 1500 ] || pb+=" hook-rc/time"
[ -s "$T/res/paused.hook.out" ] && pb+=" hook-stdout"; [ -s "$T/res/paused.hook.err" ] && pb+=" hook-stderr"
cmp -s "$T/res/before-paused.json" "$ST/$SEAT.runtime" || pb+=" record-changed"
new=$(nothing_new); [ -z "$new" ] || pb+=" wrote:$new"
[ "$left" = 0 ] || pb+=" clients-left:$left"
[ -z "$pb" ]; report "(h) paused server bounded" $? "${pb:+FAILED:$pb · }status line rc $slrc in $slms ms, hook rc $hkrc in $hkms ms; nothing written; no tmux client left"
s0=${EPOCHREALTIME//[.,]/}
{ timeout -s KILL 3 "${TENV[@]}" bash "$T/old/seatrec-glue.sh" hook idle < "$T/s/hook.Stop" > /dev/null 2>&1; orc=$?; } 2>/dev/null
oms=$(( (${EPOCHREALTIME//[.,]/} - s0) / 1000 ))
[ "$orc" = 137 ]; report "(h) control: gate as merged" $? "rc $orc after $oms ms (137 = still blocked, killed at 3 s)"
touch "$T/stop"

# (e) times: median of N runs, wall clock, each call as Claude makes it (bash, the status line or the hook)
echo "      times (median of $N, ms): status line unpatched -> patched; one hook (PostToolUse)"
ok=0
for c in a b c; do
  b=$(median_ms "$T/res/$c/t.base"); n=$(median_ms "$T/res/$c/t.new"); k=$(median_ms "$T/res/$c/t.hook")
  printf '        (%s) %-34s status line %6s -> %6s (+%s) · hook %6s\n' "$c" \
    "$(case $c in a) echo 'outside tmux';; b) echo 'tmux pane, unbound';; c) echo 'tmux pane, bound (writes the record)';; esac)" \
    "$b" "$n" "$(awk -v x="$n" -v y="$b" 'BEGIN{printf "%.1f", x-y}')" "$k"
  [ "$(wc -l < "$T/res/$c/t.new")" = "$N" ] || ok=1
  awk -v x="$n" -v y="$b" -v k="$k" 'BEGIN{exit !((x-y) < 500 && k < 500)}' || ok=1
done
report "(e) times measured" $ok "$N runs per call; added cost and hook each under 500 ms"

echo; [ "$FAILS" = 0 ] && { echo "verify: ALL PASS"; exit 0; }
echo "verify: $FAILS FAIL"; exit 1
