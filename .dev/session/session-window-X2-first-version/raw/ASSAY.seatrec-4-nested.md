PASS

# Assay seatrec-4 (Revision 5, nested CLI) — worktree HEAD b1bf15e, diff 77bb85b..b1bf15e

Suite: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests` -> 80 tests OK (53 s).
My probes: private tmux server (`-S` in my own /tmp dir, `-f /dev/null`), panes under `env -i` (PATH, TMUX, TMUX_PANE only),
stand-in CLIs (`exec -a claude bash`), SEATREC_STATE_DIR in my temp dir. No real claude/codex started.

| Probe | Result |
|---|---|
| Ordinary publication from pane's own CLI (statusline, SID_A) | accepted, pinned SID_A, reader: no unknowns |
| Nested stand-in (argv[0]=claude) under pane CLI: statusline SID_B, hook SID_B, hook SID_A | all three: `nested CLI <pid>, not the pane's`; runtime part `cmp` byte-identical; no latch; reader no unknowns |
| Pane's own CLI, hook with new SID_B | `session id differs from the one pinned`; `identity_conflict` = SID_B; reader "identity unconfirmed" (unchanged) |
| Orphan (setsid, reparented) | `publisher is not a descendant of the bound pane process`; nothing written |
| Retired generation (seat rebound to a second pane; old pane publishes) | `generation 1 is not the current 2`; gen 2 record untouched, no pin, no latch |
| Residual: nested CLI started as argv[0]=`node` under the pane CLI | NOT recognised: publication accepted path reaches the pin check, session differs, `identity_conflict` latched, "identity unconfirmed" (the old bug, for this case only) |
| Copied-alone writer, `python3 -I -B` from a temp dir | statusline and hook entry points run, exit 0 (print "not in tmux" there), file parses |

Real seats dir `~/.local/state/nablarva/seats/`: empty before, empty after. My temp dirs and private tmux server removed.

## Residual, plainly
The guard keys on argv[0] basename == recorded cli. A nested CLI that names itself otherwise (`node …/cli.js`, a wrapper
with another argv[0]) still latches the parent seat. On this host, the running Claude processes I read from /proc
(read-only, started none) all show argv[0] `claude` (e.g. `claude --agent …`, and the daemon as
`/home/hruzam/.local/bin/claude daemon run …`, basename `claude`); `~/.local/bin/claude` is a symlink to a versioned
binary, not a node script. So a real `claude -p` here most likely names itself `claude`, but I did not start one, so
that is inferred from sibling processes, not observed for `-p`.

Second consequence (not tested by the suite, stated by the handoff as "does not arise"): if the pane's CLI is NOT the
pane_pid (a shell started the CLI as a child; bind passes because the CLI was not yet running), every publication from
that CLI is classed nested and quietly rejected for good. I reproduced it (`nested CLI <pid>, not the pane's`, nothing
published, seat reads as glue silent). README line 61-62 documents "bind first, then exec the CLI", so the
rule is documented, but it is silent failure rather than a refusal at bind.

## Where the account (Revision 5 in HANDOFF.seatrec-1-source.md) overstates
- "In production this case does not arise ... the pane's own process always carries the CLI name": holds only while
  every launcher execs. Nothing enforces it; the non-exec case above fails silently. Its residual note covers only
  the `node` case, not this one.
- Residual wording "the publication is accepted and can latch" is right (it latches on a differing SID; I saw it).
- The unnamed-ancestor fallback (no ancestor named cli -> plain ancestry decides) is a stated choice; it lets a nested
  CLI with an odd argv[0] through, as the residual says. No other overstatement found; the test claim (three nested
  publications, byte-identical, own-CLI latch) matches what I reproduced independently.

# Revision 6 — diff b1bf15e..191487f (hook ignores input with non-empty `agent_id`)

Verdict for Revision 6: PASS. Worktree at 191487f, clean. Suite there: 81 tests OK.
Probe: private tmux server, `env -i` pane, stand-in CLI (argv[0] claude), own SEATREC_STATE_DIR, run through the pane's own CLI.

| Probe | Result |
|---|---|
| statusline SID_A (pins) | accepted, pin A |
| hook, `agent_id` "ag1", SID_B | rc 0, `subagent event, not the seat's`; runtime and owned parts byte-identical (cmp); no latch |
| hook, `agent_id` "ag1", own SID_A | same: nothing written |
| hook, `agent_id` "" (empty) | treated as absent: published (state working), no latch, no output |
| hook, no `agent_id` | published as before (state idle) |
| statusline entry point | unchanged: publishes with own id; the same statusline with SID_B still latches |
| hook, no `agent_id`, SID_B (a /clear) | still latches `identity_conflict` = B, "session id differs" |

Real seats dir: empty before and after. Temp dir and private server removed.

Notes: the check is `agent_id not in (None, "")`, so any other value (0, false, a number, an object) also counts as a
subagent and is dropped; fail-safe, but a main-thread hook that ever sent a non-string falsy `agent_id` would go
unpublished. The statusline entry point does not look at `agent_id` at all (unchanged, as asked).
