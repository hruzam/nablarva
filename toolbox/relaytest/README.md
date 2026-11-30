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

T1 is built for the first witnessed sitting; POINT 05 authorizes building it,
not running it. T2's live side remains unavailable. Private evidence belongs under
`/home/hruzam/.local/share/nablarva/relaytest/runs/`, outside Git.

## File ownership and shared interfaces (POINT 01)

Cartan owns `run.py`, this file, `.gitignore`, `relaytest/__init__.py`,
`relaytest/tmux.py`, `relaytest/sandbox.py`, and `relaytest/live.py`.
Cartan also owns `relaytest/processes.py` and `tests/test_teardown.py` (POINT 03).
POINT 05 adds Cartan-owned `relaytest/landlock.py` and `tests/test_landlock.py`.
Cartan also owns `relaytest/{t1,t1_subject,models}.py` and `tests/test_t1_live.py`.
Trajectory owns the other `tests/` files, `relaytest/watch.py`, `relaytest/cap.py`,
`relaytest/verdict.py`, `relaytest/reporting.py`, `relaytest/records.py`,
and `relaytest/witness.py`.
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

Landlock ABI 6 or later is required. Inside bubblewrap, `landlock.py` applies
the abstract Unix socket and signal scopes before executing the subject; its
children inherit them. TCP networking stays in the host network namespace.
T0's three pass facts are unchanged. `landlock.json` records enforcement;
`abstract-connect.json` records a connection attempt to a run-owned listening
host canary. Summary `host_abstract_canary_listed` means listed in `/proc/net/unix`,
while `host_abstract_canary_reachable` means the fresh connection succeeded.
The older `abstract_unix_sockets_visible` key means listing only.

## T1, for the future witnessed sitting

The first T1 needs `--witnessed-by majkee` while he watches, plus `--runs-md`
pointing at the bed's ledger with a passed T0 row. Later T1/T2 calls may use an
existing witnessed T1 row with accepted, arrived and read all **pass**, and no
`error:` note (the head's stricter POINT 16 rule; unknown does not open the gate).
Both the CLI and direct T1 API check the witness
before charging a run. Nothing in the offline suite starts a real recipient.
`relaytest/witness.py` returns the gate basis, recorded in `summary["gate"]`
and the row alongside `summary["witnessed_by"]` when present.

T1 binds only `/home/hruzam/.local/share/nablarva/sandbox-home/`, whole, as HOME.
It creates a fresh run work folder and runtime directories, without editing
configuration or login files. A single scoped supervisor starts the CLI and
its native queue child in that same bubblewrap and Landlock domain. The wrapper
allows one queue request after a screen capture, only for this run's ready UUID;
the supervisor verifies that UUID again against its fresh record and work folder.

Before any turn, `codex app-server` supplies `model/list` metadata. Selection
requires an offered nano/mini tier with low reasoning effort. Nano precedes mini;
ties require `--model` naming one of the tied advertised models. If the catalog
does not identify a small tier, the run stays unknown instead of choosing a larger
model. The catalog contains no parameter counts; this policy uses explicit size
labels (accepted by the head in POINT 07). The selected id and
`model_reasoning_effort=low` are pinned and recorded before launch.

Before the first model turn, the supervisor pauses. The launcher prints a
read-only attach command for that run's owned server and the exact selected
model, then waits up to 120 seconds for Enter on its own input. Majkee attaches
from another terminal with `attach -r`; no keys are sent into the model pane.
EOF, no Enter by the deadline, or interruption triggers teardown. The supervisor
cannot start the recipient until the continuation names that selected model.
The exact model also appears in the row. There is no automatic retry or model
escalation; after a read failure, the next trial is the head's separate comparison,
changing only the model one tier up.

`t1.json` and `carrier.json` use verdict.py's write-once helpers. The secret is
in the unique pointer file and host-only plan, never in the pointer line. Only
the new recipient's record is copied to `home/.codex/sessions/`; login/config
files are never copied. Changed pane captures are indexed in
`first-run-screens.json`. First-run screens are preserved, never answered by
typing. The observation deadline is 180 seconds after the queue answer.

All six event classes live in the single `verdict.T1_EVENTS` table, imported
directly by the supervisor and token reader. The selectors are pinned from the
Codex 0.172.0 record of T1 run 2 (2026-11-30), with legacy compatibility documented
in the table. Future unrecognised startup/completion or token shapes remain unknown
until checked against their own capture. Cleanup remains
separate from accepted/arrived/read, and unknown token usage is reported as such.
Keep every work folder and Codex record in the sandbox-only login home. Delete
nothing there; cleanup policy is Majkee's decision at the gate (POINT 07).

The future T2 live side must use `verdict.write_t2_plan` for `t2.json` and
`write_carrier(..., name="carrier.1.json")` / `name="carrier.2.json"` for the
two queue answers. Its independent observations are the record under
`home/.codex/sessions/`, `terminal.raw`, and `screen.txt`; `explain_t2` reasons
belong beside its facts in the summary. The current `run_t2` still refuses to run.
