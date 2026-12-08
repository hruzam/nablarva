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

- `<seat>.runtime`: written by the seat's own CLI glue. Only a Claude seat has one. A Codex seat is an owned part
  only (contract §8).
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
  - **Refuses** a dead pane (`#{pane_dead}`, kept by `remain-on-exit`). Respawn it first, then bind.
  - Starts generation previous + 1. It records `bound_at`, plus `prev_generation` and `retired_at` when a previous
    generation exists.
  - Writes the owned part's checked binding `binding.{host,socket,pane,pane_pid,cli}`. It creates the owned part if
    it is absent.
  - `--cli claude`: the runtime part is replaced by a bare header. Nothing of the retired generation survives, the
    latch included.
  - `--cli codex`: no runtime part is written. One left from an earlier generation (for example a seat rebound from
    Claude to Codex) is retired by **removing** it, so nothing of it can look current. Its generation lives on in
    the owned part.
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

  `--expect-gen N` is **required** when any `binding.*` or `carrier.*` key is set: those belong to one incarnation. Any `carrier.*` key also needs `carrier.checked_at` in the same call; otherwise exit 2, nothing written.
  Without it nothing is written (exit 2). It is optional for the assignment keys, which survive a bind on purpose.
  When it is given and N is not the owned part's current generation, nothing is written (exit 3, `rebound` on
  stderr). The check is made under the seat lock, so a bind that slips in between a maintainer's look and its write
  is caught: a native id checked for the old incarnation never lands in the new one.

  Every pair is checked first. One unknown key or bad value writes nothing (exit 2). It refuses when no owned part
  exists (bind first). It also refuses when the caller's own pane carries `@seat_name` equal to the seat: a seat
  never writes its own owned part. If that check cannot be made inside tmux, it refuses too (exit 1).
- **`read`** finds the seat by name only. It reads the runtime part, else the owned part's checked binding. It checks
  liveness from the process: the pane exists on the recorded socket, is not dead, has the bound `pane_pid`, and its
  `pane_current_command` is the recorded CLI. It never judges liveness from the record's age. A dead pane kept by
  `remain-on-exit` still shows its old `pane_pid` and command name, so `#{pane_dead}` is read first.
  - Prints each field with its value, age and source.
  - Prints a `last seen` line per producer, with its age and declared refresh. That line is never a liveness claim.
  - Prints each unknown it met as `unknown   <word>: <detail>`.
  - Prints no readiness word. That stays pane-look's.

### The unknown words (contract §5) and what reaches them

| word | when |
|---|---|
| `pane absent` | The tmux lookup succeeded, but it did not resolve to the seat's pane. Either the pane is gone, or it is dead and kept by `remain-on-exit` (detail `pane dead: …`), or it has another `pane_pid` (respawned), or it runs another command than the CLI, or it carries another seat's name. |
| `tmux call failed` | The tmux call failed. The detail gives the stage (`list-panes`) and tmux's own text, unparsed. |
| `glue silent` | A runtime field is older than its own producer's declared refresh (strictly past it, with no grace). A hook (`refresh: event`) never goes silent by age. A fresh hook never refreshes status-line fields. Also used for a Claude seat with no publication yet in this generation. |
| `runtime unavailable` | No runtime producer exists for the CLI. That means Codex in this version. Such a seat is read from its owned part alone, so any runtime file is ignored, and it never reads `glue silent`. Its liveness still comes from the process. |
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
`tmux -S <first field of $TMUX> display-message -p -t $TMUX_PANE '#{pane_id}\t#{pane_dead}\t#{@seat_name}\t#{@seat_generation}'`.
The returned `pane_id` must equal `$TMUX_PANE`, because tmux answers for another pane when the target is gone. With
no name, a dead pane, or outside tmux, nothing is written.

The writer accepts a publication only when all of these hold:
1. Its generation is the record's current one.
2. The publishing process has the bound `pane_pid` among its ancestors (`/proc/<pid>/stat`, depth 64).
3. The publishing CLI is the pane's own process. Walking up from the publisher, the first ancestor whose argv[0]
   basename (`/proc/<pid>/cmdline`, the name tmux shows as `pane_current_command`) equals the recorded `cli` must be
   the bound `pane_pid`. Any other match is a nested CLI, such as a `claude -p` run from the seat's Bash tool, which
   fires its own user hooks with its own session id. That publication is rejected **quietly**: no change and no
   latch. `--verbose` says `nested CLI <pid>, not the pane's`.
