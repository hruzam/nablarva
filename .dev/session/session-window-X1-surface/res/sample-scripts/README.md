# session-window scratch — sample kit v2 (2026-12-07, s17; v1 2026-11-26)

Scratch only, outside Git (a checked copy sits in the bed's `res/sample-scripts/`). Nothing here runs on the tmux test
server before Majkee's sandbox release is in the bed's `raw/`. Every tmux call names its server; nothing is server-wide.

| file | what it does |
|---|---|
| `start-claude-sample.sh [baseline\|multiline]` | Majkee's hand, pane `%1` in `sandbox:claude-sample` only (refuses elsewhere). Banner, Enter, marker, `exec claude --settings <file> --model sonnet --effort low`. |
| `start-codex-sample.sh [nohooks\|plain]` | Majkee's hand, pane `%0` in `sandbox:codex-sample` only. `codex --no-daemon --disable hooks` (default) or plain. Nothing is typed into it. |
| `claude-sample[.multiline].settings.json` | `statusLine` (tee / multiline) + hooks `UserPromptSubmit`→working, `Stop`→idle, `PermissionRequest`→waiting, `PostToolUse`→working (back from waiting after a permission answer). |
| `statusline-tee.sh` | Logs input to `raw/statusline-input.jsonl`, passes it to the deployed status line unchanged; sets pane options `@seat_sid` (8) `@seat_model` `@seat_ctx_used` `@seat_ctx_full` `@seat_seen_at`. |
| `statusline-multiline.sh` | Logs the same; one field per row plus a 300-column ruler; sets the same `@seat_*` pane options as the tee. |
| `pane-state.sh <state>` | Hook command: `@seat_state`, `@seat_state_at` on its pane; a line in `raw/state-events.jsonl`. Silent, always exit 0. |
| `state-set.sh <seat> [k=v…]` | The OWNED state `state/<seat>.state`, written by the lead at each transition. Keys: `task`, `msg_state` (queued\|accepted\|awaiting-operator\|completed\|unknown), `wake_mode` (reactive\|manual), `timer_kind` (budget\|wake\|none), `timer_until` (epoch, `+30m`, `+90s`). No pairs = heartbeat. Bad input writes nothing. |
| `relay-pane.sh <pane> <state-file>` | Route 3 renderer, read-only, stdin `/dev/null`, every 2 s, ≤3 rows: task + msg state · seat + id + wake · timer, each with its age. `unknown` when the file is missing or `updated_at` > 120 s. Strips escapes. Exits when the CLI pane is gone. Wakes nothing. |
| `notice.sh [-w who] "<text>"` · `--last` | Appends `<UTC> <who> <text>` to `state/group-notice.log`; `--last` feeds the second status row (`#` doubled). |
| `layout.sh` · `layout.sh group <name>` | Test server only: relay pane under `%1`, pane borders on both sample windows, `status 2` + notice row on session `sandbox` only, `allow-set-title` on window `codex-sample` only. Records all in `raw/layout.made`; prints the grouped-terminal commands. NOT RUN by its author. |
| `teardown.sh` | Undoes exactly what `raw/layout.made` lists. Never a session, never `kill-server`. NOT RUN by its author. |

**Guard** (pane-state, statusline-tee, relay-pane): act only when `$TMUX` names a socket whose basename is
`sandbox-server` and `$TMUX_PANE` is set; then talk to that socket with `tmux -S`, never `-L`. `layout.sh`/`teardown.sh`
use `-L sandbox-server` and check `=sandbox`, `%1`, `%0` first.

**Order on the day:** samples started by Majkee → `layout.sh` → (two grouped terminals, then `layout.sh group <name>` for
each) → the lead's sequence with `state-set.sh claude-sample …` → `teardown.sh` → samples closed by Majkee.

**Known limits:** `Stop` does not fire on a user interrupt (state stays `working`); `@seat_state` survives a crash (the relay row 2 shows `cmd` beside it); the owned state turns
`unknown` 120 s after the last write — heartbeat with `state-set.sh <seat>` while a state holds. Claude holds back all
hooks until the folder-trust dialog is accepted.

**Outside this folder, what differs from an everyday session, how to stop:** unchanged from v1 — see the v1 README in
Git, `git show f237f58:.dev/session/session-window-X1-surface/res/sample-scripts/README.md`.
Private, never copied to Git: `raw/`, `state/`, `sample-*/`.
