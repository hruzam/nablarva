# seatrec: the seat record's writer, reader and Claude glue

**Purpose.** This tool keeps one record per seat, found by the seat's name. The record says where the seat runs
(host, tmux server, pane, CLI, session id) and what it is doing. The law is the contract
`.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`. Field names follow
`.dev/session/session-window-X1-surface/raw/fields.2026-12-07.md`. A record is a lookup hint. It is not a route
and not a permission.

Python 3 standard library only, plus the `tmux` binary.

| file | what it is |
|---|---|
| `seatrec_write.py` | The one serialized writer and the Claude glue entry points. Self-contained: copy it alone anywhere. The deployed copy is the only one everyday Claude may call. |
| `seatrec.py` | The toolbox CLI: `bind`, `state-set`, `read`. It imports `seatrec_write` for every write. |
| `tests/` | `python3 -m unittest discover toolbox/seatrec/tests`, run from the repo root. Tests use private tmux servers or a fake tmux only. |

## Storage

The record lives in `~/.local/state/nablarva/seats/`. `SEATREC_STATE_DIR` overrides it, and the tests always set
it. The directory is mode 0700 and every file 0600. None of it is ever in Git.

- `<seat>.runtime`: written by the seat's own CLI glue.
- `<seat>.owned`: written by the roster maintainer through `bind` and `state-set`.
- `<seat>.lock`: the seat's one lock. Only `bind` creates it.

Each part is JSON. The header holds `format`, `part`, `seat`, `generation`, `bound_at`, `prev_generation` and
`retired_at`. The `fields` map holds `{"value": …, "at": <epoch seconds>, "source": "<producer>"}` for each field.
The runtime part also holds `pane_pid`, `cli`, `producers` and `identity_conflict`:
- `producers` maps each producer to `{refresh, at, source}`. `refresh` is a number of seconds or `"event"`.
- `identity_conflict` is null, or the latched `{value, at, source}`.

**Every write is serialized and merged.** The writer takes `flock` on `<seat>.lock` and reads the current part. It
changes only the fields this publication observed. Then it writes a temp file in the same directory, fsyncs it and
calls `os.replace`. A field absent from the input is never written and never re-timed.

## Runtime fields (Claude status line → field)

| field | status-line JSON key |
|---|---|
| `host` | the host's node name (observed by the glue) |
| `socket` | the first comma field of `$TMUX` |
| `pane` | `$TMUX_PANE` |
| `native_id` | `session_id`, whole |
| `cwd` | `workspace.current_dir`, else `cwd` |
| `model` | `model.display_name` |
| `model_id` | `model.id` |
| `effort` | `effort.level`, only when present. There is never a settings fallback. |
| `ctx_used` | `context_window.used_percentage`, relative to the auto-compact window |
| `ctx_full` | `total_input_tokens * 100 / context_window_size`, the full-window figure, rounded to 0.1 |
| `state` | from the hook: `working` / `idle` / `waiting` |

## Commands

```sh
seatrec.py bind <seat> --socket <path> --pane <%id> --cli claude|codex
seatrec.py state-set <seat> [--expect-gen N] key=value ...
seatrec.py read <seat> [--expect-gen N] [--json]
```

- **`bind`** is the roster maintainer's act. In this version the group's launcher does it on the maintainer's behalf.
  - **Refuses** when the pane's current command already is that CLI. Bind first, then `exec` the CLI in that pane,
    so the CLI's pid is the pane's `pane_pid`.
  - Starts generation previous + 1 in both parts. It records `bound_at`, plus `prev_generation` and `retired_at`
    when a previous generation exists.
  - Writes the owned part's checked binding `binding.{host,socket,pane,pane_pid,cli}`. It creates the owned part if
    it is absent.
  - The runtime part is replaced by a bare header. Nothing of the retired generation survives, the latch included.
  - In the owned part, `carrier.*`, `binding.native_id` and `binding.checked_at` are cleared. `caption.*`, `task`,
    `msg_state`, `wake_mode`, `timer_*` and `deferral` stay, with their original times.
  - Sets `@seat_name` and `@seat_generation` on the pane. Everything runs under the seat lock, so a reader never
    sees half a bind.
