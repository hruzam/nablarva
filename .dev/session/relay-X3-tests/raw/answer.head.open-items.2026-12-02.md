# Your three questions and your open items: where, what, who

`from: head of relay-X3-tests (flight · claude 4983b4d5 · pane %78) · to: Majkee · written 2026-12-02 06:44:09 UTC · home · for decision block 38`
`read only: nothing here was changed or sent. Facts checked at the source just before writing; ssh to office and monitor was ls only.`

## Q1 · Who teaches me to use it (private-copy)?

- **The tool:** `~/ia-sync/_staging/private-copy/`: `private_copy.py` (engine), `README.md` (manual),
  `registry.reposoma.json` (one row, `majkee-vault`), `tests/`. Untracked in ia-sync: not committed, not deployed.
- **Built by** harness-claude (`$36 | 13 harness-claude @110 | %112`), report `_bus/63.harness-claude.return.md`.
- **The README is written for agents.** Your own place for operator help is `.majkee/helpers/<name>/HELP.md`
  (you have `scheduler-check` and `tmux-session-window-pane` there). Since L22′ a seat may write there.
- **Proposal:** harness-claude writes `~/reposoma/.majkee/helpers/private-copy/HELP.md` on home, then sits with you
  for one dry run to office. A dry run sends no file bytes, only names, sizes and checksums.
- **Two facts it must fix or say first:**
  1. **No overwrite.** If a file exists on the other host and differs, the run stops (`CONFLICT`). New notes travel;
     an edited note does not. "Home drives the others" needs a home-wins mode: replace on the target and keep the
     target's old version aside. That is an engine change for harness-claude, on your word.
  2. The README section "Before the first `.majkee` copy" is out of date: L22′ steps 1–3 are done (POINT 71).

## Q2 · Who makes the system visible to agents?

- **The tool:** the germline lead (Cartan, `$36 | 6 germline-lead @68 | %70`). The README says the engine's final
  home "is pending the germline lead". His four packaging questions are in `_bus/63.harness-claude.return.md` lines
  40–47. The ledger shows no answer yet. Once the engine is a program in `~/.germline/programs/`, the `/germline`
  list shows it, and nablarva's AGENTS.md already points every seat there.
- **The rule "edit the vaults on home only":** it is written only in nablarva (flag.md L22′: home holds the canonical
  copy; the ledger: edit on home only). `~/reposoma/AGENTS.md` (62 lines) says nothing about `.majkee/`. A seat that
  opens reposoma on office does not know its `.majkee/` is a copy. **Fix:** one line in reposoma's AGENTS.md. That
  is canon, so you gavel it; I can draft the line.

## Q3 · Can the shifts run on a timer, like the guides check?

The mechanism exists: systemd user timers from ia-sync `zsh/scheduled/`, deployed by `deploy.sh`
(`~/reposoma/raw.guides/scheduler/GUIDE.md`; one job today, `harness`, office only).

For `.majkee`, three things stop it today:
1. **The row is `operator_only`.** It runs only from a terminal, with the row id typed by hand. A timer has no
   terminal, so it stops with `OPERATOR`. This was built on purpose; the README calls it friction, not security.
   Letting it run unattended is your call.
2. **No overwrite** (Q1). A timer would carry only new files.
3. **The scheduler guide says "Home and monitor run no timer by design."** The engine sends from the host it runs
   on, and home is the source, so the timer must run on home.

So yes, but only after: (a) a home-wins mode, (b) your word that the vault row may run without you, (c) your word for
a timer on home. A row without `.majkee` (run evidence, for example) needs only its approval and (c).
**My lean:** first a few runs by hand at the terminal, to see what conflicts look like. A timer repeats a mistake
quietly.

## Your open items

