# Read-only host inventory · tool reach beyond home

Recorded 2026-12-06T06:20:54Z by Cartan. The same POSIX shell inventory used fixed public tool paths on home and was offered over
non-interactive SSH to the roster's office and monitor aliases. The remote SSH attempts did not start the inventory.

| Host | Observed |
|---|---|
| Home | Nablarva `fcd782a`, ia-sync `2f4ca4a`. Kit, pane-look, panewake, doorbell and relaytest are readable at their documented local paths. Bash 5.3.15, tmux 3.7c, Python 3.14.7 available. |
| Office | Registered SSH route resolves to a tailnet address. Connection timed out on port 22. Checkout, payload and local seat access are unverified today. |
| Monitor | Registered SSH hostname did not resolve. Checkout and payload are unverified today. Germline READY 131 previously recorded no tmux server. |

Home pane-look's installed `look.sh` and the local ia-sync source match SHA-256 `16853fa6d388c4f675b6885d590e1d85c4fe591d0620f3e0bafc3e03a3ced69c`.
Tailscale's local backend reported `NeedsLogin`. The client retained a local tailnet address and cached peer entries;
they do not demonstrate current SSH reachability. No remote code ran and no host settings changed.

## Office tmux recheck · 2026-12-06T06:55:04Z

The local Tailscale backend still reports `NeedsLogin`. The directory's office peer entry showed online, but
the roster's office SSH route timed out again before the remote command could run. The presence and session
count of office tmux therefore remain unverified. A further office readiness attempt needs working tailnet
authentication and SSH reachability from the verifying seat.
