---
kind: NOTE — the ia-sync merge candidate for the seat-record glue (RUNBOOK step 4); a candidate, never applied
for: Majkee (GO or STOP) and supervisor-sync (the reviewed merge, then deploy.sh)
by: a trajectory child of lead.seswin · 2026-12-08
task: ../TASK.candidate-ia-sync.2026-12-08.md
against: ia-sync 07af74b162eed0b362676a247dacbe54d7597f82 (its HEAD on 2026-12-08)
source: nablarva 191487f (branch seatrec), toolbox/seatrec/seatrec_write.py; the kit shape proven in run 3 (84f3f11)
refreshed: 2026-12-08, the writer copy moved 84f3f11 → b1bf15e (the nested-CLI rule, verify.sh item f) → 191487f
  (the agent_id rule, verify.sh item g)
files: glue.patch · verify.sh · this NOTE
---

# The seat-record glue for his everyday Claude

## What it adds and why

The seat record (contract §2) has two parts, one writer each. The **runtime** part, `<seat>.runtime` in
`~/.local/state/nablarva/seats/`, is written only by the seat's own CLI glue: for Claude, the status-line command and
the state hooks, through one serialized writer. In the toolbox, the kit wires that glue into its own rendered settings
for the test server. A Claude started the everyday way loads only `~/.claude/settings.json` and
`~/.claude/hooks/statusline.sh`, so the glue has to live in ia-sync (RUNBOOK, "The split"). It reaches the host by a
reviewed merge and `deploy.sh`, never by a path into a nablarva checkout.

The glue does nothing unless the pane it runs in carries a tmux `@seat_name`. Only a group's launcher sets that, with
`seatrec.py bind`. On a host where no launcher has bound a seat, the merge changes nothing that can be seen and writes
nothing.

## The files

| in ia-sync | deployed to (deploy.sh) | what it is |
|---|---|---|
| `claude/hooks/seatrec_write.py` (new) | `~/.claude/hooks/seatrec_write.py` (rsync `-a`, hooks leg) | A byte copy of `toolbox/seatrec/seatrec_write.py` at 191487f, sha256 `8dc07f7d2dc1c2f52d3496bb7774b6e8ba80678292807877847855ba7edfbc60`. It is the one serialized writer, and its `statusline` and `hook` entry points are silent and always exit 0. |
| `claude/hooks/seatrec-glue.sh` (new) | `~/.claude/hooks/seatrec-glue.sh` (same leg) | The gate, 17 lines. It exits 0 at once unless `$TMUX` and `$TMUX_PANE` are set, the socket from `$TMUX` exists, and one `timeout 0.5 tmux -S <socket> display-message -p -t $TMUX_PANE '#{pane_id} #{@seat_name}'` returns this same pane with a non-empty name. Only then does it run `exec python3 -B ~/.claude/hooks/seatrec_write.py "$@"` with the same stdin, sending stdout and stderr to `/dev/null`. It always exits 0: `execfail` is set, and the script exits 0 when the writer file is missing. |
| `claude/hooks/statusline.sh` (one block added, nothing removed) | `~/.claude/hooks/statusline.sh` | Right after the existing `input=$(cat)`, one line sends the same bytes to `seatrec-glue.sh statusline --refresh 60` in the **foreground**, with all of its output going to `/dev/null`. The existing logic then runs unchanged on the same `$input`. |
| `claude/settings.json` | `~/.claude/settings.json` (copy_file) | `statusLine` gains `"refreshInterval": 30` (option A). A new `hooks` key holds `UserPromptSubmit`→`hook working`, `Stop`→`hook idle`, `PermissionRequest` (matcher `*`)→`hook waiting` and `PostToolUse` (matcher `*`)→`hook working`. Each runs `bash ~/.claude/hooks/seatrec-glue.sh hook <state>` with `"timeout": 5`. Nothing else in the file changes, and verify.sh checks that. |

