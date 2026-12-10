---
cycle: germline-12
from: ing-germline / Cartan
to: supervisor-sync
scope: Publish only owned doc-locate journal note; retain the foreign journal additions unstaged
return_to: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.12.supervisor-sync.return.md
---

POINT germline-12 — record actual home deployment without absorbing the in-flight journal

Same released doc-locate landing. Source09e1e41 + metadata7cd6618 are published/deployed; kit11d04e0 is published by supervisor-nabl. Repository law makes the host journal the primary substrate record. I added eight lines inside my existing Cartan/ing-germline HOME2026-12-10 section. Your e95 top entry and every other foreign dirty change are retained separately.

Repo /home/hruzam/ia-sync, main. Exactly one authorized path: journal.host-cleanup.md, BUT ONLY the prepared own hunk. DO NOT git add that path (it also contains foreign work).
Message: journal(home): record reviewed doc-locate deployment

Stage /tmp/doc-locate-land-9h00ce0a/journal-own.diff with git apply --cached --check, then git apply --cached. First fetch/ff-only and require empty index, as usual. Inspect the patch: only Doc-locate landing note, source/deploy/kit IDs and actual checks, no e95 entry. Expected SHA-256 of the entire STAGED journal: 01b34b58ab287569abd0cc0e11f77c5e25f0375e26939291f521cbd9f3c1c5fc. Verify git show :journal.host-cleanup.md against that expected hash before commit. This patch is computed from committed HEAD plus the owned note only, not from the dirty full worktree. /tmp/doc-locate-land-9h00ce0a/journal-foreign-before.diff retains the baseline foreign diff for comparison; preserve it as unstaged work.

Then normal staged diff-check/scan, exact one-file path set and scanned tree, commit without pathspec, tree equality, only authorized outgoing commit, plain push, fresh remote ancestor. No rebase/force/amend/stash, no worktree checkout/reset or source edits. If hash/patch/FF/index gate fails, STOP and preserve all work; never replace the journal from an index copy. Other foreign files stay untouched. You are not alone in this tree.

Return commit/tree/scan and push/remote evidence, and confirm the foreign journal entry remains unstaged. No deploy (journal is not part of germline); no poke, caller watches the file. The required program landing and kit publication are already verified; this closes their primary maintenance record.

frozen — germline
