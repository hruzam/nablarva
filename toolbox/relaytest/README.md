# relaytest

Python 3 standard-library tests for the relay-X3-tests bed. This tooling does
not choose the product language. Code is in this worktree; session documents
and returns live in the main checkout. The worktree's `.dev/` is never edited.

Offline (no tokens, no server):

```sh
python3 -m unittest discover toolbox/relaytest/tests
python3 toolbox/relaytest/run.py --watch
```

Live, T0 only, blank home (no login and no tokens):

```sh
python3 toolbox/relaytest/run.py --live T0 --runs-md /home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/runs.md
```

T1 and later are intentionally unavailable. Private evidence belongs under
`/home/hruzam/.local/share/nablarva/relaytest/runs/`, outside Git.

## File ownership and shared interfaces (POINT 01)

Cartan owns `run.py`, this file, `.gitignore`, `relaytest/__init__.py`,
`relaytest/tmux.py`, `relaytest/sandbox.py`, and `relaytest/live.py`.
Cartan also owns `relaytest/processes.py` and `tests/test_teardown.py` (POINT 03).
Trajectory owns the other `tests/` files, `relaytest/watch.py`, `relaytest/cap.py`,
`relaytest/verdict.py`, `relaytest/reporting.py`, `relaytest/records.py`.
There is no tmux execution or pane typing outside `relaytest/tmux.py`.

The live side calls these offline-side interfaces (Trajectory implements):

```python
reserve_run(runs_root: Path, limit: int = 20, now=None) -> int  # cap.py; atomic daily charge
evaluate_t0(run_root: Path) -> dict[str, str]  # verdict.py; pass/fail/unknown
append_run_row(path: Path, summary: dict) -> None  # reporting.py
watch_tests(repo_root: Path, interval: float = 0.5) -> int  # watch.py
```

`evaluate_t0` consumes three independent JSON files:

* `visibility.json`: `{"paths": {"/home/hruzam/.codex": {"ls_exit": 2},
  "/home/hruzam/.claude": {"ls_exit": 2}, "/tmp/tmux-1000": {"ls_exit": 2}}}`.
  The JSON comes from the shell's `ls` commands; raw output is `visibility.txt`.
  A path passes only when exit 2 is corroborated by "No such file or directory"
  under its heading in `visibility.txt`; missing raw output is unknown.
* `environment.json`: environment mapping captured inside the sandbox.
* `teardown.json`: `{"socket_exists": false, "processes": [], "scan_complete": true}`
  captured on the host after killing this run's server. `processes` contains
  identities still present after cleanup, `scan_complete` false means unknown.

Facts use keys `real_home_invisible`, `tmux_unset`, `cleanup`. Missing/malformed
evidence is unknown. Visible paths, a set TMUX variable, or observed leftovers
are fail. The live summary includes `run_id`, `tool_commit`, `cli_versions`
(mapping), `facts`, `durations` (seconds mapping), `tokens` (0), `run_root`,
and optional `error`. Diagnostic files are outside those pass facts.

The 20-run allowance resets at midnight UTC (01:00 CET / 02:00 CEST).
