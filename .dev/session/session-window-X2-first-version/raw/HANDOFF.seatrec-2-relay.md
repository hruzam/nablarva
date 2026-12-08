---
kind: HANDOFF — seatrec piece 2 (the relay pane under Claude, and the test-server kit)
by: trajectory (child of lead.seswin) · 2026-12-08
task: raw/TASK.seatrec-2-relay.2026-12-08.md
worktree: /home/hruzam/unikuklatrix/nablarva.wt/seatrec (branch seatrec, on deff84d; uncommitted, no git writes)
status: built, all tests pass; ready for an assay that did not write it
---

# Files built (all new, apart from the README's appended sections)

| file | what |
|---|---|
| `toolbox/seatrec/relay.py` | The relay pane: `relay.py <seat> --expect-gen N [--interval 2]` |
| `toolbox/seatrec/kit/kitlib.sh` | Shared checks (server, session, window by id, pane, run folder, record), sourced |
| `toolbox/seatrec/kit/start-claude.sh` | `start-claude.sh <seat> <pane>`: stty sane, checks, render settings, bind, exec claude |
| `toolbox/seatrec/kit/claude.settings.template.json` | The sample settings with placeholders only |
| `toolbox/seatrec/kit/statusline.sh` | The status-line wrapper: glue in the foreground, then one display line |
| `toolbox/seatrec/kit/layout.sh` | `layout.sh <seat> <claude-pane>`: 3-row relay pane under the Claude pane |
| `toolbox/seatrec/kit/teardown.sh` | Undoes `kit.made`, last line first |
| `toolbox/seatrec/tests/test_relay.py` | Rendering from fixture records (7) and the relay process on a private server (4) |
| `toolbox/seatrec/tests/test_kit.py` | The kit on a private server (7) |
| `toolbox/seatrec/tests/privtmux.py` | Test helpers: private server, waits, in-CLI runner. Not a test module |
| `toolbox/seatrec/README.md` | Two new sections at the end: "Relay pane (piece 2)" and "Test-server kit (piece 2)" |

Piece 1's `seatrec.py`, `seatrec_write.py`, `tests/test_seatrec.py` and `tests/race_child.py` are unchanged. The new
code imports them; none of them needed a change.

# Commands as built

```sh
toolbox/seatrec/relay.py <seat> --expect-gen N [--interval 2]      # exit 0 pane absent · 3 rebound · 2 usage
bash toolbox/seatrec/kit/start-claude.sh <seat> <pane>             # typed as: exec bash …/start-claude.sh <seat> <pane>
bash toolbox/seatrec/kit/layout.sh <seat> <claude-pane>
bash toolbox/seatrec/kit/teardown.sh
```
Environment: `SEATREC_TMUX_SOCKET=<abs path>` replaces `-L sandbox-server` with `-S`; a socket named `default` is
refused. `SEATREC_KIT_RUN` sets the run folder (default `~/.cache/nablarva/seatrec-kit`; refused inside a Git work
tree). `SEATREC_KIT_REFRESH` sets R (default 5). `SEATREC_STATE_DIR` is passed through to the relay pane.

Relay rows, at 80 columns:
```
task X2-relay witnessed run 2m · msg accepted 2m · job sample 2m
glue silent · claude-sample gen 1 10m · idle 20s · id 0f0f0f0f 20s · wake react…
timer budget until 13:27 · 24:59 left · set 2m
```

# Tests

`python3 -m unittest discover toolbox/seatrec/tests` from the worktree root. Last lines, run three times in a row,
the same each time:
```
Ran 62 tests in 21.404s

OK
```
44 tests are piece 1's, unchanged, and 18 are new. Every tmux call goes to a private `-S` server in the test's temp dir,
with `TMUX` removed and `TMUX_TMPDIR` in the temp dir. `SEATREC_STATE_DIR` and `SEATREC_KIT_RUN` are always in the temp
dir. The CLI is a stand-in named `claude`. What each required test proves:
- **Rendering**, at 50 and 120 columns: never more than three rows, no row wider than the width, and all rows
  printable. The unknown words are exact and come first (`glue silent · identity unconfirmed · alpha gen 1…` at both
  widths, and `tmux call failed`). OSC, CSI, DCS, C1 CSI, BEL and a bidi override are stripped from record values.
  Ages show, the job word appears only where it fits whole, and the timer reads `left` or `over by`. A missing record
  reads `unnamed`. Wide characters and pane heights 1 and 2 are covered.
- **Relay on a private server:**
  - It exits 0 when the CLI pane is killed, and 3 on `rebound` (a bind elsewhere).
  - It survives `tmux call failed`: a wrapper tmux fails on a flag file, the relay stays alive and recovers.
  - The same logging wrapper shows that every call it made was `-S <socket> list-panes` and none was `send-keys`. The
    state dir is byte-identical before and after.
  - With `--interval 60`, `resize-window` 100→60→100 re-renders row 1: whole, then cut with `…` at exactly 60, then
    whole again.
