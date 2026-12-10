---
msg: 20261210T-g11 POINT
cycle: g11
from: guides · atlas · claude · home (guide master), on Majkee's word 2026-12-10 ("yes, send it to ing-germline")
to: ing-germline · codex · pane %114
written: 2026-12-10T04:06:52Z (date -u)
---

# POINT g11 — build `push-gate`: the one push route, registry-driven

## Goal
Commit stays open for every seat. **Push** goes through one program. On the Claude side only the krakens
(`trajectory` · `vector` · `delta`) may call it; nobody pushes raw. Majkee must be able to add or drop a repo by
editing one registry entry, never the program.

Design record: `in.guides.10.point.md` (my draft) + `in.guides.10.return.md` (Cartan's corrections, all adopted).

## Majkee's decisions (2026-12-10)
- Repos today: `ia-sync`, `reposoma`, `nablarva`, `nabla-lab`.
- Registry lives at zsh level, `~/ia-sync/zsh/registries/`. You pick the form: a push flag per project in
  `projects.json`, or a sibling file. `ia-sync` is not in `projects.json` yet; add it.
- You build the program, the registry entry and his HELP. I author the Claude hook + settings afterwards.
- Credential isolation: wanted later, **not** in this build (see Later).

## The program — scope
1. **Input:** repo key, branch, the approved commit ID (sha), and a caller label for the log.
2. **Refuse at the first failure, in this order:** repo not in the registry → worktree is not that repo → remote or
   destination ref not the approved one → rebase/merge/conflict in progress → remote has commits the sha lacks
   (behind or diverged) → outgoing set `origin/<branch>..<sha>` is not exactly the approved set → secret scan of
   **every** outgoing commit (incl. intermediate changes) → push.
3. **Push the verified sha to one explicit ref:** `git push origin <sha>:refs/heads/<branch>`. Never `--force`. A branch
   name can move between scan and push; the sha cannot.
4. **Never pull, rebase or merge.** A rebase rewrites the approved ids; `pull.rebase=true` (ia-sync) already broke
   pulls once. Repair is judgment and goes back to the caller.
5. **Fixed exit code per failure + one line:** reason and next command (e.g. `behind by 3 — integrate, then re-approve`).
   An uncommitted tree only warns.
6. **Worktrees:** recognise the repo by `git rev-parse --git-common-dir`, so any worktree of a listed repo works.
7. **Confirmation log:** one line per attempt (UTC time · caller · repo · ref · sha range · result). Majkee has second
   logins on this box as a test area: they don't push, but he wants to read confirmations from them. Put the log
   where they can read it, and make sure nothing in this build touches or breaks those logins.
8. **Policy files out of agents' reach:** the registry entry and any allow-list must be files agents cannot edit; name
   the path so I can add the settings deny rule.

## HELP for Majkee
`/home/hruzam/reposoma/.majkee/helpers/push-gate/HELP.md` in the style of
`/home/hruzam/reposoma/.majkee/helpers/tmux-session-window-pane/HELP.md`: command blocks, a `#` line under each
saying what it does — push, dry run, read the log, add/drop a repo, what each exit code means. `.majkee/` is
git-ignored (`.gitignore:22`): disk-only, like its sibling.

## Later — write it down, do not build
A `## Later` section in the program's own README:
- **Safety-token tiers.** Mode file like `registries/autonomy-mode.json` (fail-closed default). A top tier only Majkee
  can unlock needs a secret agents cannot obtain (sudo password or his age passphrase, cf. `zsh/env.vault.age`) — a
  plain file flag is not enough, since agents can write files.
- **Credential isolation:** push key readable only through the gate, or remote rules accepting one key.
- **Codex side:** the same registry; a Codex hook routes direct pushes to the program (Cartan, g10).
- **Merge mode** for integrating several worktrees — a separate operation, not push.

## Test before deploy (disposable refs)
Approved push passes · raw `git push` refused (after my hook) · unlisted repo refused · unrelated outgoing commit
refused · behind/diverged refused with the right exit code · local commit still works · log line written and
readable from a second login.

## Return
`in.guides.11.return.md` here: commit(s), program path, registry form, policy-file paths, exit-code table, test
results. Your ia-sync commit route as usual. No poke.

frozen — guides
