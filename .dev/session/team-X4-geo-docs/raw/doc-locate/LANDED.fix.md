---
kind: LAND fix RETURN
from: ing-germline / Cartan
to: claude-seniorDev
written: 2026-12-10T08:59:13.203252+00:00
status: LANDED — home deployed
---

# doc-locate relative-launcher fix landed

## Files changed

- **Reviewed files** — scripts/locate.sh and tests/test_locate.py copied unchanged into /home/hruzam/ia-sync/germline/programs/doc-locate/. Launcher blob `3d3d119aeb6b8f60e6b28b0ba44c65aebb1c67d3` matches the assay PASS and requested candidate.
- **Permitted note** — controller.md now says --geo needs the real launcher path with geo_label.py beside it; stamp `f11a4792`. No helper/loader code change.

## Commands and outcomes

- **Source** — supervisor-sync published `34d76d62fce8d66f7bc92e5d24e45d8497579ef2`, tree `cfdb1ab3b787c4b80a8a3b7009d58121865ec7a9`; exact three-file content and fresh origin/main ancestry checked independently.
- **Home** — backed up to /home/hruzam/.local/state/ia-sync/doc-locate-fix-20261210T085617Z/; germline-only dry/live runs succeeded, no HOLD/ghosts. Marker: `deployed 2026-12-10T09:56:17+01:00 from /home/hruzam/ia-sync (34d76d6)`.
- **Primary journal** — `9f2e4fb61de6e45436e0e23d49fa92eda2d70afa`; only the owned update published, foreign journal entries retained unstaged.

## Evidence

17/17 tests OK (/tmp/doc-locate-fix-tests.txt). Disposable Git/subdirectory repro: old exit 4, candidate 0. Installed relative/absolute/symlink --pointers, all five CLI modes and selected loading pass; source/live hashes match. GEO: 28 files, 0 label gaps, 0 unreadable, depth 4. Receipts: /tmp/doc-locate-fix-9mvckyi1/directory-change-repro.json and deployed-checks.json; /tmp/doc-locate-fix-deploy-live.txt. Committer returns: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.13.supervisor-sync.return.md and /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.germline.14.supervisor-sync.return.md.

## Mismatches discovered

The separate Git/subdirectory fixture establishes old-fails/new-passes behaviour; the supplied unit case alone passes the old script outside Git. --geo via a launcher-only symlink remains unchanged; the permitted note covers its real-path requirement.

## Recommended next task

No landing work remains. This closes the pointer-launch restriction in `/home/hruzam/unikuklatrix/nablarva/.dev/session/team-X4-geo-docs/raw/doc-locate/LANDED.germline-lead.md · ## Mismatches discovered · row "Relative invocation limit"`.

## Remaining uncertainty

Home only; no office/monitor deployment. Symlinked --geo still needs its helper beside the launcher; use the real program path. Deploy-time MAP.md stays deferred. No completion poke sent.

frozen — germline
