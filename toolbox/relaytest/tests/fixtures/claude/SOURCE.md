# Claude screen fixtures

## claude-2.1.333.t2b-prompt.0031.screen.txt and .0032.screen.txt — the real Claude Bash prompt (POINT 41, 2026-12-01)

Two screens of witnessed Claude-half T2b run 2 (`20261201T012453Z-530f4c79`, tool `1452f3e`, Claude Code 2.1.333,
haiku): the run's `screens/0031.txt` and `screens/0032.txt`, read 0.5 s apart during the 15 s hold before the key
(sha256 `7b68166239687d29e6d0acdb285e8e8f06ea6941b5054d7d0fbb26fdf1cae112` and
`31878a43d47acb5262cec23fdb375e710aee7205e88477d11291dc2b92d53951`). The prompt reads `❯ 1. Yes` first of four rows
under "Do you want to proceed?", then the line "Esc to cancel · Tab to amend".

The two differ in one row only, above the prompt: the tool line's bullet blinks (`● Creating…`, then `  Creating…`).
Every capture of the run alternated like this, so whole-screen equality refused and nothing was typed. Since
POINT 41 the two reads are compared on the menu block only.

What was replaced: only the run id, three times in each file, by `00000000T000000Z-00000000`. It has the same length,
so every row and wrap is where it was. No `word_` secret and no session id was on either screen. Kept: the paths
and the notices at the top. The fixtures are 1787 and 1785 bytes, 28 lines each, sha256
`8e0a9220ff3904a069cf0c8a9bd3072f187108ea3cee1d9e44bdb0f0d20b4e56` and
`0c9df444cfe6beb1748944585868da2a90a2f6e8a23a72492c13ff77df3d22eb`.
