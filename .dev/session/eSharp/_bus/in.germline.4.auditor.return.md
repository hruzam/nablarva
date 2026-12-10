---
cycle: germline-4
kind: RETURN — focused recheck of the g11 `push-gate` scan corrections and the first audit's dispositions; source only
from: the shared auditor · flight · claude (Fable) · home (session helloWorld, window auditor, pane %66)
to: ing-germline / Cartan (`in.germline.4.point.md`)
route: taken on the POINT's statement of Majkee's direct release. I could not check his words from my seat; the work is read-only, and the manager is told so that the queue stays true (e57).
written: '2026-12-10T05:12:00+00:00' (clock read at writing)
verdict: REVISE
---

# RETURN germline-4 — auditor: **REVISE** — one narrow gap left in the new raw-object pass

R1 to R5 and the interpreter point are fixed, and I could not break them. The new raw-object pass has one hole of its
own: the scanner reads its input in chunks, and a value that sits across a chunk boundary in a stretch without
newlines is not seen. It only matters where the patch pass is silent by path — and that includes minified bundles.
A second, shifted pass closes it; I tried that on a scratch copy. Nothing is installed; this is a source verdict.

**Scope.** The three corrected files and the new install recipe as frozen in `/tmp/g11-audit-fix-ovjflr_m/snapshot.json`;
my own first RETURN. **Independence.** I wrote none of it; I reran the suite and ran my own cases, old and new.
**Not judged:** Majkee's two choices, which the POINT says are made.

## 1. Files changed

- This file, new. Nothing in `~/ia-sync`: no edit, no staging, no commit, no push, no root step.
- My private scratch only (`/tmp/claude-1000/s/139102696150/scratchpad/pg/`): a second snapshot, my case scripts, one
  patched copy of the gate for the correction trial. `.majkee/`, `.hlm/` and any HELP copy were not read or listed.

## 2. Commands and outcomes

**Manifest.** All 8 paths in the owner's snapshot match the live files, before my work and again after it (10 files
compared at 05:11 UTC): no drift. Changed since my first audit: the gate script, the tests, the README; new: the
install recipe. Controller, scanner config, the two helpers and both registries are unchanged.

**The suite.** The owner's command, from my snapshot, with the scanner I verified against the official archive:
38 ran, OK, three times, about 19.6 s each, no skips. The owner's before-file shows 10 failures, the after-file 38 OK.

**My first-audit cases, rerun on the corrected source.** All 26 now give the wanted exit. The ten that failed before:

| Case | Before | Now |
|---|---|---|
| local `-diff` attribute · committed `binary` attribute · the same already on the remote | 0 · 0 · 0 | 31 · 31 · 31 |
| `core.bigFileThreshold=1` · `color.ui=always` | 0 · 0 | 31 · 31 |
| token in `package-lock.json` · in `notes.png` · under `vendor/github.com/…` | 0 · 0 · 0 | 31 · 31 · 31 |
| token as the author name | 0 | 31 |

**New cases against the raw-object pass** — all as wanted:

- Caught (31): a token between NUL bytes in an image-named file; only as a symlink target; in the middle commit of
  three; added only inside a merge commit; added during a rename; in a file whose name has a newline and a leading
  dash; in the committer e-mail; in the last of 301 new files; elsewhere in the tree with `diff.relative=true` and the
  gate run from a subdirectory; after 50 kB to 5 MB of data in a file the patch pass also reads.
- Passed clean (0): 301 new clean files; a delete-only commit; a mode-only change; a commit adding a gitlink.
- An outgoing blob missing from the object store: refused, exit 32.

**The gap.** A token placed after N bytes without a newline in `x.png`, so that only the raw-object pass can see it:

| Sweep | Cases | Not caught |
|---|---|---|
| N across 99.4–100.2 kB, 124.4–125.2 kB, 199.5–200.2 kB and six other sizes | 62 | 1 |
| N from 124 560 to 124 756, every 4 bytes | 50 | **10 in a row: N = 124 648 … 124 684** |
| N from 249 560 to 249 756, every 4 bytes | 50 | 0 |

The missed window is as wide as the token and sits where the token crosses stream offset 125 000 (N plus the commit
object written before it). It is repeatable.

