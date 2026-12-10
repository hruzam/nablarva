# Installation staleness check · 2026-12-07

Scope is the shared install workflow, the Sublime Observer candidate and the
previously qualified pane-look payload. Observed home at 09:02:24 UTC and office
and monitor at 09:02:23 UTC. This is a read-only host comparison.

| Host | ia-sync HEAD | Nablarva HEAD | Known Sublime Text package | Sublime Observer |
|---|---|---|---|---|
| home / hruzam | b08d995787 | a77d280b94 | 4.4215-1 | Eligible, manual recipe 1.1. No receipt or payload in checked install paths. |
| office / hruzam-120922 | ea59670d66 | 61a964fca5 | 4.4200-1 | Outside recipe eligibility. No receipt or payload in checked install paths. |
| monitor / hruzam-mntr | ea59670d66 | 61a964fca5 | 4.4215-1 | Outside recipe eligibility. No receipt or payload in checked install paths. |

## Matched and stale

- All three copies of `deploy.sh`, `install-pkgs/run.sh`, its README, the
  Sublime Observer recipe, and `SYNC_DISCIPLINE.md` matched the verified ia-sync
  release `ea59670d666acb6a16e598b7d4d26889f7042fd7`. All script syntax checks
  exited 0. The whole checkout revisions need not match for these files to match.
- All three README inventories listed v1.0 while the same authoritative recipe
  declared 1.1. The recipe remains home-only, manual and unqualified. The home
  review copy now points at the recipe for version and eligibility.
- All three five-file component source digests match one another and the frozen
  identifiers in the owning STATUS. All three deployed pane-look files match
  the approved ia-sync revision `e821e5e683027de4e836e96541f3232995055151`.
- Home and monitor have the same Sublime Text version. Office has an earlier
  build. Package presence and matched source bytes do not establish publisher
  runtime compatibility. No editor or pane was started or observed.

## Checks and boundaries

Read-only local Python and strict, noninteractive ordinary SSH to `office`
and `hruzam-mntr` ran the same probe. It verified the remote hostnames,
read `/etc/os-release`, ran Git `rev-parse --verify HEAD` and per-file
`status --porcelain=v1`, hashed known files with SHA-256, ran `bash -n` on
the two scripts and `pacman -Q sublime-text` against the local package database.
It read only the named recipe entry from the existing
`XDG_STATE_HOME/ia-sync/installed.json` or its default. Installed paths checked
are the standard Sublime Text loose package directory and archive path under
the observed configuration root. No installer ran and this check did not
exercise a plugin or an alternate Sublime profile.
[Raw host checks](installation-staleness.before.json)

## Discovery and prepared source edits

Houston checked the route through AGENTS.md and the team kit. The new
vendor-neutral check defines what to read, operation triggers, and how to
record comparable host evidence. An explicit task brief can invoke it today.
[Installation check](../../../../docs/installation-check.md)

The ia-sync review worktree was detached at the verified origin revision.
It carries a pointer from the installer README and sync discipline, and uses
the existing project registry to locate the Nablarva checkout. The README
refers to the recipe for version and eligibility. The sync discipline states
the scope of an update across all eligible automatic tasks. These two source
documents are prepared for review in the isolated worktree.
[Installer README](/home/hruzam/ia-sync.wt/nablarva-installation-check/install-pkgs/README.md) ·
[Sync discipline](/home/hruzam/ia-sync.wt/nablarva-installation-check/SYNC_DISCIPLINE.md)
