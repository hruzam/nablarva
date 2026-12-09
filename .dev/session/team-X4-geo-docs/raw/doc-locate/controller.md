---
name: doc-locate
description: "Write documents a reader can enter by passage; resolve or lint a path · ## H2 · row locator before sending a reader there."
stamp: 5149538b
---

# doc-locate — point at the passage, not the file

**What.** Writing rules for any document another seat will read: Nablarva docs, kit rows, briefs, POINTs, germline
identities, cards and controllers. Also `scripts/locate.sh`, which resolves a locator to exactly that passage or lints a
document's anchors. Candidate from Nablarva team-X4 (Majkee decisions 01 and 02, 2026-12-08/09).

**Trigger.** Before you write a pointer into another document, and before you publish a document that others will
point into.

## Write

- **Sections:** an H1 introduction and H2 sections. Each H2 line is unique in its file and is the only anchor
  (`raw.guides/guide-writing/res/navigation.md`; its `nav:` map is optional).
- **Rows:** in a list of assets or rules, each item starts with a bold label, `- **label** — …`, unique within its H2.
- **Pointers:** name the passage where the reader sees it before opening the file:
  `<path> · ## <exact H2> · row "<label>"` (the row part only for lists). A line range may follow as a hint and never
  replaces the label. Pin a commit only for durable citations.
- **Instruction files:** one `AGENTS.md` per repo; `CLAUDE.md` holds only `@AGENTS.md`.

## Check

```sh
bash ~/.germline/programs/doc-locate/scripts/locate.sh 'docs/team-kit.md · ## Scripts and tools · row "shell and agent configuration deployment"'
bash ~/.germline/programs/doc-locate/scripts/locate.sh --check <file>    # duplicate H2s or row labels
```

**Authority: read only.** It prints text from the named file; it never edits.

**Stops.** 2 usage · 3 anchor or row missing or not unique (nothing printed) · 4 lint problems. 0 means found or clean.

**Return.** The passage (the H2 section, or the one row up to the next item, heading or blank line), or the lint report.

**Why** (team-X4 P1, n=1 per cell). Claude and Codex both found the row with or without a locator. The locator cut
Claude's reading from 3 162 to 799 bytes. Codex read wide either way, so narrow reads are a reader habit and this script
makes them one call.

**Requirements.** Bash, awk, grep. Tests: Python 3 (`tests/test_locate.py`).
