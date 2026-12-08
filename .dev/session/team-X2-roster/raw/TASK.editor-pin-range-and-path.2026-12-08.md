# TASK — editor-pin: store range pins top-to-bottom; fix the stale store path on one key

`amended 2026-12-08 for the nablarva home (Majkee: "go, toolbox/editor-pin/") · written 2026-12-08T03:43:25Z by hemisphere-c (hemr) · requested by Majkee in hemr's pane, 2026-12-08 ("yes, write the task card for the coder") · task card only: the dispatching POINT names the executor and the RETURN path`

## Where the code lives

- **Source (edit here):** `/home/hruzam/unikuklatrix/nablarva/toolbox/editor-pin/`. Copied unchanged 2026-12-08 from `applications-in-common` (HEAD `c3bba24`; README header records provenance). Untracked in nablarva until the supervisor commits it. The factory copy is history: do not edit it.
- **Deployed copy (do not edit):** `~/.config/sublime-text/Packages/User/{editor_pin.py, pin_core.py, "Default (Linux).sublime-keymap"}`. Python files are identical to source at check (`diff -q` silent).
- **Pin store:** `~/.wires/pins.jsonl` (`pin_core.py` L18 `GLOBAL_STORE`; `skill/claim-pins.sh` L28).

## Evidence (observed 2026-12-08)

1. **A range marked bottom-to-top is stored backwards.**
   - Record `ts 2026-12-08T03:29:55Z` in `~/.wires/pins.jsonl`: file = deployed keymap, `line: 91`, `line_end: 64`. Its 28-line snippet equals file lines 64–91.
   - A reader using `line..line_end` gets one line; `claim-pins.sh` (L122–124) renders "91-64".
   - **Cause:** `editor_pin.py`, `EditorPinTagEndCommand`. It computes `lo/hi` (L619–620) for the snippet but stores `line = start_line` (L625) and `line_end = end_line` (L649). The `formatted` label (L628), the duplicate check (L638) and the status message (L675) are also unnormalized.
2. **`ctrl+alt+=` hands out an old store path.** The source `Default.sublime-keymap` L140 (same in the deployed keymap) calls `editor_pin_address` with `target_file: "~/.pins/pins.jsonl"`, `prompt_text: "read from source:"`. That is clipboard-only (`editor_pin.py` L398–406), so nothing is written, but the pasted pointer names `~/.pins/pins.jsonl`, the H5-era path (README, H5 paragraph). The live store is `~/.wires/pins.jsonl`, and `~/.pins` does not exist.

## Change

1. **`pin_core.py`:** add a pure helper `normalize_range(a, b)` → `(min(a, b), max(a, b))`. Follow the file's existing typing style (`from typing import …`). No 3.9+ syntax such as `tuple[int, int]`, because the plugin runs inside Sublime's Python host (version not verified).
2. **`editor_pin.py`, `EditorPinTagEndCommand`:** use the normalized pair for `line`, `line_end`, the `formatted` label, the duplicate check and the status message. Snippet logic stays as it is (already correct). Record keys and schema are unchanged, and single-line pins are untouched.
3. **`Default.sublime-keymap` (source only), L140:** `target_file` becomes `"~/.wires/pins.jsonl"`. The deployed personal keymap is Majkee's: change it only on his word.
4. **`test_pin_core.py`:** add `test_normalize_range` covering a<b, a>b and a==b.

## Checks

- `cd /home/hruzam/unikuklatrix/nablarva/toolbox/editor-pin && PYTHONDONTWRITEBYTECODE=1 python3 test_pin_core.py` must end with `All tests passed.`. Baseline 2026-12-08: 6 PASS. pytest is not installed; run the file directly.
- `diff -r -x __pycache__ ~/www/elements-factory/applications-in-common/experiments/editor-pin-sublime /home/hruzam/unikuklatrix/nablarva/toolbox/editor-pin` shows changes only in the four files above, plus the README header already added by hemr.
- **Manual, after an authorized deploy (Majkee):** tag a range bottom-to-top, then run
  `python3 -c 'import json,os;o=json.loads(open(os.path.expanduser("~/.wires/pins.jsonl")).read().splitlines()[-1]);L=open(o["file"]).read().splitlines();print(o["line"]<=o["line_end"], L[o["line"]-1:o["line_end"]]==o["snippet"].splitlines())'`
  It should print `True True`.

## Gates

- **Write only** those four files in `toolbox/editor-pin/`.
- **No deploy** into `~/.config/sublime-text`, **no edit** of `~/.wires/pins.jsonl`, no README edit, and nothing outside `toolbox/editor-pin/`. Do not create `__pycache__`; tests run with `PYTHONDONTWRITEBYTECODE=1`.
- **No commit or push.** The owner, or a named committer, stages exact paths after review.
- **Review:** hemr reviews the diff and the test output; heml may add the other-vendor check.

## Return

Six-field RETURN at the path the dispatching POINT names:
- the diff (paths plus nature of change);
- the test output;
- `git diff --stat`;
- mismatches;
- remaining uncertainty (Sublime host Python version; manual check pending).

