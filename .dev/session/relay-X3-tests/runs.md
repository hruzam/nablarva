# runs — relay-X3-tests

One row per live run (RUNBOOK, "Reading a result"). Rows are appended by
`toolbox/relaytest` (`reporting.append_run_row`) and never rewritten.

| run id | test | tool commit | CLI versions | facts | durations (s) | tokens | notes |
|---|---|---|---|---|---|---|---|
| 20261129T111714Z-926b2b45 | T0 | c09bc38d054b · src 8131488dfe08 | codex: codex-cli 0.172.0 · claude: 2.1.332 (Claude Code) | real_home_invisible: pass · tmux_unset: pass · cleanup: fail | probe: 0.24 · teardown: 0.073 · total: 0.394 | 0 | host abstract sockets visible inside: yes |
