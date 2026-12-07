#!/usr/bin/env bash
# ff-shared-checkout.sh — fast-forward a checkout that several seats work in, without losing one byte of uncommitted work.
#
# Why: the shared checkout always holds other seats' uncommitted files. When the remote gains a commit that touches one of
# them, `git pull --ff-only` refuses, every push from this host is blocked, and seats start publishing from side worktrees.
# What it does, for the files the fast-forward would change:
#   - clean in the working tree            -> nothing to do;
#   - untracked here, added by the target  -> must be byte-identical to the target's version, else ABORT;
#   - tracked and modified here            -> three-way merge (working copy · HEAD version · target version) with
#                                             `git merge-file`. The merged text is put back after the fast-forward,
#                                             so the seat's own uncommitted lines survive. A conflict -> ABORT.
#   --keep <path> (repeatable): for this one path a conflict does not abort; the working copy is put back exactly as it
#   was. Only for a path whose working copy the caller has read and found to contain the target's change already — the
#   usual case is a line the target deletes and the working copy has deleted too, with other lines added beside it.
#   The script cannot judge that by itself (it looks the same as "one side edited the line, the other deleted it"),
#   so the one who assigns the run names the path and says why.
# It never stashes, rebases, resets, commits or pushes. Without --apply it only reports. On any failure after it has
# started to change files it puts every touched file back.
#
# Usage:  ff-shared-checkout.sh <repo> <target-commit> [--apply] [--keep <path>]...
# Written by the eSharp manager, 2026-12-07 (decisions record, sections 19 and 21). Run by a supervisor seat on a POINT.
set -euo pipefail
repo=${1:?repo}; target=${2:?target commit}; shift 2
apply=""; keep=()
while [ $# -gt 0 ]; do
  case "$1" in
    --apply) apply="--apply"; shift ;;
    --keep)  keep+=("${2:?--keep needs a path}"); shift 2 ;;
    *) echo "unknown argument: $1"; exit 2 ;;
  esac
done
cd "$repo"
T=$(git rev-parse --verify "$target^{commit}")
H=$(git rev-parse HEAD)
[ "$H" != "$T" ] || { echo "already at $(git rev-parse --short "$T")"; exit 0; }
git merge-base --is-ancestor "$H" "$T" || { echo "ABORT: not a fast-forward (HEAD $(git rev-parse --short "$H") is not an ancestor of the target)"; exit 1; }
[ -z "$(git diff --cached --name-only)" ] || { echo "ABORT: the index holds staged paths:"; git diff --cached --name-only; exit 1; }
[ ! -e "$(git rev-parse --git-dir)/MERGE_HEAD" ] || { echo "ABORT: a merge is in progress"; exit 1; }

work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
untracked=(); merged=(); n=0
while IFS=$'\t' read -r st f; do
  n=$((n+1))
  code=$(git status --porcelain -- "$f" | cut -c1-2)
  [ -n "$code" ] || continue                                   # clean here
  case "$code" in
    '??')
      [ "$st" = A ] || { echo "ABORT: $f is untracked here but the target does not add it ($st)"; exit 1; }
      [ "$(git hash-object "$f")" = "$(git rev-parse "$T:$f")" ] || { echo "ABORT: untracked $f differs from the target's version"; exit 1; }
      untracked+=("$f"); echo "identical untracked: $f" ;;
    ' M')
      [ "$st" = M ] || { echo "ABORT: $f is modified here and the target does '$st' to it"; exit 1; }
      slot="$work/$(printf '%s' "$f" | sha1sum | cut -c1-12)"
      cp -p "$f" "$slot.keep"; cp "$f" "$slot.mine"; git show "$H:$f" > "$slot.base"; git show "$T:$f" > "$slot.theirs"
      if git merge-file -q "$slot.mine" "$slot.base" "$slot.theirs"; then
        merged+=("$f"); echo "mergeable modified:  $f"
      elif [[ " ${keep[*]} " == *" $f "* ]]; then
        cp "$slot.keep" "$slot.mine"                       # named by the caller: the working copy stands as it is
        merged+=("$f"); echo "kept as it is (--keep): $f"
      else
        echo "ABORT: $f — the uncommitted change conflicts with the target (see --keep in the header)"; exit 1
      fi ;;
    *) echo "ABORT: $f has state '$code' here; not handled"; exit 1 ;;
  esac
done < <(git diff --name-status --no-renames "$H" "$T")
echo "target $(git rev-parse --short "$T") · $n paths change · ${#untracked[@]} identical untracked · ${#merged[@]} to merge back"
[ "$apply" = "--apply" ] || { echo "dry look only; nothing changed (add --apply)"; exit 0; }

slot_of() { echo "$work/$(printf '%s' "$1" | sha1sum | cut -c1-12)"; }
restore() {
  echo "FAILED — putting the touched files back"
  for f in "${untracked[@]}"; do [ -e "$f" ] || { mkdir -p "$(dirname "$f")"; git show "$T:$f" > "$f"; }; done
  for f in "${merged[@]}"; do cp -p "$(slot_of "$f").keep" "$f"; done
}
trap 'restore; rm -rf "$work"' ERR
for f in "${untracked[@]}"; do rm -- "$f"; done
for f in "${merged[@]}"; do git checkout -q -- "$f"; done
git merge -q --ff-only "$T"
for f in "${merged[@]}"; do cat "$(slot_of "$f").mine" > "$f"; done
trap 'rm -rf "$work"' ERR
for f in "${untracked[@]}"; do [ "$(git hash-object "$f")" = "$(git rev-parse "$T:$f")" ] || { echo "PROBLEM after the fast-forward: $f"; exit 1; }; done
echo "fast-forwarded to $(git rev-parse --short HEAD); files still modified here: $(printf '%s ' "${merged[@]}")"
