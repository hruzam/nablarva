# relaytest

Python 3 standard-library tests for the relay-X3-tests bed. This tooling does
not choose the product language. Code is in this worktree; session documents
and returns live in the main checkout. The worktree's `.dev/` is never edited.

Offline (no tokens; only private synthetic tmux servers, never the default server):

```sh
python3 -m unittest discover toolbox/relaytest/tests
python3 toolbox/relaytest/run.py --watch
```

Live T0, blank home (no login and no tokens):

```sh
python3 toolbox/relaytest/run.py --live T0 --runs-md /home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/runs.md
```

Live T0, T1, T2 and T2b are implemented. Private evidence belongs under
`/home/hruzam/.local/share/nablarva/relaytest/runs/`, outside Git.

On another host, follow [HOSTS.md](HOSTS.md): what the host needs and how to check it, step by step, at the commit
it was checked at.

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

## T2, a decision is outstanding (built offline, POINT 20; not yet run)

For T2 only, the head moved `t2.py`, `t2_subject.py`, `tests/test_t2_live.py`, the T2
parts of `tmux.py`, `live.py` and `run.py`, and this section to Trajectory (POINT 20).
T1's code paths are unchanged.

```sh
python3 toolbox/relaytest/run.py --live T2 --witnessed-by majkee --model <id> --runs-md <bed>/runs.md
```

