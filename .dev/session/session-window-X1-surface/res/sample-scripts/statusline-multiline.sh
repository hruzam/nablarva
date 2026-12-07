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

here=${SWKIT_DIR:-/home/hruzam/.cache/nablarva/session-window}   # SWKIT_DIR: the kit's self-test only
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

# Pane fields for routes 3 and 4 (added 2026-12-07, s17 attempt 2; same block as statusline-tee.sh). Same guard as pane-state.sh: only when
# $TMUX names a socket whose basename is sandbox-server and $TMUX_PANE is set; talks to that
# socket (tmux -S), never -L. Silent: nothing from here reaches the status line output.
sock=${TMUX-}; sock=${sock%%,*}   # ${TMUX-}: set -u must not abort the status line outside tmux
if [ -n "${TMUX:-}" ] && [ -n "${TMUX_PANE:-}" ] && [ "${sock##*/}" = sandbox-server ]; then
  # One jq pass; every value whitelisted so no control text or tmux '#' format reaches an option.
  fields=$(printf '%s' "$input" | jq -r '
    [ (.session_id // "" | tostring | .[0:8]),
      (.model.display_name // .model.id // "" | tostring),
      (.context_window.used_percentage // "" | tostring),
      ( .context_window as $c
        | if ($c.total_input_tokens|type) == "number" and ($c.context_window_size|type) == "number"
             and $c.context_window_size > 0
          then ($c.total_input_tokens * 100 / $c.context_window_size | floor | tostring)
          else "" end )
    ] | join("\u001f")' 2>/dev/null)
  IFS=$'\037' read -r f_sid f_model f_used f_full <<< "$fields"
  f_sid=$(printf '%s' "${f_sid-}" | tr -cd '0-9a-fA-F-')
  f_model=$(printf '%s' "${f_model-}" | tr -cd 'A-Za-z0-9 ._()/+-' | cut -c1-40)
  f_used=$(printf '%s' "${f_used-}" | tr -cd '0-9.')
  f_full=$(printf '%s' "${f_full-}" | tr -cd '0-9')
  tmux -S "$sock" set-option -p -t "$TMUX_PANE" @seat_sid "$f_sid" \; \
    set-option -p -t "$TMUX_PANE" @seat_model "$f_model" \; \
    set-option -p -t "$TMUX_PANE" @seat_ctx_used "$f_used" \; \
    set-option -p -t "$TMUX_PANE" @seat_ctx_full "$f_full" \; \
    set-option -p -t "$TMUX_PANE" @seat_seen_at "$(date +%s)" >/dev/null 2>&1
fi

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
