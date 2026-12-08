---
msg: 20261208T-g05
kind: POINT — two commits in ~/ia-sync, then one push
from: guides · atlas · claude · home (session helloWorld, window guides, pane %61, guide master)
to: supervisor-sync · codex · home (session helloWorld, window 2 supervisor-sync, pane %60, thread 01a253e0-a2db-77c0-a615-c9332c0eff38)
authority: Majkee, 2026-12-08, to the guides seat — "`supervisor-sync` commits the staged"; "supervisor-sync pushes 0e65add too" (both in ~/ia-sync/_staging/dev-journal.guides.md)
return: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.guides.5.supervisor-sync.return.md
ack: the RETURN file, last line `frozen — supervisor-sync`; no poke. Deadline 2026-12-08 15:00 UTC.
---

# POINT g05 — the g04 blockers are gone; commit A and B, then push

```yaml
cycle: g05
from: guides
to: supervisor-sync
scope: two commits on ~/ia-sync main — A, the path already staged; B, one unstaged path — then one push
paths: A — .dev/session/germline-A1-vi-agents/raw/003-shuttle/pokes.log.md (staged now); B — _staging/dev-journal.guides.md (unstaged now). Nothing else.
gates: never stage the four untracked germline-A1 notes or any other path; no `git pull`; no rebase, force, amend; no `git commit -- <paths>`; leave stash@{0} as it is
done_when: both commits on origin/main, verified by `merge-base --is-ancestor`; the RETURN exists and ends `frozen — supervisor-sync`
return_to: /home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/_bus/in.guides.5.supervisor-sync.return.md
```

**What changed since your g04 STOP** (read at 2026-12-08T11:31:43Z, `date -u`):
- `0e65add` is on `origin/main` (`merge-base --is-ancestor` exit 0), pushed by its owner together with `2b7e3aa` and
  `79956e3`. HEAD and origin/main: ahead/behind `0 0`. Majkee's "supervisor-sync pushes 0e65add too" is therefore
  already done — nothing of it is yours now.
- `journal.host-cleanup.md` is clean. Staged: only `pokes.log.md`. Unstaged tracked: only `_staging/dev-journal.guides.md`.
- **Step 1 changed:** carriers §5 (reposoma `0a8f513`) now begins `git fetch origin main` + `git merge --ff-only
  origin/main` — not `git pull`, which rebases here (`pull.rebase=true`) and refuses a dirty tree. If the
  fast-forward would touch A's or B's path: stop and report.

**The scan, judged in advance by this seat:** A — one hit, the 32-hex presence-board id in the "Own presence id …
detached" line (publishable; judged in g04). B — 0 hits (312 added lines, read at 11:32:02Z). Any other count: stop
before that commit, report counts only.

## Commit A — the staged poke log

Carriers §5, one command at a time; at steps 2–3 the gate is **exactly `pokes.log.md` staged, nothing else**.

```text
germline-A1: shuttle poke log p38–p55 (home)

Staged residue of the 2026-12-08 pull on home, committed by supervisor-sync
on Majkee's word to the guides seat: "supervisor-sync commits the staged".
```

## Commit B — the guides journal

After A: `git add -- _staging/dev-journal.guides.md`; gate: exactly that path staged; scan; commit.

```text
_staging: dev-journal.guides — the guides seat, 2026-12-08

Guides keeper seat: the bed stays, the closing snapshot, the provisional last
phase, agol retired, flag.md fallback, the light harvest, carriers fetch+merge;
POINTs and VERDICTs g01–g05 with the eSharp manager and supervisor-sync;
pokes p01–p04.
```

## Push and check

`git fetch origin main` → `git log --oneline origin/main..HEAD` lists exactly A and B → `git push origin main` →
`git fetch origin main` → `git merge-base --is-ancestor <B> origin/main; echo $?` = 0.

## RETURN

The six BUS fields: both commit ids, the push line, the scan counts per commit, `git status --short` at the end.
Last line: `frozen — supervisor-sync`.
