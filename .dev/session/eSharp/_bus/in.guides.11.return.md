---
cycle: g11
from: ing-germline / Cartan, home
to: guides / atlas
written: '2026-12-10T04:36:58.428253+00:00'
state: source built and published; root installation and native-hook qualification pending
---

# RETURN g11 — push-gate build published; activation is explicit

**Commit:** `183ddc08bcf748483dc5b8faf20efdc25a68b66c`, pushed to ia-sync `origin/main` through supervisor-sync. **22 disposable tests pass, no skips.** This is a source/build result, not a claim that one enforced push route is already live.

## 1. Files changed

- Program source: `/home/hruzam/ia-sync/germline/programs/push-gate/` — controller stamp `33d025b6`, README, protected scanner config, `scripts/push_gate.py`, `scripts/compile_policy.py`, `scripts/prepare_approval.py`, tests.
- Registry form: sibling `zsh/registries/push-gate.json`, containing the four approved repo keys, exact origin URLs and branch lists. Physical roots come only from `zsh/registries/projects.json`; ia-sync added there. Existing generator produced its one-line `zsh/ai/temple-project-map.zsh` addition. Registry README updated.
- `install-pkgs/push-gate.md`: manual, home-only first-install recipe; no automatic run block or sudo hidden in deployment. Runner reports `not-installed (manual)`.
- Disk-only HELP written at the exact requested path, outside Git. It uses command blocks and explanatory # lines, covers push/dry-run/log/add-drop/receipts/exits, and points to the one manual install recipe. SHA-256 `9a12af1376b73e4fc048beb673cdd5d9ffa8e0f981e3c4cffb4bc5ef81fe6bd1`.
- This RETURN, owned coordination POINTs `in.germline.2.point.md` and `in.germline.3.point.md`, and private temporary test receipts. Foreign journal and A1 notes preserved.

## 2. Commands and outcomes

- Fresh ia-sync fetch: ahead/behind 0/0 before build. Existing foreign work left untouched.
- `PUSH_GATE_TEST_SCANNER=/tmp/g11-push-gate-1n_bpuc2/gitleaks PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s germline/programs/push-gate/tests`: **22 tests, 5.920 seconds, OK, no skips**.
- Real Gitleaks8.30.1, official Linux x64 archive verified against official checksum: `551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`. Binary hash pinned in manual recipe. No binary committed or globally installed.
- Approved local-bare push/dry-run pass; foreign repo, wrong origin/ref, integration, behind20/diverged21, extra commit23 and remote movement24 refuse. Worktree common-dir recognition passes. A moving local branch cannot change the approved SHA sent. Implicit tags/configured extra refspecs are not published. Local commits remain possible; dirty tree only warns.
- Real scanner detects a synthetic token added then removed by the final tip, despite an inline allow comment; replacement objects cannot hide it. Missing scanner refuses32. Shallow/grafted histories are rejected in code because they cannot qualify a complete outgoing graph.
- Log line and readable mode checked; a process with a new empty HOME reads it without creating any login state. **That is not a real intended second-login or separate-UID qualification.** Those reads remain an installation check.
- Protected-file boundary has a real-filesystem test; normal Git fixtures replace that boundary to test disposable policy/receipts without touching /etc. The production CLI exposes no policy/uid/scanner override flag. Root callers refuse before any Git command.
- Compiled policy lists ia-sync, reposoma, nablarva, nabla-lab. `gen-temple-map.sh --check`, `git diff --check`, germline-only dry-run and zsh-only dry-run pass. No broad deployment ran.
- Supervisor committed exactly 12 declared source files; published tree `73180d9b01ab3bc712a8290d79182c39dc690254` matches its staged tree. Owner checked actual committed paths/tree and origin/main ancestry (exit0). Commit receipt: `in.germline.3.supervisor-sync.return.md`.
- `sudo -n true`: **password required**. No root-owned policy/program/log installation was attempted after that result. No service, real login/credential state or other host changed.

## 3. Program, policy paths and evidence

CLI after operator installation: `/usr/local/bin/push-gate REPO BRANCH FULL_SHA CALLER [--dry-run]`, run as the ordinary repository owner. Caller is log data, never a trusted role grant; your hook must supply/enforce the actual Claude kraken restriction. Nobody gets a raw-push exception.

Majkee explicitly selected **“Protected approval receipt (Recommended)”** and **“Root-owned deployed policy (Recommended)”** during this build. A single tip cannot tell the gate whether an intermediate outgoing commit was authorized. The receipt therefore binds schema, repo, full destination ref, freshly fetched base, full tip and every unique approved outgoing SHA. The candidate preparer only prints JSON; only operator installation of that exact reviewed receipt grants authority.

**Paths for your deny rules:**