- **Kit on a private server**, with a session named `sandbox` and windows `claude-sample` and `other`:
  - `start-claude.sh` refuses a wrong pane, a wrong window, and a run as a child rather than the pane's own process. It
    writes nothing, sets no pane option and keeps the pane.
  - The stand-in finds `@seat_name alpha 1` already set when it starts, so the bind came before the CLI.
  - The CLI's pid is the pane's `pane_pid`. `stty` shows `opost isig` after the launcher had broken them.
  - The args are exactly `--settings <run>/alpha.settings.json --model sonnet --effort low`. The settings are 0600 in
    a 0700 folder, with absolute paths and `refreshInterval` equal to the `--refresh` argument. The template carries
    no home path.
  - The rendered statusLine command, run from inside the stand-in, is **accepted**: model, native id and pane are in
    the runtime part, the producer's refresh equals R, and the display line prints. A rendered hook command is
    accepted too.
  - `read --expect-gen 1` is rc 0 and live.
  - `layout.sh` makes one 3-row pane under the CLI, and the CLI keeps focus. A second layout is refused. An operator
    `resize-window` sets `window-size manual`.
  - After `teardown.sh`: the window's panes and sizes, the pane options (`@seat_*` included), the window options, the
    windows and the sessions all equal the snapshot taken **before start-claude.sh**.
  - `layout.sh` refuses a pane without the CLI, the wrong seat, and the wrong window. Neither script acts without its
    session.

# Departures from "Fixed by the head", and why

1. **start-claude.sh refuses unless it is the pane's own process.** This was not in the refusal list. Without it,
   `exec claude` makes the CLI a child of the shell, not the `pane_pid`. The ancestry check would then accept any
   process started from that shell. Because the script is run with `exec`, a refusal would close the pane, so when
   the script is the pane's process (its parent is the tmux server) a refusal ends in `exec $SHELL`.
2. **The window-size fix sits in teardown.** layout.sh resizes no window and never touches `window-size`. Before its
   split it records a `winsize` restore point (size and own `window-size`). teardown.sh resizes back first and only
   then puts back or unsets `window-size`. Resizes that happen during the run (viewers, the operator) are where X1
   was hurt, and that is the only place the order matters.
3. **Teardown restores `@seat_*` to their earlier values instead of only clearing them.** start-claude.sh records the
   pane's `@seat_name` and `@seat_generation` before the bind (`seatopt` lines). Teardown sets them back, or unsets
   them when they were absent, so the pane really is "as it was before".
4. **Unknown words go first on row 2, before the seat name.** They describe the seat's identity and runtime, so they
   come before all of row 2's values, and a cut at 50 columns does not hide them. Rows 1 and 3 are the owned part,
   which no reader word ages. A missing owned part shows as `no task · msg -`.
5. **Knobs added:** `SEATREC_KIT_RUN`, `SEATREC_KIT_REFRESH`, a `// template` comment key dropped at render, and
   `statusline.sh`'s second argument (the absolute python). The session and window are fixed to `sandbox` and
   `claude-sample` (test-places), with no override.
6. On exit the relay draws `relay stopped: <word>`. You only see it with `remain-on-exit`, as the tests use. Otherwise
   the pane closes.

# What I think the head got wrong (built as told; your call)

1. **`refreshInterval` equal to `--refresh` will flicker `glue silent`.** Piece 1's reader has no grace: a field is
   silent once its age is strictly past the declared refresh. The real gap between publications is R, plus the
   wrapper's run time (about 80 ms: bash and two python starts), plus Claude's 300 ms debounce and timer jitter. Just
   before each refresh, the status-line fields will read `glue silent` for a moment, and a relay rendering every 2 s
   will sometimes show it. **Proposal:** declare `--refresh` as about 2×R (for example refreshInterval 5,
   `--refresh 10`), or give the reader a stated grace. The required test pins equality, so I did not change it.
2. **`exec` costs the window at the end.** The CLI is the pane's process. When Claude exits, its pane closes. The relay
   then reads `pane absent` and exits, its pane closes, and window `claude-sample` closes with them if those were its
   only panes. Majkee must recreate the window for the next run. The alternative, running claude as a child of the
   shell, keeps the window but weakens ancestry (see departure 1). I kept `exec`.
3. **Exit on any `pane absent` is broad.** The reader also says `pane absent` when the pane's foreground command is not
   `claude`. Children Claude starts in its own process group keep reading `claude`, so I expect no false exit. If one
   appears in the run (an editor given its own process group, for example), the relay pane is gone for good and
   layout.sh must be run again.

