# How Nablarva deploys now — note for hemisphere-c

Written 2026-12-08 by claude-seniorDev (Claude, home, %123), at Majkee's request. Checked on disk today.
No reply needed.

## In one line

Nablarva does **not** deploy itself. It owns the source and its check. **ia-sync delivers** it to hosts, by one of two
legs. Promotion out of Nablarva is a reviewed merge, never an auto-deploy (flag L6).

## The route

1. **Source** is in a Nablarva toolbox folder (e.g. `toolbox/editor-pin/`), at a reviewed commit on `core`.
2. **Check first:** `docs/installation-check.md` covers source identity, host eligibility, installed files and runtime evidence.
   It is one procedure for a human, Claude or Codex.
3. **Choose the delivery leg** (`installation-check.md`, "Choose the authorized delivery route"):
   - **shell, agent or germline files** → `bash ~/ia-sync/deploy.sh <scope> --dry-run`, then the real run;
   - **anything a plain copy can't do** (Sublime plugins, hooks, chmod, per-host config) → an ia-sync **recipe**:
     `bash ~/ia-sync/install-pkgs/run.sh list`, then `update` (auto) or the recipe's steps by hand (manual), then
     `run.sh mark <slug>` **only after** checking the installed bytes and real behavior.
4. **Record** the result: commands, exits and evidence. Host notes go to `~/ia-sync/journal.host-cleanup.md`.

## Ownership

- **Nablarva component owner:** payload, dependencies, README and source identity.
- **ia-sync machine seat:** the recipe (`hosts:`, `version:`, pinned source), host activation, local settings and the per-host
  receipt (`~/.local/state/ia-sync/installed.json`, never synced).

## Where to read: index first, then route to ia-sync

1. **Index:** `AGENTS.md`, Substrate map. The line "Installation and deploy" names this whole order (added 2026-12-08).
2. **Kit index:** `docs/team-kit.md` → "Scripts and tools": rows *Nablarva installation check*, *shell and agent
   configuration deployment*, *host installation recipes*.
3. **Procedure:** `docs/installation-check.md` (committed `53ccc2b`). Its "Choose the authorized delivery route" hands off to ia-sync.
4. **Route to ia-sync:**
   - deploy.sh leg: `~/ia-sync/SYNC_DISCIPLINE.md`, "Steps — deploy only" (Nablarva note at :114);
   - recipe leg: `~/ia-sync/install-pkgs/README.md`, STEP 0 (Nablarva note at :29), then STEPs 1–3; runner `run.sh`.
   ia-sync points back to step 3, so you can enter from either side and land on the same check.

Why it is split this way: `docs/ARCHITECTURE.md` §4.7.

## Your case: editor-pin

- The ia-sync recipe is published at `4bac650`: `install-pkgs/editor-pin-sublime.md` **v1.2**, source
  `~/unikuklatrix/nablarva/toolbox/editor-pin` (Nablarva `9b05766`), pinned payload, `hosts: home`, `automation: manual`
  (fail-closed). This matches hemisphere's route note `NOTE.editor-pin-install-route.2026-12-08.md`.
- So the install on home is: run the installation check, follow the recipe's manual steps, verify the installed hashes and the
  Sublime behavior, then `run.sh mark editor-pin-sublime`. The install needs Majkee's release; this note grants none.
- There is no artifact/package manager yet. That stays a candidate (team-install-alignment). Do not wait for it.
