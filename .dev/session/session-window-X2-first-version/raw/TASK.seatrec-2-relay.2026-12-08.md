---
kind: TASK — build piece 2 of 2 (the relay pane under Claude and the test-server launcher kit); for one implementing child of lead.seswin
by: lead.seswin · 2026-12-08
worktree: /home/hruzam/unikuklatrix/nablarva.wt/seatrec (branch seatrec; piece 1 committed as deff84d, assay PASS) — the ONLY tree you edit
owns: toolbox/seatrec/relay.py · toolbox/seatrec/kit/ · new tests under toolbox/seatrec/tests/ · the README's new
  sections for these — plus the one handoff file below. seatrec.py and seatrec_write.py are piece 1's, assayed: read
  them, import them, do not change them (if one needs a change, stop and say so in the handoff)
handoff: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/HANDOFF.seatrec-2-relay.md
next: an assay that did not write this; then a witnessed run on the tmux test server from a run worktree
---

# seatrec piece 2 — the relay pane under Claude, and the kit that binds, lays out and tears down

**One sentence.** Build the read-only relay pane that renders one seat's record under its Claude pane, and the
test-server kit that binds a sample seat before its CLI starts, wires the glue, lays the relay pane out and tears it
all down — with the X1 kit fixes, and tests.

## Read first

1. The contract: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`
2. Piece 1 as built: `toolbox/seatrec/README.md` in the worktree (commands, `read --json`, exit codes, the glue's
   wiring rules), then the code as needed.
3. The X1 kit, the starting point: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/res/sample-scripts/`
   — `README.md`, `relay-pane.sh`, `layout.sh`, `teardown.sh`, `start-claude-sample.sh`, `claude-sample.settings.json`.
4. What X1 proved and must be fixed: the X1 packet, sections "Recommendation" and "Kit fixes for the next run":
   `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/packet.status-surface.2026-12-07.md`
5. The test places: `/home/hruzam/unikuklatrix/nablarva/docs/test-places.md`, sections "tmux test server" and "Rules".

## Fixed by the head

1. **Relay pane** — `toolbox/seatrec/relay.py <seat> --expect-gen N [--interval 2]`:
   - Finds the seat **by name** through piece 1's reader (`read --json`, or by importing it) — never by a pane id.
   - At most **three rows**, none wider than its own pane (cut with `…`): (1) task · message state, and the caption's
     job word only where it fits; (2) seat · generation · state (working/idle/waiting) · native id, short · wake mode;
     (3) timer — budget or wake time, time left (the chess clock; display only), or `no timer`. Every value shows its
     age. Every unknown the reader met is shown in the contract's words, before the values it affects.
   - Reads its own width **each render** (a resize re-renders); strips escape and control characters from every
     record value; stdin `/dev/null`; redraws in place without scrolling.
   - **Exits** when the reader says `pane absent` for the CLI's pane (the seat's CLI is gone) or `rebound` (the
     generation it was started with is no longer current). Shows `tmux call failed` and keeps going (one failure is not
     an exit). Never sends keys, never wakes anything, writes nothing.
2. **Kit** — `toolbox/seatrec/kit/`, for the tmux test server only:
   - Every script names its server: `-L sandbox-server` by default; `SEATREC_TMUX_SOCKET=<path>` overrides it for tests
     (`-S`). Every script checks its target before each change and changes only its own session's panes and windows —
     nothing server-wide, never `kill-server`, never a session it did not make, never `sandbox-terwor`.
   - `start-claude.sh <seat> <pane>` — run **inside** the target test pane: refuses unless `$TMUX_PANE` is that pane on
     the named server and its **window** is the expected one (kit fix: check the window, not the session name);
     `stty sane` first (kit fix); `seatrec.py bind <seat> --socket … --pane … --cli claude` while the CLI is not yet
     running; renders the sample settings (below) into a private run folder outside Git; then `exec claude --settings
     <rendered> --model sonnet --effort low`, so the CLI is the pane's `pane_pid`.
   - The sample settings template: `statusLine` → a kit wrapper that runs `seatrec_write.py statusline --refresh <R>`
     **in the foreground** with the same stdin, then prints a short display line; `refreshInterval` **equal to R**;
     hooks `UserPromptSubmit`→working, `Stop`→idle, `PermissionRequest`→waiting, `PostToolUse`→working, each calling
     `seatrec_write.py hook <state>` in the foreground. Absolute paths are filled in at render time from the worktree
     the kit runs from; the template in Git carries no personal path.
   - `layout.sh <seat> <claude-pane>` — splits a relay pane of three rows under the Claude pane running `relay.py <seat>
     --expect-gen <current>`; any resize comes **before** `window-size` is unset (kit fix); records everything it made
     in the run folder.
   - `teardown.sh` — undoes exactly what the record lists, and **clears the `@seat_*` pane options** it or the bind set
     (kit fix). Never a session, never `kill-server`.
   - The owned part for the sample seat is the roster maintainer's (the head) — the kit does not write it.
3. **Out of scope:** a relay pane under Codex, a pane title or notice row, a roster listing, an overview window, any
   change to `seatrec.py`/`seatrec_write.py`, anything outside the `owns:` list.

## Tests (required; `python3 -m unittest discover toolbox/seatrec/tests` from the worktree root, all passing — piece 1's included)

- rendering from fixture records at two widths (e.g. 50 and 120 columns): never more than three rows, no row wider
  than the width, the unknown words present and exact, escapes in record values stripped, ages shown;
- on a private tmux server: the relay exits when the CLI pane is killed and on `rebound`; survives one `tmux call
  failed`; never calls `send-keys` (a logging fake tmux proves it); re-renders after a resize to the new width;
- the kit on a private server (`SEATREC_TMUX_SOCKET`): `start-claude.sh` refuses a wrong pane and a wrong window, binds
  before the CLI (a stand-in CLI as piece 1's tests use), and the rendered settings carry absolute paths and
  `refreshInterval` == `--refresh`; a publication through the kit's status-line wrapper from that stand-in is
  **accepted** (foreground, ancestry holds); `layout.sh` then `teardown.sh` leaves the pane options and panes as they
  were before, `@seat_*` included.

## Rails (for your whole task, and for any child you spawn)

- Edit only the `owns:` list inside `/home/hruzam/unikuklatrix/nablarva.wt/seatrec`, and write the one handoff file.
  Never the shared `core` checkout otherwise, `~/ia-sync`, `~/.claude`, `~/.codex`, or `~/.local/state` outside a
  test's temp dir.
- tmux: only private servers your tests create. **Never run the kit against the real test server** (`-L
  sandbox-server`) — that is the witnessed run's, later. Never the default server.
- Never start a real `claude` or `codex`; stand-ins only.
- No git writes. Never read or list `.majkee/` or `.hlm/`. The remote is public: synthetic values only.
- At most one child of your own (delta). A refused action is reported back, never worked around.

## Handoff (at the path above; short)

Files built, the commands as built, the test command and its last lines, every departure from "Fixed by the head" and
why, what you think the head got wrong, and the exact steps the witnessed run will need (start, layout, the owned
part's `state-set` lines, teardown) as you would hand them to someone else.
