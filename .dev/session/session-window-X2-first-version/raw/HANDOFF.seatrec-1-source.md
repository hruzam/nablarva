---
kind: HANDOFF — seatrec piece 1 (the source), from the implementing child of lead.seswin
task: raw/TASK.seatrec-1-source.2026-12-08.md
worktree: /home/hruzam/unikuklatrix/nablarva.wt/seatrec (branch seatrec, at 72aa950); nothing committed (no git writes)
date: 2026-12-08
---

# seatrec piece 1 — handoff

## Files built (all new, untracked, under toolbox/seatrec/ in the worktree)

- `toolbox/seatrec/seatrec_write.py`: the serialized writer (`SeatLock`, `read_part`, `write_part`, `bind_parts`,
  `owned_set`, `publish`) and the glue entry points. Stdlib plus the `tmux` binary. Its dependencies are stated in the
  docstring. It imports nothing from the toolbox, and a test runs it copied alone with `python3 -I`.
- `toolbox/seatrec/seatrec.py`: the toolbox CLI (`bind`, `state-set`, `read`). Every write goes through `seatrec_write`.
- `toolbox/seatrec/README.md`: storage, field mapping, commands, the seven words and what reaches each, exit codes,
  glue wiring, stated limits.
- `toolbox/seatrec/tests/test_seatrec.py` (39 tests) and `tests/race_child.py`. The child is a real separate
  process for the race tests.

## The CLI as built

```
seatrec.py bind <seat> --socket <path> --pane <%id> --cli claude|codex
seatrec.py state-set <seat> key=value ...
seatrec.py read <seat> [--expect-gen N] [--json]
seatrec_write.py statusline --refresh <seconds> [--verbose]   < status-line JSON   (silent, exit 0)
seatrec_write.py hook <working|idle|waiting> [--verbose]      < hook JSON          (silent, exit 0)
```

Exit codes: 0 means no unknown, or written. 1 means unknown(s) met, or refused. 2 means usage or bad input, nothing
written. 3 means `rebound` was met.

Storage is `~/.local/state/nablarva/seats/<seat>.{runtime,owned,lock}`, or `$SEATREC_STATE_DIR`. The directory is
0700 and the files 0600.

Runtime field names:
- From the status line: `host` `socket` `pane` `native_id` `cwd` `model` `model_id` `effort` `ctx_used` `ctx_full`.
- From the hook: `state`.

## Tests

Command, from the worktree root: `python3 -m unittest discover toolbox/seatrec/tests`. Last lines of the last run:

```
[seatrec] glue statusline, accepted path, n=40: median 49.3 ms, max 68.1 ms
.........................
----------------------------------------------------------------------
Ran 39 tests in 10.659s

OK
```

What the tests cover:
- **Merge race:** 16 processes × 15 publications, two producers. Each publication writes its own unique field, and
  every one survives (no lost update). A concurrent sampler never sees a torn file.
- **Absent fields:** a field missing from the input is not written or re-timed.
- **Bind racing publication:** 25 binds against 4 × 60 publishers. Every sampled runtime field equals the current
  generation, and both parts always share it.
- **Old producer after rebind:** rejected by generation, and separately by ancestry (pane option forged to the new
  generation). In both cases it does not pin.
- **Bind on a private tmux server:** refuses a pane running `claude`, increments, retires, and sets both pane options.
- **Session-id conflict:** rejected whole. The latch holds through a later original-id publication and clears on bind.
- **Bounded glue:** a held lock gives 0 in under 1.0 s. A hung fake tmux gives 0 in under 1.5 s. A hung stdin gives
  0 in under 1.5 s.
- **Names:** no `@seat_name` or no tmux means no file.
- **state-set:** refuses its own seat, a missing owned part, and ten kinds of bad input.
- **Reader:** all seven words are printed exactly. The freshness boundary is tested at 9.999, 10.0 and 10.001 s with
  refresh 10. A fresh hook does not refresh status-line fields. Liveness comes from the process: a pane running
  `bash`, a killed pane, a dead server. `--expect-gen` gives `rebound` and exit 3.