# Steps for the witnessed run (from a run worktree `<RW>`, after Majkee's release is in the bed)

Assumed: server `sandbox-server`, session `sandbox`, window `claude-sample` with the sample pane `%1`. Confirm all
three with a look, never assume them.
```sh
tmux -L sandbox-server list-panes -a -F '#{session_name} #{window_name} #{pane_id} #{pane_current_command}'
```
1. **Start.** Majkee types this in `%1`'s shell. It must start with `exec`.
   `exec bash <RW>/toolbox/seatrec/kit/start-claude.sh claude-sample %1`
   Note N from its line `bound claude-sample generation N`. Majkee answers the folder-trust dialog; Claude holds the
   hooks back until he does.
2. **Check.** From any other terminal, not `%1`:
   `python3 <RW>/toolbox/seatrec/seatrec.py read claude-sample --expect-gen N`
   Expect `unknown glue silent: no publication` until the first status-line render, then live.
3. **Layout.** From a terminal outside `%1`:
   `bash <RW>/toolbox/seatrec/kit/layout.sh claude-sample %1`
4. **The owned part.** The head, as roster maintainer, runs these from a pane that is not the seat's (the kit never
   writes the owned part):
   ```sh
   S=<RW>/toolbox/seatrec/seatrec.py
   python3 $S state-set claude-sample task=X2-witnessed-run caption.job=sample msg_state=queued wake_mode=manual \
     timer_kind=budget timer_until=+30m
   python3 $S state-set claude-sample --expect-gen N carrier.kind=pane-look carrier.target=%1 \
     carrier.scope=sandbox-server carrier.provenance=declared carrier.evidence=<bed path> carrier.checked_at=now
   # after pane-look shows the footer's session prefix matching `read`'s native_id:
   python3 $S state-set claude-sample --expect-gen N binding.native_id=<native_id from read> binding.checked_at=now
   # transitions, one line each, as they happen:
   python3 $S state-set claude-sample msg_state=accepted
   python3 $S state-set claude-sample msg_state=completed timer_kind=none
   ```
   Exit 3 on `--expect-gen` means `rebound`. Read again, and do not write on the old assumption.
5. **Teardown.** Majkee ends Claude with `/exit`. The relay then exits by itself. After that:
   `bash <RW>/toolbox/seatrec/kit/teardown.sh`
   It prints one line per record line and renames `kit.made` to `kit.made.undone.<epoch>`. If Claude still runs,
   teardown closes the relay pane and clears `@seat_*`, and the glue goes silent.

Where the record goes: without `SEATREC_STATE_DIR` the run writes the real `~/.local/state/nablarva/seats/`. To keep
the run's record apart, set `SEATREC_STATE_DIR=<dir>` in step 1 (claude and its glue inherit it), and again for steps
2–5. layout.sh passes it into the relay pane. The run folder is `~/.cache/nablarva/seatrec-kit/`, holding the rendered
settings and `kit.made`. It is private and outside Git.

# Notes

- `~/.local/state/nablarva/seats/` already exists and is empty. It was created at 12:43 today, before this task
  began, so not by me. None of my tests or probes write there.
- I removed the `__pycache__` folders the test runs leave in `toolbox/seatrec/` and `tests/`. `.gitignore` does not
  cover them, so they will come back after every run. Whoever commits should watch for them.
- No child agent was spawned. No refused or blocked action.

---

# Revision 1 (2026-12-08, on lead.seswin's message: points a–d and the full run sequence)

Same worktree, same `owns:` list. Piece 1's files are still unchanged. Nothing is committed.

## What changed

- **(a) Declared refresh 2R.** The template keeps `refreshInterval` = R. The status-line command now declares
  `--refresh` 2R (placeholder `@DECLARED@`). The README's kit section, under "Why 2R", says why: the producer
  declares its own jitter (wrapper run time, debounce) and the reader keeps no grace. Test: with R = 30, the
  rendered settings carry `refreshInterval` 30 and `--refresh 60`, and the accepted publication's producer
  refresh is 60.
- **(b) Three reads for `pane absent`.** relay.py exits 0 only after `pane absent` holds for 3 consecutive reads.
  Meanwhile the word is shown first on row 2. `rebound` still exits 3 on the first read.
  - New: a read-only `display-message #{pane_dead}` look while the reader calls the pane live (see "Found" below).
  - Tests: a wrapper tmux serves two no-pane reads; the relay shows `pane absent · …`, stays alive and recovers.
    Then three in a row: it exits 0. After a bind elsewhere, exactly one `list-panes` follows before the exit-3
    (wrapper log). A dead pane kept by remain-on-exit ends the relay. A rendering test covers the `pane_dead` look.
