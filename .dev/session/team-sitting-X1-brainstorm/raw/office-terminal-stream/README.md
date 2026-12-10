# pane-view — watch one office terminal from home, live and read only

`candidate · claude-seniorDev · 2026-12-08 · POINT 13 (team-sitting-X1-brainstorm) · not installed anywhere`

## Use it

From home, inside your own tmux (any pane or a new window):

```sh
# 1. find the pane id on office (the kit's live roster command, read only)
ssh office "tmux list-panes -a -F '#{window_name} #{pane_id} #{pane_current_command} #{pane_title}' | sort -u"

# 2. watch it
bash ~/unikuklatrix/nablarva/.dev/session/team-sitting-X1-brainstorm/raw/office-terminal-stream/pane-view.sh --host office %12

#    or in a window of its own
tmux new-window -n office-view "bash …/pane-view.sh --host office %12"
```

- **Stop:** Ctrl-C, or close that window. The office pane keeps running. **Reconnect:** run the same command again.
- **Your keyboard does nothing** while you watch: keys are not forwarded (`ssh -n`) and not echoed.
- Options: `-i 0.3` refresh interval in seconds (default 0.5). `-S /abs/socket` reads a private tmux server instead of
  the default one. `--local` watches a pane on this machine (used by the tests).
- Exit codes: 0 stopped by you · 2 usage · 3 pane not found or it went away · 5 tmux or ssh failed (its message is shown).

To **work** in an office terminal (type into it), use the interactive baseline instead:
`ssh -t office tmux attach -t =<session>`. ovitmugen's D2 note already plans that as `ov-up --host office`.

## Why this shape

| Need (POINT 13) | Native `tmux attach -f read-only,ignore-size` | pane-view |
|---|---|---|
| live output of the selected terminal | yes | yes (refresh every `-i` s, colours kept) |
| viewer input ignored | yes, tmux drops it | yes, never forwarded |
| **no output from a neighbouring target** | **no**: it shows the whole window, so a split neighbour leaks, and it follows the session's current window | yes: one pane, chosen by id |
| no change on office | attaches a tmux client (visible in `list-clients`) | no client; only `display` + `capture-pane` |
| disconnect and reconnect, target still running | yes | yes |

The neighbour leak is shown by `test_baseline_native_read_only_attach_ignores_input_but_shows_the_neighbor`. That is
the one requirement that justifies a separate program. Everything else reuses what exists: OpenSSH (one call,
`BatchMode=yes`, `StrictHostKeyChecking=yes`, no config edit) and tmux's own read commands. There is no daemon,
listener, install step or saved output.

**What it is not:** it is not a byte stream. It redraws a snapshot of the pane every interval, without a cursor. For a
person watching, that is enough. A program that needs exact output should get its own contract (see Seams).

## Evidence

- `test_pane_view.py`: 11 tests on a private tmux server per test (`-S` in a fresh `/tmp/pv-*` directory, killed and
  removed after). No default server, no live pane. `test-results.txt` has 3 consecutive full runs on home, all OK.
- A fake `ssh` on `PATH` records the exact arguments and runs the remote part under **zsh** (`zsh -c`), as office's
  login shell would. That checks the command line and its quoting without touching a real host.

## Still to check on office (Cartan, over the configured SSH route)

1. `--host office` against a disposable fixture pane on office (private socket, like X1): live frames, keys ignored,
   Ctrl-C ends it.
2. **After Ctrl-C, the remote loop is gone** within about one interval. Run `pgrep -af 'pane-view'` on office: nothing.
   The remote part ends on the closed pipe (SIGPIPE). The local test covers that path, but not through a real sshd.
3. `BatchMode=yes` works for the route (key login, no prompt) and the known office host key is accepted under
   `StrictHostKeyChecking=yes`. Your ssh config says `ask`; this call is stricter and does not change it.
4. Office has `base64` (coreutils) and `bash`, and `tmux` is on the non-interactive PATH (baseline: `/usr/bin`).

## Seams (who would own it later)

- **ovitmugen** (D2): `ov-up --host office` is the *interactive whole-UI* attach. pane-view is its *read-only,
  one-pane* sibling. They should stay two entry points, and the window frame shape stays ovitmugen's.
- **Window line (seat-record contract):** a seat record could hand over the pane id, so you would not have to look it up. pane-view
  takes a `%N` and needs nothing else.
- **Stage 2 broker / L5:** cross-host agent traffic is the broker's protocol. This viewer is for a human, carries no
  agent messages and sends nothing (L4: tmux send-keys injection is a recorded death).
- Proposed home if promoted: `toolbox/pane-view/` in Nablarva (owner open), and an ia-sync shell function later if
  Majkee wants a short command.
