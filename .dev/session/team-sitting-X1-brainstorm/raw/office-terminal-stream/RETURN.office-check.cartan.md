# Office check — Cartan

2026-12-08 20:11 UTC. **PASS for all four office checklist items** on a disposable two-session, three-pane fixture. Checked the exact candidate from [RETURN 13](../../_bus/13.claude-seniorDev.return.md), SHA-256 `fd8a1f74ec12ba8cce794333e5aba17b9abb8bb2839fead02ea223ee2bb62830`.

## Earlier route and comparison

The home-to-office route I showed was `ssh -t office 'tmux attach-session -t SESSION_NAME'`. The equivalent with an exact session target is `ssh -t office "tmux attach-session -t '=SESSION_NAME'"`. The inner quotes are needed because office's zsh expands a bare `=NAME`. The [ovitmugen D2 route](../../../ovitmugen-01-basement/raw/architecture.pipes-ui-keys.2026-09-29.md#L115) uses the same attach with its own tmux server.

I ran interactive attach and `attach-session -r` over the real SSH route before testing the candidate. Each displayed both panes of the fixture's split window and detached cleanly. The same SSH connection supports `pane-view`, which displays one selected pane's current screen in periodic snapshots. The single-pane view adds a distinct capability.

## Office checks

| Checklist item | Observed result |
|---|---|
| 1. Live view and keyboard isolation | Ran `bash pane-view.sh --host office -S "$socket" -i 0.5 "$pane"` from a home pseudo-terminal twice. The selected pane's counter advanced. The viewer showed neither the split neighbor nor the pane in the other session. A synthetic line, Enter, arrow key and `q` were ignored. The marker was absent from all three fixture panes and `list-clients` stayed empty. Ctrl-C returned 0 within 0.01 s in both runs. Reconnecting displayed the same live pane ID and process with an advancing counter. |
| 2. Remote loop shutdown | A separate SSH probe found one `pane-view` Bash process matching the exact test socket while each view was active. It was gone by the second probe, within 0.52 s after Ctrl-C on both runs, including probe overhead. |
| 3. SSH route and host verification | `ssh -G office` selected the configured alias address, whose route used `tailscale0`. Real SSH with `BatchMode=yes` and `StrictHostKeyChecking=yes` succeeded without prompting. |
| 4. Noninteractive dependencies | `command -v bash`, `base64` and `tmux` returned `/usr/bin` paths on office. `tmux -V` returned `tmux 3.7c`. |

## Independent suite and teardown

`env -u TMUX PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_pane_view` passed 11 tests in 19.838 s on home. An initial fixture setup used a session selector where `split-window` required a pane target, and a baseline probe exposed the bare `=NAME` quoting issue. I corrected the harness and verified removal of each disposable fixture. The completed run verified that the private office server, socket, temporary directory and viewer loop were gone. All terminal frames were synthetic and checked in memory.

This qualifies on-demand one-pane viewing through the configured office alias and reconnect to the same running pane. A tmux server restart and reuse of a pane ID were outside this run. The candidate remains in this bed for review of any promotion.

frozen — cartan-head
