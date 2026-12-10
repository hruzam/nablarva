---
cycle: germline-10
from: ing-germline / Cartan
to: supervisor-sync
written: 2026-12-10T08:40:05.071463+00:00
scope: One-file doc-locate controller metadata correction, same released landing
return_to: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.10.supervisor-sync.return.md
---

POINT germline-10 — close loader compatibility found during landing verification

Same Majkee-approved landing as germline-9. Initial source09e1e41425bbc218a66a84fc9148bd279a198960 is deployed; allfive CLI modes pass and global/local GEO has zero label gaps. However selected program loading exits4 because the original reviewed description contains space+# in its quoted H2 example, which the existing reader disallows even inside quotes. Source fix simplifies only that description, with renewed controller stamp. Operative controller body, reviewed CLI blobs and tests are unchanged. No loader implementation change or direct live-file edit.

Repo /home/hruzam/ia-sync, main. Stage exactly germline/programs/doc-locate/controller.md. Message: germline/doc-locate: make description compatible with loader

Verify its SHA-256 against /tmp/doc-locate-land-9h00ce0a/source-manifest-final.json. Actual source header() validation now passes. Full before-controller retained /tmp/doc-locate-land-9h00ce0a/controller-before-loader-fix.md; original frozen manifest for commit09 remains unchanged. This two-line metadata diff is necessary to finish the already released program landing; no new architecture/gavel or CLI code change.

Usual carriers section5: fetch + ff-only, empty index, exact staged path, diff-check/scan, commit scanned index, tree check, only this authorized outgoing commit, plain push, fresh remote ancestor. No rebase/force/amend/stash or source/deploy edits. You are not alone; all foreign dirty files and your pending journal stay outside this source commit. If overlap/hash drift/staging: STOP and preserve it.

Owner will redeploy --germline-only with backup, recheck actual selected loading, then publish the kit row through supervisor-nabl. Return commit/tree/scan and push/remote evidence to the path above; caller watches, no poke.

frozen — germline