- **`state-set`** writes the owned part through the same writer, with source `state-set`.
  - `binding.native_id`: 0-9 A-Z a-z `. _ : -`, at most 128 characters.
  - `binding.checked_at`: an epoch, or `now`.
  - `carrier.kind`: a token.
  - `carrier.target`, `carrier.scope`: text.
  - `carrier.provenance`: `declared` or `demonstrated`.
  - `carrier.evidence`: a path.
  - `carrier.checked_at`: an epoch, or `now`.
  - `caption.job`, `caption.ask_me_for`, `caption.assignment`, `task`, `deferral`: text.
  - `msg_state`: `queued`, `accepted`, `awaiting-operator`, `completed` or `unknown`.
  - `wake_mode`: `reactive` or `manual`.
  - `timer_kind`: `budget`, `wake` or `none`.
  - `timer_until`: an epoch, `+30m` or `+90s`.

  `--expect-gen N` is **required** when any `binding.*` or `carrier.*` key is set: those belong to one incarnation.
  Without it nothing is written (exit 2). It is optional for the assignment keys, which survive a bind on purpose.
  When it is given and N is not the owned part's current generation, nothing is written (exit 3, `rebound` on
  stderr). The check is made under the seat lock, so a bind that slips in between a maintainer's look and its write
  is caught: a native id checked for the old incarnation never lands in the new one.

  Every pair is checked first. One unknown key or bad value writes nothing (exit 2). It refuses when no owned part
  exists (bind first). It also refuses when the caller's own pane carries `@seat_name` equal to the seat: a seat
  never writes its own owned part. If that check cannot be made inside tmux, it refuses too (exit 1).
- **`read`** finds the seat by name only. It reads the runtime part, else the owned part's checked binding. It checks
  liveness from the process: the pane exists on the recorded socket, has the bound `pane_pid`, and its
  `pane_current_command` is the recorded CLI. It never judges liveness from the record's age.
  - Prints each field with its value, age and source.
  - Prints a `last seen` line per producer, with its age and declared refresh. That line is never a liveness claim.
  - Prints each unknown it met as `unknown   <word>: <detail>`.
  - Prints no readiness word. That stays pane-look's.

### The unknown words (contract §5) and what reaches them

| word | when |
|---|---|
| `pane absent` | The tmux lookup succeeded, but it did not resolve to the seat's pane. Either the pane is gone, or it has another `pane_pid` (respawned), or it runs another command than the CLI, or it carries another seat's name. |
| `tmux call failed` | The tmux call failed. The detail gives the stage (`list-panes`) and tmux's own text, unparsed. |
| `glue silent` | A runtime field is older than its own producer's declared refresh (strictly past it, with no grace). A hook (`refresh: event`) never goes silent by age. A fresh hook never refreshes status-line fields. Also used for a Claude seat with no publication yet in this generation. |
| `runtime unavailable` | No runtime producer exists for the CLI. That means Codex in this version. |
| `identity unconfirmed` | No record at all, no owned part, no checked binding, a latched `identity_conflict`, neither a pinned nor a checked native id, or the two disagree. |
| `unnamed` | No record has this name, or the recorded pane carries no `@seat_name`. |
| `rebound` | `--expect-gen` differs from the current generation, or the pane carries another `@seat_generation`. |

### Exit codes

| code | command | meaning |
|---|---|---|
| 0 | read | No unknown was met. |
| 0 | bind, state-set | Written. |
| 1 | read | At least one unknown, none of them `rebound`. |
| 1 | bind, state-set | Refused: the pane already runs the CLI, tmux failed, no such pane, lock busy, no owned part, or own seat. |
| 2 | any | Usage error, bad input, or an unreadable part file. Nothing was written. |
| 3 | read | `rebound` was met. Read again; do not deliver on the old assumption. |
| 3 | state-set | `--expect-gen` is not the owned part's current generation. Nothing was written. |

## Claude glue

