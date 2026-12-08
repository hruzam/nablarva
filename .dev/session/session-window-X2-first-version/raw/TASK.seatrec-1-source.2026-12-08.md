---
kind: TASK — build piece 1 of 2 (the source); for one implementing child of lead.seswin
by: lead.seswin · 2026-12-08 · revised on the buddy's opposition (_bus/13.audit-seswin.return.md, REVISE, 8 points, all taken)
worktree: /home/hruzam/unikuklatrix/nablarva.wt/seatrec (branch seatrec, at 72aa950) — the ONLY tree you edit
owns: toolbox/seatrec/ in that worktree — plus the one handoff file below, which you may write
handoff: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/HANDOFF.seatrec-1-source.md
next: piece 2 (the relay pane under Claude and the launcher kit) reads your reader; an assay that did not write this
  checks it from this task and your evidence, not from your account
---

# seatrec piece 1 — the seat record's writer, reader and Claude glue

**One sentence.** Build `toolbox/seatrec/`: the serialized writer of the seat record's two parts, the bind that starts a
generation, the owned-part setter, the reader that says which "unknown" it met, and the Claude glue (status-line
publisher and state hooks) — against the FINAL contract, with tests.

## Read first (in this order; nothing else is needed)

1. The contract — the law of this task: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`
2. Field names: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/raw/fields.2026-12-07.md`
   (section "Fields" only — the Claude column says which status-line JSON key carries what)
3. The trial kit, as a starting point, not the product:
   `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/res/sample-scripts/` —
   `README.md`, `statusline-tee.sh`, `pane-state.sh`, `state-set.sh`, `claude-sample.settings.json`
4. Test convention: `toolbox/panewake/tests/test_panewake.py` (lines 1–30) — every tmux call in a test goes to a
   private server, `-S` a socket in a temp dir.

## Fixed by the head (do not redesign; flag in your handoff if you think one is wrong)

1. **Two files, one writer implementation.**
   - `toolbox/seatrec/seatrec_write.py` — the serialized writer and the Claude glue entry point. **Self-contained**:
     Python 3 stdlib only, plus the `tmux` binary; imports nothing from the toolbox. The ia-sync merge candidate will
     later carry it as a deployed copy (everyday Claude may call deployed copies only, never a path into a nablarva
     checkout); it must work copied alone to any directory. State its dependencies at the top of the file.
   - `toolbox/seatrec/seatrec.py` — the toolbox CLI (bind, state-set, read); imports `seatrec_write` for every write.
   - `README.md` and `tests/` beside them.
2. **Storage.** `~/.local/state/nablarva/seats/<seat>.runtime` and `<seat>.owned`, JSON, mode 0600, directory 0700.
   `SEATREC_STATE_DIR` overrides the directory (tests always set it). Never in Git.
3. **Serialized merge write** (contract §2): one lock per seat (e.g. `flock` on `<seat>.lock`), read the current part,
   change only the fields this publication observed — each `{"value": …, "at": <epoch seconds>, "source":
   "<producer>"}` — write a temp file in the same directory, fsync, `os.replace`. A field absent from the input is
   left as it was; **never fabricate** a value or a fresh time for it. Racing producers must both survive.
4. **Bounded, silent glue.** The lock is taken with a bounded wait (≤ 200 ms, then give up); every `tmux` call has a
   timeout (≤ 500 ms). On any failure the glue writes nothing, prints nothing and exits 0. The toolbox CLI may wait
   longer but never forever. Median glue time well under 100 ms on this host — measure and report it.
5. **Bind is the roster maintainer's act** (in this version done by the group's launcher on the maintainer's behalf):
   `seatrec.py bind <seat> --socket <path> --pane <%id> --cli claude|codex`.
   - **Refuses** when the pane's current command already is that CLI: a binding is made before the CLI starts. The
     launcher then `exec`s the CLI in that pane, so the CLI's pid is the pane's `pane_pid`.
   - New generation = previous + 1 (1 if none), `bound_at`; the previous one recorded as `prev_generation` with
     `retired_at`. Written into **both** parts — the owned part is created here if absent (bind is a maintainer
     write) — with the owned part's **checked binding**: `binding.host` `binding.socket` `binding.pane`
     `binding.pane_pid` `binding.cli`, each with its time. The runtime part keeps the header (seat, generation,
     `bound_at`, `prev_generation`, `retired_at`, `pane_pid`) and **no field of the retired generation**.
   - In the owned part, bind **clears** everything that belonged to the old incarnation — `carrier.*`,
     `binding.native_id`, `binding.checked_at` — and **keeps** the assignment fields (`caption.*`, `task`,
     `msg_state`, `wake_mode`, `timer_*`, `deferral`) with their original times. Nothing retired comes back.
   - Sets the pane options `@seat_name` and `@seat_generation` on that pane on that server.
6. **The glue learns name and generation from its own pane** — `$TMUX` gives the socket (first comma field),
   `$TMUX_PANE` the pane; one `tmux -S <socket> display-message -p -t $TMUX_PANE '#{@seat_name}\t#{@seat_generation}'`.
   **No name → no file, no output, exit 0** (contract §2). Not in tmux → same.
7. **A publication belongs to its incarnation.** The writer accepts a runtime publication only when (a) its generation
   is the part's current one, and (b) the publishing process has the bound `pane_pid` among its ancestors (walk
   `/proc/<pid>/stat` parents, bounded depth). Anything else is rejected whole: no change, exit 0 for the glue, a
   reason on stderr only with `--verbose`.
