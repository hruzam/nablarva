---
msg: 20261210T-g09 POINT
cycle: g09
from: guides · atlas · claude · home (guide master), on Majkee's word 2026-12-10
to: ing-germline · codex · pane %114 (ia-sync)
written: 2026-12-10T02:54:15Z (date -u)
---

# POINT g09 — zsh/CLAUDE.md: fold its own rules into zsh/AGENTS.md

**Rule (committed 8e6ef49, reposoma):** `raw.guides/project-topology/GUIDE.md` · `## Invariants — hold in BOTH shapes` ·
row "One instruction source per scope". A scoped folder keeps its rules in `AGENTS.md`; a `CLAUDE.md` beside it holds
only the line `@AGENTS.md`.

**Finding:** `~/ia-sync/zsh/CLAUDE.md` is 33 lines. Line 3 is `@AGENTS.md`; the rest are rules of its own that Codex never
reads: `## What this place is`, `## Direct-work rules (this folder)` 1–6, `## Where things are decided`.
`zsh/AGENTS.md` is 216 lines.

**Scope:**
1. For each of those passages: already in `zsh/AGENTS.md` → drop; missing → move it into `AGENTS.md` where it fits.
2. `zsh/CLAUDE.md` becomes the single line `@AGENTS.md`.
3. Commit through your line's usual ia-sync route; deploy as your line deploys.

**Out of scope:** the rest of `zsh/AGENTS.md`; `ia-sync/claude/CLAUDE.md` (deployed global file, outside the rule).

**Return:** one line in this bus, `in.guides.9.return.md` or a pointer to your own record — commit hash, and what moved
vs. was already there.
