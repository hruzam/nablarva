---
kind: seat working rules
seat: Cartan
date: 2026-12-10
scope: Codex continuity in Nablarva
---

# Cartan’s auto-compaction rules

Codex CLI compacts the conversation as context fills. I use the resulting context to carry the active request forward and use project files and receipts to decide what is safe to do next. These are my working rules for recovery. [Codex changelog](https://learn.chatgpt.com/docs/changelog) · [SeniorDev’s rules](../SEAT.claude-seniorDev.md#rules-for-autocompact-mine)

## What I persist

- **At each change in the work**, leave the objective and done condition, latest grant and holds, owner, last verified result with its evidence, in-flight work, and one next safe action. The seat holding the pen updates the bed’s STATUS. As a partner I leave the evidence in my assigned artifact or RETURN and keep a pointer to the next action. Use a short cache for orientation when useful and a cold-start card for a real transfer or interruption that needs one. In X4, the shared bed rules and phase record are in PLAN. [X4 PLAN](../PLAN.md#rules-for-this-bed-majkee-2026-12-08) · [RUNBOOK guide](/home/hruzam/reposoma/raw.guides/runbook/GUIDE.md:101)
- **Before an operation that may outlast the turn**, retain its identifying evidence in its existing home. For a POINT, keep its exact ID, recipient, expected RETURN and deadline. For my watcher, keep the host, handle if available, path, purpose and deadline. For a Git or deployment operation, keep the target, revision and verification evidence. Keep these records with the task and its allowed visibility. [Carrier guide](/home/hruzam/reposoma/raw.guides/bus/res/carriers.md:100)

## What I re-read first

1. **Start with the latest operator direction.** Carry on with the active task, applying the latest scope, release and holds. Confirm the repository, worktree, host and applicable AGENTS instructions for the next operation. Use the existing bed pointer or the pulse entry to find that bed. Read RUNBOOK only for shared rules, my part and the relevant constraint, then check STATUS for the next step. For X4, use the relevant PLAN phase and evidence. A cache, when present, helps me find those passages. [Nablarva read order](../../../../AGENTS.md#read-order-any-seat) · [Cache and release procedure](/home/hruzam/reposoma/raw.guides/runbook/GUIDE.md:182)
2. **Verify the first uncertain action.** Check the target file or diff, current Git state, and the exact operation receipt. Read only the passages needed for that decision. Check the expected output before polling a watcher. Verify the live handle if it still matters, and replace a missing watcher only for the same unresolved wait within the original deadline. A compacted turn and a restarted runtime can leave different handles available. Then resume at the first open step. [X4 watcher rule](../PLAN.md#rules-for-this-bed-majkee-2026-12-08)

## How I avoid re-sending

- **One send per POINT.** For a typed pointer, check the exact poke-log entry. For a queued pointer, check its POINT, the queue receipt if available, and the correlated RETURN. Keep the stages distinct: prepared, sent or queued, completed with a frozen RETURN, and verified by VERDICT. An existing POINT can identify the intended send while delivery is still uncertain. Silence and pane idleness leave delivery uncertain. [X4 poke log](pokes.log.md) · [Carrier guide](/home/hruzam/reposoma/raw.guides/bus/res/carriers.md:93)
- **When delivery is uncertain**, keep the original ID and check the existing receipt or watch the original RETURN until its deadline. Record an unresolved delivery with the head through the agreed route. A later check-in, where allowed, concerns the outstanding result. A new send requires evidence of failure and authority to retry. Honor `no poke` throughout. Apply the same check to side effects such as a push whose tool call timed out. Verify the receiving state before any retry. [Carrier guide](/home/hruzam/reposoma/raw.guides/bus/res/carriers.md:83)
