PASS
Assay of seatrec piece 2 (relay, kit) and piece 1 Revisions 2-3 · worktree nablarva.wt/seatrec · tmux 3.7c · private -S server only · SEATREC_STATE_DIR in my temp dir throughout. 31 items.

Ran: `python3 -m unittest discover toolbox/seatrec/tests` -> Ran 71 tests, OK (43.7 s). Then my own probes (below), stand-in `claude` only.

## Checklist and probes
1. Full suite: PASS - 71 tests OK.
2. Relay sends no keys, writes no file: PASS - fake tmux logging wrapper over a 6 s run: 12 calls, all `list-panes -a -F`; zero send-keys; state dir (find, mtime, size) identical before/after; grep finds no send-keys in relay.py/seatrec.py/kit.
3. Width: PASS - render_rows on a real reader report at widths 1..129: no row wider, at most 3 rows. Row 2 leads with unknown words ("glue silent · alpha gen…" at 24; "glue silent…" at 12).
4. Hostile values: PASS - CSI, OSC, C1 CSI, NUL, bidi override stripped; CJK counted double and cut at exactly 30/60.
5. Resize re-render: PASS - on the private server, 100 -> 40 -> 24 columns, row cut with "…" each time, no scroll.
6. `pane absent` x2 then live does not exit; x3 exits 0: PASS - fake tmux sequences A,A,L,L,A,A,L,A,A,A -> exit after read 10; A,A,A -> exit after read 3.
7. `tmux call failed` survived: PASS - L,F,L,L,A,A,A ran to read 7.
8. `rebound` exits at once: PASS - expect-gen 5 vs record 1: rc 3 after 1 read.
9. Kit refuses outside pane/window: PASS - start-claude.sh asked for %0 from %0-in-wrong-name ("this is pane %0, not %1") and run in window `other` ("not window claude-sample"); layout.sh and respawn.sh refuse pane %1 (window other). Receipt shows the refusals. Nothing written to state on refusal; refusal handed the pane back to a shell.
10. Nothing server-wide: PASS - grep: no kill-server/kill-session/new-session/set -g/-s; tmux verbs used: display-message, has-session, kill-pane, list-panes, list-windows, resize-pane/-window, respawn-pane, set-option, show-options, split-window; every call via T (names -S).
11. layout -> teardown restores: PASS - pane options, window options, window size 100x24, panes, `remain-on-exit` all equal the snapshot taken before start (empty pane options; I resized the window to 60 between, teardown resized back first, then unset window-size; @seat_* unset, remain-on-exit unset). Second layout refused while a relay pane is on record.
12. layout.sh resizes nothing, sets remain-on-exit on Claude pane, relay pane is 3 rows with `--expect-gen` current: PASS.
13. respawn.sh refuses live pane: PASS ("not dead"); refuses unrecorded: PASS (`beta %0`); other window: PASS.
14. exit -> respawn -> start: PASS - generation 2; `read --expect-gen 1` prints `rebound`, rc 3; `--expect-gen 2` has no rebound.
15. Rev 3, dead pane kept by remain-on-exit: PASS - reader says `pane absent: pane dead: ...`; `bind` refused ("pane dead ... respawn it first", rc 1); glue run from the dead pane wrote nothing (`pane dead: %0`, runtime mtime unchanged); relay exited by itself.
16. 5-column pane row rejected: PASS - awk-trimmed list-panes -> `pane absent`, not live.
17. Rev 2, malformed part file: PASS - `{not json`, `[1,2]`, non-UTF-8 each gave ONE line `nothing written: unreadable part <file>: ...`, rc 2, no traceback, from both `bind` and `state-set`.
18. Rendered settings: PASS - absolute paths, refreshInterval 30, glue `--refresh` 60 (2R), every glue call foreground (no `&`), `env SEATREC_STATE_DIR=...` in statusline and all four hooks; settings file 0600; template carries no personal path.
19. Publication through the wrapper from the stand-in: PASS - accepted, landed only in my state dir (model, ctx, native id, pane); display line printed; rc 0.
20. Tee unset writes nothing: PASS - tee dir stayed empty; bytes the glue received identical (cmp) incl. 0xff, NUL, no trailing newline.
21. Tee set: PASS - one JSON line per input, UTC ms, producer, args, raw exact (round-trips to the original bytes); dir 0700, file 0600; glue still received identical bytes.
22. Receipt order: PASS - begin -> checks passed -> bind (rc 0, generation 1) -> exec; restart appended a block with generation 2; refusal is last line of its block.
23. Receipt before bind in kit.made: PASS - `bound` and `seatopt` lines recorded before the bind.
24. Statusline wrapper exits 0 / foreground / ancestry holds: PASS (item 19).
25. Hook states: PASS - hook working/idle published via glue and via tee.py, relay showed working/idle.
26. start-claude.sh binds before CLI: PASS - pane showed @seat_name/@seat_generation, bind line in receipt precedes exec; CLI is the pane's own process (args: --settings <run>/alpha.settings.json --model sonnet --effort low).
27. Relay owned-part rendering (task, msg, caption job where fits, timer with time left, ages): PASS (output lines seen).
28. `timer_until=+30m` in the handoff's run steps: PASS - accepted.
29. Real seats dir: PASS - `ls -la --time-style=full-iso` identical before and after (empty, same mtime).
30. Piece 1 diff since deff84d is what Rev 2-3 say (pane_dead in reader, bind, glue pane_seat; 6-column row): PASS.
31. Handoff steps claims checked against my runs (respawn, layout again, teardown with relay gone): PASS.

## Where the handoffs overstate
- Piece-2 handoff body still shows "Ran 62 tests" and the first "Steps" / `relay.dead_check` text; Revisions 1-2 replace them. Read only the latest revision. Not a code defect.
- Piece-2 handoff "Rev 2 (c): the two comment lines are now false": the comment was since edited by the head and now reads right; the `if len(row) == 6` guard after it is still always true (harmless dead condition, seatrec.py ~254).
- Piece-2 handoff says it removed `__pycache__` folders; they are back after every run (my suite run recreated untracked `toolbox/seatrec/__pycache__/` and `tests/__pycache__/` in the worktree - my doing, python writes them, I did not delete anything).

## Defects the head should know, strongest first
1. (Mine, rail slip, disclosed) On my first attempt a pane shell rc rewrote PATH, so start-claude.sh's `exec claude` started the REAL claude, which stopped at the folder-trust dialog; I did not answer, and killed it at once. It used my temp settings file; real seats dir untouched (item 29). The kit trusts PATH for `claude` and does not print which binary it resolved; the receipt's exec line has "claude" only, not the resolved path. For the witnessed run, a pane shell whose rc changes PATH is a hazard only for stand-ins, not for the real run.
2. Row 2 can cut an unknown word at narrow widths (12-column pane: `glue silent…`); at 3 stacked unknowns a pane under ~50 columns hides the seat name. Task criterion is "survive the cut" at the leading position - holds; but the second and third unknown words may be cut.
3. kit.made accumulates earlier-generation lines across a respawn/restart (winsize, paneopt recorded twice, seatopt with the earlier-generation "had=1" values); teardown unwinds them correctly last-first (verified) but the record is noisy and relies on that order.
4. The relay's `relay stopped: <word>` line shows only while the pane lives; with the pane closing on exit it is rarely visible.
5. `respawn.sh` on a pane in another window is refused for the window, so the "unrecorded pane" refusal was proven by seat name (`beta %0`), not by an unrecorded pane inside claude-sample.
