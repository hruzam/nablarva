# doorbell: one session, one configured watch

**Purpose.** Watch selected file metadata and emit one stable-change notice. Configure the invocation, never copy
or edit the script per bed. Bash, GNU find/coreutils, grep, sed and diff are required; pane hand-off also needs Python 3 and tmux.

**Authorization.** Majkee block 79 (2026-12-05) in
`.dev/session/relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md`; scope and per-session adjustments:
`.dev/session/team-X0-kit/_bus/02.head.point.md` and `02.head.addendum2.md`.
Inspection still needs authority for the selected paths. A notice is a hint, not a RETURN or proof of completion.

## Commands

One example line a RUNBOOK's Shared rules can carry (fill its own `BED` and private `NOTICE`):

```sh
bash toolbox/doorbell/doorbell.sh --bed "$BED" --watch _bus --interval 2 --timeout 3600 --action notice --notice "$NOTICE"
```

| Argument | Default / meaning |
|---|---|
| `--bed DIR` | Current directory; resolves once at start |
| `--watch PATH` (repeat) | Replaces the default `_bus raw STATUS.md CACHE.lead.md`; relative paths use the bed |
| `--fork DIR` | Optional extra watch path; no fork required; relative to bed |
| `--exclude GLOB` (repeat) | Replaces defaults `raw/pokes.log.md`, `*/pokes.fork.log.md`, `*.call.out`; `--exclude ''` disables exclusions |
| `--interval SECONDS` | 2; positive fractional values allowed |
| `--stable SECONDS` | 3; nonnegative, zero disables debounce |
| `--timeout SECONDS` | 14400; nonnegative integer seconds from start |
| `--state FILE` | Private `${XDG_STATE_HOME:-$HOME/.local/state}/nablarva/doorbell/<bed-hash>/state` |
| `--action stdout\|notice\|panewake` | `notice`; all modes print one report; notice/panewake also write the notice file |
| `--notice FILE` | `notice.txt` beside state; relative state/notice paths use the invocation directory |
| `fresh` / `--fresh` | Reset baseline after the caller's own writes, then wait |
| `--pane %N`, `--socket PATH`, `--line TEXT` | Panewake target, optional explicit server, line (default: `[doorbell] watched paths changed; check the notice`) |

CLI arguments win over `DOORBELL_BED/FORK/STATE/MAX/INTERVAL/STABLE/ACTION/NOTICE` environment fallbacks.
No baseline yet means take one at startup. One watcher per state file; no lock. A different watch for the same bed
needs its own `--state`. Baseline/notice must be outside Git and outside watched paths. New files/directories use
umask 077; pre-existing permissions are unchanged.

## Actions and limits

`notice` only writes a private notice and stdout. `stdout` writes no notice file.
For `panewake`, name **the caller's own, authorized pane** with `--pane`; use `--socket` for another server.
It writes the notice and baseline first, then arms exactly one existing [panewake](../panewake/README.md) timer for 1 second later.
Panewake owns identity binding, look-first, empty/idle checks, exact read-back and one Enter; doorbell bypasses none.
Arming succeeds before delivery: exit 0 is **not** a delivery receipt. State/logs are beside the baseline in `panewake/`.
A failed/uncertain hand-off returns 2, leaves the baseline advanced, and is never automatically retried.
Existing panewake retry/lifetime rules and authorization limits apply; it is a separate sleeper after doorbell exits.
To list/cancel, set `STATE_FOLDER` to the baseline's directory, then use:

```sh
python3 toolbox/panewake/panewake.py --state-dir "$STATE_FOLDER/panewake" list
python3 toolbox/panewake/panewake.py --state-dir "$STATE_FOLDER/panewake" cancel "$TIMER_ID"
```

`TIMER_ID` comes from the arm receipt or list. A default-directory panewake command will not see these timers.

Exit 0: one stable change processed. Exit 3: timeout with no change. Exit 2: invalid arguments, setup/write or hand-off failure.
Only immediate regular files are watched; missing watch paths are ignored. Size/mtime only, not contents/hashes.
Metadata-preserving edits can be missed; newline or `|` in names is unsupported. The stable wait can pass the nominal timeout.
State, notices and stdout contain names: keep them private; no transcript/capture/evidence belongs in Git.

The old “private” label described the cache/evidence location; its code held no secret. Paths are invocation data for portability.

The original cache script and dated rescue stay unchanged until origin verification, then removal is the head's
or Majkee's decision. Companion `notice.sh` is separate: a tmux status-line flash, never called by doorbell, and is not promoted here.

## Tests

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s toolbox/doorbell/tests -v
```

Filesystem tests use temporary paths only (legacy defaults/exclusions, custom watch/notice/options, invalid arguments).
The hand-off test uses the existing fake prompt on a fresh **private tmux socket**, never the default or a live CLI/pane.
No model or login state is used.
