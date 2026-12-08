PASS

# Assay seatrec-3 — fixes after run 2 (worktree nablarva.wt/seatrec vs 3aa71f0) · 2026-12-08

Rails kept: SEATREC_STATE_DIR / SEATREC_KIT_RUN / SEATREC_TMUX_SOCKET in my own temp dir; private tmux (-S, -f /dev/null,
panes under `env -i`, stand-in `claude`/`codex` first on PATH, a tiny C binary for the claude one); no real CLI. Real
~/.local/state/nablarva/seats/ listed before and after: empty (`.` and `..` only, same mtime). Temp dir removed.

| # | Item | Probe (mine) | Result |
|---|---|---|---|
| 0 | suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests` | 78 tests OK; no `__pycache__` in toolbox/seatrec after |
| 1 | codex bind = owned only | `bind.sh cx1 %1 --cli codex`; state dir has `.owned`+`.lock` only; pane opts set; reader: `runtime unavailable`, `identity unconfirmed`; with a running `codex` stand-in: "runs codex", no `glue silent` | PASS |
| 1 | older runtime retired | claude seat published, rebound to codex (API and via bind.sh): `.runtime` gone; planted leftover runtime part: reader ignores it, still `runtime unavailable` | PASS |
| 2 | glue never makes a runtime part for codex | publish after codex rebind: "no runtime part (seat not bound)"; planted rt (cli codex, and cli claude with owned codex): "bound to codex, which has no runtime part" | PASS |
| 3 | claude->codex->claude | kit: cl1 start-claude -> bind.sh codex: runtime gone; start-claude again: runtime exists, publish accepted at gen 5, reader shows runtime fields | PASS |
| 4 | bind.sh prior opts + teardown | prior `@seat_name`/`@seat_generation` set, then unset; teardown restored both exactly, CLI not running and with `codex` running | PASS |
| 4 | bind.sh refusals | wrong window, cli already running, missing pane, bad cli/seat/pane/usage, no server, `default` socket, grouped session sandbox-terwor, other session's window named codex-sample: all REFUSED, state dir unchanged | PASS |
| 5 | no bytecode | every python call in kit/*.sh, tee.py, rendered settings has `-B` (grep + rendered JSON); clean copy: start-claude, layout (relay pane up), status line command, teardown: 0 `.pyc`/`__pycache__`; `.gitignore` = `__pycache__/` | PASS |
| 6 | NO_COLOR | pane env `NO_COLOR=1`; exec'd stand-in's environment has no NO_COLOR; receipt `env: NO_COLOR unset for the CLI (it was set to '1')` | PASS |
| 7 | 0600 | caller umask 022: kit.made, start-receipt.log, settings.json, kit.made.undone.* all 600; run dir 700 | PASS |
| 7b | umask restored | exec'd stand-in's `Umask: 0022` | PASS |
| 8 | regressions (one probe each) | retired generation refused; non-descendant publisher refused; identity latch holds (latched after differing id, reader `identity unconfirmed`); dead pane (remain-on-exit) reads `pane dead`; malformed runtime part raises Unreadable on read and publish | PASS |

## Where the accounts overstate
- Handoff 1 gives "Ran 76 tests"; the tree now runs 78 (count stale, not a defect).
- Handoff 2 says bind.sh refuses "the same wrong targets" as start-claude.sh. It refuses the same server/window/session/
  pane targets, but by design omits start-claude's TMUX_PANE / own-process / not-inside-tmux checks (it runs from the
  operator's shell). Not a defect; the claim is a little wide.

## Defects worth the head's note (none blocks)
1. bind.sh's "pane already runs the CLI" check keys on `pane_current_command`; a CLI started as a script reads `sh`, so
   it would not be refused (real claude/codex binaries name themselves; only a concern for stand-ins).
2. bind.sh writes `kit.made` records before the second look; a refusal at "started meanwhile" leaves lines that teardown
   then restores harmlessly (verified order is last-first; not exercised by me).
3. A refused window/session in bind.sh/start-claude gives one generic message ("not window X of session sandbox") even when the
   real reason is the foreign grouped session.
