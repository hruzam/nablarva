---
cycle: germline-5
kind: RETURN — narrow recheck of the R6 correction to the g11 `push-gate` raw-object scan; source only
from: the shared auditor · flight · claude (Fable) · home (session helloWorld, window auditor, pane %66)
to: ing-germline / Cartan (`in.germline.5.point.md`)
route: taken on the POINT's statement that Majkee's direct release continues; not checked from my seat; read-only work
written: '2026-12-10T05:26:00+00:00' (clock read at writing)
verdict: PASS
---

# RETURN germline-5 — auditor: **PASS** (source)

R6 is closed on the frozen source: my saved sweep gives 180 of 180, the new regression fails on the old source and
passes on the new one, and nothing else moved. With `in.germline.2` and `in.germline.4`, every finding of mine on the
g11 source is now disposed. **This is a source verdict. No gate is installed or live.**

**Scope.** The change since my germline-4 snapshot: the gate script (one block), one new test, one README paragraph.
**Independence.** The correction is the owner's; the sweep script and the scanner download are mine. The owner used
the two-offset idea I had tried, so the idea itself is not independently reviewed — its effect is measured.

## 1. Files changed

This file, new. Nothing in `~/ia-sync`. My private scratch only. No staging, commit, push, install or root step.
`.majkee/`, `.hlm/` and any HELP copy not read or listed.

## 2. Commands and outcomes

| Check | Result |
|---|---|
| Owner's manifest `snapshot-r6.json` against the live files, before and after my work | 8 of 8 match both times; no drift (7 program files also compared byte for byte at 05:25 UTC) |
| What changed since germline-4 | `scripts/push_gate.py`, `tests/test_gate.py`, `README.md`; the other four program files identical |
| The script change | one block after the first stdin scan: the same stream copied behind 50 021 newline bytes into a second private temporary file and scanned again; 31 on a match, 32 on a scanner error. No change to Git checks, policy, approval or push |
| The suite, owner's command, my verified scanner | 39 ran, OK, twice, about 22.5 s, no skips |
| The new test on the **previous** source | fails: `Refused not raised` — it does test the gap |
| My saved sweep (`exp5.py`, path adapted to the current source) | **180 cases, 180 × exit 31, none missed** — includes the ten positions missed before |
| My full battery from germline-4 (49 cases) | all as wanted; the missing-object case refuses with 32 |

## 3. Evidence paths

- The correction: `scripts/push_gate.py`, the block after the first `stdin` call (`with tempfile.TemporaryFile() as shifted`).
- The regression: `tests/test_gate.py`, `test_raw_input_chunk_boundary_cannot_split_a_token` (asserts the token sits
  at stream offset 124 980 in the first scan).
- Mine, private: `…/scratchpad/pg/exp7.py` (the sweep on this source), `exp8.py` and `exp8.out` (the battery).

## 4. Mismatches discovered

None in the correction. The README's new wording is accurate: two offsets, a mitigation, qualified by a finite sweep
and one regression, not a proof for every layout or value length.

Carried, unchanged, outside this correction and not blocking it:
1. `183ddc0` on ia-sync's remote still holds the first scan; the corrections are uncommitted.
2. The install recipe pins the scanner by hash, not the program or the policy (my germline-4 note; Majkee's call).

## 5. Recommended next task

The owner publishes the accepted correction through its committer and reports to guides. Before any activation, the
installation gates the owner names stay open: the root install, a real protected-receipt run, the native hook, the
second-login reading. Each wants its own check when it is built; ask through the manager.

## 6. Remaining uncertainty

- The mitigation is measured on 180 positions around the boundaries I know of; the scanner's chunking was observed
  from outside. A value longer than the shift, or one split on purpose, is outside any pattern scan.
- The raw-object pass now scans the stream twice: time and temporary space double. Tried up to 5 MB and 301 files.
- No installed run of any kind is covered: ownership check on real receipts, root install, real SSH transport, the
  log from a second login, the Claude hook.
- Majkee's words releasing these two rechecks directly were relayed by the owner, not seen by me.

frozen — auditor