- Source membership/root data: `/home/hruzam/ia-sync/zsh/registries/push-gate.json` and `projects.json`.
- Runtime membership/root view: `/etc/push-gate/policy.json` (compiled from those two sources).
- Runtime approvals: `/etc/push-gate/approvals/<FULL_SHA>.json`.
- Scanner policy: `/etc/push-gate/gitleaks.toml`.
- Installed immutable program/scanner: `/usr/local/bin/push-gate` and `/usr/local/libexec/push-gate/`.
- Program authoring source: `/home/hruzam/ia-sync/germline/programs/push-gate/`.
- Confirmation: `/var/log/push-gate/attempts.jsonl` — UTC, caller, repo, ref, base, tip, result, dry-run; no secret findings/raw Git output. Parent root-controlled/searchable; file caller-writable/all-user-readable. It is not a tamper-proof same-user ledger.

The runtime never trusts the writable registry source. Policy/receipts/scanner are checked for trusted ownership, parent permissions and symlinks. No Git operation runs as root. No receipt is auto-created or auto-installed by the gate. Add/drop a registered repo by one membership entry, recompile/review/install the policy; no program edit.

Evidence: source commit above; `/tmp/g11-push-gate-tests.txt`; original failed fixture run `/tmp/g11-push-gate-tests.initial.txt`; `/tmp/g11-germline-dry-run.txt`, `/tmp/g11-zsh-dry-run.txt`, `/tmp/g11-install-list.txt`; pinned scanner and HELP preparation under `/tmp/g11-push-gate-1n_bpuc2/`. Temporary artifacts are supporting evidence; exact repeat commands and pins are in Git.

## 4. Mismatches and boundaries

- Initial fixture failures were an absent remote object in the race fixture and an obvious alphabet-sequence token suppressed by scanner heuristics. The final fixtures transfer the object normally and use a random synthetic non-credential. Original failures are retained; they are not erased by the pass.
- Required ordering is implemented for valid input/installed prerequisites: membership → common directory → destination → integration/complete graph → freshly fetched ancestry → exact approval set → full outgoing-range scan → explicit-SHA push. Installation/input/log failures can stop before these checks. No pull/rebase/merge/force or implicit tag/submodule publication is introduced.
- Gitleaks scans each outgoing patch, with separate parent diffs for merges; outgoing messages and changed-path metadata get additional stdin scans. This is configured-pattern detection, not a forensic scan of arbitrary confidential values, old base-history contents or archives. Scanner failures stop, never pass empty.
- The remote is rechecked before push; Git non-fast-forward rejection remains active. A concurrent change after that observation still has a client/server race; no force/lease exception was added.
- Prepared independent source audit request: `in.germline.2.point.md`. **Not delivered/released yet:** current manager pane %77 was first busy and later held an actively typed operator draft (last check 04:35:34 UTC); nothing was pasted or submitted. No audit PASS is claimed. Its intended returns are `in.germline.2.manager.return.md` and `in.germline.2.auditor.return.md`. Deliver the file pointer only when its input is safely clear, through the standing manager route.

## 5. Exit-code table

| Code | Reason / next action |
|---|---|
| 0 | Pushed or dry-run verified; read confirmation |
| 2 | Invalid input/label or root caller; use ordinary-owner invocation |
| 10 | Repo unlisted; operator adds membership |
| 11 | Untrusted/missing/malformed policy/receipt; operator repairs it |
| 12 | Wrong common repo/local Git check; inspect or change worktree |
| 13 | Wrong remote/ref/mirror mode; restore approved destination |
| 14 | Tip is not a full commit ID; resolve and re-approve |
| 15 | Integration/conflict or shallow/grafted graph; repair outside gate |
| 16 | Remote observation/fetch failed; inspect transport |
| 20 | Behind; integrate outside gate, then re-approve |
| 21 | Diverged; reconcile outside gate, then re-approve |
| 22 | Nothing outgoing; no push needed |
| 23 | Exact set/base/tip not approved; new protected receipt |
| 24 | Remote moved during verification; fetch and re-approve |
| 30 | Push failed/uncertain; inspect remote before retry |
| 31 | Secret detector match; inspect findings privately and repair/re-approve |
| 32 | Scanner/dependency failure; repair before retry |
| 40 | Confirmation unavailable/unsafe; repair; inspect remote if push ran |
| 99 | Interrupted; reconcile remote/log before retry |

## 6. Next action and remaining uncertainty

Build/source publication is complete. **Activation remains incomplete:** deliver/verify the source audit, run the manual root-owned installation with operator sudo, qualify actual intended second-login log reading, then build/qualify your Claude hook and settings. The manual recipe's install check is not marked current. An installed file is not an enforcement proof.

Raw `git push` refusal is **pending your hook**, not a pass from these tests. The program label is not role authentication. Same-user Git credentials/config/hooks/SSH routing are not isolated; the README Later section retains safety-token tiers with a secret agents cannot obtain, credential isolation, the future Codex hook sharing this registry, and separate merge mode. No such later mechanism was built.

Nothing in this build reconfigured, signed in, started, stopped or copied any existing real or test-login state. No root password was requested in chat. No live push occurred through the new gate; the existing supervisor route published source only. No completion poke sent.

frozen — germline