4. It carries a session id.
5. That id equals the generation's pinned id. The first accepted publication pins it.

A different id from the pane's own CLI (a `/clear` or a resume in place: same pid, new session) is rejected whole and
latches `identity_conflict`. Only the next bind clears the latch. Hook
publications carry `state` with source `hook:<hook_event_name>` (the state word when the name is absent) and declare
refresh `event`.

**Subagent events are not the seat's.** A hook input with a non-empty `agent_id` comes from a subagent's tool event:
an in-process Agent-tool subagent, forks included. Such a subagent has no CLI process of its own, so rule 3 cannot
catch it, and the docs do not say which `session_id` it carries. The `hook` entry point writes nothing for it: no
change, no pin, no latch, exit 0. `--verbose` says `subagent event, not the seat's`. The seat's own main-thread hooks
(no `agent_id`, or an empty one) publish as before. The `statusline` entry point is unchanged.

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
  The writer refuses every runtime publication for a seat whose owned part says `binding.cli` = codex. The glue
  never creates a runtime part in any case; only `bind --cli claude` does.
- One host. Cross-host lookup is later.

## Relay pane (piece 2)

`relay.py` is the read-only pane under one Claude seat's pane. The kit's `layout.sh` starts it; it can also run by hand
in any pane.

```sh
relay.py <seat> --expect-gen N [--interval 2]
```

- It finds the seat **by name** through `seatrec.evaluate` (the same reader as `read`), never by a pane id.
- At most three rows, each cut to the pane's width with `…`:

  | row | shows |
  |---|---|
  | 1 | `task <task> <age> · msg <state> <age>`, then `· job <caption.job> <age>` only when it fits whole |
  | 2 | the unknown words the reader met, then `<seat> gen <N> <age of the bind> · <state> <age> · id <first 8> <age> · wake <mode> <age>` |
  | 3 | `timer budget until HH:MM · MM:SS left · set <age>`, `timer wake at HH:MM · …`, `over by MM:SS`, or `no timer` |

  Example, 80 columns:
  ```
  task X2-relay witnessed run 2m · msg accepted 2m · job sample 2m
  glue silent · claude-sample gen 1 10m · idle 20s · id 0f0f0f0f 20s · wake react…
  timer budget until 13:27 · 24:59 left · set 2m
  ```
- The unknown words appear in the contract's words (`tmux call failed`, `glue silent`, `identity unconfirmed`, …), first
  on row 2. They come before the values they affect, so a cut never hides them. A value not set shows `-`.
- Each render reads its own width and height from its terminal. A resize (SIGWINCH) re-renders at once. Each row is
  addressed and cleared in place, with no newline, so the pane never scrolls.
- Every record value loses escape sequences (CSI, OSC, DCS and their C1 forms) and then every non-printable character.
- stdin is `/dev/null`. It never sends keys, wakes nothing and writes no file. Its only tmux call is the reader's
  read-only `list-panes` on the record's own socket. A dead pane kept by `remain-on-exit` reads `pane absent` from the
  reader's `#{pane_dead}` column.

| exit | when |
|---|---|
| 0 | `pane absent` held for **3 consecutive reads**: the seat's CLI is gone. Until then it is shown like any unknown, so a passing foreground change does not end the pane. |
| 3 | The reader said `rebound`, on the first read: the record is no longer at generation N. |
| 2 | Usage error. |

`tmux call failed` is shown and the relay keeps going. So is a record it cannot read (`cannot read <seat>: …`).

## Test-server kit (piece 2)

