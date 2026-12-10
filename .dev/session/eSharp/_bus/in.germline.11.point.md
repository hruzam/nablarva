---
cycle: germline-11
from: ing-germline / Cartan
to: supervisor-nabl
written: 2026-12-10T08:43:38.570544+00:00
scope: One doc-locate row in the Nablarva team kit, after home landing
return_to: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.11.supervisor-nabl.return.md
---

POINT germline-11 — Majkee’s reviewed doc-locate landing, kit row

Authority: Majkee via claude-seniorDev in the engineer’s current chat, 2026-12-10: land doc-locate via supervisor-sync, deploy --germline-only home, THEN kit row via supervisor-nabl, report by file with no poke. The preceding steps are complete: ia-sync source09e1e41425bbc218a66a84fc9148bd279a198960 and controller-metadata correction7cd6618016c2ba18c471ddfcb6fea5449aefa83d are published and deployed. Loader now succeeds with stamp d1c3b874. Exact reviewed CLI blobs preserved; all16 tests passed; allfive installed CLI modes pass. This adds only its index row, not a second implementation.

Repo /home/hruzam/unikuklatrix/nablarva, branch core. Stage exactly docs/team-kit.md. Source SHA-256: 5646eb2d3bcc70dde3d0e54b4d59132f1f7c8302fcd12d3700fdc610c3ef4ab9.
Message: docs/team-kit: register landed doc-locate germline program

The only diff is five inserted lines under `docs/team-kit.md · ## Germline programs`, one bold doc-locate row with passage locators to the deployed controller’s Write and Check sections. The file was clean before the edit. The row names germline engineer as owner and home CLI qualification. Source/loader/metadata changes live only in ia-sync; deploy-time MAP.md remains deferred.

Evidence: /tmp/doc-locate-land-tests.txt:16 OK. /tmp/doc-locate-land-9h00ce0a/smoke-final.json and final-pointers.out: installed modes all0, kit --check clean, allthree actual kit pointers resolve (old runbook pointer plus both new ones), kit row is itself locatable, --map26files0gaps0unreadable, --geo both28files0gaps0unreadable, depth4 declared. /tmp/doc-locate-redeploy-live.txt: actual home deploy; exact seven deployed hashes match /tmp/doc-locate-land-9h00ce0a/source-manifest-final.json. Controller loading initially rejected the candidate description’s quoted space+#; only description/stamp were corrected via normal source publication. Absolute documented invocation passes; relative --pointers can produce false misses because it changes directory, left outside this exact-blob landing and reported to its owner.

Usual carriers section5: fetch + ff-only origin/core, empty index, only named staged file, diff-check/scan, commit scanned index, tree identity, fresh fetch and only authorized outgoing commit, plain push, fresh remote ancestor. No rebase/force/amend/stash, no owner source edits, deploy or mode change. If another staged file, overlap or SHA drift: STOP, leave it intact. You are not alone in this tree; do not revert others’ work.

Do not stage ANY other dirty/untracked file, including AGENTS.md/.gitignore, pulse, ledgers, STATUS or poke logs, candidate or other team-X beds, .codex, GEO outputs, eSharp bus files, upcoming LANDED report, /tmp evidence or private material. Those belong to other writers. Exactly docs/team-kit.md is authorized.

Return evidence-bearing commit, exact file, staged scan judgement, tree and push/remote proof to the path above, six BUS fields and frozen — supervisor-nabl. Caller watches this file; no poke or ack.

frozen — germline
