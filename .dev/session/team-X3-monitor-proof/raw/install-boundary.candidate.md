# Nablarva installation boundary · discussion draft

## What is delivered today

- `ia-sync/deploy.sh` copies reviewed machine configuration into live locations. Its
  `--zsh-only`, `--germline-only` and `--codex-only` modes select individual legs.
  `pane-look` is a shared germline program, with source and deployment ownership there.
  [Deployment discipline](/home/hruzam/ia-sync/SYNC_DISCIPLINE.md:57)
- `ia-sync/install-pkgs/run.sh update` checks recipes eligible on the current host and
  applies new or stale automatic recipes. It reports manual steps for the operator and
  keeps install receipts on the target machine. The runner is a second leg for work
  outside a file sync. [Recipe runner](/home/hruzam/ia-sync/install-pkgs/README.md)
- A project can already own the payload while a host recipe owns the final activation.
  `toolbox/sublime-observer/SublimeObserver/` contains the five payload files. The current
  manual, home-only recipe in ia-sync locates them via a particular local Nablarva
  checkout. That path is a concrete dependency a portable artifact could remove.
  [Project payload](../../../../toolbox/sublime-observer/README.md) ·
  [Current recipe](/home/hruzam/ia-sync/install-pkgs/sublime-observer.md)

## Candidate package contract

Nablarva builds a versioned artifact for each selected component from a reviewed Git
revision. It contains the released payload and documents prerequisites, owned paths,
and install, verify and removal procedures. Record the artifact checksum and payload
version. Keep machine configuration, credentials, operator roles, and the installation
receipt on the host. A machine recipe can consume the same artifact if the operator
chooses that route. Native dependencies such as Sublime Text or tmux remain explicit.
[Nablarva packaging direction](/home/hruzam/unikuklatrix/nablarva/docs/ARCHITECTURE.md:248) ·
[XDG state and runtime paths](https://specifications.freedesktop.org/basedir/latest/)

The host proof distinguishes transport, bytes installed, agent findability and actual
execution permission. Packaging can make the bytes and entry point portable. Tmux and a
Codex sandbox still determine whether the consumer can use the tool in its own runtime.
For unattended shell entry, give documented executable resolution. Monitor's installed
Codex binary is outside its noninteractive SSH PATH.
[Monitor baseline](monitor.baseline.md)

## Small first test

Use the existing editor package as a candidate, coordinated with its owning session.
Build the five reviewed payload files into Sublime's native package format. Install the
artifact into a disposable Sublime profile with no ia-sync checkout or familiar source
path. Verify a synthetic view through the existing witness, reinstall the same artifact,
then remove the owned package and check the profile for residue. Check for a loose
same-name package, since Sublime can give loose files precedence over the archive.
Record prerequisites and any steps still coupled to the machine. Package choice,
promotion and normal-profile adoption remain operator decisions.
[Sublime package format](https://www.sublimetext.com/docs/packages.html) ·
[Existing verification entry](../../../../toolbox/sublime-observer/README.md)
