#!/usr/bin/env bash
# POINT 96: exercise the controller block against a scratch origin. Never touches the real repo's refs or remote.
# Run: bash harness.sh   (reads land.sh beside it; all git state lives in a mktemp folder, removed on exit)
set -uo pipefail
P=$(cd "$(dirname "$0")" && pwd)
MAIN=/home/hruzam/unikuklatrix/nablarva
BASE=4c329798dbc889a4ef52f7616696ef625add6d6b
TIP=08787fffc32260559cfe94fd7c9a6c97da5c9cbb
OLD=0b1fc43f6bd53c9cdd211feb721e2f0b08890ec6
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0
git clone -q --bare --no-local --single-branch -b core "$MAIN" "$T/origin.git"
git -C "$T/origin.git" fetch -q "$MAIN" "merge/relay-tests-into-core:refs/heads/_tip"
git -C "$T/origin.git" update-ref refs/heads/core "$OLD"
git -C "$T/origin.git" update-ref -d refs/heads/_tip
TEST_BLOCK=$T/block.sh
sed "s#^REPO=/home/hruzam/unikuklatrix/nablarva\$#REPO=$T/work#" "$P/land.sh" > "$TEST_BLOCK"
grep -q "^REPO=$T/work$" "$TEST_BLOCK" || { echo "harness: REPO not replaced"; exit 2; }

fresh() {   # a work clone as the main checkout stands: on core at BASE, the branch at TIP, origin at OLD
  rm -rf "$T/work"
  git -C "$T/origin.git" update-ref refs/heads/core "$OLD"
  rm -f "$T/origin.git/hooks/pre-receive"
  git clone -q --no-local "$T/origin.git" "$T/work"
  git -C "$T/work" remote -v | grep -qv "$T/origin.git" && { echo "harness: wrong remote"; exit 2; }
  git -C "$T/work" fetch -q "$T/origin.git" "+refs/heads/core:refs/remotes/origin/core"
  git -C "$T/work" fetch -q "$MAIN" "merge/relay-tests-into-core:merge/relay-tests-into-core" "core:refs/heads/_base"
  git -C "$T/work" reset -q --hard "$BASE"
  git -C "$T/work" branch -q -D _base
  git -C "$T/work" -c user.name=h -c user.email=h@invalid config user.name h
  git -C "$T/work" config user.email h@invalid
}
run_case() {  # name, expected (STOP|DONE)
  local name=$1 want=$2 out rc after before wbefore wafter
  before=$(git -C "$T/origin.git" rev-parse refs/heads/core)
  wbefore=$(git -C "$T/work" rev-parse core)
  out=$(bash "$TEST_BLOCK" 2>&1); rc=$?
  after=$(git -C "$T/origin.git" rev-parse refs/heads/core)
  wafter=$(git -C "$T/work" rev-parse core)
  local pushed=no; [ "$after" != "$before" ] && pushed=yes
  local localmoved=no; [ "$wafter" != "$wbefore" ] && localmoved=yes
  local last; last=$(printf '%s\n' "$out" | grep -E '^(STOP|DONE)' | tail -1)
  local ok=FAIL
  if [ "$want" = STOP ] && [ $rc -ne 0 ] && [ $pushed = no ] && [[ $last == STOP* ]]; then ok=ok; fi
  if [ "$want" = DONE ] && [ $rc -eq 0 ] && [ "$after" = "$TIP" ] && [[ $last == DONE* ]]; then ok=ok; fi
  printf '%-4s %-32s exit=%-2s origin_moved=%-3s local_core_moved=%-3s %s\n' "$ok" "$name" "$rc" "$pushed" "$localmoved" "${last:0:80}"
}

fresh; git -C "$T/work" branch -q -f merge/relay-tests-into-core 64118827e4c06a520dda1d55e240698fe39bfc4e
run_case "branch not at audited tip" STOP
fresh; git -C "$T/work" checkout -q --detach
run_case "checkout not on core (detached)" STOP
fresh; echo x >> "$T/work/AGENTS.md"; git -C "$T/work" add AGENTS.md
run_case "staged change in the index" STOP
fresh; git -C "$T/work" commit -q --allow-empty -m "core moved"
run_case "core moved past BASE" STOP
fresh; git -C "$T/origin.git" update-ref refs/heads/core "$(git -C "$T/origin.git" commit-tree -m elsewhere "$OLD^{tree}")"
run_case "origin/core moved elsewhere" STOP
fresh; mkdir -p "$T/work/toolbox/relaytest"; echo block > "$T/work/toolbox/relaytest/README.md"
run_case "merge blocked (untracked file)" STOP
fresh; printf '#!/bin/sh\necho rejected-by-test >&2\nexit 1\n' > "$T/origin.git/hooks/pre-receive"; chmod +x "$T/origin.git/hooks/pre-receive"
run_case "push rejected by the remote" STOP
fresh
run_case "happy path (origin at 0b1fc43)" DONE
fresh; git -C "$T/origin.git" update-ref refs/heads/core "$BASE"
run_case "happy path (origin at 4c32979, as now)" DONE
echo "real repo core: $(git -C "$MAIN" rev-parse core)  real origin/core (cached): $(git -C "$MAIN" rev-parse origin/core)"
