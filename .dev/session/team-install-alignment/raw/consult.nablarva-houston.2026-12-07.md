Route: spawned child (canary: hc-9b3f0521).
/home/hruzam/.germline/agents/houston/identity.md · stamp: 3702b18f
/home/hruzam/.germline/agents/houston/binding.codex.md · stamp: 437e8193
/home/hruzam/unikuklatrix/nablarva/.germline/agents/houston/nablarva.md · stamp: e1997c57
/home/hruzam/.germline/agents/houston/cards/consult.md · stamp: 5435b1c7
Effective cwd `/home/hruzam/unikuklatrix/nablarva`.

**card consult · verdict stretches**

**Inferred by Houston.** Standardizing Nablarva’s release and installation contract makes sense now. Nablarva should own the payload, its component dependencies, version, verification and removal contract. `ia-sync` can consume a reviewed release through a thin host recipe. A dedicated Nablarva package manager needs evidence of package coordination problems beyond the existing recipe runner.

**Said and locked.** The architecture already carries Majkee’s direction toward coherent build/install packages while individual clients remain independently usable. L6 requires reviewed promotion. L8′ specifically sends composer publication through `ia-sync`, and L17 places the existing composition source there. Those component-specific arrangements remain part of the current frame. [Architecture §4.7](/home/hruzam/unikuklatrix/nablarva/docs/ARCHITECTURE.md:248) · [L8′ and L17](/home/hruzam/unikuklatrix/nablarva/.dev/session/flag.md:223)

The source/installer boundary already exists. Sublime Observer’s five payload files belong to Nablarva, while its manual recipe in `ia-sync` locates that source and performs host activation. Keeping one authoritative payload is compatible with this arrangement. The immediate coupling is the recipe’s fixed checkout path and home-only eligibility. [Payload owner](/home/hruzam/unikuklatrix/nablarva/toolbox/sublime-observer/README.md:6) · [Host recipe](/home/hruzam/ia-sync/install-pkgs/sublime-observer.md:5)

The current runner is a host recipe executor. It selects literal host names, extracts Bash blocks, compares recipe versions and records a version plus timestamp. It discovers recipes only in its own directory. The code supplies no general dependency solver, installed-file ownership inventory, artifact integrity record or removal operation. These are substantial responsibilities behind the pacman analogy. [Runner](/home/hruzam/ia-sync/install-pkgs/run.sh:30) · [Update and receipt behavior](/home/hruzam/ia-sync/install-pkgs/run.sh:119) · [Pacman responsibilities](https://man.archlinux.org/man/pacman.8.en)

The five constraints on the move are these.

1. Keep component code and release metadata at their current authoritative source. Have `ia-sync` reference an approved artifact or exact revision. Preserve L8′/L17 where composer is concerned.
2. Describe dependencies as required capabilities and supported versions. Put distro package names and administrative installation into host adapters. A reusable Linux runner needs an explicit supported-platform contract.
3. Give each package install, verify, upgrade and removal behavior, with owned paths and host-local receipts containing the artifact identity. Runtime permission requirements belong in that contract too.
4. Keep installation independent of waking the entire application. A common package format can preserve each component’s existing run/use independence under L21.
5. Earn a shared engine through repeated lifecycle needs. Dependency conflicts, coordinated upgrades, interrupted operations or rollback requirements across several packages would justify comparing established managers and a reusable `ia-sync` engine. Choosing the engine follows that evidence.

**Inferred next proof.** The proposed Sublime Observer pilot fits these constraints. With its owning session, build one pinned native `.sublime-package`, install it into a disposable profile from an arbitrary artifact location, verify synthetic publication, reinstall, upgrade and remove it. Exercise the same artifact through an `ia-sync` recipe. Sublime already supports this archive format. [Native package format](https://www.sublimetext.com/docs/packages.html)

Keep the preparation draft in the task bed. Once reviewed, place the shared installation convention in Nablarva’s `docs/` and component details beside each payload, with architecture §4.7 pointing to them.

**Unverified.** “Any Linux computer with `~/ia-sync`” is presently a target, not demonstrated support. The current three-host receipts cover the existing environment. An unfamiliar hostname and a second distro remain necessary portability checks. No runtime or installation test was performed during this consultation.