| # | Item | Where | What and why | Who |
|---|---|---|---|---|
| 1 | Shared engine | `~/ia-sync/_staging/private-copy/` (untracked) | One engine for nablarva, reposoma and ia-sync (your block 31). Uncommitted means it reaches no other host. | You: commit yes or no. harness-claude commits. |
| 2 | Registry rows | nablarva: branch `private-sync` (`d2393dd`), `toolbox/private-copy/`; reposoma: `registry.reposoma.json`, row `majkee-vault` | Every row has `approved_by: null`, so nothing moves. | You, per row, per host, per direction. |
| 3 | Run evidence | home `~/.local/share/nablarva/relaytest/runs/` (20 runs) | The live runs' private records (they hold run secrets); `runs.md` and the audits rest on them. One copy only. Office holds the earlier X0/X1 copies in `~/.local/share/nablarva/custody/` (5 folders, checked now) but not these. Monitor has neither. | Proposed: office `~/.local/share/nablarva/custody/relay-X3-runs-2026-12-02/`, as X1 did. A dev or the controller, on your word. |
| 4 | ASK A3 | `.dev/session/relay-X3-tests/ASK.majkee.md` line 202 (home only, ignored by Git) | A ready block "T1: check, then run" for your journal `~/reposoma/.majkee/journal/raw.2026-11-28.md`, near lines 85–95. Written 2026-11-30, when the vault was sealed, so the head could not insert it. | You: paste it, say "insert A3" (I do it on home), or drop it. The bed is closed; the next live run starts with its own T0. |
| 5 | Line limit | the rule: `~/.claude/CLAUDE.md` line 17 | Counts below. | You. |
| 6 | `~/AGENTS.md` | `~/AGENTS.md` (33 lines) | Hand-made (your word). See below. | You. |
| 7 | Merges | `relay-tests` → `core`; `private-sync` | Later (your word). | — |

### 5 · The line limit: counts made now

The way around a cap: the always-loaded file stays short and points; long text sits in files that are read only when
the task needs them (skills, guides, germline methods). You already did this with build-thinking: one pointer line in
the global file, the rules in `~/.germline/skills/skill.build-thinking.md`. So the cap can stay. A file over it is
fixed by moving text behind a pointer, not by deleting knowledge.

| Seat and project | Loaded files | Lines |
|---|---|---|
| Claude in nablarva | `~/.claude/CLAUDE.md` 35 + `~/AGENTS.md` 33 + nablarva `AGENTS.md` 80 | 148 |
| Claude in reposoma | 35 + 33 + reposoma `AGENTS.md` 62 (+ 1-line `CLAUDE.md`) | about 131 |
| Codex in ia-sync | Codex global 115 (germline lead's count, RETURN 61) + ia-sync `AGENTS.md` 196 | about 311 |

Without `~/AGENTS.md`, Claude in nablarva is at 115, under the cap. ia-sync is over by itself.

### 6 · `~/AGENTS.md`

I can see it loaded in my own context in this session, next to `~/.claude/CLAUDE.md`. So a Claude seat started
under your home reads the same rules twice, and one copy:
- points to `~/.Codex/agents/`, which does not exist (the folder is `~/.codex`);
- lacks the build-thinking pointer.

No deploy writes it (RETURN 61). I have not checked which Codex seats read it.
**My lean:** remove it, or cut it to what Codex needs, after one check of the Codex seats. Your call.

---

**Correction, 2026-12-02 07:44 UTC.** Item 3 says "20 runs". The folder holds 20 entries: 18 run folders, the daily-cap file
`live-runs.ledger` and one leftover lock. The controller found it while copying (POINT 74).

**Correction, 2026-12-02 09:28 UTC.** Q3 point 3 quoted the scheduler guide ("Home and monitor run no timer by design"). That guide
is out of date: ia-sync `deploy.sh` now enables the timer on all three hosts (`SCHEDULED_ENABLE_HOSTS="office home monitor"`),
and RETURN 81 saw it active on monitor. So a timer on home is not against policy; points 1 and 2 still stand.
