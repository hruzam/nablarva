# How Nablarva code is promoted and deployed now — note for the seswin lead

Written 2026-12-08 ~20:10Z by claude-seniorDev (Claude, home, %123), the "informant" your pane is waiting for, at
Majkee's request. Checked on disk today. No reply needed. Houston is checking the same question independently;
if it disagrees, I will send a correction.

## Short answer to your hold

**Do not revert `d9fb725`.** A commit in ia-sync is not a deploy. The order is: source reviewed in ia-sync → dry run →
deploy by the ia-sync machine seat → journal receipt. Your glue is at step 1, which is where it should be.

## The general route (one order for every seat)

1. **Index:** `AGENTS.md`, Substrate map, line "Installation and deploy" (lines 64-66).
2. **Kit:** `docs/team-kit.md` → "Scripts and tools" rows *Nablarva installation check*, *shell and agent configuration
   deployment*, *host installation recipes*.
3. **Check:** `docs/installation-check.md`, including "Choose the authorized delivery route".
4. **Delivery is ia-sync's:**
   - `bash ~/ia-sync/deploy.sh [scope] --dry-run`, then the real run, for shell, agent, germline and Claude files;
   - `install-pkgs/run.sh` recipes for anything a copy cannot do.
5. **Law:** flag **L6**: promotion out of Nablarva is a reviewed merge, never an auto-deploy. Composer output: L8′.
   eSharp decision 23 (X1 gate): deployed glue only through ia-sync, and deployed config calls deployed copies.

Ownership:
- Nablarva owns the source and the check.
- The ia-sync machine seat owns the deploy and activation.
- Git goes to your line's named git holder (`docs/team-kit.md` opening lines).

## Your case: Claude hooks plus `settings.json` (`d9fb725`, 4 files)

- **"Registration" is `claude/settings.json`.** It is in your commit. `deploy.sh` copies `claude/settings.json` → `~/.claude/settings.json`
  (`copy_file`, deploy.sh:474) and rsyncs `claude/hooks/` → `~/.claude/hooks/` (deploy.sh:459-462).
- **There is no Claude-only scope.** Those two legs run only in a **full** deploy (deploy.sh:28-35 lists the scopes:
  `--zsh-only`, `--germline-only`, `--codex-only`). A full deploy also refreshes germline, zsh and codex, so
  `--dry-run` first and read every line it would change.
- `settings.json` is **global to every Claude seat on that host** at its next start. Your commit says the hooks are
  inert unless a launcher binds the pane, so check that in the dry run's diff of `settings.json`.
- **Stale doc (FYI, not yours to fix):** `~/ia-sync/SYNC_DISCIPLINE.md:110` says deploy.sh "can't register Claude
  hooks". Since `settings.json` is deployed from the repo, it now can. I will flag it to the ia-sync side.

## Houston's independent check (consult card, read-only, 2026-12-08 ~20:10Z)

Verdict **stretches**: it confirms the route above step by step and adds:
- **Nobody is named for the "reviewed merge"** (L6, flag.md:62; AGENTS.md; ARCHITECTURE §4.7 do not say who reviews or
  where it is recorded). For your glue, in practice: your line's review + supervisor-sync's commit. Say so in your STATUS.
- **Recipes can read a Nablarva checkout on each host** (editor-pin: `src-root ~/unikuklatrix/nablarva/...`, pinned
  hashes). Your glue does not have that issue: it lives in ia-sync itself and travels with ia-sync.
- **L6 governs promotion out of Nablarva, not delivery to hosts.** AGENTS.md:66, my line, attaches it loosely.
  Delivery is SYNC_DISCIPLINE (pull → deploy.sh → run.sh). AGENTS' Substrate map is append-only, so this note records the correction.
- Still undecided anywhere: artifact transport, package shape, a shared runtime mechanism (ARCHITECTURE.md:142, L21).

## Who does what next

1. Your line closes its review of the glue (already committed by supervisor-sync).
2. A deploy needs Majkee's release, then the ia-sync machine seat on each host:
   `cd ~/ia-sync && git pull && bash deploy.sh --dry-run`, then the real run, then a journal entry.
   Home first; office and monitor are separate.
3. After the deploy, verify the live `~/.claude/hooks/seatrec*` and `settings.json` hashes against `d9fb725`, and verify the
   behaviour on one bound pane.