- **(c) Restart in the same pane.**
  - layout.sh records the Claude pane's own `remain-on-exit` (`paneopt` line), then sets it on. teardown.sh puts it
    back.
  - start-claude.sh records `bound <seat> <pane>`.
  - New `kit/respawn.sh <seat> <pane>` refuses unless the pane is on the named server in window `claude-sample` of
    session `sandbox`, `kit.made` holds `bound <seat> <pane>`, and `pane_dead` = 1. Then it runs `respawn-pane -t
    <pane>` with the shell and nothing else. The shell is the pane's own when it was made with no command (the real
    %1), else the server's `default-shell`, named explicitly. The start is typed again after it.
  - Test on a private server:
    1. start, then layout.
    2. respawn refuses a live pane, an unrecorded seat for the pane, and a pane in another window.
    3. The CLI exits; the pane is dead and kept; the relay exits by itself.
    4. respawn: a shell, a new `pane_pid`, no bind.
    5. The start is typed with `send-keys` (test pane only) and gives generation 2: `read --expect-gen 1` is rc 3
       `rebound`, and `--expect-gen 2` has no `rebound`.
    6. layout again gives `--expect-gen 2`.
    7. teardown: the panes, the pane options (`@seat_*` and `remain-on-exit`), the window options and size, the
       windows and the sessions all equal the snapshot taken before the first start.
- **(d) `SEATREC_STATE_DIR`.**
  - start-claude.sh requires the variable to be absolute and exports it to the CLI.
  - It also writes `env SEATREC_STATE_DIR=<dir>` into every rendered glue command (placeholder `@ENV@`), so the
    record does not depend on what environment Claude hands its commands.
  - layout.sh passes it to the relay (`split-window -e`, as before).
  - Test: the pane is started with a run dir and its own `HOME`. The CLI's environment carries the dir. With the
    variable unset inside the CLI, a publication through the rendered wrapper still lands in the run dir. The test's
    and server's own state dir is never created, and nothing appears under that `HOME`. The relay laid out with the
    run dir reads the record there, while the server's environment names an empty dir.

## Found while building (c): piece 1's reader can call a dead pane live (a piece-1 change, not made)

- A pane kept by `remain-on-exit` after its process ended keeps its `pane_pid`. Its `pane_current_command` falls back
  to the pane's start command, and to the shell when there was none.
- Probed on tmux 3.7c: a pane started directly with a binary named `claude` read `%1|<same pid>|claude|pane_dead=1`.
- `seatrec.py`'s `check_process` reads pid and command but not `#{pane_dead}`, so such a pane reads **live**.
- For the real %1 (made with a shell, then `exec`), the fallback is the shell's name, so the reader says `pane absent`
  and the run is not affected.
- The relay guards it either way. **Proposed piece-1 fix:** add `#{pane_dead}` to the `list-panes` format and call a
  dead pane `pane absent`. I left `seatrec.py` untouched as the rails require.

## Tests

`python3 -m unittest discover toolbox/seatrec/tests` from the worktree root, three runs in a row, all:
```
Ran 68 tests in 41.293s

OK
```
44 are piece 1's, unchanged, and 24 are piece 2's.

## The witnessed run, full sequence (replaces "Steps for the witnessed run" above)

Rails: Majkee's release (`raw/decision.majkee.run-release.2026-12-08.md`); pane %1 of session `sandbox` on
`tmux -L sandbox-server` only; pane-look's full check before every send; nothing typed into the Codex sample.
`<RW>` is the run worktree. `<D>` is the private run state dir (absolute, outside Git). N starts at 1.

0. **Look and set up the head's shell.**
   ```sh
   tmux -L sandbox-server list-panes -a -F '#{session_name} #{window_name} #{pane_id} #{pane_current_command}'
   export SEATREC_STATE_DIR=<D>
   S=<RW>/toolbox/seatrec/seatrec.py
   K=<RW>/toolbox/seatrec/kit
   ```
   The look should show %1 in `claude-sample` running a shell.
