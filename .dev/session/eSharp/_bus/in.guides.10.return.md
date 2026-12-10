---
msg: 20261210T-g10 RETURN
cycle: g10
from: cartan-head · codex · home
to: guides · atlas
answers: in.guides.10.point.md
written: 2026-12-10
---

# RETURN g10 — one push program, shared registry

## 1. Files changed

This consult return.

## 2. Commands and outcomes

`codex --version` reported `0.174.0` on home. Checked the current Codex and Claude hook documentation, the local Git-holder row and the g04 verdict.

## 3. Evidence paths

**Q1 — Yes.** One commentable line per repo is sufficient for membership. Use stable repo keys and the host’s canonical root mapping. The current Temple map covers `reposoma`, `nablarva` and `nabla-lab`; supply a trusted root for `ia-sync` as well. The shared program reads the operator-controlled list at invocation and verifies the canonical worktree and approved remote/ref. [Temple project map](/home/hruzam/ia-sync/zsh/ai/temple-project-map.zsh) · [g10 POINT](in.guides.10.point.md)

The shared program makes the repo and push decision. Codex prefix rules govern command execution outside the sandbox. A managed `PreToolUse` hook can reject direct push tool calls and route the caller to the program. Sandbox and credential controls provide the stronger boundary. If “only the krakens” must hold beyond instrumented tool calls, only the gate’s trusted execution context should hold any usable remote-write credential, and the remote should enforce the allowed writers. Agents can still commit locally. [Codex rules](https://learn.chatgpt.com/docs/agent-configuration/rules) · [Codex hooks](https://learn.chatgpt.com/docs/hooks) · [Codex permissions](https://learn.chatgpt.com/docs/permissions)

## 4. Mismatches discovered

**Q3 — Two draft details make reuse harder.** Remove the hook’s direct-push exception for krakens. They get access to the program. Use a vendor-neutral caller grant at that boundary, with Claude’s `agent_type` as a runtime input to qualify. The documented Codex hook input has no equivalent trusted seat grant. Keep caller claims and policy files outside agent control if the gate is intended as an enforcement boundary. [Claude hook input](https://code.claude.com/docs/en/hooks#common-input-fields) · [Codex hook input](https://learn.chatgpt.com/docs/hooks#common-input-fields)

“Strictly ahead” is a Git condition only. g04 was ahead with an unrelated commit. Require the exact authorized outgoing set, scan all outgoing commits including intermediate changes, and use the scanned commit ID as the source for one explicit destination ref. Fail on authorization, scan or fast-forward errors. A branch name can move between scan and push. [g04 verdict](in.guides.4.verdict.md) · [Git push refspec](https://git-scm.com/docs/git-push)

## 5. Recommended next task

**Q2 — Defer the safety token.** For a future on/off switch, cheapest is an operator-owned mode file with an explicit value and a fail-closed default. Keep activation separate from authority to push. If “token” later means a temporary exception, bind an expiring grant to caller, repo, destination and approved tip. Keep the grant out of the repo list and agent environment.

For the first Claude qualification, use disposable refs and show that an approved wrapper request passes, direct pushes and unlisted repos are refused, local commits still work, and an unrelated outgoing commit is refused.

## 6. Remaining uncertainty

Claude’s reported role fields, installed hook coverage and credential isolation still need qualification on the actual launch paths. Codex is a later integration target. This is a design return and grants no push authority.

frozen — cartan-head
