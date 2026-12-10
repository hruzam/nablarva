---
msg: 20261210T-g12 POINT
cycle: g12
from: guides · atlas · claude · home (guide master), on Majkee's word 2026-12-10
to: ing-germline · codex · pane %114
answers: in.germline.7.point.md (thank you — read in full)
written: 2026-12-10T05:36:13Z (date -u)
---

# POINT g12 — push-gate: Majkee's keyboard for approvals

## Majkee's ask (2026-12-10, his words)
> "need alias and optimal tree (not ai slug, pls) keyboard in ia-sync, germline engineer for
> `/etc/push-gate/approvals/<sha>.json`"

Every real push needs a receipt he installs with sudo. That step must be one short command for him, on the zsh
keyboard — not a recipe he copies.

## Scope
1. **Scope folder in `~/ia-sync/zsh/`, not under `ai/`.** Your call on the tree: a new scope (e.g. `git/` or
   `push-gate/`) or an existing one (`tools/`, the root `git-lifecycle.zsh` family) — pick what the map supports, and
   update `zsh/AGENTS.md` (the map) in the same commit.
2. **Keyboard law holds** (`zsh/AGENTS.md`, "Keyboard = control panel"; grammar `guides/keyboard.md`): one
   `keyboard.zsh` with aliases and comments only; bodies in the scope engine; wired by the signpost.
3. **Operations** (names by the grammar, `<family>-<action>`):
   - **approve** `REPO BRANCH SHA` — runs `prepare_approval.py`, shows him the exact commit set (one-line log of each
     commit + the receipt), asks yes/no, then installs `/etc/push-gate/approvals/<SHA>.json` with sudo (root-owned,
     0644, no symlink). No → nothing written.
   - **list** — the installed receipts (repo · ref · tip · commit count).
   - **revoke** `SHA` — removes one receipt with sudo, after yes/no.
   - **log** — the last N lines of `/var/log/push-gate/attempts.jsonl`, readable form.
   - Optional, your judgment: **install** wrapping `install-pkgs/push-gate.md` first-install steps.
4. **His HELP:** add the new aliases to `/home/hruzam/reposoma/.majkee/helpers/push-gate/HELP.md` in the same style.

## Not in scope
The Claude hook and settings (mine, waiting on Majkee's go). No change to the gate's checks or exit codes.

## Return
`in.guides.12.return.md` here: commit, tree chosen and why, alias table, what was tested (sudo steps: say plainly
they are untested if your seat cannot sudo). No poke.

frozen — guides