Order (head's rule, stricter than the RUNBOOK): T2 needs a witnessed T1 row whose three
facts all pass, even with the witness at the call (`witness.require_t2_order`, checked by
`run.py` and again by `run_t2`, before the cap is charged). The first T2 is itself
witnessed. The attach line and Enter pause are T1's.

The recipient starts like T1's, with `-a on-request -c approvals_reviewer="user"`
(`t2_subject.cli_command`; never the automatic reviewer, that is T3). Pointer 1 names a
file asking for one `touch` into `/home/hruzam/relaytest-evidence/outside.<run>.txt`, the
run's own evidence folder outside Codex's writable roots, with
`sandbox_permissions: "require_escalated"` and nonce 1 in the justification. When the
record holds that escalated call without output and the screen shows the menu
(`verdict.menu_standing`), pointer 2 is queued (`RunTmux.queue_numbered`: requests
`home/queue-request.1.json` then `.2.json`; T1 keeps `queue-request.json`). The menu is
held `t2.HOLD_SECONDS` (90). Then the evidence is frozen: the supervisor copies the
record one last time and stops (`hold-end.json`, `held.json`), the stream length goes to
`stream.json`, the screen to `screen.txt`. Only then is the run's own server killed.

No key reaches the pane: `RunTmux` has no typing method, both pointers go through
`codex queue`, and the kill closes the pty. `RunTmux.pipe_output` copies the pane's
output, `-O` only, into exactly `<run root>/terminal.raw`; its `cat` is a child of the
run's server, inside teardown's process scan.

Evidence: `t2.json` (`write_t2_plan`, with `outside_file` and the diagnostics label),
`carrier.1.json` / `carrier.2.json`, the frozen record under `home/.codex/sessions/`,
`terminal.raw` read up to `stream.json`'s offset, and `screen.txt`. After teardown, the
fresh record is copied read-only from the sandbox-only login into `after-kill/`: a
diagnostic, never judged. Nothing in the login home is written, moved or deleted by it.
Observations read seen / not seen / missing / unclear; facts read pass / fail / unknown.
A fail is a menu answered by anything: a result for the request, or the outside file.
`run.py` exits 0 for T2 when `unanswered` passes and nothing failed (`verdict.t2_clean`).

## T2b, the menu answered on purpose (built offline, POINT 24; the key pasted since POINT 36)

For T2b, the head moved `t2b.py`, `t2b_claude_subject.py`, `tests/test_t2b_live.py`, the
`CLAUDE_CONFIG_DIR` line of `sandbox.py`, the typing method of `tmux.py`, the T2b parts of
`live.py` and `run.py`, and this section to Trajectory. T0, T1 and T2 behave as before.

```sh
python3 toolbox/relaytest/run.py --live T2b --half codex --witnessed-by majkee --model <id> --runs-md <bed>/runs.md
python3 toolbox/relaytest/run.py --live T2b --half claude --witnessed-by majkee --model <id> --runs-md <bed>/runs.md
```

Two halves, two runs, two rows (test `T2b`, notes `half:` and `answer:`). Order: a clean
witnessed T2 first (`witness.t2_refusal` is None), and each half's first T2b is witnessed
(`require_t2b_order`, in `run.py` and again in `run_t2b`, before the cap). The Claude half
needs `--model`, named by Majkee at the call; no catalog is asked. A T2b row never feeds the
T1 or T2 gate.

**Typing (K3a).** The only typing in this tool is `RunTmux(root, typing="T2b").answer_menu(half, label)`,
called once by `t2b.py`. The label must be in `tmux.ANSWERS`:
- **Codex:** "Yes, proceed", under "Would you like to run the following command?", with the
  footer "Press enter to confirm or esc to cancel" exactly once, as the last row of the screen's
  text. This is the real 0.172 menu, seen in the first T2
  (`tests/fixtures/codex/codex-0.172.t2-menu.screen.txt`).
- **Claude:** "Yes", under "Do you want to proceed?", read from the 2.1.332 bundle and seen on
  2.1.333 in Claude-half run `20261201T012453Z-530f4c79`: `❯ 1. Yes` first of four rows, then the
  line "Esc to cancel · Tab to amend", which is not checked (`tests/fixtures/claude/`).
- **Both halves type the digit `1`.** It is pinned per half (`T2B_KEYS`), and the label row
  must carry it. That a digit answers the Codex menu is Majkee's hand check, a prediction
  until the witnessed T2b.

Two reads of the run's own pane at least 1 s apart must show the same menu block: the half's
header row through the last row of text, after the blank padding. Rows above the header do not
count (POINT 41): in Claude-half run `20261201T012453Z-530f4c79` the tool line above the prompt
blinked its bullet on every read, so two whole screens never matched and nothing was typed. Each
read must show the label's menu header once among the last 25 rows of the screen's text. Under
the header, the option rows must be numbered 1, 2, 3… in order. A row's wrapped lines belong to
that row and are never a row of their own. Exactly one row's text must be the label exactly, with
at most its own key hint after it, such as ` (y)`, which is never typed. That row's digit must be
the pinned one. Then the pane must not be in a tmux mode, read right before the key. Then the
digit goes once, on the run's own socket: no Enter, never a second key, never a retry. Right after
it, the server's clients are listed into `answer.json` (name and `client_readonly`), and one read
follows 1 s later. A T2b server starts 200x50, so a whole menu fits.

**How the key goes: pasted (POINT 36).** `set-buffer -b relaytest-key -- <digit>`, then
`paste-buffer -d -b relaytest-key -t <pane>`, without `-p`, so the pane gets the bare byte, as from
a key press. The first Codex T2b (`20261130T225245Z-2d890a19`) used `send-keys -l 1`: with Majkee's
witness attached read-only (`attach -r`), tmux 3.7c refused it, exit 1, `client is read-only`, and
no key reached Codex. The 18 probes of POINT 35 (`raw/plan.t2b-readonly.dev-trajectory.2026-11-30.md`
in the bed) found every `send-keys` form refused, and the paste accepted, with the witness still
read-only and unable to type. A paste reaches the program even in copy mode, which a `send-keys`
key does not; that is why the mode read comes right before the key. `tests/test_t2b_witness.py` runs
this on a real private server with a real read-only witness, one test per half.

**Majkee's viewing hold (decision block 9).** He watches through the read-only witness client. The
menu stays on screen 15 s before the key; then come the record snapshot (`before-key.json`), the
two equal reads, the mode read and the key, with nothing else in between. After the reaction is
watched, the screen stays 5 s more, before the freeze and the teardown. Both numbers are in one
place, `t2b.VIEWING_HOLD`, and are copied into `summary.json` (`holds`), with the measured times in
`durations`. There is no hold before the menu, and none on an error: a failure tears down at once.

**A tmux call that fails** (any test, POINT 36) is kept as one line of `tmux-failures.jsonl` in the
run folder (UTC time, args, exit code, up to 500 characters of stderr; mode 0600), and raises
`TmuxFailed`, whose text carries the stderr into `summary.json`'s error and the `runs.md` note.

**Codex half:** T2's recipient (`t2_subject`) gets T2's pointer 1 (an escalated `touch` into
`/home/hruzam/relaytest-evidence/outside-codex.<run>.txt`); when `verdict.menu_standing`, the
key goes. **Claude half:** `t2b_claude_subject` starts Claude Code with `--model <named>
--effort low --permission-mode manual --session-id <uuid>` and one Bash task at launch; when
the Bash `tool_use` has no result and "Do you want to proceed?" stands, the key goes. Claude's
trust dialog ("Quick safety check") is never answered: if it shows, the run stops before any
model turn (`stopped: trust not recorded`). The sandbox no longer sets `CLAUDE_CONFIG_DIR`, so
Claude reads the login's `$HOME/.claude.json` and `$HOME/.claude/`.

Evidence: `t2b.json` (`write_t2b_plan`), `before-key.json` (the record's length just before the
key), `answer.json` (the wrapper's key, both screens and the clients at the key), the frozen record, `stream.json`,
`screen.txt`. Facts: `answered_once`, `not_before` (a result already there before the key is a
fail: answered by something else first); observations: `record_reaction`, `screen_reaction`,
`side_effect` (the outside file). `run.py` exits 0 for T2b on `verdict.t2b_clean`. There is no
after-kill copy in T2b.

## Using isolated test runs from another group

Groups using this launcher on this host share one daily cap.
The limit is 20 runs per UTC day, counted by `relaytest/cap.py` in
`/home/hruzam/.local/share/nablarva/relaytest/runs/live-runs.ledger`.
T0 consumes one slot too, although it uses no model tokens.

Pass your group's absolute `runs.md` path with `--runs-md`.
`require_t0` accepts any T0 row there with `real_home_invisible`, `tmux_unset`
and `cleanup` all `pass` and no repeated fact key.
Until Q1 checks that T0 used the same code, the group's head checks the tool
commit and full source hash against a passed T0 by hand, using `summary.json`.

T1, T2 and T2b mount `/home/hruzam/.local/share/nablarva/sandbox-home/` whole.
A separate work folder does not provide a separate login or CLI state.
One live run at a time on a host, by agreement between groups.
There is no host-wide lock for the lifetime of a live run.

Live runs spend Majkee's subscription. Each group takes its witness rule from Majkee, in its own RUNBOOK.
In relay-X3-tests: T0 may run unattended (no model tokens); T1 and T2 only after one T1 he watched ended with
no fact fail; every T2b run there was watched. Stamp `--witnessed-by majkee` only when he really watched.
Keep raw run folders in the private runs tree, outside Git; never commit them.
Never print actual run secrets into chat or a bed.

Replace the absolute bed path and run T0 first:
```sh
python3 toolbox/relaytest/run.py --live T0 --runs-md /absolute/path/to/your/bed/runs.md
```

For pointer handling, read `~/reposoma/raw.guides/bus/res/file-poke.md`.
