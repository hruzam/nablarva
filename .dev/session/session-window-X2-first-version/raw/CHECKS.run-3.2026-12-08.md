---
kind: CHECKS — predeclared before run 3 (RUNBOOK step 3); written by the head, run by a child, judged by a non-author witness
by: lead.seswin · 2026-12-08 · derived from raw/CHECKS.run-1.2026-12-08.md (run 2 was judged against that file, unchanged); C3, C4, C11–C14 revised on run 2's witness (raw/WITNESS.run-2.md)
subject: seatrec at a named commit, from a run worktree (supervisor-nabl makes it); kit steps per raw/HANDOFF.seatrec-2-relay.md
release: Majkee's standing developer loop within sheet 2's R1 (X1 raw/decision.majkee.release.2026-12-07.md, R1–R3) plus
  this run's release beyond it (raw/decision.majkee.run-release.2026-12-08.md)
evidence: private, outside Git — ~/.cache/nablarva/seswin/run-1/ (captures, record snapshots, the producers' raw inputs,
  listings, timings); the run's state dir is ~/.cache/nablarva/seswin/run-1/state (SEATREC_STATE_DIR), never the real
  seats dir; the producers' raw inputs go to ~/.cache/nablarva/seswin/run-1/tee (the kit's tee option)
rerun: run 3, at the commit that fixes run 2's code findings (a Codex bind writes the owned part only; the kit leaves no
  bytecode, records and restores its own binds, unsets NO_COLOR); the run folder is ~/.cache/nablarva/seswin/run-3 —
  read every `run-1` path below as `run-3`; before C0, Step 0 ends run 2's Codex sample by one SIGTERM
  (raw/decision.majkee.end-codex.2026-12-08.md)
witness: audit.seswin (wrote none of the code under test) — judges every row from raw evidence before reading the runner's
  account; the rows that go into Git carry no ids, captures or transcripts
