# queue — relay-X3-tests

`a plain work list in this bed's own rhythm (POINT / RETURN / STATUS) · head-owned · started 2026-12-01 00:05 UTC on Majkee's ask (explain file, from-majkee-01)`
`Until now the deferred work lived in STATUS lines and the head's memory. From here it lives in this file.`
`Line shape borrowed from the old /program-pulse skill (unused for a long time): [status] id · scope · owns · gate · intent · log. No Vara, no 0012 lifecycle.`

## dev side-quest — parked until the test loop ends (Majkee: "It can wait until end of test loop -> separate dev* side-quest")

- [parked] Q1 · relaytest/t0-match · owns: toolbox/relaytest/relaytest/{t1,live,t2,t2b,reporting}.py, toolbox/relaytest/tests/test_{t1,t1_live,t2_live,t2b_live}.py · gate: assay · a live test starts only on a passed T0 with the same full source hash and the same CLI versions; record which T0 opened the gate · log: raw/explain.t0-match.head.2026-11-30.md §6–9 + from-majkee-01 (B, strict hash + CLI versions)
- [parked] Q2 · relaytest/stale-menu-names · owns: toolbox/relaytest/tests/test_t2.py, toolbox/relaytest/tests/test_t2_live.py (serialize after Q1: shares test_t2_live.py) · gate: assay · test strings still name "Yes, just this once" (menu B): test_t2.py 1, test_t2_live.py 1; align them with the real menu A. The 2 hits in test_t2b_live.py may be deliberate wrong-label cases: check, don't assume · log: — (spec to write when issued)
- [parked] Q3 · relaytest/answer-after-read · owns: toolbox/relaytest/relaytest/tmux.py · gate: assay · if the read after the key fails, answer.json is not written and answered_once reads unknown although the key went; decide record-first or keep conservative · log: _bus/01.dev-trajectory.return.md "POINT 36" §6
- [parked] Q4 · relaytest/startup-helper · owns: (set when issued; serialize after Q1, it shares t1/t2/t2b) · gate: assay · one shared startup helper for T1/T2/T2b instead of three copies · log: — (spec to write when issued)
- [parked] Q5 · relaytest/ctrl-c · owns: toolbox/relaytest/relaytest/t2b.py · gate: assay · Majkee's Ctrl-C did not stop the waiting Claude-half run ("complete freeze", 2026-12-01 ~01:06 UTC); the run ended on its own 180 s menu deadline, cleanly. Find out which window had the key (launcher or read-only witness) and whether run.py takes SIGINT during the menu wait · log: STATUS 2026-12-01 01:0x lines, run 20261201T010307Z-cfa3bb20
- [parked] Q6 · relaytest/onboarding-preflight · owns: (set when issued) · gate: assay · before a Claude-half run, read only `hasCompletedOnboarding` from the sandbox login and refuse to start if it is not true, so a run is not spent on the first-run theme screen · log: run 20261201T010307Z-cfa3bb20 (screen: "Choose the text style")
- [parked] Q7 · relaytest/claude-footer-pin · owns: toolbox/relaytest/relaytest/tmux.py · gate: assay · pin Claude's closing line "Esc to cancel · Tab to amend" as its footer (last row, exactly once), like Codex's; and decide whether Claude's block should start at " Bash command" so the command box is inside the compared block · log: _bus/01.dev-trajectory.return.md "POINT 41" §6
- [parked] Q8 · relaytest/claude-tokens · owns: (set when issued; after Q1) · gate: assay · the Claude half reports tokens "unknown": token_usage reads only Codex rollouts; read Claude's own session record (usage fields only) · log: run 20261201T014610Z-91ebed39

## head — at closure (not kraken lines; kept here so none lives only in memory)

- [done] H1 · the T2b Claude half (witnessed): run 3 `20261201T014610Z-91ebed39` passed on every fact (runs 1–2 fail-safe: first-run screen; blinking bullet → POINT 41)
- [parked] H2 · audit2's one blind check, then the GO/STOP ask to Majkee
- [parked] H3 · the observations record (`.dev/observations/`, from CACHE.head.md's team-design notes). Include: this bed ran its deferred work from a plain queue.md; if that repeats in other beds, propose a two-vendor skill to Majkee (his offer, 2026-12-01)
- [parked] H4 · a sandbox-home cleanup-rule proposal (draft only; sandbox-home is never changed without Majkee). Include: the sandboxed Claude shows "4 MCP servers need authentication" (account-side connectors visible in the sandbox login, run 20261201T012453Z-530f4c79); the onboarding gap (Q6)
- [parked] H5 · offer `look.sh` and `panewake` to session-window-X1-surface (pointer only)
- [parked] H6 · bed commit at close (never ASK.majkee.md, CACHE.*.md, raw/roster.relay-X3.md)
