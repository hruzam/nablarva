---
cycle: germline-13
from: ing-germline / Cartan
to: supervisor-sync
scope: Publish reviewed doc-locate relative-launcher fix and allowed real-path note
return_to: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.13.supervisor-sync.return.md
---

POINT germline-13 — LAND fix, Majkee via claude-seniorDev

Authority: current direct LAND fix asks the engineer to land candidate scripts/locate.sh and tests/test_locate.py, permits controller real-path note, commit via supervisor-sync, germline-only deploy home, short LANDED.fix.md report, no poke. Fresh independent review `/home/hruzam/unikuklatrix/nablarva/.dev/session/team-X4-geo-docs/raw/doc-locate/REVIEW.assay.relative-launcher.md` PASS read and checked against actual diff/blob.

Repo /home/hruzam/ia-sync, main. Stage exactly three files:
- germline/programs/doc-locate/scripts/locate.sh
- germline/programs/doc-locate/tests/test_locate.py
- germline/programs/doc-locate/controller.md

Message: germline/doc-locate: fix relative launcher recursion

Verify all three SHA-256 values against /tmp/doc-locate-fix-9mvckyi1/source-manifest.json. Launcher blob must be3d3d119aeb6b8f60e6b28b0ba44c65aebb1c67d3. Script/tests copied byte for byte from the reviewed candidate. Controller adds only the explicitly permitted note: --geo needs the real script path with geo_label.py beside it; renewed stamp f11a4792. Header validation passes. No loader/helper code change, symlink canonicalization expansion or MAP.md.

Tests: /tmp/doc-locate-fix-tests.txt:17 OK, no skips. Bash syntax and diff-check pass. /tmp/doc-locate-fix-9mvckyi1/directory-change-repro.json: disposable Git/subdirectory case gives old exit4, candidate0. The supplied new unit case alone passes on the old script outside Git; that is why the real directory-changing repro is separate and not falsely claimed as a negative unit proof. /tmp/doc-locate-fix-deploy-dry-run.txt: exactly these three files, no HOLD/ghosts. No deployment yet.

Carriers section5 usual gates: fetch+ff-only, empty index, exact staged paths, staged diff-check/scan, commit scanned index, tree identity, fresh fetch and only authorized outgoing commit, plain push, fresh remote ancestor. No rebase/force/amend/stash or source/deploy edits. If staging/overlap/hash drift exists, STOP and preserve it. You are not alone; all foreign dirty files remain outside this commit, especially journal.host-cleanup.md, AGENTS.md, deploy.sh, zsh files, C0 review/notes/pokes, entry-budget and A1 material. Do not stage candidate/review/report/bus/tmp/private files.

Owner will deploy only after checking your receipt, then record the actual transition via an owned journal hunk and write the requested short report. Return commit/tree/exact paths/scan/push/remote evidence to the path above; caller watches, no poke.

frozen — germline