- **Standalone:** the writer copied alone runs both entry points.

Real-CLI stand-in:
- The private-server tests use a launcher that waits for the bind and then runs `exec -a claude bash <stand-in>`.
- The stand-in's argv[0] is `claude` and its pid is the pane's `pane_pid`. It runs the glue as its child, the way
  Claude runs a status-line command.
- I checked on this host that tmux 3.7c reports `pane_current_command` = `claude` for that process.

## Measured glue time

This is the accepted statusline path, measured inside the bound pane with `$EPOCHREALTIME`, 40 runs each. It
includes the tmux lookup and the fsync'd atomic write. **Medians were 50.3, 46.3 and 49.3 ms** across three suite
runs; max about 70 ms. About 19 ms of that is imports (json+re about 10 ms, subprocess about 6 ms), and the rest is
interpreter start and one tmux round trip. The test asserts a median under 100 ms.

## Departures from "Fixed by the head" (each built, each my call; please confirm or overrule)

1. **A publication without a usable session id is rejected.** The task is silent on this. Pinning and the conflict
   latch mean nothing without an id, and Claude always sends `session_id` on both paths.
2. **The runtime header also carries `cli`.** This is beside the listed seat, generation, bound_at, prev_generation,
   retired_at and pane_pid. It lets a reader check liveness from the runtime part alone.
3. **The glue's lookup format is `'#{pane_id}\t#{@seat_name}\t#{@seat_generation}'`**, not the two-field one. A probe
   showed that `display-message -t %99` on a missing pane **succeeds** and answers for another pane. The returned
   `pane_id` must equal `$TMUX_PANE`, or the glue treats the pane as unnamed. `bind` checks the same way.
4. **Hook source is `hook:<hook_event_name>`** (for example `hook:UserPromptSubmit`), falling back to
   `hook:<state word>`. I read "<event>" as the hook's event. The hook also re-times `native_id`, because it observed
   the id.
5. **How each condition maps to a word.** The contract leaves these cases open; my calls:
   - `pane absent` covers: the CLI is not running in the pane, the pane has another `pane_pid` (respawned), or the
     pane carries another seat's name.
   - `unnamed` covers: a pane with no `@seat_name`, as well as no record at all by that name.
   - `rebound` covers: a pane whose `@seat_generation` differs from the record.
   - `glue silent` covers: a Claude seat bound but not yet published.
   - `identity unconfirmed` adds two cases to the task's three: neither a pinned nor a checked native id, or the two
     disagree.
6. **After a latch, original-id publications still merge.** The latch stays; it keeps the *first* conflicting id
   and its time.
7. **Fail-closed own-seat check.** `state-set` refuses when, inside tmux, it cannot check its own pane.
   `state-set` with no pairs is refused: the kit's heartbeat is dropped, because owned fields have no age rule.
8. **The reader takes a shared lock (bounded at 2 s) to read both parts.** This is what makes "a reader racing a bind
   sees one whole generation" hold.

## What I think the head got wrong (or left open)

1. **Codex liveness by `pane_current_command == codex` will not hold on this host.** `codex` here is
   `~/.npm-global/.../codex.js` with `#!/usr/bin/env node`, so the pane reports `node`.
   - A live Codex seat therefore reads `pane absent`, and `bind --cli codex` cannot detect a codex already running.
   - Claude is an ELF launched as `claude` and is fine.
   - Piece 2 or the next contract revision needs a decision. Options: a command recorded at bind (`--cmd node`, weak),
     a process-tree check for the codex binary under `pane_pid`, or the native codex binary.
   - Not built; flagged only.
2. **`state-set` has no generation guard.** A maintainer write racing a rebind lands in the new generation. For
   example, a `binding.native_id` checked for the old incarnation is written just after bind cleared it, and reads as
   confirmed. Suggest `state-set --expect-gen N`, refused on mismatch. Not built; it is a small addition if wanted.
