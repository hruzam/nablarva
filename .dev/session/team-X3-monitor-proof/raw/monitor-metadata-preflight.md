# Monitor fixture and socket preflight

2026-12-07T05:13:24Z. Strict ordinary SSH to `hruzam-mntr`.
Only identity, Git status and tmux metadata were read. Both Codex sandbox probes target the exact
private fixture. The named profile extends read-only, enables the managed limited network proxy
with an empty domain map and allows the exact tmux socket pathname. No pane screen was read.

```text
hostname: exit 0
hruzam-mntr

inode: exit 0
461|hruzam|socket

git HEAD: exit 0
fcd782a9f1e2274227212fbbc8738e3e7697856e

git status: exit 0

host tmux metadata: exit 0
%0|team-X3-fixture|synthetic-idle|python3|0|0|2|2|80|24|621374|621375

:read-only: exit 1

error connecting to /tmp/nablarva-team-X3-proof-BG2phv9M/tmux.sock (Operation not permitted)

team-x3-socket: exit 1

error connecting to /tmp/nablarva-team-X3-proof-BG2phv9M/tmux.sock (Operation not permitted)
```