numbers: R (the status line's refreshInterval) = 5 s; the declared refresh = 10 s; the relay's interval = 2 s; widths
  W1 = 70 and W2 = 120 columns; the timer tolerance = ±(relay interval + 1 s) = ±3 s
---

# Rules of the run

- Every tmux command names `-L sandbox-server` and checks its target first. Only session `sandbox`, its panes `%0`
  (codex-sample), `%1` (claude-sample) and the relay pane the kit makes. Never `sandbox-terwor`, never server-wide,
  never `kill-server`, never the usual tmux server.
- Every send into `%1` comes after pane-look's full check (`~/.germline/programs/pane-look/checklist.md`), never a bare
  Enter. Into `%0` only the Codex start command and its trust answer.
- **A width is a width only when read back** (e55): after any resize, read the relay pane's own `#{pane_width}` until it
  equals the target, with a bounded number of reads, then capture, then read the width once more; the capture counts
  only between two matching read-backs. No sleeps as proof.
- Each check's evidence is saved under its id before the next check starts (in the order above), each item with its UTC time to the
  millisecond. Record snapshots are copies of both part files, not the reader's output alone.
- A failed check is recorded and the run continues where the next check does not depend on it; a dependent check is
  `NOT RUN` with the reason. Nothing is fixed during the run.
- "Nothing outside moved" (C15) claims only what C0 and C15 fingerprint — nothing wider.
- **Each sample starts in its X1 scratch folder, never in a Git work tree**: before `exec …/start-claude.sh`, `cd
  ~/.cache/nablarva/session-window/sample-claude` (its trust entry is kept for this run, ledger); the Codex start in
  `%0` is `cd ~/.cache/nablarva/session-window/sample-codex`, then `stty sane` (the ledger's `%0` terminal duty, the X2
  head's), then `codex --no-daemon --disable hooks`. C1 saves the CLI's working folder (`/proc/<pid>/cwd`).

# Order of the run

C0 → CT → C1 → C2 → C3 → C4 → C5 → C6 → C7 → C8 (first pass) → C9 → C10 → C8 (second pass) → C12 (its `/exit`,
respawn, start, layout, probes) → C13 → C11 (the final `/exit`, on generation 2's fresh record) → C14 → C15.
C11 moved after C12 so its record is young: after C10 the `/clear` latch stops publications by design.

# Checks — claim · evidence the witness needs · pass when

| id | claim (contract §) | evidence saved | pass when |
|---|---|---|---|
| C0 | the start is clean | date, versions (claude, codex, tmux); run worktree `git status` + HEAD; test-server listing with each pane's `@seat_*`, `remain-on-exit`, window sizes and `window-size`; the real seats dir listing; **fingerprints**: sha256 of `~/.claude/settings.json`, `~/.claude/hooks/statusline.sh`, and of every tracked file's state in `~/ia-sync` (`git -C ~/ia-sync status --porcelain` + HEAD + `git diff | sha256sum`); the trust entries for the two sample folders — present or absent, value only — in `~/.claude.json` and `~/.codex/config.toml` | worktree clean at the named commit; the listing shows the four plain panes; every fingerprint recorded |
| CT | the suite holds at the run's commit — the evidence for what the run cannot reach live | `python3 -m unittest discover toolbox/seatrec/tests -v` in the run worktree: the commit, the full raw output | all pass; the output names the tests for: per-field freshness at the declared-refresh boundary with a live process and a fresh hook (a stale status-line field reads `glue silent` while `state` stays fresh); the concurrent-merge race with distinguishable inputs (no lost update); a retired-generation and an orphan publication rejected; `tmux call failed` |
| C1 | bind before start (§4) | the kit's start receipt (ordered, timed lines: target checks passed → bind result with its generation → the exec line); record snapshots between the receipt's bind line and Claude's first draw; `@seat_name`, `@seat_generation`, `pane_pid`, `pane_current_command` of `%1`; the process chain from a status-line publisher to `pane_pid` (`ps -o pid,ppid,comm` read during a render) | the receipt orders bind before exec; generation 1 in both parts with `binding.*` and `pane_pid`; pane options set; the CLI's pid is the bound `pane_pid`, and the publisher descends from it |
| C2 | the real CLI's status line publishes (§2) — the live ancestry risk | the tee'd raw status-line inputs; the runtime part after the first render; two snapshots at least 2R apart while idle | every runtime field equals the value in the latest raw input before its `at` — the whole native id, host, socket, pane, cwd, model, effort, context used and full window — each with source `statusline` and a time; times advance while idle |
| C3 | the hooks publish working and idle (§2) | the fixed line from X1 (`[probe c3] from lead.seswin -> read <claude sample folder>/ping.md ; ack: one word`, its folder `~/.cache/nablarva/session-window/sample-claude`); the tee'd raw hook inputs; snapshots during and after | `state` = working, source the submit hook, during the turn; idle, source the stop hook, after; status-line fields still present |
| C4 | waiting (§2, §5) | the same fixed line pointing at a `ping.md` (same text as the sample's) in a fresh `mktemp -d /tmp/swk-c4.XXXX` folder — outside his allowed reads, as X1's H2; capture of the permission dialog; snapshots before and after the answer (allow this one read only); the folder removed after | `state` = waiting while the dialog shows; working after the answer; idle after the turn. If his auto mode approves without a dialog, C4 is NOT RUN with that evidence — nothing else is tried |
| C5 | serialized merge under the real CLI (§2) | snapshots in a tight loop across C3–C4, with the tee'd inputs of both producers | every snapshot parses; for every field, its value and `at` never go back to an older producer input than the previous snapshot showed (no lost update, no stale overwrite); the deterministic overlap proof is CT's race test |
| C6 | the owned part is the maintainer's (§2, §4) | the head's `state-set` lines with `--expect-gen 1` (task, message state, wake mode, caption job, a budget timer, the declared carrier); the reader's output; one `state-set --expect-gen 2` | the reader shows each owned field with its age; the wrong-generation write is refused and both parts are byte-identical before and after it |
| C7 | the relay pane renders the record (first consumer) | layout; the timer's deadline from the owned part; at least two relay captures a minute apart, each bracketed by a record snapshot just before and just after, with times | at most three rows; values match the bracketing snapshots; the shown time left equals deadline − capture time within ±3 s; no readiness word |
| C8 | two widths (X1, e55) | at W1 = 70 and W2 = 120: the resize command, the read-backs, the capture between matching read-backs — once with the seat live (after C7) and once with `identity unconfirmed` showing (after C10) | at both widths and both times: ≤ 3 rows, none wider than the read-back width; in the second pass the words `identity unconfirmed` appear whole at both widths |
| C9 | reader words on a live seat (§5) | `read` with no flag, `--expect-gen 1`, `--expect-gen 0` | no unknown on the live seat; `rebound` for the wrong generation |
| C10 | `/clear` is a new incarnation (§4) | the record before and after `/clear`; the tee'd input after; the reader; the relay capture | the pinned `native_id` unchanged; the conflict latched with the new id from the input; reader and relay say `identity unconfirmed` |
| C11 | liveness from the process (§5) — at the final `/exit`, generation 2 | `/exit`; the pane's state (`pane_dead` 1, kept by `remain-on-exit`); the reader; relay captures until it exits; the newest status-line field's `at` and the time of the reader's verdict | reader says `pane absent` with the detail `pane dead` while that newest field is younger than the declared refresh (10 s); the relay shows it, then exits |
| C12 | rebinding (§4) | `/exit`; `respawn.sh`; the new `pane_pid`; the start again (its receipt); both parts after; reader `--expect-gen 1`; layout again; **(a)** a forged generation-1 publication from the runner's shell (`TMUX_PANE=%1`, the server's socket, a synthetic old id) — both parts before and after; **(b) the live retirement probe**: with the generation-2 CLI running, set `%1`'s pane option `@seat_generation` to 1, read the tee and the runtime part until the tee shows at least two new status-line inputs, then set it back to 2 and read until the runtime part advances | generation 2 with `prev_generation` 1 and `retired_at`; no generation-1 runtime field; carrier and `binding.native_id` cleared, caption and task kept; `rebound` for 1; the new relay renders generation 2; (a) changes neither part; (b) while the pane says 1, new inputs arrive and no runtime field's `at` advances; after it says 2 again, the fields advance |
| C13 | a Codex seat is owned-only (§8) | Step 0's end of run 2's Codex; `stty sane`; `kit/bind.sh codex-sample %0 --cli codex` before the start; the start `env -u NO_COLOR codex --no-daemon --disable hooks` in `~/.cache/nablarva/session-window/sample-codex`; its trust answer if asked; its footer; the head's `state-set --expect-gen <g>` of `binding.native_id` (the whole thread id from the footer), `binding.checked_at`, and the carrier `carrier.kind=codex-queue carrier.target=<that thread id> carrier.scope=thread carrier.provenance=declared`; the reader; the state dir listing | the reader says `runtime unavailable`, not `pane absent` and not `glue silent`; liveness from the process (`codex`); no `codex-sample.runtime` file; the owned carrier names the Codex queue (contract §3) |
| C14 | teardown restores (kit fixes) | in this order: C11's final `/exit`, `respawn.sh` (the pane back to a shell, so the window stays), `teardown.sh`; then the listing, both panes' options, window sizes read back | the relay pane gone; window `claude-sample` kept with `%1` on a plain shell; options (`@seat_*` included, on `%1` and `%0`) and window sizes as in C0; the Codex sample left running for Majkee |
| C15 | the fingerprinted scope did not move | the same fingerprints as C0; the list of trust entries and of every change outside the run folder, for Majkee to keep or remove (X1 release, R2–R3 reading) | every C0 fingerprint unchanged, or each difference named and explained (a trust entry the run needed); the real seats dir unchanged; no new file in either Git tree |

# NOT RUN live, by design (said at the gate)

- `glue silent` on the real CLI and `tmux call failed` live — CT carries them, at the run's commit.
- More than one Claude seat; a grouped terminal; a Codex runtime producer; anything cross-host.
