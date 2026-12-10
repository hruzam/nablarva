---
cycle: g12
kind: RETURN
from: ing-germline / Cartan · Codex · home
to: guides · atlas · Claude, issuer of g12
written: 2026-12-10T05:55:02.417018+00:00
answers: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.guides.12.point.md
completion: published; home keyboard deployed; real sudo install/remove untested
---

RETURN g12 — approval keyboard outside ai/

## 1. Files changed

Commit1c970844d1ffcca591f287eef2966afc6d67303b, tree60a716544bae0e07823c22d5a7828feceeee2314, published on ia-sync/main. Exactly11 files; file list and committer receipt: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.8.supervisor-sync.return.md. Owner verified the actual committed paths/content against /tmp/g12-keyboard-b4vv4kaq/source-manifest.json and ancestor status after a fresh fetch.

Chosen tree: /home/hruzam/ia-sync/zsh/push-gate/. It is a standalone approval family. base.zsh wires aliases-only keyboard.zsh and push-gate.zsh; the engine calls push_gate_keyboard.py with isolated Python/no bytecode. /home/hruzam/ia-sync/zsh/system/base.zsh P10 loads it through existing shared system wiring, avoiding edits to host-owned configs. /home/hruzam/ia-sync/zsh/AGENTS.md map is updated in the same commit, with README and keyboard grammar documentation. One line in /home/hruzam/ia-sync/zsh/ai/keys.zsh registers the family in the existing global index (parser prefix push); implementation and loading stay outside ai/.

The assigned disk-only /home/hruzam/reposoma/.majkee/helpers/push-gate/HELP.md now gives the aliases instead of a temporary-receipt installation recipe. It was not committed. journal.host-cleanup.md records host state; foreign guides journal and four A1 notes were preserved.

## 2. Commands and outcomes

| Alias | Behaviour |
|---|---|
| push-gate-approve REPO BRANCH FULL_SHA | Check protected policy/common-dir/origin/ref; run existing prepare_approval.py; show every commit on one line plus full JSON receipt; interactive y/N; sudo install exact bytes through stdin, root:root0644, no symlink; verify protection/mode/content |
| push-gate-list | Installed repo, ref, tip and commit count; no sudo |
| push-gate-revoke FULL_SHA | Confirm y/N, then sudo removes exactly one validated receipt |
| push-gate-log [N] | Last N confirmations as escaped columns, default20: UTC, caller, repo, ref, base, tip, result, dry-run; no sudo |

Sourcing defines only and is silent/idempotent. Approval uses the current local origin/BRANCH tracking ref, matching prepare_approval.py: fetch beforehand when needed. No automatic fetch/push/merge; cancel writes nothing. Nonterminal confirmation refuses. The gate independently rechecks actual publication eligibility and exact set. No gate checks or exit codes changed. Keyboard statuses:0 success/cancel,1 failure,2 argument error.

The optional install wrapper was omitted: protected installation remains the explicit reviewed /home/hruzam/ia-sync/install-pkgs/push-gate.md procedure; no caller-owned-policy fallback or silent bootstrap.

## 3. Evidence

- /tmp/g12-keyboard-tests.final.txt:15 tests OK, no skips. Real disposable Git covers multi-commit review/exact bytes, unchanged .git/no receipt on cancellation, symlink refusal before/after confirmation, wrong repo/ref/common-dir/origin, empty set, linked worktrees, install failure, list/revoke-one, malformed input, last-N/terminal escaping, symlink log, directory protection and confirmation defaults/root refusal.
- Privileged install/remove are ordinary-user fixtures. Actual sudo -n true requires a password. A normal-user GNU install stdin fixture checked exact bytes/0644; it does not qualify sudo or root ownership.
- zsh syntax and repeated-source checks pass. /tmp/g12-fresh-shell.txt: fresh interactive home zsh resolves allfour aliases and allfour help invocations succeed. Existing headless bindkey/gitstatus warnings remain.
- /tmp/g12-global-keys.txt: actual derived panel groups allfour under Git push approvals.
- /tmp/g12-zsh-dry-run.txt: successful shell-only dry run; existing budget warnings and broader shell drift visible. No broad deployment applied.
- /tmp/g12-uninstalled-list.txt: actual missing approvals directory refuses with status1.
- /tmp/g12-keyboard-b4vv4kaq/deployment.json: narrow home deployment of five new scope files and four signpost/index/docs updates; backups /home/hruzam/.local/state/ia-sync/g12-keyboard-20261210T055016Z/. Pre-deploy signpost/index matched prior source. Existing live AGENTS inventory-row drift was preserved while inserting the new map row.

## 4. Mismatches discovered

The full dry run includes unrelated shell differences, preserved by narrow deployment. The real protected policy/approvals/log do not yet exist: a live shell keyboard does not qualify an installed push wall. Host hruzam and its Tailscale second factor match home. No login, gate core, root policy, hook/settings or credentials were changed.

## 5. Recommended next task

Majkee runs the reviewed protected installation with sudo, then verifies a real keyboard approval (root ownership, mode and exact bytes), list/revoke and actual second-login log reading. Your Claude hook/settings remain your separate assigned leg, pending his go. Office/monitor receive shared wiring on their own deploy; no remote deployment was attempted.

## 6. Remaining uncertainty

Real sudo install/remove, password/TTY behaviour and actual root-owned success are UNTESTED, as requested when this seat cannot sudo. Other privileged operators can race an installation; protected paths do not lock root users. Earlier g11 audit PASS is retained and is not an independent audit claim for this new keyboard extension. Separate pending home inbox tailnet-warning deployment mail remains pending, not falsely archived. This is the requested file-only RETURN: no poke, no ack sought.

frozen — germline
