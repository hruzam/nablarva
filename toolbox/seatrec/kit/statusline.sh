#!/usr/bin/env bash
# statusline.sh <declared-refresh> [python] — the kit's Claude status-line command (rendered into the sample settings).
# Hands the exact stdin to tee.py, which (1) tees it to $SEATREC_TEE_DIR when that is set, (2) runs
# seatrec_write.py statusline --refresh <declared-refresh> in the FOREGROUND with the same bytes, and (3) prints one
# short display line: model · effort · ctx N% · id. Always exits 0 (Claude shows nothing on a non-zero exit).
# The settings render <declared-refresh> as 2 x their refreshInterval: the declared refresh includes this producer's
# own jitter (run time, Claude's 300 ms debounce); the reader keeps no grace.
refresh=${1:-10}
py=${2:-python3}
"$py" -B "$(dirname "${BASH_SOURCE[0]}")/tee.py" statusline --display statusline --refresh "$refresh" || printf 'seatrec\n'
exit 0
