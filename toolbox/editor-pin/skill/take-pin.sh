#!/usr/bin/env bash
# take-pin — one-shot consume: print pins to stdout, then clear the store.
# Usage: take-pin.sh [session]
#   session  — pin group name (default: "default")
#              matches the MCP_SESSION_ID used by the Sublime plugin.
#
# Workflow: press ctrl+alt+p in Sublime → run take-pin.sh in agent terminal
#           → agent receives pin context → store is cleared for next session.

set -euo pipefail

SESSION="${1:-${MCP_SESSION_ID:-default}}"
PINS_DIR="$(dirname "$(realpath "$0")")/../pins"
STORE="$PINS_DIR/${SESSION}.jsonl"

if [ ! -f "$STORE" ] || [ ! -s "$STORE" ]; then
    echo "take-pin: no pins in session '${SESSION}'" >&2
    exit 0
fi

cat "$STORE"
: > "$STORE"

echo "take-pin: consumed and cleared session '${SESSION}'" >&2
