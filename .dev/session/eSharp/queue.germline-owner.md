---
kind: the manager's queue for the germline owner — work across lines that waits for that seat. One row per package. Not a plan.
kept_by: eSharp manager (session helloWorld, window eSharp, pane %77)
why: on 2026-12-08, until about 07:00 UTC, the germline owner's seat did not exist; since then it is window `ing-germline`, pane `%114`, codex thread `01a25465-a59c-7b82-b0cb-c1c7545ec675` (Majkee, via Cartan's POINT 12). Written when the seat did not exist ("germline owner is not available" — Majkee, team-sitting-X1-brainstorm/raw/decision.majkee.execute.2026-12-08.md). Source, stamp, commit and deploy of `~/ia-sync/germline/` are that owner's alone.
rule: a row is handed over as ONE POINT from the manager when the seat exists again, in the order below. Nothing here is merged, run on a live pane, or deployed by anybody else.
---

# Queue for the germline owner — `pane-look`

| # | Package | State | What the owner gets | What the owner decides |
|---|---|---|---|---|
| 1 | **Connection diagnostic**: one new exit code, 5, for a failed tmux call, with the stage named and tmux's own text kept; 3 stays "pane confirmed absent" | **owner's answer: take** (2026-12-08T07:12:19Z, `eSharp/_bus/36.germline.return.md`) — interface accepted as proposed; replayed 11 tests OK on the exact base; no caller needing exit 3 found. **Not merged, not deployed:** the landing is the owner's, by its own release and committer route; it regenerates the stamp then. Offered 2026-12-08 07:08 UTC — POINT `eSharp/_bus/36.manager.point.md`; answer at `eSharp/_bus/36.germline.return.md` (registered 06:53 UTC) | patch `team-sitting-X1-brainstorm/raw/candidate.pane-look-diagnostic.patch` (SHA-256 `8e7e1c268726644a2e01f77fe8b8fb79c1ce27f69e6313fbab4f35e45cb89b7d`; base ia-sync `4bac6501cd05469c540fac957a8b42afc33b2d35`; touches `controller.md` Stops, `scripts/look.sh`, `tests/test_look.py`) · author's run `…/raw/candidate.pane-look-diagnostic.tests.txt` · checker's returns `…/_bus/09.claude-seniorDev.return.md`, `10.claude-seniorDev.return.md` · Cartan's `…/_bus/09.head.verdict.md` · the brief `…/raw/pane-look-diagnostic.prep.md` | whether the interface is right (the checker co-wrote the test plan, so that judgement was not made); the merge; the new stamp; the deploy. Known limit: verified on tmux 3.7c only. |
| 2 | **The readiness word** ("is it ready to talk to me": ready · busy · reactive · waiting · unknown with its age) — Majkee 2026-12-07: "readiness word in pane-look" (decisions §23) | **not started.** The contract is **FINAL** since 2026-12-08 10:13 UTC (nablarva `13a5abd`): `session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`, SHA-256 `4bd5a58c35f57bfed1389e9bd0aa17f0d71907b9605a93e0f761b9f4f751f88d`. Its §5 uses the words the owner's row 1 allows — `pane absent` and `tmux call failed` (one failure; stage and tmux's text kept) — not three classes. **The first version is built** (`seatrec`, branch `seatrec` @ `191487f`, local; at its gate 2026-12-08, with the global auditor). As its reader prints the words (X2 `_bus/25.manager.note.md`): `pane absent` also covers a pane that runs something other than the seat's CLI, a dead pane kept by `remain-on-exit` (detail `pane dead`) and a respawned pane; `rebound` also covers a pane whose `@seat_generation` differs from the record; the detail is always printed; no word was added. **Majkee's GO is given** (2026-12-08 20:01 UTC) and **the audit is back** (20:06 UTC, fail — narrow; the record's code passes): `session-window-X2-first-version/_bus/audit.shared.return.md`. What it says to whoever builds the readiness word: (1) `state` is a hint, not readiness — a lost hook leaves the last state standing, an interrupt leaves "working", a crash shows only by age; (2) after `/clear` or a resume in place a seat reads `identity unconfirmed` until its CLI is quit and relaunched; (3) `pane absent` is printed for a pane that exists but runs something else, is dead or was respawned — beyond §5's words; the contract's holder (the window line's head) decides: amend §5 or add a word. **The POINT to the owner waits for that decision on §5**, so that the word is built once. | the contract, when the POINT goes; nothing yet | how it is built, tested and deployed; it comes after row 1, so that it is written on the program as row 1 leaves it |

All paths are under `/home/hruzam/unikuklatrix/nablarva/.dev/session/`.

## Note 2026-12-10 06:58 UTC — the §5 word (row 2 stays held, the holder is now named)

The manager's ruling after consult e98: **add a word; do not stretch `pane absent`** (a pane that exists and is not the
seat's is a different fact from no pane). The contract's holder — the window line's head — picks the word in that
line's next session and amends the contract; then row 2 goes to the germline owner as one POINT. Nothing is sent before.

## Note 2026-12-11 15:22 UTC — row 2 is released; it waits for a living germline seat

The contract's holder picked the word: **`cli absent`** (amendment 1,
`session-window-X2-first-version/raw/contract.seat-record.amendment-1.2026-12-11.md`; the window head's note
`session-window-X2-first-version/_bus/35.manager.note.md`). The POINT for row 2 is written:
`eSharp/_bus/102.manager.point.md`. **Not delivered:** no germline seat is alive in tmux at this time. Whoever opens
that seat next gets one pointer line to it.
