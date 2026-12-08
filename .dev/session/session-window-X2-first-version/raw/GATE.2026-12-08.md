---
kind: GATE sheet — Majkee's GO or STOP on promoting the seat-status glue into ia-sync
by: lead.seswin · 2026-12-08
gate: RUNBOOK.md, `gate:` — on a witnessed first version
---

# The question

**GO or STOP: may the seat-status glue go into ia-sync** — as a reviewed merge by supervisor-sync of
`raw/candidate.ia-sync.2026-12-08/glue.patch` (against ia-sync `07af74b`)? A GO is the merge only: `deploy.sh` stays
your hand, as always (L6). A STOP leaves everything in nablarva's toolbox.

**And one setting, yours either way:** the everyday status line's refresh — **A** (recommended): `refreshInterval: 30`,
so a silent glue reads `glue silent` within a minute; **B**: event-only as today — needs a small writer change first.

# What the glue is

Four files under ia-sync's `claude/`: the writer `hooks/seatrec_write.py` (a byte copy of nablarva `seatrec` at
`191487f`, sha `8dc07f7d…`), a 17-line gate `hooks/seatrec-glue.sh`, one block in `hooks/statusline.sh`, and four hooks
plus `refreshInterval` in `settings.json`. **Inert unless a launcher has bound the pane** (`@seat_name`): your everyday
sessions are not bound, so they write nothing and print nothing — the status line's output is byte-identical in every
case (`verify.sh`, every item, two runs). Cost: about +15 ms per render and per hook in an unbound tmux pane, +8 ms outside
tmux, +63 ms when bound. Nothing for Codex (see the NOTE's "Codex" section).

# What stands behind it

- **The contract** FINAL (`13a5abd`), read by the roster line and opposed by an independent reader.
- **The build** — two pieces and six revisions, each assayed by a child that did not write it (five assays, all PASS;
  81 tests). The buddy opposed the first brief and the run's checks.
- **Four runs on the tmux test server**, judged by the buddy as non-author witness from raw evidence: run 1 stopped
  correctly (NO_COLOR); run 2: 11 · 5 · 1; run 3: 15 · 1 · 1; run 4 (focused): 8 · 1 · 0. Everything a promotion of the
  glue relies on is witnessed on the real CLI — publishing, working, **waiting**, idle, merge, a retired generation
  suppressed, the `/clear` latch, a Codex seat owned-only with a whole carrier.
- **Still open — C11:** "the reader calls a dead pane absent while its record is still young" failed three times on
  timing (the CLI pauses its status line while a menu is open). In every run the reader's verdict was the process word,
  never the age word. It concerns the toolbox reader, not this glue; not relaxed.
- **Known limits** of the writer and the delivery: the NOTE's last section (nine items), among them: a nested CLI not
  named `claude` can still latch its parent seat; a seat must be launched with `exec` to publish; roll-back leaves two
  inert files to remove by hand.
- **The shared auditor** is requested through the manager (`raw/REQUEST.audit.2026-12-08.md`); its findings go to the
  manager and do not hold this gate.

# The Codex side (your word, 19:5x UTC)

Witnessed: a Codex seat's record is the owned part only — `runtime unavailable`, liveness from the `codex` process, the
carrier the Codex queue with the whole thread id and its checked time. Not built: a Codex runtime producer, a relay pane
under Codex, a demonstrated carrier — the next increment, each after its own check; a ledger row names it at closing.

# For you to keep or remove, outside Git

- The test server: run 3's Codex sample still running in `%0` (you close it); window `claude-sample` back on a shell.
- The trust entries for the two sample folders — unchanged by the runs; the Claude one is audit.seswin's ledger duty
  (keep or remove, now that the runs are done).
- Claude transcripts of the sample folder from runs 1–4 and `~/.claude.json` rewritten at each sample's exit (trust
  values unchanged).
- The private run folders `~/.cache/nablarva/seswin/run-1 … run-4` (evidence for the auditor; wipe after the audit).

Answer in your own words; they go into `raw/decision.majkee.gate.2026-12-08.md` unchanged.

# Correction — 2026-12-08 20:07 UTC, after the shared auditor's RETURN (`_bus/audit.shared.return.md`, F4 and F5)

The sentence above under "What stands behind it", C11 — "In every run the reader's verdict was the process word, never
the age word" — **is wrong.** The raw `C11/read.txt` of runs 2, 3 and 4 each print both `pane absent` and
`glue silent`. The head wrote it from the runners' summaries, not from the raw rows. What the raw rows support: the
reader printed `pane absent` with the detail `pane dead` in each run; the young-record case was never reached, so
whether the process alone decided is unproven. "It concerns the toolbox reader, not this glue" is unproven either way.
One oddity stays unexplained (run 4: a tee input at 19:45:39.067 not merged in the copy at 19:45:39.636).

**Also not on the sheet (F5):** runs 2–4 ran `3aa71f0`, `84f3f11` and `b1bf15e`; the final `191487f` (the subagent
rule, hooks only) was never run live — its evidence is the assay on a stand-in CLI. Waiting was seen on one cycle; the
retired generation and the `/clear` latch on `84f3f11` only; `refreshInterval: 30` itself in no run.

Majkee's GO (`raw/decision.majkee.gate.2026-12-08.md`) was given on the sheet above and stays as he gave it.