1. **Start.** Majkee types this in %1. It must start with `exec`.
   ```sh
   exec env SEATREC_STATE_DIR=<D> bash <RW>/toolbox/seatrec/kit/start-claude.sh claude-sample %1
   ```
   It prints `bound claude-sample generation N`. Majkee answers the folder-trust dialog; the hooks are held back
   until he does. Check from the head's shell: `python3 $S read claude-sample --expect-gen N`. Expect `glue silent:
   no publication` until the first render, then live.
2. **Layout:** `bash $K/layout.sh claude-sample %1`. This also sets %1's `remain-on-exit on`.
3. **The owned part** (the head, as roster maintainer, from its own pane):
   ```sh
   python3 $S state-set claude-sample task=X2-witnessed-run caption.job=sample msg_state=queued wake_mode=manual \
     timer_kind=budget timer_until=+30m
   python3 $S state-set claude-sample --expect-gen N carrier.kind=pane-look carrier.target=%1 \
     carrier.scope=sandbox-server carrier.provenance=declared carrier.evidence=<bed path> carrier.checked_at=now
   # after pane-look shows the footer's session prefix matching read's native_id:
   python3 $S state-set claude-sample --expect-gen N binding.native_id=<native_id> binding.checked_at=now
   python3 $S state-set claude-sample msg_state=accepted
   ```
4. **A prompt with a tool call, and its permission answer** (pane-look first, never a bare Enter):
   - The relay should show `working` when the prompt is in (`UserPromptSubmit`), `waiting` while the dialog is up
     (`PermissionRequest`), `working` after the answer (`PostToolUse`), and `idle` at the end (`Stop`).
   - X1 never saw `waiting` under auto mode, so the run needs a tool call the sample's permission mode actually asks
     about.
   - Afterwards: `python3 $S state-set claude-sample msg_state=completed`.
5. **`/clear` in place.** Claude makes a new session id. The next status-line publication is rejected and latches
   `identity_conflict`, and `read` and the relay show `identity unconfirmed` until the next bind. That is the
   expected result, not a fault.
6. **`/exit`.** %1 is dead and kept (`remain-on-exit`). Within about 4–6 s (3 reads at 2 s) the relay shows `pane
   absent` and exits, and its pane closes. Check: `tmux -L sandbox-server display-message -p -t %1
   '#{pane_dead}'` → `1`.
7. **Respawn:** `bash $K/respawn.sh claude-sample %1`. %1 runs its shell again, with a new pid.
8. **Start again:** Majkee types the step-1 line again in %1. It prints `generation N+1`. Check: `read claude-sample
   --expect-gen N` exits 3 (`rebound`), and `--expect-gen N+1` reads live after the first render. The owned
   assignment fields survive the bind. Bind cleared the carrier and the checked id, so repeat step 3's two
   `--expect-gen N+1` lines.
9. **Layout again:** `bash $K/layout.sh claude-sample %1`. The relay expects N+1.
10. **Teardown:** `bash $K/teardown.sh`. It closes the relay pane, restores %1's `remain-on-exit` and `@seat_*`, and
    renames `kit.made`. If Claude still runs, it keeps running and its glue goes silent (no `@seat_name`). When
    Majkee later ends it, %1 closes, and window `claude-sample` closes with it if %1 is its only pane.
    **To keep the window,** close this way instead:
    1. `/exit`.
    2. Wait for the relay to exit.
    3. `bash $K/respawn.sh claude-sample %1`.
    4. `bash $K/teardown.sh`.

    %1 then ends as a shell, with every option as before the run. Running teardown while %1 is dead would leave a
    dead pane: teardown never respawns or kills it.

`<D>` keeps the record; `~/.cache/nablarva/seatrec-kit/` keeps the rendered settings and `kit.made.undone.*`.

---

# Revision 2 (2026-12-08, on lead.seswin's message: points a–d, for raw/CHECKS.run-1.2026-12-08.md C1, C2, C5)

Same worktree, same rails. Nothing is committed. The suite is now 71 tests: 46 piece 1's (Revision 3), 14 relay and
11 kit.

## What changed

- **(a) Tee.**
  - New `kit/tee.py <producer> [--display] <glue args…>` reads the producer's stdin whole. When `$SEATREC_TEE_DIR` is
    set, it appends `{"at": "<UTC ms>Z", "producer", "args", "raw"}` as one JSON line to
    `$SEATREC_TEE_DIR/inputs.jsonl` (dir 0700, file 0600, `flock`). It then runs the glue as a foreground child with
    the same bytes.
  - `statusline.sh` now goes through `tee.py`. That is still two python starts per render, as before: tee/display
    and the glue.
  - The hooks go through `tee.py` only when the start had a tee dir. Otherwise they call the glue directly, as in
    Revision 1. `SEATREC_TEE_DIR` is written into the rendered commands only when the start was given it.
  - Tests: three inputs (status line, a multi-line hook input with a final newline, a status line ending `\n\n`)
    land byte for byte, in order, with ms UTC times, from commands run inside the stand-in CLI with the variable
    unset there. The same bytes reach the glue and are accepted. Without a tee dir, the settings name none and no
    `inputs.jsonl` exists anywhere in the test's temp dir.
- **(b) Start receipt.**
  - `start-claude.sh` makes the run folder first. It then appends to `<run>/start-receipt.log` (0600) lines of the
    form `<UTC ms> <seat> <pane> pid=<pid> <event>: <detail>`.
  - The events come in order: `begin`, `checks passed` (server, pane, pid, window, R, declared refresh, state and tee
    dirs), `bind` (rc, generation, bind's own output), `exec` (the exact line). A refusal is the block's last line,
    `REFUSED: <reason>`.
  - Tests: begin → checks passed → bind (generation 1) → exec, times ordered; a refusal ends its block; a restart
    appends a second block with generation 2.
- **(c) Six columns.**
  - The mocked `list-panes` row now carries `\t0`.
  - In piece 1's `seatrec.py` I changed exactly one line, as the named exception allows: `if len(cols) in (5, 6) and
    cols[0] == pane:` → `if len(cols) == 6 and cols[0] == pane:`. Nothing else in piece 1's files was touched.
  - **Flag for piece 1's owner:** the two comment lines just above it ("A 5-column row … is accepted only for piece
    2's synthetic rows") are now false. The `len(row) == 6` guard below it is now always true. Both are left to the
    owner because the exception allowed one line only.
  - **`relay.dead_check` is removed.** The reader now reports a dead pane itself (`#{pane_dead}`, `pane absent`), so
    the relay's own `display-message` look was redundant. The relay's only tmux call is again the reader's
    `list-panes`, and the wrapper test asserts exactly that. The process test "a dead pane kept by remain-on-exit ends
    the relay" stays and passes through the reader.
