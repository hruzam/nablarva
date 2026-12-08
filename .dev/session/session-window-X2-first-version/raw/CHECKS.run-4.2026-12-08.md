---
kind: CHECKS — predeclared before run 4, a focused run (Majkee: "Short run 4, then gate", raw/decision.majkee.run-4.2026-12-08.md)
by: lead.seswin · 2026-12-08 · derived from raw/CHECKS.run-3.2026-12-08.md (its rules, numbers and evidence conventions hold)
subject: seatrec at b1bf15e (after 84f3f11: the sample starts in the asking mode; state-set writes a carrier whole with `carrier.checked_at`; a nested CLI does not latch the seat)
release: as run 3 (X1 R1–R3; raw/decision.majkee.run-release.2026-12-08.md); Claude sample %1 only; nothing typed into Codex
evidence: private — ~/.cache/nablarva/seswin/run-4/evidence/<id>/; state ~/.cache/nablarva/seswin/run-4/state; tee …/run-4/tee
witness: audit.seswin — judges every row from raw evidence before the runner's account
numbers: R = 5 s; declared refresh 10 s; relay interval 2 s
---

# What run 4 settles, and what it does not repeat

It closes run 3's open rows only: C4 (waiting, live), C11 (liveness from the process with a young record, and the relay's
display and exit), and the carrier's checked time (contract §8). Everything else stands on run 3's witnessed rows
(raw/WITNESS.run-3.md) and is not repeated, except C0, CT, C1, C2, C14 and C15 as the frame of this run.

# Order

C0 → CT → C1 → C2 → layout → C4 → C13′ → C11 → C14 → C15.

# Checks

| id | claim (contract §) | evidence saved | pass when |
|---|---|---|---|
| C0 | the start is clean | as run 3's C0; plus `%1` on a plain shell and run 3's Codex still running in `%0` | worktree clean at the named commit; listing as expected; fingerprints recorded |
| CT | the suite at the run's commit | as run 3's CT | all pass, including the two new tests (asking mode in the start; carrier refused without `carrier.checked_at`) |
| C1 | bind before start, in the asking mode | the start receipt (checks → bind with generation → the permission mode line → cli path and version → exec); the CLI's argv from `/proc/<pid>/cmdline` | bind before exec; the CLI runs with `--permission-mode manual` |
| C2 | the status line publishes | the tee; two runtime snapshots at least 2R apart | values match the raw input; times advance |
| C4 | waiting (§2, §5) | X1's fixed line pointing at a `ping.md` copy in a fresh `mktemp -d /tmp/swk-c4.XXXX`; capture of the permission dialog; snapshots before, during and after the answer (allow this one read only); the tee's hook inputs; the folder removed after | `state` = waiting, source the permission-request hook, while the dialog shows; working after the answer (the post-tool hook); idle after the turn (the stop hook). If no dialog shows even in the asking mode, C4 is NOT RUN with that evidence |
| C13′ | a Codex seat's carrier carries its checked time (§8) | run 3's live Codex seat in run 3's state dir (`SEATREC_STATE_DIR=…/run-3/state`), generation as recorded there: one `state-set --expect-gen <g>` with the carrier keys but no `carrier.checked_at` (both parts copied before and after); then the same with `carrier.checked_at`; the reader | the first is refused and both parts are byte-identical; the second writes the carrier with `carrier.checked_at`; the reader says `runtime unavailable`, liveness from the process; nothing typed into `%0`; no runtime file |
| C11 | liveness from the process with a young record (§5), and the relay's display and exit | the relay laid out and showing generation 1; wait until the tee shows a new status-line input and the runtime part's newest status-line `at` advanced; then pane-look and `/exit` at once; read `pane_dead` every 0.2 s; the reader **immediately** on the first dead read; relay captures every 0.5 s until it exits | the reader says `pane absent` with `pane dead` while the newest status-line field is younger than 10 s; the relay shows `pane absent` and exits |
| C14 | teardown restores | `respawn.sh`, `teardown.sh`; the listing, both panes' options, window sizes | as run 3's C14 |
| C15 | the fingerprinted scope did not move | as run 3's C15 | as run 3's C15 |
