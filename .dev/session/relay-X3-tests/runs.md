# runs — relay-X3-tests

One row per live run (RUNBOOK, "Reading a result"). Rows are appended by
`toolbox/relaytest` (`reporting.append_run_row`) and never rewritten.

| run id | test | tool commit | CLI versions | facts | durations (s) | tokens | notes |
|---|---|---|---|---|---|---|---|
| 20261129T111714Z-926b2b45 | T0 | c09bc38d054b · src 8131488dfe08 | codex: codex-cli 0.172.0 · claude: 2.1.332 (Claude Code) | real_home_invisible: pass · tmux_unset: pass · cleanup: fail | probe: 0.24 · teardown: 0.073 · total: 0.394 | 0 | host abstract sockets visible inside: yes |
| 20261129T112741Z-ae0975ca | T0 | 3defbf597b09 · src 65c825b68f7e | codex: codex-cli 0.172.0 · claude: 2.1.332 (Claude Code) | real_home_invisible: pass · tmux_unset: pass · cleanup: pass | probe: 0.341 · teardown: 0.106 · total: 0.459 | 0 | host abstract sockets visible inside: yes |
| 20261129T113747Z-d06feaf1 | T0 | 7f09734463b1 · src b425c3b4e681 | codex: codex-cli 0.172.0 · claude: 2.1.332 (Claude Code) | real_home_invisible: pass · tmux_unset: pass · cleanup: pass | probe: 0.352 · teardown: 0.106 · total: 0.465 | 0 | host abstract sockets visible inside: yes |
| 20261130T014758Z-b4f4266e | T1 | 3861cf329083 · src 633052141b19 | codex: unknown | accepted: unknown · arrived: unknown · read: unknown | teardown: 0.109 · total: 1.696 | unknown | witnessed by: majkee · gate: witnessed by majkee at the call · error: RuntimeError: RuntimeError: account catalog has no unambiguous nano/mini model supporting low effort |
| 20261130T020601Z-6376d498 | T1 | d661303000f9 · src f86f105416b3 | codex: codex-cli 0.172.0 | accepted: pass · arrived: unknown · read: unknown | witness_wait: 76.872 · startup: 83.022 · after_queue: 180.414 · teardown: 0.108 · total: 263.743 | 71477 | witnessed by: majkee · gate: witnessed by majkee at the call · model: gpt-6-luna |
| 20261130T023809Z-a5126616 | T0 | dcda9b129e12 · src 1c47e0342d30 | codex: codex-cli 0.172.0 · claude: 2.1.332 (Claude Code) | real_home_invisible: pass · tmux_unset: pass · cleanup: pass | probe: 0.348 · teardown: 0.109 · total: 0.469 | 0 | host abstract sockets visible inside: yes |
| 20261130T030904Z-5954f3ab | T0 | 6803b917d43e · src 4bf2c9036da3 | codex: codex-cli 0.172.0 · claude: 2.1.332 (Claude Code) | real_home_invisible: pass · tmux_unset: pass · cleanup: pass | probe: 0.345 · teardown: 0.106 · total: 0.461 | 0 | host abstract sockets visible inside: yes |
| 20261130T033837Z-6d5d913e | T0 | b7a1b6420737 · src f515bc3d1a8c | codex: codex-cli 0.172.0 · claude: 2.1.332 (Claude Code) | real_home_invisible: pass · tmux_unset: pass · cleanup: pass | probe: 0.248 · teardown: 0.106 · total: 0.365 | 0 | host abstract sockets visible inside: yes |
