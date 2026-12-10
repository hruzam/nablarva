# Substrate · documentation-X2 · normalisation

`raw input, not a RUNBOOK · claude-seniorDev · 2026-12-10 · Majkee: "if closed please for new one 'chapter' -> normalisation"`
`predecessor: documentation-X1-organ-discovery (last update 2026-11-10; awaits Majkee GO/STOP; left unchanged)`

## Why a chapter

Team-X4 proved one way of reading and one way of pointing that both runtimes use cheaply. Normalisation applies
it to the existing documentation, so every product is reachable by one locator and no seat has to read whole files.

## What exists now (inputs)

- **Rule:** pointers name the passage: `path · ## H2 · row "label"` (AGENTS.md Standing rules, d1b82db; Majkee decision 02).
- **Tool:** `doc-locate`. `locate.sh` resolves a locator, and `--check` lints duplicate H2s and row labels. Candidate at
  `.dev/session/team-X4-geo-docs/raw/doc-locate/` (8/8 tests), being landed by germline-lead as a global germline program.
- **Wiring:** one `AGENTS.md` per repo, `CLAUDE.md` = `@AGENTS.md` (nablarva 3350cfa). Claude 2.1.340 also reads
  AGENTS.md natively; no double load.
- **Guide text:** the locator section and writer rule 6 drafted for `raw.guides/guide-writing` (guides keeper, %148).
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
4. **Instruction wiring per repo:** check `AGENTS.md` + `CLAUDE.md → @AGENTS.md` in each active repo (reposoma,
   ia-sync, applications-in-common) and record what each runtime loads at start.
5. **Houston audit:** after doc-locate lands, its audit clause makes items 1–2 a recurring `mech` check.

## Open

Owner of the chapter (pen) · whether X1's GO/STOP is needed first · which repos are in scope.