8. **Native session id pinning.** The first accepted publication in a generation pins that generation's native session
   id (whole). A later publication carrying a different id is **rejected whole** — none of its fields merge — and
   latches `identity_conflict` (the seen id and its time) in the runtime part. The latch clears **only** on a new
   bind; a later publication with the original id does not clear it. (A `/clear` or a resume in place is a new
   incarnation: the seat reads `identity unconfirmed` until its launcher restarts and rebinds it — a stated limit.)
9. **Glue entry points**, both `seatrec_write.py` subcommands, silent, always exit 0, never block the CLI:
   - `statusline --refresh <seconds>` — reads Claude's status-line JSON on stdin; publishes the runtime fields it
     observed (host, socket, pane, session id whole, working directory, model, effort, context used / full window —
     both figures if present, per the field list); records producer `statusline` with the **declared refresh** given.
     Prints nothing — the existing status-line script keeps its own output; the candidate calls this beside it.
   - `hook <working|idle|waiting>` — reads the hook JSON on stdin (`session_id`); publishes `state` with source
     `hook:<event>`; producer `hook` declares refresh `event` (never goes silent by age).
10. **Owned part setter** (contract §2, §6b, §8): `seatrec.py state-set <seat> key=value …`, through the same writer.
    Keys: `binding.native_id` `binding.checked_at` (the maintainer's checked id — the reader's fallback where no
    runtime part exists, e.g. a Codex seat); `carrier.kind` `carrier.target` `carrier.scope` `carrier.provenance`
    (`declared`|`demonstrated`) `carrier.evidence` (a path) `carrier.checked_at`; `caption.job` `caption.ask_me_for`
    `caption.assignment`; `task`; `msg_state` (queued|accepted|awaiting-operator|completed|unknown); `wake_mode`
    (reactive|manual); `timer_kind` (budget|wake|none) `timer_until` (epoch, `+30m`, `+90s`); `deferral`. Unknown keys or
    bad values write nothing. It **refuses** when no owned part exists (bind first) and when the caller's own pane
    carries `@seat_name` equal to `<seat>` (a seat never writes its own owned part).
11. **Reader** — `seatrec.py read <seat> [--expect-gen N] [--json]`: finds the seat by name only (never by pane id);
    reads the runtime part, else the owned part's checked binding; checks liveness **from the process** — the pane
    exists on the recorded socket and its `pane_current_command` is the recorded CLI — never from the record's age.
    Prints each field with value, age and source, and every unknown it met in the contract's words exactly:
    `pane absent` · `tmux call failed` (with the failed stage and tmux's own text, not parsed) · `glue silent` ·
    `runtime unavailable` · `identity unconfirmed` (no checked binding, a latched `identity_conflict`, or no owned
    part) · `unnamed` · `rebound` (`--expect-gen` differs from the current generation). **Freshness is per producer,
    with no grace of yours**: a field is `glue silent` when older than its own producer's declared refresh (contract
    §5); a fresh hook never makes old status-line fields fresh. A "last seen" line prints its age and producer and is
    never called live. Exit codes documented in the README. The reader prints **no** readiness word (pane-look's,
    later).
12. **Out of scope:** the relay pane, layout, start and teardown scripts (piece 2); a Codex runtime producer; any
    roster listing; anything outside `toolbox/seatrec/`.

## Tests (required; `python3 -m unittest discover toolbox/seatrec/tests` from the worktree root, all passing)

Invariants, not only reachability:
- merge keeps both producers' fields under a real concurrent race (many processes); a torn file is never observed;
  an absent input field is never written or re-timed;
- concurrent bind and publication: no accepted publication mixes generations; no retired field or carrier survives a
  bind; a reader racing a bind sees one whole generation;
- an old producer publishing after a rebind — before the new producer's first publication — is rejected (generation or
  ancestry), and does not pin;
- `bind` refuses a pane already running the CLI; bind increments, retires, sets both pane options (private tmux server);
- session-id conflict: the payload is rejected whole, the latch holds, a later original-id publication does not clear
  it, a new bind does;
- bounded waits: a held lock and a hung `tmux` (a fake on PATH that sleeps) — the glue returns 0 under an elapsed-time
  ceiling you assert;
- no `@seat_name` → no file; `state-set` refuses its own seat, a missing owned part, and bad input;
- each of the seven unknown words reachable and printed exactly; freshness at the declared-refresh boundary (just
  inside, just past); a fresh hook does not refresh status-line fields; liveness from the process (a pane running
  something else, a killed pane) on a private tmux server; `--expect-gen` → `rebound`;
- `seatrec_write.py` copied alone to a temp dir still runs its glue entry points.

## Rails (for your whole task, and for any child you spawn)

- Edit only `toolbox/seatrec/` inside `/home/hruzam/unikuklatrix/nablarva.wt/seatrec`, and write the one handoff file
  named above. Never edit the shared `core` checkout otherwise, `~/ia-sync`, `~/.claude`, `~/.codex`, or anything in
  `~/.local/state` outside a test's temp dir.
- tmux: only private servers your tests create (`-S` a socket in a temp dir; `kill-server` only on that socket).
  Never the default server, never `-L sandbox-server`, never `sandbox-terwor`.
- No git commit, push, branch or worktree command — the head commissions commits. `git status`/`git diff` read-only is fine.
- Never read or list `.majkee/` or `.hlm/`. The remote is public: no personal paths, ids, transcripts or captures in
  code, tests or fixtures (synthetic values only).
- At most one child of your own (delta), and only for a surgical subtask; the group's limit is three concurrent.
- A refused action is reported back, never worked around.

## Handoff (write it at the path above; short)

What you built (files), the CLI as built, the tests and their result (the command and its last lines), the measured
glue time, every place you departed from "Fixed by the head" and why, and anything you think the head got wrong.
