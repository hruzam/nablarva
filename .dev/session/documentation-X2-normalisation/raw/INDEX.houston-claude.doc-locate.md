---
kind: houston consult (claude, headless, nablarva CWD)
date: 2026-12-10T08:36:47Z
asked-by: claude-seniorDev for Majkee ("via Houston -> list index in project documentation including appropriate helper write-find approach")
run: cd ~/unikuklatrix/nablarva && claude -p --agent houston (read-only tools)
---


Route: spawned by a parent agent → child; otherwise main session (canary: cl-e1a94c37).
/home/hruzam/.germline/agents/houston/identity.md · stamp: 3702b18f
/home/hruzam/.germline/agents/houston/binding.claude.md · stamp: 6181ad36
/home/hruzam/unikuklatrix/nablarva/.germline/agents/houston/nablarva.md · stamp: e1997c57
/home/hruzam/.germline/agents/houston/cards/consult.md · stamp: 5435b1c7

**card: consult · verdict: stretches.** No files written. V = verified by reading; I = inferred: houston.

**1. Where to index it (one home: the kit row; everything else points to it)**
- **Required.** `docs/team-kit.md · ## Germline programs · row "doc-locate"`. That section already lists germline programs as `before:` rows (V). Proposed row: `- **doc-locate**, read or check a passage locator — `~/.germline/programs/doc-locate/controller.md` (Write, then Check) · germline engineer · `before: writing a pointer, or publishing a document others will point into`` (I).
- **Required.** `AGENTS.md · ## Standing rules · row "Pointers name the passage"`. Add one clause at the end: "Tool: `docs/team-kit.md · ## Germline programs · row "doc-locate"`." This line is a draft diff for Majkee (RUNBOOK.draft K6, V). The same row says germline controllers are bound by `~/ia-sync/germline/README.md`. That README has no "passage" or "locator" text in it (V by grep). Either the claim is stale or the README needs the rule. That decision belongs to the germline owner.
- **Optional, after landing.** `.dev/session/documentation-X.ledger.md · ## Standing`. Change "germline candidate, team-X4" to a pointer to the kit row (V that the current text is there).
- **Leave out:** the wake rows at the top of team-kit, because the AGENTS rule already covers wake; PROJECT-DESIGN and ARCHITECTURE, because this is a tool, not an organ (L16.9); and HELP.md, because it is the operator's private file (I).

**2. How seats write and find**
- **wake:** the AGENTS rule only. Know the locator form; you don't need to run anything.
- **before: writing a pointer:** write the locator as one backticked span. Then run `--pointers <file>` and check that the "checked" count matches what you wrote. `0 checked` also passes (V, RUNBOOK.draft · Pointer rule).
- **before: publishing a document others will point into:** give it a `description:` or a clear H1, use one H2 per anchor and bold row labels, then run `--check <file>` (V, controller · ## Write).
- **before: reading a long file:** use `locate '<locator>'`. Exit 3 means stop and ask; never guess. To choose a file, use `--map <dir> [depth]`.
- **`--geo` is `on-order`:** a GEO-label view for germline and doc owners, not a routine for every seat. It needs Python and stops at depth 4 (V, controller) (I).

**3. Locks**
- **L6 fits, with one gap.** The source is in `~/ia-sync/germline/programs/doc-locate/` (V). The ia-sync controller has stamp `745ec5ac`, but the bed's candidate has `e3a3eed8` (V), so two versions exist. After review, only the deployed copy should be pointed at.
- **L9′ fits.** The index goes in a conventions doc (addendum §1), not in pulse or STATUS. But the controller's "Why" cites `raw/P1.cartan.check.md`, which sits in a bed that will be pruned. A durable doc needs a commit pin there (identity, Evidence discipline 7) (V/I).
- **L16 stretches.** L16.10 (one home per fact) is met by the single kit row. L16.7 (ceremony must be earned) means `--pointers` stays a rule for writers, not a required gate, lint or CI step. The evidence so far is n=1 per cell (V, controller · Why).
- **L21 fits.** This is a read-only document tool, not a shared layer or transport, and it releases nothing (I).
- **Addendum fits.** §1 makes `docs/<topic>.md` the home for conventions; team-kit's scope line says "pointers only" (V).

**4. What has to wait until it lands**
- `~/.germline/programs/doc-locate/` does not exist yet. Only pane-look, private-rsync and push-gate are deployed (V). So the kit row, the AGENTS clause and the ledger update all wait for deploy. Until then, the RUNBOOK.draft "Fixed facts" candidate path stays, under the head's pen.
- Choose the final controller stamp, then reconcile the two copies.
- HELP.md has no `--geo` section, and line 11 points at the future path (V). Updating it is the operator's choice.

**Not checked:** whether `/germline` lists the new program, and whether the 10 tests pass.