## Status after execution (hemr, 2026-12-08)

- **Done in source:** `delta` (fresh subagent) changed the four files. hemr reviewed: 7 PASS, diff limited to scope. heml gave the other-vendor PASS (`_bus/27.hemisphere.return.md`, VERDICT 27).
- **Not done:** commit/push (supervisor, exact paths, Majkee's release); Sublime deploy and manual check (Majkee); install-recipe path in `~/ia-sync` (its owner).

## Draft team-kit row (for the custodian; not applied)

Proposed addition to `docs/team-kit.md` §Scripts and tools, beside the "project organs in `toolbox/`" bullet:

```
- **editor-pin** — Sublime line and range pins for agents, `toolbox/editor-pin/` (README first; live store
  `~/.wires/pins.jsonl`; install recipe `~/ia-sync/install-pkgs/editor-pin-sublime.md` still names the old factory
  path) · maintainer **open**; 2026-12-08 fix task: hemisphere-c · `before: changing, deploying or reading pins`
```

## Deploy track (hemr, 2026-12-08; route from heml's NOTE.editor-pin-install-route and Houston's consult)

| stage | what | who | state |
|---|---|---|---|
| 0 · source | `toolbox/editor-pin/` in nablarva: code `e3eca24`, README `9b05766` | hemr + delta; supervisor-nabl commits | **done** (pushed) |
| 1 · receiving recipe | `~/ia-sync/install-pkgs/editor-pin-sublime.md` v1.2 (runner header, pinned sha256 of the two .py files, fail-closed install block, verify, rollback) plus the README inventory row | hemr writes; heml reviews (round 1 REVISE: install block did not fail closed → fixed; both failure paths re-tested) | in progress |
| 2 · promote | commit **only** those two ia-sync paths through a temporary index, so other owners' staged files stay untouched; push `main` | supervisor-sync | next |
| 3 · install (home) | `run.sh` gates on `install:check`; paste the Steps block: backups first, then copy the two files, then `mkdir ~/.wires`. The keymap is not touched (personal; optional one-line edit) | hemr, under Majkee's standing blessing | after 2 |
| 4 · verify | installed sha256 equal to the pinned values (hemr); live bottom-to-top range pin → one-liner prints `True True` (Majkee in Sublime) | hemr · Majkee | after 3 |
| 5 · receipt | `bash ~/ia-sync/install-pkgs/run.sh mark editor-pin-sublime` (records 1.2 on home) | after 4 passes | — |

- **Rollback:** restore `Packages/User/*.bak-<stamp>`, then `run.sh unmark editor-pin-sublime`.
- **Outside this track:** the office host (not in `hosts:`; add later if wanted); the markdown-preview and sublime-keymap recipes that still read the factory folder; the team-kit row (custodian). `deploy.sh` does not install this plugin.

### Install result, home (per `docs/installation-check.md`; written 2026-12-08T05:47:29Z)

| step | evidence | state |
|---|---|---|
| host and scope | `hostname` → hruzam; nablarva `core` `9b05766`; Sublime `Packages/User` | matched |
| source and contract | ia-sync `4bac650` recipe v1.2, `hosts: home`, manual; source hashes match the pinned values | matched |
| install | `install:check` → prereqs ok; Steps block → rc 0; backups `editor_pin.py.bak-20261208-064401`, `pin_core.py.bak-20261208-064401` | done |
| installed files | `sha256sum -c` in `Packages/User` → both OK | matched |
| receipt | `~/.local/state/ia-sync/installed.json` has no `editor-pin-sublime` entry yet | absent until the live test |
| runtime | bottom-to-top range pin plus the one-liner (Majkee) | **unverified**, pending |

- **Host journal:** `~/ia-sync/journal.host-cleanup.md` currently holds another owner's **staged** change, so the entry is written after the live test, and only once that staging has cleared or its owner agrees.

### Closed (2026-12-08T11:11Z)

- **1.3 installed on home.** Source nablarva `39534b2`; recipe ia-sync `2b7e3aa`.
- **Runtime:** Majkee's two range pins, both `True True`.
- **Receipt:** `installed.json` `editor-pin-sublime = 1.3` (11:09:54Z).
- **Journal:** ia-sync `79956e3`.
- **Lesson:** a plugin helper imported as a top-level module survives Sublime's reload. 1.3 reloads it itself; upgrading from 1.2 needed a restart once.

### Unfinished business (for the ledger)

- **Do not repoint yet:** `~/ia-sync/install-pkgs/sublime-keymap.md` and `markdown-preview-settings.md` still read `applications-in-common/experiments/editor-pin-sublime/`, and both have `hosts: home office`.
  - The office's nablarva checkout has **no** `toolbox/editor-pin/` yet (checked over ssh on 2026-12-08), so repointing now would break office installs.
  - **Order:** office pulls nablarva (≥ `3ffcecf`) → repoint `src-root` and paths in both recipes (the toolbox copies are identical, except keymap L140 `~/.wires`) → bump versions → only then may the factory folder be retired.