Both entry points are subcommands of the deployed `seatrec_write.py`. They are silent and always exit 0, so they
never block the CLI:
- The lock wait is at most 0.2 s, each tmux call at most 0.5 s, and the stdin read at most 0.5 s.
- On any failure they write nothing and print nothing. `--verbose` puts the reason on stderr.

```sh
seatrec_write.py statusline --refresh <seconds>   # stdin: the status-line JSON; prints nothing
seatrec_write.py hook <working|idle|waiting>      # stdin: the hook JSON (session_id, hook_event_name)
```

The glue learns the seat from its own pane with one call:
`tmux -S <first field of $TMUX> display-message -p -t $TMUX_PANE '#{pane_id}\t#{@seat_name}\t#{@seat_generation}'`.
The returned `pane_id` must equal `$TMUX_PANE`, because tmux answers for another pane when the target is gone. With
no name, or outside tmux, nothing is written.

The writer accepts a publication only when all of these hold:
1. Its generation is the record's current one.
2. The publishing process has the bound `pane_pid` among its ancestors (`/proc/<pid>/stat`, depth 64).
3. It carries a session id.
4. That id equals the generation's pinned id. The first accepted publication pins it.

A different id is rejected whole and latches `identity_conflict`. Only the next bind clears the latch. Hook
publications carry `state` with source `hook:<hook_event_name>` (the state word when the name is absent) and declare
refresh `event`.

**Wiring (for the candidate, not done here).** Keep the existing status line. Call the glue beside it, in the
foreground, and set a `refreshInterval` equal to the declared refresh. Without one, the status line renders only on
events and its fields go `glue silent` between them.

```sh
# statusline wrapper: input=$(cat)
printf '%s' "$input" | python3 <deployed>/seatrec_write.py statusline --refresh 5
printf '%s' "$input" | bash <existing status-line script>
```

Hooks:
- `UserPromptSubmit` → `hook working`
- `Stop` → `hook idle`
- `PermissionRequest` → `hook waiting`
- `PostToolUse` → `hook working`

**Call the glue in the foreground.** The ancestry check accepts any publisher that still has the bound pane process
among its ancestors. A backgrounded call (`&`, `setsid`) is therefore accepted while its parent chain to the CLI is
alive. It is rejected once it is orphaned, that is, re-parented away from the CLI because its parent exited first. A
foreground call never depends on that timing.

## Recovery from an unreadable part

The writer replaces parts atomically, so it never leaves a torn file. A part can still be damaged by hand or by
another tool. Then `bind`, `state-set` and `read` print one line, `nothing written: unreadable part <file>: <reason>`
(`read` says `cannot read`), and exit 2. The glue stays silent and publishes nothing for that seat. To recover, the
roster maintainer:

1. Moves the named file aside, for example `mv <file> <file>.bad`. Do not edit it in place.
2. Rebinds the seat from its launcher: `seatrec.py bind <seat> --socket … --pane … --cli …`, before the CLI starts.
   - If only `<seat>.runtime` was bad, bind continues from the owned part's generation and keeps the assignment
     fields.
   - If `<seat>.owned` was bad, the assignment fields (`caption.*`, `task`, `msg_state`, `wake_mode`, `timer_*`,
     `deferral`) are lost. Set them again with `state-set`.
   - If both parts are gone, the generation restarts at 1. A reader holding an older generation number may then miss
     a `rebound`. Prefer to keep a readable part whenever one is left.
3. Sets the carrier and the checked native id again with `state-set --expect-gen <new generation> …`. Bind clears
   them anyway.

## Stated limits

- A `/clear` or a resume in place is a new incarnation with a new session id. The seat reads `identity unconfirmed`
  until its launcher restarts and rebinds it.
- `Stop` does not fire on a user interrupt, so `state` can stay `working`. The record says what the hook last saw,
  with its age.
- The own-seat refusal in `state-set` is a guard on `$TMUX`/`$TMUX_PANE`, not a security boundary.
- Codex has no runtime producer in this version: its record is the owned part only, read as `runtime unavailable`.
- One host. Cross-host lookup is later.