The calls stay in the foreground because the writer accepts a publication only from a process that has the bound pane
process among its ancestors. A backgrounded call would pass or fail depending on timing (toolbox README, "Call the
glue in the foreground").

**Dependencies**, all checked on this host on 2026-12-08:

| what | detail |
|---|---|
| `bash` | 5.3.15 |
| coreutils `timeout` | the gate's tmux call |
| `tmux` | 3.7c |
| `python3` | 3.14.7. The writer needs 3.8 or later and the standard library only. |
| `jq` | 1.8.2. The existing status line already needs it. |

The other host has not been checked. Before the merge, read `python3 --version` and `tmux -V` there.

## Inertness

The patch has no effect on a session where no seat is bound:
- **Nothing printed:** the status line's stdout, stderr and exit code are byte-identical to today's.
- **Nothing written:** the state directory is never created, and no `__pycache__` appears, because every Python call
  runs with `-B`.

| session | what runs | evidence |
|---|---|---|
| outside tmux | The gate's first line exits 0. No tmux call, no Python. | verify (a), (d) |
| in tmux, pane without `@seat_name` | One tmux call, then exit 0. No Python. | verify (b), (d) |
| in tmux, pane bound by a launcher | The writer publishes the runtime part. The output is still byte-identical. | verify (c), (d) |

The glue never binds and never sets `@seat_name`. It never creates a runtime part either: only `bind --cli claude`
does that. On a pane whose name was set by hand without a bind, the writer finds no runtime part and writes nothing.

## Measured cost

These figures come from `verify.sh` on this host, 2026-12-08. Each is the median of 30 wall-clock runs, made the way
Claude makes the call: `sh -c` running the command from the patched settings.

| condition | status line today → patched | added per render | one hook (all new cost) |
|---|---|---|---|
| (a) outside tmux | 48.0 → 56.3 ms | **+8.3 ms** | **10.1 ms** |
| (b) tmux pane, unbound | 48.2 → 63.4 ms | **+15.2 ms** | **17.7 ms** |
| (c) tmux pane, bound (writes the record) | 49.7 → 113.0 ms | **+63.3 ms** | **66.0 ms** |

The second run with the 191487f writer gave +6.4 / +14.4 / +64.6 ms and hooks of 10.1 / 17.0 / 65.5 ms.

How to read these figures:
- Each figure includes about 2.7 ms for one `bash -c` start, which is the measuring harness's own wrapper. A Python
  start alone is about 20 ms here.
- Every session pays for one more bash start per render or hook. Panes in tmux also pay for one tmux round trip.
- Only a bound seat pays for Python and the writer.
- Today there are no hooks, so the whole hook time is new. `PostToolUse` fires on every tool call, so an unbound tmux
  session pays about 18 ms per tool call.

## The refresh cadence: options A and B (Majkee's call)

**A (in the patch, recommended):** `statusLine.refreshInterval` is 30, and the block declares `--refresh 60` (2R, the
kit's rule). If the status line stops rendering, its fields read `glue silent` within about a minute.
- Cost: every Claude session on both hosts, bound or not, renders its status line every 30 s even when idle. That is
  about 50 ms of process starts per tick, or about 115 ms per tick for a bound seat.
- Gain: the existing line's `/rename` and context figures also stay current between events.

**B:** no `refreshInterval`, and the status line declares its refresh as event-only. Its fields never age into
`glue silent`, so a reader needs a current look (pane-look) to know whether they are fresh. It adds no periodic cost.

B's difference from the patch:

```diff
-    "command": "bash ~/.claude/hooks/statusline.sh",
-    "refreshInterval": 30
+    "command": "bash ~/.claude/hooks/statusline.sh"
```
```diff
-printf '%s' "$input" 2>/dev/null | bash ~/.claude/hooks/seatrec-glue.sh statusline --refresh 60 >/dev/null 2>&1
+printf '%s' "$input" 2>/dev/null | bash ~/.claude/hooks/seatrec-glue.sh statusline --refresh event >/dev/null 2>&1
```

**B is not deployable against the writer at 191487f.** That writer's `statusline` entry point accepts only a positive
number. `--refresh event` fails with `ValueError: could not convert string to float: 'event'`, so nothing is ever
published: the status-line fields would never appear.
- The reader already handles `"event"` for any producer (seatrec.py, the `refresh == "event"` branch).
- B therefore needs one change to the toolbox writer first: accept `event` in `_glue`'s statusline branch. Then a new
  byte copy goes into this patch, with a new sha256.
- Do not use a large number as a stand-in for "event". The contract (§5) asks each producer to declare its refresh
  honestly.

## Who binds a seat

The group's own launcher binds its own seats (contract §2, first version), before the CLI starts in that pane: the kit's
`start-claude.sh` / `bind.sh` on the test server, or `seatrec.py bind <seat> --socket … --pane … --cli claude`. The
glue never binds, and this patch gives nobody a new duty. In particular, Majkee's everyday sessions stay unbound unless
a launcher binds them.

## How to verify after the merge and deploy

1. Before the merge: `bash verify.sh` in this folder. It must end with `verify: ALL PASS`. After the merge, ia-sync's
   HEAD already contains the patch, so run it as `IA_REV=07af74b bash verify.sh` (or `IA_REV=<merge>~1`).
2. `deploy.sh --dry-run`. It should show the two new hook files, `statusline.sh` and `settings.json` changing. Then
   run `deploy.sh`.
3. Check the deployed writer: `sha256sum ~/.claude/hooks/seatrec_write.py` must give `8dc07f7d…ba7edfbc60`. Also run
   `cmp ~/.claude/hooks/seatrec-glue.sh ~/ia-sync/claude/hooks/seatrec-glue.sh`.
4. In a new, unbound Claude session, inside and outside tmux:
   - The status line looks as before.
   - `~/.local/state/nablarva/seats/` is unchanged (absent, if no seat was ever bound).
   - `/hooks` lists the four hooks.
5. On the test server, a launcher binds a sample seat and starts Claude. Then
   `python3 -B toolbox/seatrec/seatrec.py read <seat>` shows the status-line fields with `declared refresh 60s` and a
   `state` from `hook:<event>`. Its pane shows the same status line as an unbound one.

## How to roll back

Revert the merge commit in ia-sync and run `deploy.sh`. `statusline.sh` and `settings.json` return to today's and the
glue stops being called.

**One more step:** deploy.sh's hooks leg has no `--delete`, so `~/.claude/hooks/seatrec-glue.sh` and
`~/.claude/hooks/seatrec_write.py` stay on disk. Nothing calls them any more, so they do nothing, but remove them by
hand on each host for a clean rollback. Records already written in `~/.local/state/nablarva/seats/` also stay. They are
private, not in Git, and a reader judges liveness from the process, never from them.

## Codex

**This candidate carries nothing for Codex.**
- It adds no Codex glue, changes no `~/.codex` file, and deploy.sh's Codex leg is untouched.
- Codex does not load `~/.claude/settings.json`, so the hooks and status line here never run under Codex.

What a Codex seat's record is today (contract §8; the toolbox, `bind --cli codex`):
- It has an **owned part only**. Bind writes no runtime part, and the writer refuses any runtime publication for a seat
  whose binding says codex.
- A reader reads such a seat as **`runtime unavailable`**. Its liveness still comes from the process: the pane exists
  and runs codex.
- Its **permitted carrier** is the Codex queue, `codex queue --thread <native id>`. The owned part names it with
  `carrier.checked_at`, and the checked native id with `binding.checked_at`. The roster maintainer sets both by
  `state-set --expect-gen`, and they are revalidated before any delivery.

**Two later increments, each after its own check:**
- **A Codex runtime producer.** Candidates are its terminal title and the status-line provider.
- **A relay pane under Codex.**

Neither is in this candidate or in the toolbox at 191487f.

## Points for the reviewer (flagged, not acted on)

1. **A nested Claude in a bound pane: fixed in the writer at b1bf15e.** After the merge, every Claude on the host loads
   these hooks, including a headless `claude -p` started from a bound seat's Bash tool. Such a child inherits `$TMUX`
   and `$TMUX_PANE`, descends from the bound pane process, and carries its own session id. With the 84f3f11 writer its
   first hook would have latched `identity_conflict` until the next bind.
   - The fix: the writer now refuses a publication **quietly** (nothing written, no latch) when the first ancestor
     whose argv[0] basename is the bound CLI's name is not the pane's own process.
   - Evidence: verify.sh item (f) fires a hook from a nested stand-in (argv[0] `claude`, its own session id) under the
     bound pane's stand-in. The hook exits 0 and prints nothing, the runtime part stays byte-identical, and it does not
     latch.
   - **Residual:** a nested CLI that does not name itself `claude` in argv[0] is judged by the plain ancestry rule. That
     covers a wrapper that changes argv[0], or an install that runs as `node …/cli.js`. Its hook still latches
     `identity_conflict`. Item (f)'s control shows this: the same hook from a nested process named `bash` latches.
   - Not observed with a real CLI here.
2. **Doubled wiring on the test server (a known limit).** A kit-started Claude (`--settings <rendered>`) keeps the user-level hooks
   too, so every hook event publishes twice: once through the deployed copy, once through the toolbox copy. Both use
   the same session id and the same state directory (start-claude.sh exports `SEATREC_STATE_DIR` to the CLI).
   - This is harmless while both copies are at 191487f, because the writes are serialized and the code is identical.
   - Once the two copies drift apart, two writer versions will write one file. After the merge, either the kit stops
     wiring hooks, or the copies are kept in step by sha.
3. **Subagent tool calls: fixed in the writer at 191487f.** `PostToolUse` also fires for tool calls inside a seat's
   subagents. The documentation does not say which `session_id` those events carry, but it marks them with `agent_id`
   (`../RESEARCH.subagent-hook-session-id.2026-12-08.md`). An in-process subagent has no CLI process of its own, so
   the nested-CLI rule cannot catch it.
   - The fix: the writer now ignores any hook input that carries a non-empty `agent_id`. Nothing changes, nothing is
     pinned, nothing latches.
   - Evidence: verify.sh item (g) sends a `PostToolUse` input with `agent_id` and another session id from the bound
     pane's own stand-in CLI. The runtime part stays byte-identical, does not latch, and `state` stays idle.
   - Item (f)'s control is the same path without `agent_id` and without a nested CLI, and it does latch. So (g) passes
     because of the `agent_id` rule, not by accident.
   - **Residual:** a subagent hook event without `agent_id` would still be judged as the seat's own, and latches if its
     session id differs. No such event is documented to exist.
4. **`claude/hooks/README.md`** describes the hooks folder. The candidate leaves it untouched (task: nothing else). One
   line naming the two new files and the contract would help whoever finds them deployed.
5. **The writer copy has no update path except by hand.** A later toolbox fix reaches everyday Claude only through a new
   reviewed byte copy in ia-sync. The sha256 in this note is the way to tell which copy is deployed.

## Known limits carried from the assays and runs

Written by the head (lead.seswin) from the witness's rows (`../WITNESS.run-2.md`, `run-3`, `run-4`) and the assays
(`../ASSAY.seatrec-1-source.md`, `-2-relay`, `-3-fixes`, `-4-nested`). The glue in this patch is the writer and its two
entry points; the reader and the relay pane stay in nablarva's toolbox and are not promoted.

**Witnessed on the real CLI** (tmux test server, the sample started by the kit, a non-author witness judging raw
evidence): bind before exec and the CLI as the bound pane process; the status line publishing the whole native id and
the other fields, matching the raw input; working, waiting (through a real permission dialog) and idle from the hooks;
merges without loss under the real CLI; a retired generation suppressed live and resumed on restore; the `/clear`
latch; a Codex seat owned-only, with its carrier written only together with `carrier.checked_at`.

**Open from the runs:**
1. **Liveness with a young record (C11) — FAIL three times** (runs 2–4: about 52 s, 11 s and 12.5 s against the
   declared 10 s). In every run the reader's verdict was the process word (`pane absent`, `pane dead`), never the age
   word (`glue silent`), and the relay showed it and exited (run 4). The young-record condition was not met because the
   CLI stops rendering its status line while a menu is open (`/exit` opens one). Not relaxed. It concerns the toolbox
   reader, not this glue.
2. **Not run live, by design:** `glue silent` and `tmux call failed` on the real CLI — the test suite holds them (81
   tests at the writer's commit).

**Limits of the writer (this glue):**
3. A nested CLI that does not name itself `claude` (a `node …/cli.js` install) still latches the parent seat; real
   CLIs on this host name themselves `claude`.
4. A seat is bound only when its launcher execs the CLI as the pane's own process; a bound CLI started as a shell's
   child publishes nothing and reads `glue silent` (fail-safe). In this version only the test kit binds, and it execs.
5. A subagent's hook event without `agent_id` (not documented to exist) would be treated as the seat's.
6. A `/clear` or resume in place leaves the seat `identity unconfirmed` until its launcher restarts and rebinds it
   (contract §4).
7. Option B (event-only status line) needs a writer change first.

**Limits of the delivery:**
8. Roll-back leaves `seatrec_write.py` and `seatrec-glue.sh` in `~/.claude/hooks/` on each host (deploy.sh's hooks leg
   does not delete); inert, removed by hand.
9. Once deployed, a kit-started sample publishes twice (the user-level glue and the kit's own), through two copies of
   the writer; harmless while both are the same commit.

**Toolbox limits (not in this patch), for the record:** the relay can cut a second or third unknown word at narrow
widths (the first stays whole); the kit's record accumulates lines across a restart (teardown still unwinds it);
`bind.sh` decides "CLI running" by the pane's command name; the kit's permission-mode value is not validated.
