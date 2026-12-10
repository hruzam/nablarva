# Independent check · doc-locate relative-launcher fix · assay (Claude subagent, fresh) · 2026-12-10

**VERDICT: PASS.** The author (claude-seniorDev) did not review it.

- **diff landed vs candidate:** exactly 3 changes.
  - `SELF="$(cd "$(dirname "$0")" && pwd -P)/$(basename "$0")"` after `set -uo pipefail`;
  - the recursive call runs `bash "$SELF"` (was `"$0"`);
  - geo's helper dir is `$(dirname "$SELF")`.
- `bash -n` is ok; `unittest test_locate -v`: **17 tests OK** (new: `test_pointers_work_with_a_relative_launcher_path`).
- **Repro:** the landed script via a relative path → `MISS … row "carriers"`, `1 missing` (the bug). The candidate, same command → `0 missing`.
- **Absolute launch:** ok. **Symlink launch** (different dir): ok for `--pointers`.
- **Note (not required, not changed):** with a symlinked launcher, `--geo` looks for `geo_label.py` beside the symlink, not the target. Document
  "launch by real path" or resolve with `readlink -f` in a later reviewed change.

Candidate script blob: `3d3d119aeb6b8f60e6b28b0ba44c65aebb1c67d3`.