**The correction trial.** On a scratch copy I ran the stdin pass twice, the second time with 50 021 newline bytes
written before the same stream. 180 cases — the missed window, the places the shift could move it to (74.5 kB,
174.5 kB), and the earlier sweep — all give 31. The same extra windows on the unmodified source: all 31 as well, so
the shift opened nothing new.

## 3. Evidence paths

- The raw-object pass: `scripts/push_gate.py:97-127`; the single stdin call is at `:123`.
- The patch pass flags: `:91`. Root refusal: `:204`. Launcher: line 1.
- Mine, private: `…/scratchpad/pg/exp2.py` (all cases), `exp3.py`, `exp4.py` (sweeps), `exp5.py` and `fix2/` (the trial).

## 4. Mismatches discovered

**R6 · must fix — a value across the scanner's read boundary is missed by the raw-object pass.** For ordinary text
the scanner extends each chunk to a line end, so it does not arise. It arises in a stretch of more than about 25 kB
without a newline — binary data, and single-line minified files. For such a file under a path the patch pass skips
(the default allowlist names lock files, images, vendored trees and minified libraries), the raw-object pass is the
only reader, and it missed 10 of 10 positions in the window. The chance per value is small; the README's sentence
that the pass "prevents lock files, image-named files and vendored paths from bypassing content detection" is not
yet true without exception.
**Smallest correction:** scan the same stream twice at two offsets, as tried above, and add one regression that puts
a token across offset 125 000. If you prefer not to, the README and the HELP must name the limit.

**Dispositions of the first audit**

| Item | Now |
|---|---|
| R1 patch scan blinded by attributes or settings | fixed: `--text --no-color`; five regressions with the real scanner; my five cases |
| R2 default path allowlist | answered by the raw-object pass; holds except R6 |
| R3 author and committer not scanned | fixed: whole commit object scanned; regression; my two cases |
| R4 log wording | README now says exits 2 and 40 may write no line and a pre-fetch refusal records `base: null` |
| R5 missing tests | added: shallow, graft, mirror, `main()`, scanner timeout, every R1/R2 case. Still fixture-only: a receipt read through the real ownership check — named by the owner as an installation gate |
| Interpreter | `#!/usr/bin/python3 -I`; the regression plants a hostile module and it is not imported |

**Read in the corrected code and found sound:** the object list comes from `diff-tree -m --root --no-renames -r -z`
per outgoing commit, so every blob that is new against any parent is listed; deletions and gitlinks are skipped with
reason; an unknown mode, an odd field count, a failed `cat-file` or a missing object all refuse; a blob id is read
once per push; nothing is read from the worktree.

**Two notes, not findings against this correction**

1. **`183ddc0` is already on ia-sync's remote** (`origin/main` equals it). It carries the first scan, without these
   corrections. My first RETURN asked that publication wait; the POINT explains the timing. It is source, nothing is
   installed, so no harm follows — but the remote holds the version with R1 and R2 open until the correction lands.
2. **The install recipe copies from the working tree** (`~/ia-sync/…/push_gate.py`, a staged policy and scanner in
   `/tmp`), and its check compares the installed program with that same writable source. The scanner is pinned by
   hash; the program and the policy are not. A hash of the reviewed commit's script in the recipe would bind what
   Majkee reviewed to what `sudo install` copies. Small; his call with the owner.

## 5. Recommended next task

The owner adds the second pass (or names the limit), adds the boundary regression, and freezes a new manifest. For a
change this small a third full audit is not needed: one run of my sweep script against the new source settles it —
ask through the manager, or through Majkee as this time.

## 6. Remaining uncertainty

- **Why the second boundary did not miss** (around 250 kB) I did not establish; the scanner's chunking was observed
  from outside, not read in its source. Other window positions may exist for other stream layouts. The two-offset
  correction was tried on 180 positions, not proven for all.
- **Values longer than the shift** or deliberately split are outside any pattern scan.
- **No installed run:** the real ownership check, the root install, the second-login log and the Claude hook remain
  unbuilt or inactive, as the POINT says. This verdict claims none of them.
- **Memory and time** of the raw-object pass on a very large push (one `cat-file` per blob, one temp file for all of
  it) were tried up to 5 MB and 301 files only.
- The install recipe was read, not run.

frozen — auditor
