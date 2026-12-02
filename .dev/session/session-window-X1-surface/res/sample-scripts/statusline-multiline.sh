#!/usr/bin/env bash
# statusline-multiline.sh — status-line command of the Claude sample (multiline mode, step 4).
# Appends its input like statusline-tee.sh, then prints one field per row in the agreed
# order, and a last row of exactly 300 characters: a ruler whose every tenth column
# carries its number, so a cut (where the numbers stop) and a wrap (where they go on,
# on the next row) can be read off the pane.
# Plain text, no colour: the docs warn that escape codes in multiline output render worse.
# Effort has no fallback to settings here: an absent effort shows as "(absent)".
set -u

# Taken first, before any external command: bash (checkwinsize) may set COLUMNS/LINES
# itself after one runs, and the record must show only what Claude supplied.
cols_set=${COLUMNS+1}; cols=${COLUMNS-}
lines_set=${LINES+1}; lines=${LINES-}

here=/home/hruzam/.cache/nablarva/session-window
log="$here/raw/statusline-input.jsonl"

input=$(cat)
ts=$(date -u +%Y-%m-%dT%H:%M:%SZ)

mkdir -p "$here/raw"
# columns/lines: the variable's text as a string, null when unset (no tput, no stty).
env_args=(--arg ts "$ts" --arg cs "$cols_set" --arg c "$cols" --arg ls "$lines_set" --arg l "$lines")
env_obj='ts: $ts, columns: (if $cs == "1" then $c else null end), lines: (if $ls == "1" then $l else null end)'
if ! line=$(printf '%s' "$input" | jq -c "${env_args[@]}" "{$env_obj, input: .}" 2>/dev/null) || [ -z "$line" ]; then
  line=$(jq -cn "${env_args[@]}" --arg raw "$input" "{$env_obj, input: \$raw}")
fi
printf '%s\n' "$line" >> "$log"

j() { printf '%s' "$input" | jq -r "$1 // empty" 2>/dev/null; }

model=$(j '.model.display_name')
effort=$(j '.effort.level // .effort // .reasoning_effort')
cwd=$(j '.workspace.current_dir // .cwd')
ctx=$(j '.context_window.remaining_percentage')
name=$(j '.session_name // .session.name')
sid=$(j '.session_id')
tp=$(j '.transcript_path')

ruler=''
for ((n = 10; n <= 300; n += 10)); do
  label="${n}|"
  pad=$((10 - ${#label}))
  ruler+=$(printf '%*s' "$pad" '' | tr ' ' '-')"$label"
done

printf '%s\n' "model:      ${model:-(absent)} / effort ${effort:-(absent)}"
printf '%s\n' "directory:  ${cwd:-(absent)}"
printf '%s\n' "context:    ${ctx:-(absent)}${ctx:+% left}"
printf '%s\n' "name:       ${name:-(absent)}"
printf '%s\n' "session id: ${sid:-(absent)}"
printf '%s\n' "transcript: ${tp:-(absent)}"
printf '%s\n' "$ruler"
