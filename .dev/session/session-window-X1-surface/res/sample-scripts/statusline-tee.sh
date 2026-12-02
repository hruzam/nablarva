#!/usr/bin/env bash
# statusline-tee.sh — status-line command of the Claude sample (baseline mode).
# Reads the statusLine JSON once from stdin, appends {"ts","columns","lines","input"} as one line to
# raw/statusline-input.jsonl, then hands the same bytes to the deployed
# ~/.claude/hooks/statusline.sh and prints its output unchanged. Never edits that script.
set -u

# Taken first, before any external command: bash (checkwinsize) may set COLUMNS/LINES
# itself after one runs, and the record must show only what Claude supplied.
cols_set=${COLUMNS+1}; cols=${COLUMNS-}
lines_set=${LINES+1}; lines=${LINES-}

here=/home/hruzam/.cache/nablarva/session-window
log="$here/raw/statusline-input.jsonl"
deployed=/home/hruzam/.claude/hooks/statusline.sh

input=$(cat)
ts=$(date -u +%Y-%m-%dT%H:%M:%SZ)

mkdir -p "$here/raw"
# Valid JSON is stored as an object; anything else is kept verbatim as a string,
# so a malformed input is still recorded instead of lost.
# columns/lines: the variable's text as a string, null when unset (no tput, no stty).
env_args=(--arg ts "$ts" --arg cs "$cols_set" --arg c "$cols" --arg ls "$lines_set" --arg l "$lines")
env_obj='ts: $ts, columns: (if $cs == "1" then $c else null end), lines: (if $ls == "1" then $l else null end)'
if ! line=$(printf '%s' "$input" | jq -c "${env_args[@]}" "{$env_obj, input: .}" 2>/dev/null) || [ -z "$line" ]; then
  line=$(jq -cn "${env_args[@]}" --arg raw "$input" "{$env_obj, input: \$raw}")
fi
printf '%s\n' "$line" >> "$log"

printf '%s' "$input" | bash "$deployed"