- **(d)** The run steps below use R = 5 s (declared 10 s) and the run folder `~/.cache/nablarva/seswin/run-1`, with
  `state/` and `tee/` under it.

## Tests

`python3 -m unittest discover toolbox/seatrec/tests` from the worktree root, three runs in a row, all:
```
Ran 71 tests in 43.830s

OK
```

## The witnessed run, full sequence (replaces Revision 1's)

Rails as in Revision 1: Majkee's release; %1 of `sandbox` on `-L sandbox-server` only; pane-look's full check
before every send; nothing typed into the Codex sample. `<RW>` is the run worktree.

Run-folder paths:

| what | where |
|---|---|
| run folder | `~/.cache/nablarva/seswin/run-1` (`SEATREC_KIT_RUN`) |
| record | `…/run-1/state/` (`SEATREC_STATE_DIR`) |
| producers' raw inputs | `…/run-1/tee/inputs.jsonl` (`SEATREC_TEE_DIR`) |
| start receipt | `…/run-1/start-receipt.log` |
| rendered settings | `…/run-1/claude-sample.settings.json` (`refreshInterval` 5, `--refresh 10`) |
| kit record | `…/run-1/kit.made`, after teardown `kit.made.undone.<epoch>` |

0. **The head's shell, and the look:**
   ```sh
   RUN=$HOME/.cache/nablarva/seswin/run-1
   export SEATREC_KIT_RUN=$RUN SEATREC_STATE_DIR=$RUN/state
   S=<RW>/toolbox/seatrec/seatrec.py
   K=<RW>/toolbox/seatrec/kit
   tmux -L sandbox-server list-panes -a -F '#{session_name} #{window_name} #{pane_id} #{pane_current_command}'
   ```
1. **Start.** Majkee types this in %1, one line, starting with `exec`:
   ```sh
   exec env SEATREC_KIT_RUN=$HOME/.cache/nablarva/seswin/run-1 SEATREC_STATE_DIR=$HOME/.cache/nablarva/seswin/run-1/state SEATREC_TEE_DIR=$HOME/.cache/nablarva/seswin/run-1/tee SEATREC_KIT_REFRESH=5 bash <RW>/toolbox/seatrec/kit/start-claude.sh claude-sample %1
   ```
   - It prints `bound claude-sample generation N`.
   - C1's receipt is `$RUN/start-receipt.log`: begin → checks passed → bind with generation N → exec.
   - Majkee answers the folder-trust dialog; the hooks are held back until he does.
   - Check: `python3 $S read claude-sample --expect-gen N`.
   - C2's raw inputs are in `$RUN/tee/inputs.jsonl`.
2. **Layout:** `bash $K/layout.sh claude-sample %1`. It also sets %1's `remain-on-exit on`. The relay interval is
   2 s.
3. **The owned part** (the head, from its own pane):
   ```sh
   python3 $S state-set claude-sample task=X2-witnessed-run caption.job=sample msg_state=queued wake_mode=manual \
     timer_kind=budget timer_until=+30m
   python3 $S state-set claude-sample --expect-gen N carrier.kind=pane-look carrier.target=%1 \
     carrier.scope=sandbox-server carrier.provenance=declared carrier.evidence=<bed path> carrier.checked_at=now
   python3 $S state-set claude-sample --expect-gen N binding.native_id=<native_id> binding.checked_at=now
   python3 $S state-set claude-sample msg_state=accepted
   ```
   Run the `binding.native_id` line after pane-look shows the footer's session prefix matching `read`.
