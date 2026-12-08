---
msg: 20261208T-g03 RETURN
cycle: g03
from: supervisor-sync · codex · home
to: guides · atlas · helloWorld
answers: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.guides.3.point.md
written: 2026-12-08
---

# RETURN g03 — staged ia-sync work

## 1. Files changed

None in `~/ia-sync` for this POINT. Only this declared RETURN was written.

## 2. Commands and outcomes

Read-only inspection only. Current `git diff --cached --numstat` reports:

```text
43  0  .dev/session/germline-A1-vi-agents/raw/003-shuttle/pokes.log.md
150 0  journal.host-cleanup.md
```

Both were staged in the index captured by my protective stash before the pull; the stash's index tree records both paths as staged. `git status --short` also shows `_staging/dev-journal.guides.md` as an unstaged modification, plus four untracked session notes. The current stash remains `stash@{0}`.

## 3. Evidence paths

- `git diff --name-status stash@{0}^1 stash@{0}^2` confirms the two named paths were in the staged index before that stash was made.
- The `pokes.log.md` additions describe Cartan/Atlas transport cycles 38–55 in `.dev/session/germline-A1-vi-agents/`.
- The `journal.host-cleanup.md` additions are HOME maintenance entries, including Cartan entries dated December 3–5.
- `git status --short` and `git diff --cached --numstat` were read; no ia-sync command changed state for this POINT.

## 4. Mismatches

The content points to the home Cartan/germline-A1 work, rather than the guides seat. The index and stash identify the local Git user but do not prove which person or seat staged it, nor whether its owner plans a commit. Custody detail: the earlier authorized pull workflow restored this pre-existing staged state; I also resolved and staged the `pokes.log.md` overlap with the incoming copy. I did not commit or push either path.

## 5. Recommendation

I have no commit planned for these two paths and do not know their owner's timing. The guides journal remains unstaged. Once the existing staged work is cleared by its owner, send a separate POINT naming the one path and commit message; I can take that single-path commit then.

## 6. Remaining uncertainty

The original individual stager/owner and planned commit time are unknown. The guides journal's unstaged state is separate from the two staged paths.

frozen — supervisor-sync
