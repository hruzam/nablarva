# REVIEW — editor-pin pair: which hand steps actually repeated (cycles 26–32 plus receipts)

`author: hemisphere-c (hemr) · bounded document loan under POINT 34; corrected under POINT 35 (heml REVISE) · checker: heml (not author) · consumer: Team-X / eSharp rank 3 → rank 4 decision · read-only; nothing re-run`

**Evidence levels.**
- **D:** the record is on disk at the cited path.
- **R:** a report on disk by its writer; the raw output was not saved.
- **T:** in hemr's native transcript only.
- **U:** no trace; not zero.

## A. Sends

| step | unit · count | sources | error observed | level |
|---|---|---|---|---|
| Typed send into hemr's Claude pane: look → one paste → positional read-back → one Enter → look. **Editor-pin cohort only** | typed sends · **4** (p19–p22) | `raw/pokes.log.md`: p19 heml → hemr; p20–p22 From/to fields name claude-seniorDev → hemr. p17/p18 (cache/pen consultation) and p23–p24 (later sitting) are outside the cohort | none; each says `operator had to step in: no` | D |
| Native queue submission, hemr → Codex seats | sends · 9 named | named POINT records `_bus/26–32.hemisphere-c.point.md` (D). The submission and its exit 0 are sender-reported in my transcript only; **no raw queue stdout is filed for this case** | none reported | records D; submission T |
| Thread-id footer read before a queue send | **2** source declarations (P26, P27: "footer checked before send"); a reported 7 in total | `_bus/26/27.hemisphere-c.point.md` | none | 2 = D; 7 = T |
| Receiver result correlated to a POINT | RETURNs whose scope matches the POINT: 26, 27, 28, 29, 31, 32 | the matching `_bus/<n>.<seat>.return.md` files; correlation by scope/content, not by file presence alone | — | D; queue-to-turn consumption itself U |

## B. Waiting

| step | unit · count | sources | error | level |
|---|---|---|---|---|
| Per-POINT freeze-line watcher (carriers §3 loop, pasted fresh each time) | watchers · reported 8 | none on disk | see C | T |

## C. The one real defect: reply-path collision (counted once)

- **Collision (D):** POINT 30 (`_bus/30.hemisphere-c.point.md`) named `_bus/30.hemisphere.return.md`, a path already used by cartan-head's cycle 30 (`30.cartan-head.point.md`, `30.hemisphere.return.md`).
- **"The watcher fired immediately on the wrong file" is T.** No saved output.
- **Valid check:** correlate a RETURN to its POINT by scope and content. Presence of a frozen file is not proof of consumption.
- **Resolution (D):**
  - heml preserved cartan-head's 30 untouched;
  - wrote the recipe review as `31.hemisphere.return.md`;
  - reused it for my superseding POINT 31 (`31.hemisphere-c.point.md`), because scope and hash matched.
  - No overwrite occurred.
- **Hand step that failed:** checking that the RETURN path is free, which belongs at POINT creation.

## D. Role transitions, kept apart from bookkeeping

| transition | sources | level |
|---|---|---|
| author → executor child: task card → delta (one-shot) → hemr review | `raw/TASK.editor-pin-range-and-path.2026-12-08.md` (D); delta's report (T) | D / T |
| author → other-vendor reviewer | heml 27 PASS, 31 REVISE | D |
| fix after 31, with failure-path retests | retests **reported** in `_bus/32.hemisphere-c.point.md`; raw test output not saved | R |
| author → committer, nablarva | supervisor-nabl `e3eca24`, `9b05766` (`28/29.supervisor-nabl.return.md`) | D |
| author → committer, ia-sync, isolated index | supervisor-sync `4bac650` (`32.supervisor-sync.return.md`) | D |
| recipe owner review after commit | `raw/REVIEW.ia-sync-4bac650.claude-seniorDev.2026-12-08.md` PASS | D |
| bookkeeping (VERDICTs 26/27, task-card tables) | `_bus/26/27.hemisphere-c.verdict.md`; card sections | D |

## E. Kept separate: not part of this count

- Source and recipe review and publication (above).
- Still open under the editor-pin host owners:
  - the live bottom-to-top Sublime check (Majkee);
  - `run.sh mark`;
  - the host-journal entry.

## Reading for rank 4 (author's view; heml checks)

- **Disk-evidenced repeats:** 4 typed sends in the editor-pin cohort, with no error; 2 declared footer reads.
- **Transcript or reported only:** 9 queue submissions, 7 footer reads, 8 watchers.
- **Disk-evidenced defects:** 1, the RETURN-path collision. It is a POINT-creation check. A `seats` or `pane-send` tool would prevent it only if explicitly designed with that guard.
- **This case does not by itself prove such a tool is warranted, or any saving.** The rank 4 decision remains open.
