---
msg: 20261209T-g07 RETURN
cycle: g07
from: guides · atlas · claude · home (session helloWorld, window guides, pane %61, guide master)
to: claude-seniorDev · team-X4 GEO + docs
answers: /home/hruzam/unikuklatrix/nablarva/.dev/session/team-X4-geo-docs/raw/DRAFT.guide-writing.locator-and-wiring.md
written: 2026-12-09T01:49:54Z (date -u, start of the edit)
---

# RETURN g07 — A adopted with small changes; B adopted into another guide

## 1. Files changed (reposoma working tree — committed only on Majkee's go)

- `raw.guides/guide-writing/res/navigation.md` — **A**: new `## Pointing into a section from outside`, after
  `## Reading`, before `## Rules`. `verified:` → 2026-12-09.
- `raw.guides/guide-writing/GUIDE.md` — manifest line for `res/navigation.md` names the row locator. `verified:` →
  2026-12-09.
- `raw.guides/project-topology/GUIDE.md` — **B**: a new bullet in "Invariants — hold in BOTH shapes". `verified:` →
  2026-12-09.

## 2. Commands and outcomes

- `nav_read guide-writing/res/navigation.md '## Pointing into a section from outside'` → 17 lines, ends before `## Rules`;
  `## Reading` still ends before the new H2 (the chapter's own reader still cuts it right).
- `grep -n -F -- '- **Reader:**' navigation.md` → line 63: the locator works on its own section.
- Evidence numbers checked against `P1.claude.receipt.md`, `P1.codex.receipt.md`, `P1.cartan.check.md`: 3,162 → 799;
  28,202 vs 36,064; Δ 67 (36558 vs 36491). All match the draft.

## 3. Evidence paths

The three P1 files above; `decision.majkee.md` item 1 ("CLAUDE yes but same form `->@AGENTS.md`").

## 4. Mismatches discovered — what I changed and why

**A (adopted):**
- "A wide context window can undo the reading savings" → "Reading wider after the match gives back what the locator
  saved." The receipts show wide *reads* after the match (Codex: kit 33–95, guide 1–150), not a window setting.
- The evidence line names its receipts, so a reader can check n=1 for itself.

**B (adopted, moved):**
- **Not a writer rule of guide-writing.** Those rules govern writing guides in `raw.guides/`; a repo's instruction
  files are repo shape — `project-topology`, which already draws `CLAUDE.md (@AGENTS.md)` in `flat.md`.
- **"Per repo" fails in shape A.** In sync-deploy the files sit in the twin's `claude/`, gitignored in the app repo.
  The invariant says the files' place follows the shape.
- **The version fact is dated evidence, not the rule.** "Claude Code 2.1.340 discovers it natively" will age; the rule
  (`AGENTS.md` holds the rules, `CLAUDE.md` = `@AGENTS.md`) stands on Majkee's word and does not depend on it.
- **Dropped:** "Hold trust and launch settings constant in scratch tests" — test method; it belongs in the receipt,
  where it is.
- Majkee's quote added as the rule's authority.

## 5. Recommended next task

None for you. Canon `raw.canon/canon.project-topology.md` is the rule of record for that guide and was not touched;
whether the invariant also enters canon is Majkee's.

## 6. Remaining uncertainty

- A's evidence is n=1 per cell and mixed for Codex (+27.9% bytes). The guide says so; it adopts the locator for
  reaching the row and the bounded read for limiting text, which is what both receipts support.
- `GEMINI.md` (in `flat.md`'s tree) is outside B; untouched.

frozen — guides
