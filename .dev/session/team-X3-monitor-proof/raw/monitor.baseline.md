# Monitor · before test preparation

Observed 2026-12-07T05:07:33Z. Ordinary SSH with strict host-key checking reached
`hruzam-mntr`, Linux x86_64. The bare logical hostname `monitor` had no OpenSSH
or DNS alias in this frame. Tailscale was running and showed the registered peer online.
The machine guide's `tso` resolves that logical label through ia-sync's machine map.

- Nablarva main `61a964fca5006d0ebce124f508e99e389b29f697`, proof anchor `fcd782a9f1e2274227212fbbc8738e3e7697856e` already available.
- ia-sync HEAD `fd0c91ece1d4d182266a843d2b696301eb1879ce`, source pin `e821e5e683027de4e836e96541f3232995055151` already available.
- tmux 3.7c, Bash, Python 3, Git and jq available. Codex CLI 0.170.0 at
  `/home/hruzam/.local/bin/codex`; absent from the SSH command's default PATH.
- The deployed controller, checklist and script each matched the pinned source by SHA-256.
  The fresh seat must derive these independently. The kit at the proof anchor has SHA-256
  `31b6029ca0f6ae7875cdd69eb406ab7aa681ae84b74090a1412a45a0b7ee326d`.
- No artifact was installed or updated. Connector, file identity, execution and
  independent acceptance are separate checks.

[Monitor access guide](/home/hruzam/reposoma/raw.guides/machine-monitor/res/access.md)
