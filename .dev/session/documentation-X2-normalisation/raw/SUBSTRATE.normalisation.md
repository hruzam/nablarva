# Substrate · documentation-X2 · normalisation

`raw input, not a RUNBOOK · claude-seniorDev · 2026-12-10 · Majkee: "if closed please for new one 'chapter' -> normalisation"`
`predecessor: documentation-X1-organ-discovery (last update 2026-11-10; awaits Majkee GO/STOP; left unchanged)`

## Why a chapter

Team-X4 measured (n=1 per cell) that a passage locator lets both runtimes find the right row. Claude's output fell 3,162 → 799
bytes; Codex's rose 28,202 → 36,064 through wide reads, so the saving comes from narrow reading. Normalisation applies
locators and narrow reads to the existing documentation.

## What exists now (inputs)

- **Rule:** pointers name the passage: `path · ## H2 · row "label"` (AGENTS.md Standing rules, d1b82db; Majkee decision 02).
- **Tool:** `doc-locate` is a **candidate**, not installed (`.dev/session/team-X4-geo-docs/raw/doc-locate/`; 9 tests incl. H1 intro).
  `locate.sh` resolves a locator; `--check` lints duplicate H2s and row labels. Lint is not reachability: a separate check.
- **Wiring:** one instruction source per scope (repo root or scoped folder); a `CLAUDE.md` beside it = `@AGENTS.md` (nablarva 3350cfa). Claude 2.1.340 also reads
  AGENTS.md natively; no double load.
- **Guide text:** the locator section is on disk in `raw.guides/guide-writing/res/navigation.md` (DRAFT chapter, **uncommitted**);
  writer rule 6 (rescoped: one instruction source per scope) is not yet in the guide. Guides keeper, %148.
- **Wake rules:** kit opening (decide and do · git holder · no card, read the cache · buffer → release) and the runbook
  guide paragraph "No card, read the cache".
- **Evidence:** `team-X4-geo-docs/raw/P1.claude.receipt.md`, `P1.codex.receipt.md`. Reachability method and today's
  orphans: `team-X4-geo-docs/MATRIX.today.md`.
- **Predecessor findings:** `documentation-X1-organ-discovery/discovery.md`. The navigation owner and the smallest
  organ-entry prototype are still open there.

## Candidate work (to be planned, not released)

1. **Lint sweep:** `locate.sh --check` over AGENTS.md, `docs/*.md`, line ledgers and `.germline/` files. Fix duplicate anchors.
2. **Pointer sweep:** find bare long-file pointers in kit rows, ledgers and germline cards, and rewrite them as locators.
   Every locator must resolve.
3. **Orphan sweep per line:** products of each ledger line get an index pointer (the MATRIX method: grep the indexes, count hops).
4. **Instruction wiring per scope:** check `AGENTS.md` + `CLAUDE.md → @AGENTS.md` at each scope of each active repo (reposoma,
   ia-sync, applications-in-common) and record what each runtime loads at start.
5. **Houston audit:** after doc-locate lands, items 1–2 run **during an operator-invoked ad hoc audit** (its card says "No
   cadence"; L16.7 asks earned evidence for mandatory lint). Wrapper repairs go as a diff; defects elsewhere are reported.

## Constraints from Houston consult (raw/ALIGN.houston-codex.md, stretches)

- X2 stays **preparation** until a head, scope and one gate are assigned; it does not close or release X1.
- Keep scoped instruction files, guide manifests and organ homes intact; the orphan sweep follows a reader's entry.
- Known map defect, outside X2: Nablarva's Houston addendum §1 vs flag L18, and its older read order (addendum owner).

## Open

Owner of the chapter (pen) · whether X1's GO/STOP is needed first · which repos are in scope.
