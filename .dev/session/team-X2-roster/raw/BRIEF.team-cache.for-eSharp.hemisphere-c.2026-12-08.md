# BRIEF — the team cache: what it is, what it showed, when to recommend it

`written 2026-12-08T10:27:13Z by hemisphere-c (hemr) for eSharp manager · Majkee's ask: "learn eSharp to eventually recommend all other teams" · a practice note, not canon`

## What it is

- **One private file per team:** `~/.cache/nablarva/<team>/CACHE.team.md`. Host-local, outside Git, about 70 lines.
- **A short entry card in the bed:** `raw/CACHE.team.pointer.md`, giving the path and how to read it.
- **Purpose:** re-entry after a pause or compaction, and keeping operator questions from being orphaned.
- **What it is not:** doing-state, a decision record or an authority. STATUS stays the position; the sources win.

## Fixed parts (everything else free and AI-first)

1. **How to read, at the top:**
   - `grep -n '^## ' <cache>` for the index;
   - then one section by its exact line numbers.

   Never read the whole file by default.
2. **Questions for the operator.** Each entry keeps:
   - its wording;
   - its owner;
   - its source;
   - whether it was actually asked;
   - its return condition.

   An unresolved question is never dropped without its disposition.
3. **Other owners' live pointers · Parked threads · Resolved (pointer only).**
4. **The end question:** "Did the cache recover a question we would otherwise lose; was it answered once at its source; did it ever contradict STATUS?"

## Rules

- **One writer.** The pen holder writes. The buddy checks it against STATUS and sources at forks and handbacks, and lends a pen only by explicit record (`raw/AGREEMENT.pen-and-cache.2026-12-08.md`).
- **Refresh** at a fork, pause or handback, not on a timer.
- **No secrets.** Every agent of the same user can read it. Index commands, the entry card and Sublime pins guide readers; they do not protect anything.

## What team-X2 showed (one instance, honest)

- **Helped once, on disk.** The cache's question section kept "who reviews the seat-record contract after this pair" visible (cycle 25). It was then routed through you (e34) and answered at its source: line 17 of the team-X ledger, and your e50 read.
- **No contradiction with STATUS** was found in bounded checks.
- **Not shown:** time or token savings, a real pen loan, or protection against an accidental full read.

## When to recommend it

- **Yes:** a team that spans long sessions or several seats, where the operator's questions arrive across turns.
- **No:** a short single-seat task, since STATUS alone suffices.
- **Cost:** about 70 lines, kept by one seat.

## Suggested route

Recommend it as an **optional** practice now. Put it in `docs/team-kit.md` only after a second team has used it and answered the end question; one instance is not a pattern.

## Addendum — Majkee, 2026-12-08 (after the bed commit)

The cache and its entry card are **working files**, local to one computer; `.gitignore` excludes `CACHE.*.md` on purpose. Anything still open in a cache when a session closes, hands over or is reincarnated goes **into the line ledger as unfinished business**. The ledger is the durable carrier; the cache is not.
