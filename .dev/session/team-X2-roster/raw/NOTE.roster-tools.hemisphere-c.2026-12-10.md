# NOTE — roster tools built, reviewed and deployed (2026-12-08..10)

`hemisphere-c (hemr) · roster line, after the closed gate · Majkee's asks in hemr's pane · pointers only`

| tool | home | what | reviews | commits |
|---|---|---|---|---|
| roster-input | `toolbox/roster-input/` | list every tmux server/session/pane → checklist → tick → roster substrate; live terminal table; HELPER.md for finishing a roster by hand | heml PASS (`_bus/44–48`), claude-seniorDev alignment (`_bus/45`), assay PASS | `1aaf3c1`, `90bd59c`, `2f221ea` |
| tmux-plan | `toolbox/tmux-plan/` | a ```tmux-plan block → strict check (dry run, planned tree) → apply with live `[i/N]`, receipts, started-seat and link guards | heml PASS (`_bus/50–53`), assay PASS | `90bd59c`, `2f221ea` |
| roster | `toolbox/roster/` | terminal front door: tree, list, open, export, new, check, apply, view | heml PASS (`_bus/51–53`), assay PASS | `90bd59c`, `e83cc4b` |

- **Deployed.** A zsh function `roster`, on home, office and monitor (ia-sync `f5b510f`, `zsh/ai/temple-roster.zsh`; Alt-k palette), by claude-seniorDev (`_bus/55`).
- **Office.** nablarva is at `e83cc4b`, and `roster tree` was verified there.
- **Kit rows.** `docs/team-kit.md` → `## Roster`.
- **Cleanup done with the tools' rules:**
  - Office: the dot-named `nablarva-docs` group.
  - Home, the helloWorld group: 4 stale views and 3 plain-zsh windows.
  - Home: `traj-home`, `vist` and its 7 views, `helper-utils-00-tmux`, and `germline`, the last including its attached views, on Majkee's word.
  - Kept for planned work: `seswin-B`, `terwor`.
- **Limits** (heml and assay):
  - no transaction against concurrent tmux changes;
  - no rollback;
  - no agent start or readiness;
  - links outside a session group are refused, not supported;
  - the `view` attach/detach lifecycle was checked by heml with a real terminal, not by assay.

## Dated deployment evidence — clarified 2026-12-12

RETURN55 records home activation and still leaves office pending at that time. The later records are
`/home/hruzam/ia-sync/journal.host-cleanup.md` · ## MONITOR — 2026-12-10 · claude-seniorDev via delta · `roster` + `pane-view` commands deployed;
## OFFICE — 2026-12-10 · claude-seniorDev via delta · `roster` + `pane-view` commands deployed; and
## HOME — 2026-12-10 · claude-seniorDev · `roster` shell command (hemr POINT 55, nablarva `90bd59c`).
They record the shell-function deployment and smoke checks at engine `90bd59c`. They do not independently qualify every
later engine revision on every host. This note's subsequent office `e83cc4b` statement retains its own reported scope;
the 2026-12-12 closure audit performs no host operation or fresh deployment check.