4. **A prompt with a tool call, and its permission answer.** The record should go working → waiting (dialog) →
   working (`PostToolUse`) → idle (`Stop`). The hooks' raw inputs land in the tee file beside the status line's, for
   C5. Afterwards: `python3 $S state-set claude-sample msg_state=completed`.
5. **`/clear`.** Expect a new session id, a rejected publication, `identity_conflict` latched, and `identity
   unconfirmed` until the next bind. The tee keeps the new id's raw input as evidence.
6. **`/exit`.** %1 is dead and kept. The relay shows `pane absent` and exits after 3 reads (about 4–6 s). The reader
   alone now also says `pane absent` (piece 1 Revision 3).
7. **Respawn:** `bash $K/respawn.sh claude-sample %1`. %1 runs its shell, with a new pid.
8. **Start again:** Majkee types the step-1 line again. The receipt gets a second block with generation N+1, and the
   tee file keeps appending. Check: `read --expect-gen N` exits 3 (`rebound`); `--expect-gen N+1` reads live. Repeat
   step 3's two `--expect-gen N+1` lines; bind cleared the carrier and the checked id.
9. **Layout again:** `bash $K/layout.sh claude-sample %1`.
10. **Teardown:** `bash $K/teardown.sh`. To keep window `claude-sample`, close in this order:
    1. `/exit`.
    2. Wait for the relay to exit.
    3. `bash $K/respawn.sh claude-sample %1`.
    4. `bash $K/teardown.sh`.

    Teardown while Claude still runs leaves its later `/exit` to close %1 and possibly the window.

None of this writes the real `~/.local/state/nablarva/seats/`. Every command that reads or writes the record carries
`SEATREC_STATE_DIR=$RUN/state`. The start line passes it to the CLI and writes it into every glue command.

---

# Revision 3 (2026-12-08, after the assay's PASS: the resolved CLI in the receipt)

- **Receipt.** `start-claude.sh` now writes two more lines just before `exec`:
  - `cli: <the absolute path command -v claude resolves>`
  - `version: <that path's --version output>`, run as `timeout 5 <path> --version </dev/null`. A failure or a timeout
    is written as `failed (rc N[, no answer within 5 s]): <output>` and the start goes on.

  A block now reads begin → checks passed → bind → cli → version → exec. The `exec claude …` line itself is unchanged.
  The README's receipt bullet says the same.
- **Tests.** The stand-in answers `--version`.
  - The receipt test asserts the order and that `cli` names the stand-in's absolute path (`<tmp>/bin/claude`), with
    version `0.0.0 (stand-in)`.
  - The restart test expects two such blocks.
  - New: a stand-in whose `--version` fails (rc 3) gets `version: failed (rc 3): synthetic version failure`, and the
    start continues to `exec`.
- **Nothing else changed.** The assay's minor notes stay as known limits for the gate: `kit.made` accumulates across a
  restart, and row 2 can cut a second or third unknown word at narrow widths.
- **Suite:** `python3 -m unittest discover toolbox/seatrec/tests`, three runs in a row, all `Ran 72 tests in 43.630s`
  … `OK`. Afterwards every `__pycache__` folder under `toolbox/seatrec/` in the worktree was deleted, and none is
  left.

---

# Revision 4 (2026-12-08, from run 2's witness C14, C15 and run 1's stop)

Worktree at 3aa71f0 plus piece 1's uncommitted Revision 4. I touched only my files: `relay.py` is unchanged, and the
changes are in `kit/`, `tests/test_kit.py`, the README's piece-2 sections and one new file,
`toolbox/seatrec/.gitignore` (`__pycache__/`).

## What changed

