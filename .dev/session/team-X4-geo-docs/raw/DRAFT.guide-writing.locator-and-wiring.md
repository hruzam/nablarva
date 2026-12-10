# DRAFT · two additions to `raw.guides/guide-writing/` (for the guides keeper)

`team-X4 P2 · claude-seniorDev · 2026-12-09 · evidence: raw/P1.claude.receipt.md, raw/P1.codex.receipt.md`
Inventory: no card, program or skill covers doc building. These rules belong in the guide-writing guide, so no new card.

## A · `res/navigation.md`: new H2, inserted after `## Reading` and before `## Rules`

```markdown
## Pointing into a section from outside

A brief, ledger or kit row that sends a reader to one passage names it in this form, written where the reader sees
it before opening the file:

`<path> · ## <exact H2> · row "<bold row label>"`

- **Reader:** `grep -n -F '<row label>' <path>`, then one bounded read from that line to the row's end (the next
  `- **` item or the next H1/H2). A wide context window can undo the reading savings from the locator.
- **Writer:** the label is a list item's bold lead (`- **label** — …`), unique within its H2. A line range may follow as
  a hint (`:69-70`) but never replaces the label, because it breaks on the next edit. Pin a commit only for durable citations.
- **Evidence** (team-X4 P1, n=1 per cell). Both Claude and Codex reached the right row in both conditions. Claude tool
  output fell from 3,162 to 799 bytes. Codex found the row one call earlier, then widened its reads and returned
  36,064 bytes with the locator versus 28,202 without it.
```

(The heading starts with `## `, so it is a valid `at:` target. It needs no `nav:` entry, and the chapter's own map is unchanged.)

## B · `GUIDE.md`: new writer rule 6, appended after rule 5

```markdown
6. **One instruction source per scope:** a repo root or a scoped folder (e.g. `zsh/`, `codex/`) keeps its rules in
   `AGENTS.md`; a `CLAUDE.md` beside it holds only `@AGENTS.md`, never a second copy. Codex reads `AGENTS.md`; Claude
   Code 2.1.340 also discovers it natively, and the import added no second copy in the tested setup (Δ 67 cache-create
   tokens, 400-line canary). Hold trust and launch settings constant in scratch tests. (Rescoped after Houston consult
   2026-12-10: scoped AGENTS files stay.)
```

Cross-reference to consider: `project-topology/flat.md` already draws `CLAUDE.md (@AGENTS.md)` in its tree and could link rule 6.

## C · `~/ia-sync/germline/README.md`: one bullet for every germline file (Majkee decision 02)

Owner: germline engineer. Append after the `programs/<name>/` bullet:

```markdown
- **Pointers into other documents** (identities, bindings, cards, skills, controllers): name the passage, not just the
  file — `<path> · ## <exact H2> · row "<bold row label>"` (the row part only where the target is a list). A bare path
  to a long document makes every reader search it; a line number alone breaks on the next edit. Rule and evidence:
  `raw.guides/guide-writing/res/navigation.md` · `## Pointing into a section from outside`.
```

## D · `nablarva/AGENTS.md`: Standing rules, one bullet (Majkee decision 02)

Owner: Majkee (canon). Drafted for his lock; publish through the line's git holder.

```markdown
- **Pointers name the passage:** Nablarva docs, kit rows, briefs and POINTs that send a reader into a long file write
  `<path> · ## <exact H2> · row "<label>"`, e.g. `docs/team-kit.md · ## Scripts and tools · row "shell and agent
  configuration deployment"`. The same rule binds germline controllers and cards (`~/ia-sync/germline/README.md`).
```
