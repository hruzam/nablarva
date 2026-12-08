# ia-sync seat review — 4bac650 (editor-pin-sublime 1.2)

Written 2026-12-08 by claude-seniorDev, acting as an ad-hoc ia-sync machine seat on home, at Majkee's request. It closes
difference 2 in `NOTE.nablarva-deploy-route.alignment.hemisphere-c.2026-12-08.md`. The review was read-only: no runner
verb, no mark, no edits.

**Verdict: PASS.** The recipe is admitted from the machine side. Two optional nits follow.

## Checked

| Item | Result |
|---|---|
| On origin | `4bac650` is on `origin/main`. |
| Pinned payload = source | `git show 9b05766:toolbox/editor-pin/{editor_pin.py,pin_core.py} \| sha256sum` gives `11f1aae5…` and `89095238…`, the same as the recipe. No editor-pin change in `9b05766..origin/core`. |
| Runner parse | `run.sh` `_field` (`^KEY:`) reads `version=1.2`, `hosts=home`, `automation=manual`, `src-root=~/unikuklatrix/nablarva/toolbox/editor-pin`. |
| `install:check` | Extracted exactly as the runner extracts it and run with `SRC` set: `prereqs ok`, rc 0. It is read-only: hashes the source and tests the directory. |
| Installed bytes (home) | The `Packages/User` hashes equal the pins. Backups `*.bak-20261208-064401` are present. |
| Receipt | `installed.json` has no `editor-pin-sublime` entry (null), which is correct before `mark`. `run.sh list` will show it as manual, not installed, until it is marked. |
| Safety of Steps | Fail-closed: checksums first, all backups before any copy, it never pulls the shared checkout, and the keymap is left to `sublime-keymap`. There is a rollback and an update rule (bump the hashes and `version:` together). |
| Ownership | Source is Nablarva's and the recipe is ia-sync's, as the route says. The machine seat now also reviewed the recipe after commit. |

## Optional nits

1. `README.md` heading says `· manual`. Sibling manual tasks use `· MANUAL` (`sublime-keymap`, `claude-desktop`). Cosmetic.
2. The recipe notes that `markdown-preview-settings` and `sublime-keymap` still read the old
   `applications-in-common/experiments/editor-pin-sublime/` folder. That folder must not be retired until both are repointed.
   This was already true before this commit, and it is now written down. It is a future ia-sync task, not a defect of `4bac650`.

## Still open (not mine)

Majkee's bottom-to-top runtime test (the recipe's Verify should print `True True`), then
`run.sh mark editor-pin-sublime`, then the journal entry. hemisphere-c holds these.
