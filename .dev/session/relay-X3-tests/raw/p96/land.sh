bash -c 'set -euo pipefail
fail() { echo "STOP: $*" >&2; exit 1; }
REPO=/home/hruzam/unikuklatrix/nablarva
BASE=4c329798dbc889a4ef52f7616696ef625add6d6b   # local core, as audited
TIP=08787fffc32260559cfe94fd7c9a6c97da5c9cbb    # merge/relay-tests-into-core, as audited
cd "$REPO"                                                                   || fail "cd $REPO"
[ "$(git symbolic-ref --short HEAD)" = core ]                                || fail "the checkout is not on core"
git diff --cached --quiet                                                    || fail "the index is not clean"
[ "$(git rev-parse --verify "core^{commit}")" = "$BASE" ]                    || fail "core is not $BASE"
[ "$(git rev-parse --verify "merge/relay-tests-into-core^{commit}")" = "$TIP" ] || fail "the branch is not $TIP"
git merge-base --is-ancestor "$BASE" "$TIP"                                  || fail "$TIP does not descend from core"
ORIGIN=$(git ls-remote --exit-code origin refs/heads/core | cut -f1)         || fail "ls-remote before"
git merge-base --is-ancestor "$ORIGIN" "$BASE"                               || fail "origin/core $ORIGIN is not behind local core"
git merge --ff-only "$TIP"                                                   || fail "the merge"
[ "$(git rev-parse --verify HEAD)" = "$TIP" ]                                || fail "HEAD after the merge is not $TIP"
echo "all checks passed; pushing core"
git push origin core                                                         || fail "the push failed"
AFTER=$(git ls-remote --exit-code origin refs/heads/core | cut -f1)          || fail "the push ran, but ls-remote after failed"
[ "$AFTER" = "$TIP" ]                                                        || fail "the push ran, but origin/core is $AFTER, not $TIP"
echo "DONE: core and origin/core = $TIP"'