3. **The glue's ancestry rule constrains piece 2's wiring.** "Call this beside it" must be a foreground call. A
   wrapper that backgrounds the glue (`&`, `setsid`) re-parents it and every publication is rejected.
   - The status line also needs a `refreshInterval` equal to the declared `--refresh`. Otherwise status-line fields
     go `glue silent` between events.
   - Both points are written in the README; the candidate's settings must follow them.
4. **Stretched word: `pane absent` for "the pane exists but runs something else".** The contract defines it as "a
   lookup that succeeded and did not resolve to the pane". I read "the pane" as the seat's pane running its CLI.
   pane-look's owner may want that case worded differently. The reader prints the detail (`runs 'bash', not
   'claude'`), so nothing is hidden.

## Rails kept

- Edits are only under `toolbox/seatrec/` in the worktree, plus this file. No git writes.
- tmux was used only on private servers (`-S` a socket in a per-test temp dir under `/tmp`, killed in cleanup) and a
  fake tmux on PATH. The probe server was also private and is killed.
- Synthetic ids and paths only. No child agent spawned.
- No temp dirs or stand-in processes are left behind (checked after the last run).

## Revision 1 (2026-12-08, on lead.seswin's word: departures 1–4, 6–8 accepted; changes a–c)

(a) **`seatrec.py state-set <seat> [--expect-gen N] key=value …`**
- The check runs in the writer (`owned_set(..., expect_gen=)`), under the seat lock.
- A mismatch raises `Rebound`. Nothing is written, the exit is **3** (the same as a rebound read), and stderr says
  `refused, nothing written: rebound: …`.
- **Required for `binding.*` and `carrier.*` keys.** These belong to one incarnation. Without the flag, nothing is
  written (exit 2).
- **Optional for the assignment keys** (`caption.*`, `task`, `msg_state`, `wake_mode`, `timer_*`, `deferral`). These
  survive a bind on purpose.
- A required flag is a guard the maintainer cannot forget. Making it required for every key would add a read step
  to plain assignment updates and protect nothing.
- New tests:
  - `test_a_native_id_checked_for_the_old_incarnation_is_refused_after_a_rebind`: look at generation 1, rebind, then
    the late `binding.native_id` write → exit 3, owned part byte-identical, still `identity unconfirmed`. The same
    race is also run directly against the writer, and the write at generation 2 is accepted.
  - `test_incarnation_keys_need_expect_gen_and_assignment_keys_do_not`.

(b) **A read of a seat with no record at all now prints both `unnamed` and `identity unconfirmed`** (detail:
`no owned part (no record at all)`), per contract §6b. Exit code 1. Tested in `test_unnamed_when_no_record`, text
and `--json`.

(c) **Codex point withdrawn.** The README sentence claiming a Codex pane reports `node` is removed. No code changed
and the default server was not probed. Point 1 under "What I think the head got wrong" is withdrawn: live evidence
shows the native binary as the foreground child, reported as `codex`.

README updated: the state-set synopsis and rule, exit code 3 for state-set, and the `identity unconfirmed` row.

Command: `python3 -m unittest discover toolbox/seatrec/tests` (from the worktree root). Last lines:

```
[seatrec] glue statusline, accepted path, n=40: median 52.3 ms, max 63.5 ms
...........................
----------------------------------------------------------------------
Ran 41 tests in 11.702s