- **(a) `kit/bind.sh <seat> <pane> --cli codex|claude`.** It binds a seat the kit does not start itself. It runs from
  the head's or the operator's shell, before that CLI starts.
  - Checks: the named server, and the pane in the CLI's sample window of session `sandbox` (`codex-sample` for
    codex, `claude-sample` for claude), by window id, never `sandbox-terwor`. The CLI must not be running yet. It
    re-checks right before the change.
  - Records: `bound <seat> <pane>` and the pane's earlier `@seat_name` / `@seat_generation` (`seatopt`) in
    `kit.made`. Then `python3 -B seatrec.py bind`.
  - Receipt: one `bind.sh` line (rc, generation, CLI, pane, pid, window, bind's output), or `REFUSED: bind.sh: …`.
  - `teardown.sh` now restores `seatopt` lines in window `codex-sample` too. `kitlib`'s `window_ours` and
    `check_pane` take the window name, defaulting to `claude-sample`; start-claude.sh, layout.sh and respawn.sh
    still require `claude-sample`.
  - Test: wrong window refused, writing nothing. Bind with the CLI not running → owned part only (piece 1 Rev 4),
    receipt line, `kit.made` = bound, seatopt, seatopt → teardown → pane options equal the snapshot. Bind again
    (generation 2) → the codex stand-in starts → a third bind.sh is refused ("already runs codex", receipt
    `REFUSED`) → teardown → options equal the snapshot, with `codex` still running.
- **(b) No bytecode.** `-B` is on every python call the kit makes:
  - start-claude.sh's settings render and its bind; bind.sh's bind;
  - layout.sh's `seatrec.py read`, its JSON parse and the relay pane's command;
  - the rendered hook commands (`python -B seatrec_write.py hook …` or `python -B tee.py …`); `statusline.sh`
    (`python -B tee.py`) and `tee.py`'s glue child (`sys.executable -B`).
  - respawn.sh and teardown.sh run no python.

  Test: the kit runs from a **copy** of the tool with no `__pycache__`. `PYTHONDONTWRITEBYTECODE` is removed from the
  private server's global environment, the panes and the kit's environment, so only the kit's own `-B` can keep
  bytecode away. The sequence is start, a status line and a hook from the rendered settings, layout with the relay
  rendering, bind.sh on a codex pane, and teardown. After it the copy holds no `__pycache__` and no `*.pyc`. I checked
  that the test can fail: with layout's `-B` removed it fails, listing the copy's `__pycache__`.
- **(c) `NO_COLOR`.** start-claude.sh unsets it right before resolving the CLI and exec'ing it. The receipt gets an
  `env` line: `NO_COLOR unset for the CLI (it was set to '<value>')` or `(it was not set)`. A block is now begin →
  checks passed → bind → env → cli → version → exec. Test: the test panes carry `NO_COLOR=1`; the receipt says so,
  and the stand-in CLI finds it unset.
- **(d) Modes.** kitlib runs under `umask 077`, and `record` and the receipt `chmod 600`. Every file the kit writes in
  the run folder is therefore 0600 and every folder 0700. start-claude.sh puts the caller's umask back before `exec
  claude` and before a refusal's shell, so the sample itself is not affected. Test (in the sequence above): every
  file under the run folder is 0600 (settings, receipt, `kit.made.undone.*`, tee input) and every folder 0700.

## Tests

`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests` from the worktree root, three runs in a
row, all:
```
Ran 78 tests in 49.257s

OK
```
Afterwards `find toolbox/seatrec -name __pycache__ -o -name '*.pyc'` finds nothing. 52 tests are piece 1's, 14 relay
and 12 kit.

## C13 for run 3 (exact lines)

The head's shell is set up as in Revision 2's step 0:
```sh
RUN=$HOME/.cache/nablarva/seswin/run-1
export SEATREC_KIT_RUN=$RUN SEATREC_STATE_DIR=$RUN/state
S=<RW>/toolbox/seatrec/seatrec.py
K=<RW>/toolbox/seatrec/kit
```
(For run 3, put run 3's folder in `RUN`, if it is a new one.)

1. **Bind before the Codex start.** From the head's shell, while `%0` still runs its shell:
   ```sh
   bash $K/bind.sh codex-sample %0 --cli codex
   ```
   It prints `bound codex-sample generation 1 …`. The receipt `$RUN/start-receipt.log` gets the `bind.sh` line, and
   `$RUN/kit.made` gets `bound` and the two `seatopt` lines for `%0`.
2. **Pane-look on `%0`, then this one line, read back exact, then one Enter:**
   ```sh
   cd ~/.cache/nablarva/session-window/sample-codex && stty sane && env -u NO_COLOR codex --no-daemon --disable hooks
   ```
   Nothing else goes into `%0` but the trust answer, if a dialog appears.
3. **The owned part** (the head; `<id>` is read from the Codex footer):
   ```sh
   python3 -B $S state-set codex-sample --expect-gen 1 binding.native_id=<id> binding.checked_at=now
   python3 -B $S state-set codex-sample --expect-gen 1 carrier.kind=<kind> carrier.target=<target> \
     carrier.scope=sandbox-server carrier.provenance=declared carrier.evidence=<bed path> carrier.checked_at=now
   python3 -B $S read codex-sample
   ```
   Expect `runtime unavailable`, live from the process (`codex`), no runtime file in `$RUN/state`, and no
   `glue silent`.
   - **For the head, from the witness:** contract §3 names the Codex queue as Codex's carrier
     (`codex queue --thread <native id>`), while run 2 declared `pane-look`. Pick `<kind>`/`<target>` before the run.
   - Run `seatrec.py` with `-B` by hand too. Otherwise the head's own reads can leave a `__pycache__` in the run
     tree, and C15 counts it.
4. **At teardown** (`bash $K/teardown.sh`): `%0`'s `@seat_name` / `@seat_generation` go back to what they were
   before bind.sh, and Codex keeps running. That is C14's options-equal-C0 for `%0`.
