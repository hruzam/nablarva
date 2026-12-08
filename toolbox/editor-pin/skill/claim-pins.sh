#!/usr/bin/env bash
# claim-pins — read-time pin claiming (H6 experiment)
#
# Usage: claim-pins.sh [root ...]
#
#   root  — one or more absolute paths to git roots to claim pins for.
#           Default: git rev-parse --show-toplevel from cwd; fallback = cwd.
#
# Claim predicate: a pin matches if its `root` field equals ANY of the supplied
# roots (disjunction across supplied roots; conjunction with future tag columns).
#
# EVIDENCE SCHEMA IS OPEN (Addendum A): the filter function is structured so
# additional tag=value criteria (e.g. tmux_session, pane) can be added later
# without redesigning this script.  Today's predicate is root-only; the
# extension point is the _pin_matches function.
#
# Consume semantics (safe, closes §5.2 races):
#   - Lock the store exclusively with flock -x before any read or write.
#   - Print matching lines to stdout.
#   - Rewrite the store with EXACTLY the non-matching lines (consume-by-content).
#   - NEVER truncate-all (: > STORE) — that is the lost-write race.
#
# Missing or empty store → friendly note to stderr, exit 0.
# Requires: python3 (for JSON parsing; no new runtimes beyond the baseline stack).

set -euo pipefail

STORE="${HOME}/.wires/pins.jsonl"  # wiring truth: ~/.wires/README.md card

# ── resolve roots ──────────────────────────────────────────────────────────────

if [ "$#" -eq 0 ]; then
    # default: git root of cwd; fallback = cwd
    if git_root=$(git rev-parse --show-toplevel 2>/dev/null); then
        ROOTS=("$git_root")
    else
        ROOTS=("$(pwd)")
    fi
else
    ROOTS=("$@")
fi

# ── guard: missing/empty store ─────────────────────────────────────────────────

if [ ! -f "$STORE" ] || [ ! -s "$STORE" ]; then
    echo "claim-pins: no pins in store (${STORE})" >&2
    exit 0
fi

# ── flock + consume-by-content ─────────────────────────────────────────────────
#
# We open the store fd for read+write, then flock it.  The python3 helper does
# the actual read-filter-rewrite inside the lock.  This closes both races §5.2:
#   - lost-write: rewrite is atomic within the lock; concurrent appends queue.
#   - concurrent claimers: second claimer sees the already-reduced store.

(
    flock -x 9

    python3 - "$STORE" "${ROOTS[@]}" <<'PYEOF'
import sys, json, os, tempfile

store_path = sys.argv[1]
claim_roots = set(sys.argv[2:])

# ── _pin_matches: the open-evidence claim predicate ──────────────────────────
#
# v1: a pin matches if its root value is in the supplied claim_roots set.
#
# EXTENSION POINT: to add future tag criteria (tmux_session, pane, etc.), add
# conjunctive conditions inside this function.  The caller (claim-pins.sh) does
# not need to change — it passes extra env vars or script args and the logic
# lives here.  Addendum A open-evidence schema is honoured by this structure.
def _pin_matches(record: dict, claim_roots: set) -> bool:
    pin_root = record.get("root")
    if pin_root is None:
        return False
    return pin_root in claim_roots

try:
    with open(store_path, "r", encoding="utf-8") as fh:
        raw_lines = fh.read().splitlines()
except FileNotFoundError:
    sys.exit(0)

matched = []
kept = []
for raw in raw_lines:
    raw = raw.strip()
    if not raw:
        continue
    try:
        record = json.loads(raw)
    except json.JSONDecodeError:
        # malformed line: preserve it rather than silently drop
        kept.append(raw)
        continue
    if _pin_matches(record, claim_roots):
        matched.append(raw)
    else:
        kept.append(raw)

# print matched lines to stdout with grouped rendering:
#   - first pin for a file: print absolute path as a group header, then compact
#     (line + snippet) for each pin in that group.
#   - subsequent pins for the same file: no repeated path header.
# The raw JSONL records stay full — only the printed output is compressed.
# Unknown record keys (e.g. line_end) are tolerated: the renderer reads only
# the fields it needs and ignores everything else.

def _render_matched(matched_lines):
    last_file = None
    for raw in matched_lines:
        try:
            rec = json.loads(raw)
        except json.JSONDecodeError:
            # Malformed but matched: print raw so nothing is silently swallowed.
            print(raw)
            continue
        f       = rec.get("file", "?")
        line    = rec.get("line", "?")
        # line_end present on range pins; compose a span label when available.
        line_end = rec.get("line_end")
        line_label = f"{line}-{line_end}" if line_end is not None else str(line)
        snippet = rec.get("snippet", "")
        if f != last_file:
            print(f"## {f}")
            last_file = f
        print(f"  :{line_label}")
        if snippet:
            for sline in snippet.splitlines():
                print(f"    {sline}")

_render_matched(matched)

# rewrite store with non-matching lines (atomic within flock window)
store_dir = os.path.dirname(store_path)
fd, tmp_path = tempfile.mkstemp(dir=store_dir, suffix=".tmp")
try:
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        for line in kept:
            fh.write(line + "\n")
    os.replace(tmp_path, store_path)
except Exception:
    try:
        os.unlink(tmp_path)
    except OSError:
        pass
    raise
PYEOF

) 9>>"$STORE"

# Note: 9>>"$STORE" opens the store fd for flock; append mode so the open
# itself does not truncate.  All reads/writes are done inside the python3
# helper which re-opens the file by path — the fd is purely the flock anchor.