OK
```

## Revision 2 (2026-12-08, on the assay's two findings, raw/ASSAY.seatrec-1-source.md)

(1) **An unreadable part file now fails closed.**
- `read_part` raises `Unreadable` (a `Refused` subclass), naming the file and the reason. It covers: not UTF-8,
  not JSON (including truncated), not a JSON object, a non-integer generation, malformed `fields` or `producers`.
- `bind` and `state-set` print one line, `seatrec: nothing written: unreadable part <file>: <reason> (see README,
  Recovery)`, and exit 2.
- `read` prints `cannot read …` and exits 2; it also catches TypeError and AttributeError from an odd shape.
- Nothing is written, and bind sets no pane option.
- The glue stays silent and exits 0.
- A new README section, "Recovery from an unreadable part", says what to do: move the named file aside, rebind from
  the launcher, then set again what was lost. A bad runtime part keeps the owned generation and assignment fields. A
  bad owned part loses the assignment fields. If both are gone, the generation restarts at 1.
- New tests, in class `UnreadablePart`:
  - `bind`, `state-set` and `read` against truncated, non-object, binary and wrong-shape owned and runtime parts:
    exit 2, one stderr line naming the file, no traceback, state dir byte-identical, no `@seat_name` set.
  - The glue on each damaged runtime part: silent, exit 0.
  - Recovery by `mv` aside and rebind: generation 2, task kept.

(2) **The backgrounding sentence is corrected** in the README and in the writer's docstring. The ancestry check
accepts a backgrounded call while its parent chain to the CLI lives, and rejects it only once it is orphaned. The
advice to call the glue in the foreground stays. My earlier claim, in this handoff's "What I think the head got
wrong" point 3, that a backgrounded glue gets "every publication rejected", was wrong in the same way and is
withdrawn.

Command: `python3 -m unittest discover toolbox/seatrec/tests` (from the worktree root). Last lines:

```
[seatrec] glue statusline, accepted path, n=40: median 48.4 ms, max 61.3 ms
..............................
----------------------------------------------------------------------
Ran 44 tests in 13.433s

OK
```

## Revision 3 (2026-12-08, `#{pane_dead}`, found by piece 2's builder)

Reproduced first on a private server with `remain-on-exit on`. When the stand-in CLI, started as the pane's own
command, exits, tmux keeps `pane_dead=1` but also the **old `pane_pid` and `pane_current_command=claude`**. The
reader therefore called the pane live.

What changed (piece-1 files only; relay.py, kit/ and piece 2's tests untouched):
1. **Reader.** The `list-panes` format carries `#{pane_dead}` as a 6th column, checked before pid and command. A dead
   pane gives `pane absent` with detail `pane dead: pane %N on <socket> is kept by remain-on-exit`, `process.live`
   false, and `process.dead` true.
2. **`bind`** reads `#{pane_dead}` and refuses a dead pane: exit 1, `refused: pane dead: … respawn it first`, nothing
   written, no option set.
3. **Glue.** The own-pane lookup is now `'#{pane_id}\t#{pane_dead}\t#{@seat_name}\t#{@seat_generation}'`. A dead
   pane writes nothing, still silent with exit 0; `--verbose` says `pane dead`. `state-set`'s own-seat check uses the
   same lookup and fails closed on a dead pane.

Tests:
- `PrivateServer.test_a_dead_pane_kept_by_remain_on_exit_is_pane_absent_and_refused`. The stand-in CLI (a `claude`
  symlink to bash) is the pane's own command, with `remain-on-exit on`.
  - Before the exit the pane reads live.
  - After the exit it reads `pane absent` with `pane dead` (the test asserts tmux still reported the old pid and
    `claude`), and bind refuses it.
  - Then `respawn-pane` with the launcher, bind (generation 2), and the CLI start: live again with a new
    `pane_pid`.
- `Glue.test_a_dead_own_pane_writes_nothing`.
- piece 1's fake-tmux rows are updated to the 4-column glue lookup.

**One compromise to flag.** Piece 2's `tests/test_relay.py` mocks `w.tmux` with 5-column `list-panes` rows (no
`pane_dead`), and I may not edit it. So the reader accepts a 5-column row as "no dead column".
- Real tmux always returns all 6 columns for this format, so the real path is exact.
- Suggest piece 2's builder add a 6th column (`\t0`) to those two synthetic rows. The reader should then require 6
  columns; it is a one-line change, marked in `check_process`.