`kit/` is for the **tmux test server only**. Every tmux call names its server: `-L sandbox-server`, or
`-S $SEATREC_TMUX_SOCKET` when that is set (the tests' private servers; a socket named `default` is refused). The kit
acts only in window `claude-sample` of session `sandbox`. It checks the window by id, so a grouped session's name never
matters. It never acts in `sandbox-terwor`, never makes or kills a session, never runs `kill-server`, and sets nothing
server-wide.

| file | what it is |
|---|---|
| `kit/start-claude.sh <seat> <pane>` | Run **inside** the pane as the pane's own process: `exec bash <kit>/start-claude.sh <seat> <pane>`. Runs `stty sane` first. Refuses unless `$TMUX_PANE` is `<pane>`, the pane is on the named server in window `claude-sample` of session `sandbox`, and the script is the pane's own process. Renders the settings, records `bound <seat> <pane>` and the pane's earlier `@seat_*`, runs `seatrec.py bind <seat> --socket <server> --pane <pane> --cli claude` (the CLI not yet running), then `exec claude --settings <rendered> --model sonnet --effort low --permission-mode <mode>` (mode: `$SEATREC_KIT_PERMISSION_MODE`, default `manual`, which asks; written as a `permission` receipt line first). A refusal changes nothing; as the pane's own process it ends in `$SHELL`, so the pane stays. |
| `kit/claude.settings.template.json` | The sample settings in Git, with placeholders only (`@PYTHON@ @WRITER@ @STATUSLINE@ @REFRESH@ @DECLARED@ @ENV@ @HOOK@`). The status line is `statusline.sh 2R` with `refreshInterval` = R. Hooks: `UserPromptSubmit`→`hook working`, `Stop`→`hook idle`, `PermissionRequest`→`hook waiting`, `PostToolUse`→`hook working`, each run in the foreground: the glue directly, or through `tee.py` when the start had a tee dir. |
| `kit/statusline.sh <2R> [python]` | The status-line command. It hands the exact stdin to `tee.py`, which runs `seatrec_write.py statusline --refresh <2R>` in the foreground with the same bytes, then prints one short line, `model · effort · ctx N% · id`. It always exits 0. |
| `kit/tee.py <producer> [--display] <glue args…>` | The producers' wrapper. It reads stdin whole. When `$SEATREC_TEE_DIR` is set, it appends one JSON line `{"at": "<UTC, ms>Z", "producer", "args", "raw"}` to `$SEATREC_TEE_DIR/inputs.jsonl` (directory 0700, file 0600, under `flock`). Then it runs the glue as a foreground child with the same bytes. Unset: no tee, nothing written. Always exits 0. |
| `kit/layout.sh <seat> <claude-pane>` | Splits a 3-row relay pane under the Claude pane (`split-window -v -l 3 -d`, so the CLI keeps focus). The pane runs `relay.py <seat> --expect-gen <current>`. Refuses unless the pane runs `claude`, carries `@seat_name <seat>`, and the reader finds `<seat>` on that pane at the pane's own `@seat_generation`. Sets the Claude pane's own `remain-on-exit on`, so an `/exit` leaves the pane dead and kept for respawn.sh. It resizes no window and does not touch `window-size`. |
| `kit/respawn.sh <seat> <pane>` | For a restart in the same pane. Refuses unless the pane is on the named server in window `claude-sample` of session `sandbox`, `kit.made` holds `bound <seat> <pane>`, and the pane is dead (`pane_dead` = 1). Then `respawn-pane -t <pane>` with the shell and nothing else: no bind and no CLI. The shell is the pane's own when it was made with no command, else the server's `default-shell`. The start is typed again after it. |
| `kit/bind.sh <seat> <pane> --cli codex\|claude` | For a seat the kit does not start itself (the Codex sample), run from the operator's or the head's shell **before** that CLI starts. It makes the same target checks: the named server, the pane in the CLI's sample window of session `sandbox` (`codex-sample` for codex, `claude-sample` for claude) by window id, and the CLI not yet running. It records `bound` and the pane's earlier `@seat_*` in `kit.made`, runs `seatrec.py bind`, and writes one `bind.sh` receipt line (or `REFUSED`). It starts nothing. |
| `kit/teardown.sh` | Undoes exactly what `kit.made` lists, last line first. See below. |
| `kit/kitlib.sh` | Shared checks, sourced by the kit's scripts. |

- **No bytecode:** every python call the kit makes runs with `-B`: the bind, the reader in layout.sh, the relay pane,
  the settings render, the rendered glue commands, and `tee.py`'s glue. `toolbox/seatrec/.gitignore` keeps
  `__pycache__/` out of Git in any case.
- **Modes:** the kit runs under `umask 077`, so every file it writes in the run folder (`kit.made`, the receipt, the
  rendered settings, tee files) is 0600 and every folder 0700. start-claude.sh puts the caller's umask back before
  `exec claude` and before a refusal's shell.
- **Run folder:** private and outside Git: `$SEATREC_KIT_RUN`, else `${XDG_CACHE_HOME:-~/.cache}/nablarva/seatrec-kit`.
  Mode 0700. The kit refuses a run folder inside a Git work tree. It holds `<seat>.settings.json` (0600) and the
  record `kit.made`.
- **R:** `$SEATREC_KIT_REFRESH` seconds, default 5. `refreshInterval` is R. The status line declares `--refresh` 2R.
  **Why 2R:** a producer declares the refresh it can keep, and the reader keeps no grace (contract §5): a field is
  `glue silent` the moment its age is strictly past the declared refresh. The real gap between two status-line
  publications is R plus the wrapper's own run time (bash and two python starts, about 80 ms), Claude's 300 ms debounce
  and timer jitter. Declaring R would read `glue silent` for a moment before every refresh. 2R covers that jitter. A
  status line that misses a whole tick still goes silent.
- **`SEATREC_TEE_DIR`:** when the start has it (an absolute path), start-claude.sh writes it into the rendered
  commands beside `SEATREC_STATE_DIR` and routes the hooks through `tee.py`. Without it the settings name no tee and
  the hooks call the glue directly.
- **Start receipt:** start-claude.sh appends to `start-receipt.log` in the run folder (0600). Each line has the form
  `<UTC, ms> <seat> <pane> pid=<pid> <event>: <detail>`, and the events come in order: `begin`, `checks passed`
  (server, pane, pid, window, R and the declared refresh, the state and tee dirs), `bind` (rc, generation, bind's own
  line), `env` (`NO_COLOR` unset for the CLI, and whether it was set: a server's inherited `NO_COLOR` strips the
  CLI's colours and blinds pane-look), `cli` (the absolute path `command -v claude` resolves), `version` (that path's `--version`, at most 5 s; a
  failure is written as `failed (rc N): …` and the start goes on), `exec` (the exact line). bind.sh writes one `bind.sh` line (rc, generation, CLI, pane, pid, window,
  bind's own line) or `REFUSED: bind.sh: …`. A refusal is a block's last
  line, `REFUSED: <reason>`. A restart appends a new block.
- **`SEATREC_STATE_DIR`:** when the start has it (an absolute path), start-claude.sh exports it to the CLI and also
  writes `env SEATREC_STATE_DIR=<dir>` into every glue command of the rendered settings, so the record lands there
  whatever environment Claude hands its commands. layout.sh passes it into the relay pane (`split-window -e`).
  `seatrec.py read` and `state-set` need it set the same way.
- **The record `kit.made`** has one tab-separated line per item:

  | line | written by | teardown.sh does |
  |---|---|---|
  | `bound <seat> <pane>` | start-claude.sh or bind.sh, before the bind | Nothing; respawn.sh reads it. |
  | `seatopt <pane> <@seat_*> <had> <prev>` | start-claude.sh or bind.sh, before the bind (a bind.sh pane may sit in `codex-sample`) | Puts back the pane option that was there before, or unsets it. No `@seat_*` is left behind. |
  | `paneopt <pane> remain-on-exit <had> <prev>` | layout.sh, before it sets the option | Puts back the Claude pane's own `remain-on-exit`, or unsets it. A pane already dead stays dead: run respawn.sh first if the pane should keep a shell. |
  | `winsize <window> <w> <h> <had> <prev>` | layout.sh, before anything changes | If the window's size changed, **first** `resize-window` back. **Then** it puts back or unsets the window's own `window-size`. Unsetting it alone does not resize a window with no client, and `resize-window` itself sets `manual`. |
  | `pane <relay> <window> <claude-pane> <seat>` | layout.sh, right after the split | Runs `kill-pane`, only while the pane is still in that window, the window is still ours, and its start command is `relay.py <seat>`. |

  Every change is preceded by a fresh look at the server and the target. When every line is undone, the record becomes
  `kit.made.undone.<epoch>`.
- The kit never writes the owned part. The seat's task, message state, wake mode, timer and carrier belong to the
  roster maintainer, through `seatrec.py state-set`.
- **Stated limit:** with `exec`, the CLI is the pane's process. Once layout.sh has set `remain-on-exit`, an exiting
  Claude leaves its pane dead and kept. The relay reads `pane absent` three times and exits, closing its own pane, and
  respawn.sh gives the dead pane its shell back. Before layout.sh, or after teardown.sh has restored the option, an
  exiting Claude closes its pane. If that was the window's only pane, window `claude-sample` closes with it.
