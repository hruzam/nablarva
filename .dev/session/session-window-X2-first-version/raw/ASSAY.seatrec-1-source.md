PASS
# Assay — seatrec piece 1 (2026-12-08). Subject: nablarva.wt/seatrec toolbox/seatrec/ (uncommitted). Read-only; probes in own temp dir, removed.

Ran: `python3 -m unittest discover toolbox/seatrec/tests` -> "Ran 41 tests in 11.7s OK"; glue median 51.2 ms, max 85.3 ms (< 100 ms).
Own probes on a private tmux server (-S socket in my temp dir), writer copied alone to a temp dir.

## Checklist ("Fixed by the head" 1-12), read from code + the suite
1 PASS two files; seatrec_write.py imports stdlib only (seatrec_write.py:20-28); seatrec.py imports it for every write. Copied alone: ran hook/statusline from a lone copy, accepted (probe A).
2 PASS dir 0700 (ensure_dir, :71-75), parts 0600 (write_part fchmod :137), SEATREC_STATE_DIR honoured.
3 PASS flock per seat, read-merge, tmp+fsync+os.replace+dir fsync; per-field {value,at,source}; absent fields untouched (publish :325-330). Race tests (16 procs) pass.
4 PASS lock wait 0.2 s, tmux 0.5 s, stdin 0.5 s; glue_main catches BaseException, os._exit(0). Held-lock and hung-tmux tests pass.
5 PASS bind refuses pane already running the CLI, gen+1, prev_generation/retired_at, both parts, clears carrier.*/binding.native_id/binding.checked_at, keeps assignment fields, sets both pane options (seatrec.py:40-75, :bind_parts).
6 PASS one display-message ($TMUX first comma field, $TMUX_PANE); pane_id equality check (:215).
7 PASS generation + ancestry both enforced (:314-318).
8 PASS pin, whole rejection, latch; latch survived a later original-id publication, cleared by bind (observed, probe B).
9 PASS statusline --refresh / hook, silent, exit 0, producer + declared refresh recorded.
10 PASS keys and value checks; refuses no owned part, own seat; unknown key / bad value writes nothing (observed rc 2).
11 PASS reader by name, liveness from the process, per-producer freshness, all words exact, no readiness word.
12 PASS nothing outside toolbox/seatrec/ (file list: 2 .py, README, tests/).

## Required probes
P1 PASS orphaned publisher rejected: `( … glue … & )` in the bound pane -> "publisher is not a descendant of the bound pane process <pid>". Setsid and plain `&` run as a child of the pane shell stayed descendants and were accepted (see overstatement below).
P2 PASS retired generation rejected: after rebind to gen 2, publish(gen=1) -> "generation 1 is not the current 2"; native_id stayed unpinned; gen 2 then accepted.
P3 PASS status-line fields `glue silent` past `--refresh 1` while a fresh hook existed (hook:Stop state "event"; read lists ctx_*, cwd, model, native_id… as glue silent, state not).
P4 PASS seatrec_write.py copied alone to a temp dir: hook idle exit 0, publication accepted.
P5 PASS torn/corrupt part (truncated JSON, `[1,2]`, binary 0xff): glue exit 0, stdout empty, file unchanged, reason only with --verbose. Reader: "seatrec: cannot read probe: <reason>", exit 2 (honest, names the cause).
Extras: PASS no-record read prints `unnamed` + `identity unconfirmed`; PASS bound-not-published -> `glue silent: no publication in generation 1`; PASS killed pane -> `pane absent`, killed server -> `tmux call failed: stage list-panes … no server running`; PASS codex seat -> `runtime unavailable`; PASS `--expect-gen 7` -> `rebound`, exit 3.
Garbage stdin / empty stdin / unknown entry point: exit 0, silent.

## state-set --expect-gen judged against contract §4
PASS. §4: generation is shared; reader holding an older one treats it as rebound. Required for binding.*/carrier.* (they belong to one incarnation, and bind clears them): without it exit 2, nothing written; wrong N -> exit 3, nothing written (observed). Optional for assignment keys, which the task says survive a bind with original times, so a stale-generation write there cannot resurrect anything retired. Consistent with §4 and the task. One residual: an assignment write racing a rebind is not guarded (stated by the writer's own reasoning; acceptable).

## Where the handoff overstates
- Handoff "What the head got wrong" 3 and README: "a wrapper that backgrounds the glue (`&`, `setsid`) re-parents it and every publication is rejected." Observed false for plain `&` and `setsid` from a child of the pane process (both accepted: still descendants). Only a publisher whose parent has exited (orphan) is rejected. The rule is right; the wiring advice is stricter than the behaviour.
- "Files built" still says 39 tests; Revision 1 and the run say 41 (cosmetic).
- Glue time claim (~50 ms) confirmed; not overstated.

## Defects the head should know (none blocks PASS), strongest first
1. seatrec.py bind and state-set crash with a Python traceback (exit 1) on a malformed or non-UTF-8 part file (read_part raises ValueError/UnicodeDecodeError, caught only for Refused/OSError at seatrec.py:69, :197). Fails closed, writes nothing, but no usable message and no recovery path short of deleting the file. The reader and glue handle the same files properly.
2. Stale `<path>.<pid>.tmp` can be left if the process dies between create and replace (write_part :133-152); never cleaned. Cosmetic.
3. state-set's own-seat check is skipped when $TMUX is unset, so a seat running with a scrubbed environment can write its own owned part. Matches the task text ("caller's own pane"); noted only.
4. `pane absent` is stretched to "pane runs something else" (head already accepted).

Rail note: one of my own probe commands (bind with SEATREC_STATE_DIR unset) briefly wrote seat "probe" under ~/.local/state/nablarva/seats/. I removed exactly those three files (probe.lock/.owned/.runtime); verified none remain. No other seat file touched. Temp dir and private tmux server removed; worktree not modified.

Reproduce: `cd /home/hruzam/unikuklatrix/nablarva.wt/seatrec && python3 -m unittest discover toolbox/seatrec/tests`; probes: bind a seat on a private `tmux -S` server, send `sh driver.sh` into the pane that pipes JSON into `python3 seatrec_write.py hook idle --verbose` (direct, in `( … & )`, with a foreign session id), then `seatrec.py read`.
