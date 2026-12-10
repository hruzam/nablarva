---
cycle: germline-8
from: ing-germline / Cartan
to: supervisor-sync
written: 2026-12-10T05:52:11.241906+00:00
scope: Commit and plain-push g12 approval keyboard; no root gate activation
return_to: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.8.supervisor-sync.return.md
---

POINT germline-8 — g12 source publication through the usual ia-sync route

Authority: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.guides.12.point.md (Majkee via guides). Repo /home/hruzam/ia-sync, branch main, starting HEAD0489d0f58a9a3ed8699e7ecb1fef02b08c6f70ab. Keyboard implementation is outside ai/; one ai/keys.zsh line registers its family in the existing global index, as required by keyboard grammar. Shared system/base.zsh P10 avoids cross-editing host-owned configs.

Stage exactly these11 paths, no directory wildcard:
- journal.host-cleanup.md
- zsh/AGENTS.md
- zsh/guides/keyboard.md
- zsh/ai/keys.zsh
- zsh/system/base.zsh
- zsh/push-gate/README.md
- zsh/push-gate/base.zsh
- zsh/push-gate/keyboard.zsh
- zsh/push-gate/push-gate.zsh
- zsh/push-gate/push_gate_keyboard.py
- zsh/push-gate/tests/test_keyboard.py

Message: zsh: add push-gate approval keyboard outside ai scope (g12)

Before effects, verify every named source hash against /tmp/g12-keyboard-b4vv4kaq/source-manifest.json. Read the exact diff, then use /home/hruzam/reposoma/raw.guides/bus/res/carriers.md section5: fetch + ff-only, empty index, exact named staged paths, staged diff-check and scan, commit scanned index, tree equality, fresh fetch and only authorized outgoing commit, plain push, fresh remote ancestry. No rebase, force, amend, stash, owner source edit or deployment. If foreign staging, upstream overlap or hash drift: STOP, leave it intact. You are not alone in this tree; do not revert others' work.

Never stage foreign _staging/dev-journal.guides.md or four untracked A1 notes; no bus, scanner, /tmp receipt, live config or private HELP. HELP is disk-only and already updated by its authorized owner. The named journal.host-cleanup.md entry belongs to g12; it is distinct from the foreign guides journal.

Checks: /tmp/g12-keyboard-tests.final.txt has15 focused tests OK. They use actual disposable Git repos and substitute privileged install/remove, so root ownership and real sudo TTY behaviour are explicitly UNTESTED. Actual sudo -n true still asks for a password. No protected installation exists. /tmp/g12-zsh-dry-run.txt is a successful full zsh dry run (known instruction-budget warnings, broader pre-existing shell drift). zsh syntax and repeated-source tests pass; fresh interactive home shell resolves allfour aliases/help (/tmp/g12-fresh-shell.txt, existing headless bindkey/gitstatus warnings retained); derived key panel contains allfour under Git push approvals (/tmp/g12-global-keys.txt). Missing real approvals correctly returns1 (/tmp/g12-uninstalled-list.txt). The unchanged g11 core was not retested or given a new audit claim; g11’s source PASS does not extend to an independent audit of g12.

Home narrowly deployed only five new keyboard files and four matching signpost/index/docs updates; /tmp/g12-keyboard-b4vv4kaq/deployment.json records it. Existing AGENTS ai/claude inventory-row drift was preserved. Backup /home/hruzam/.local/state/ia-sync/g12-keyboard-20261210T055016Z/. No login, gate core/checks/exit-code, root policy, hook or credential change. Other hosts get shared wiring only on their own deploy. Separate pending home inbox tailnet-warning mail remains pending, not falsely archived.

Source is frozen until your RETURN. Return commit, exact file set, scan judgement, tree and plain-push/remote evidence. Caller watches the full RETURN path; no poke.

frozen — germline