- `relay.dead_check` is now redundant (the reader already marks a dead pane not live, so it returns early). It is
  harmless and left to piece 2.

Command: `python3 -m unittest discover toolbox/seatrec/tests` (from the worktree root, piece 2's tests included).
Last lines:

```
[seatrec] glue statusline, accepted path, n=40: median 49.7 ms, max 64.7 ms
..............................
----------------------------------------------------------------------
Ran 70 tests in 42.626s

OK
```

## Revision 4 (2026-12-08, run 2's witness C13: a Codex seat is an owned part only, contract §8)

What changed (piece-1 files only; piece 2's untouched):
1. **`bind --cli codex` writes the owned part only.** That covers generation, `bound_at`, `prev_generation` and
   `retired_at`, and `binding.*`, plus the pane options.
   - No `<seat>.runtime` is written.
   - A runtime part left from an earlier generation (a seat rebound from Claude to Codex) is **retired by removing
     it**, under the seat lock, with the directory fsync'd. My call: a header marked retired would be one more shape
     a reader could mistake for current.
   - The generation is not lost: bind takes previous = max over both parts, and the owned part always carries the
     latest.
   - A later `bind --cli claude` writes a fresh runtime header at the next generation.
   - `seatrec_write.RUNTIME_CLIS = ("claude",)` decides this.
2. **Reader.** When the owned part's `binding.cli` has no runtime producer, any runtime file is ignored: `record` is
   `owned`, and no runtime fields are shown. It says `runtime unavailable`, takes liveness from the process (owned
   binding's socket, pane, `pane_pid` and CLI), and never says `glue silent`.
3. **Glue / writer.** `publish` reads the owned part under the same lock. It refuses whenever the owned part's
   `binding.cli` (or the runtime header's `cli`) is not a runtime CLI. The glue never creates a runtime part at all:
   with none present it rejects ("not bound"), and with one planted it rejects ("bound to codex, which has no runtime
   part in this version").

Tests (private server; the launcher now takes the stand-in's argv[0], so a `codex` stand-in reads `codex`):
- `test_bind_codex_writes_the_owned_part_only`: no runtime file, `binding.*` and header present, both pane options
  set. A rebind gives generation 2, still with no runtime part.
- `test_a_codex_seat_reads_runtime_unavailable_and_live_from_the_process`: live, `runtime unavailable`, no
  `glue silent`. Once the pane is killed it reads `pane absent`, still with no `glue silent`.
- `test_the_glue_never_makes_a_runtime_part_for_a_codex_seat`: both entry points run inside the codex pane, and no
  file appears. A runtime part planted for the current generation and that very `pane_pid` is left byte-identical,
  with the reason under `--verbose`, and the reader ignores it.
- `test_a_seat_rebound_from_claude_to_codex_leaves_no_current_runtime_part`:
  - The Claude seat publishes, then is rebound to Codex: the runtime file is gone, and the owned part is at
    generation 2 with `codex`.
  - The old Claude publishing again (even with its pane option forged to 2) brings nothing back.
  - The reader shows a live Codex seat with no Claude fields.
  - Rebinding to Claude gives a fresh runtime part at generation 3.

Command: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests` (from the worktree root,
piece 2's tests included). Last lines:

```
[seatrec] glue statusline, accepted path, n=40: median 49.9 ms, max 70.8 ms
...............................
----------------------------------------------------------------------
Ran 76 tests in 46.359s

OK
```

## Revision 5 (2026-12-08, from the ia-sync candidate's builder: a nested CLI latched the parent seat)

The fix, in `seatrec_write.py` only (plus tests and the README's glue section):
- `publish` checks generation and ancestry as before.
- Then `nested_cli(chain, pane_pid, cli)` walks up from the publisher. It looks at each ancestor's argv[0] basename,
  read from `/proc/<pid>/cmdline` by the new helper `argv0_name`.
- If a process named the recorded `cli` comes **before** the bound `pane_pid`, the first named ancestor is not the
  pane's own process. The publication is then rejected **quietly**: no write, no latch. `--verbose` says
  `nested CLI <pid>, not the pane's`.
- This runs before the session-id pin check, so a nested CLI never latches.
- The pane's own CLI with a new id (a `/clear` or a resume in place: same pid, new session) still latches, as before.

**One stated choice.** The rule only bites when a process named the CLI appears *below* `pane_pid`. If no ancestor
carries the name, the plain ancestry rule decides. Rejecting in that case would break the writer-level tests and
piece 2's `test_relay.py`, which publish in-process with the test runner as the bound `pane_pid`.
- In production this case does not arise. Bind refuses a pane that already runs the CLI, and the launcher then
  `exec`s it, so the pane's own process always carries the CLI name.
- Residual: a nested CLI started under another argv[0] (for example `node …/cli.js`) is not recognised. Walking up,
  the first named match is then the pane's own CLI, so the publication is accepted and can latch.

Test: `PrivateServer.test_a_nested_cli_in_the_seat_publishes_nothing_and_latches_nothing`.
- The pane's stand-in CLI publishes and pins `SID_A`.
- A nested stand-in (`exec -a claude bash -c …`, started from the pane CLI, the glue as its child) then publishes
  three times: a statusline with `SID_B`, a hook with `SID_B`, and a hook with the original `SID_A`. Each is rejected
  with `nested CLI <pid>, not the pane's`, and the runtime part stays byte-identical, with no latch.
- The reader still shows no unknown.
- Then the pane's own CLI publishes `SID_B` and the latch is set (`identity unconfirmed`).
- The existing ancestry, generation, old-producer and race tests pass unchanged.

`seatrec_write.py` sha256: `c3c70f24a549993fa88761a8c1d25a4efd9166e3f68e211f05460f929a43f501`

Command: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests` (from the worktree root,
piece 2's tests included). Last lines:

```
[seatrec] glue statusline, accepted path, n=40: median 46.2 ms, max 55.3 ms
................................
----------------------------------------------------------------------
Ran 80 tests in 49.789s

OK
```

## Revision 6 (2026-12-08, subagent hook events; raw/RESEARCH.subagent-hook-session-id.2026-12-08.md)

The change, in `seatrec_write.py` (plus the test and the README's glue section):
- The `hook` entry point now refuses an input whose `agent_id` is present and not empty (`None` and `""` count as
  absent).
- The refusal comes right after the JSON parse, before `publish`: no change, no pin, no latch, exit 0. `--verbose`
  says `subagent event, not the seat's`.
- The `statusline` entry point and the seat's own main-thread hooks are unchanged.

Test: `Glue.test_a_subagent_hook_writes_nothing_and_latches_nothing`.
- Pinned `SID_A`, then hooks carrying `agent_id`, with `SID_B` and with `SID_A`, across all three states, run both
  with and without `--verbose`. Both parts stay byte-identical, there is no latch, and stdout and stderr are empty
  without `--verbose`.
- Then, with no `agent_id`: the hook publishes `idle`; an empty `agent_id` publishes `working`; and a new session id
  (a `/clear`) still latches.

Note: this trusts the docs' statement that subagent tool events carry `agent_id`. If a future CLI sends a subagent
event without it, Revision 5's rule cannot catch an in-process subagent, and a differing id would latch the seat.
That is visible as `identity unconfirmed`, never as a silent wrong state.

`seatrec_write.py` sha256: `8dc07f7d2dc1c2f52d3496bb7774b6e8ba80678292807877847855ba7edfbc60`

Command: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests` (from the worktree root,
piece 2's tests included). Last lines:

```
[seatrec] glue statusline, accepted path, n=40: median 49.8 ms, max 57.1 ms
................................
----------------------------------------------------------------------
Ran 81 tests in 51.149s

OK
```
