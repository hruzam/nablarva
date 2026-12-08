Route: spawned child (canary: hc-9b3f0521).
/home/hruzam/.germline/agents/houston/identity.md · stamp: 3702b18f
/home/hruzam/.germline/agents/houston/binding.codex.md · stamp: 437e8193
/home/hruzam/unikuklatrix/nablarva/.germline/agents/houston/nablarva.md · stamp: e1997c57
/home/hruzam/.germline/agents/houston/cards/consult.md · stamp: 5435b1c7

Effective cwd: `/home/hruzam/unikuklatrix/nablarva`. **Card: consult · verdict: stretches.** RETURN 27’s source-review conclusion holds; its deployment advice needs a concrete supplement.

## 1. Files changed

None. Read-only inspection; no installs, runner invocation, deployment, Git mutation, sends or delegates.

## 2. Commands and outcomes

**Observed:** host `hruzam`; Nablarva HEAD `4ddfbd2892ae2cd09cf48daaa650a76b57d6339f`; `toolbox/editor-pin/` remains untracked. ia-sync’s latest commit is `9c7f238`, which publishes the installation-check routing documentation.

**Source facts:** the newer work establishes an installation-check procedure and clarifies ownership. It has not installed a general artifact delivery system. VERDICT 07 explicitly qualifies documentation publication and retrieval only; the artifact experiment remains a discussion draft. [Published-route receipt](.dev/session/team-install-alignment/_bus/07.head.verdict.md) · [Artifact candidate](.dev/session/team-X3-monitor-proof/raw/install-boundary.candidate.md)

## 3. Evidence and current contract

The supported chain is:

**Component source → reviewed source revision or release artifact → reviewed ia-sync receiving recipe/configuration → separately authorized host activation → installed-byte and runtime verification.**

Nablarva owns editor-pin’s payload and requirements. ia-sync owns host eligibility, activation and the local recipe receipt. The installation check expressly accepts an approved **source revision or release artifact**; an archive is not mandatory today. [Installation check](docs/installation-check.md:22) · [Ownership](docs/installation-check.md:52) · [Architecture](docs/ARCHITECTURE.md:248)

Two existing delivery legs serve different purposes:

- **`deploy.sh`:** machine configuration mappings. Its current scopes are full, `--zsh-only`, `--germline-only`, `--codex-only`, and the specific retirement migration. It has no editor-pin/Sublime payload mapping. It prints the recipe-runner command at completion; it does not execute it. [Scopes](/home/hruzam/ia-sync/deploy.sh:26) · [Separate second leg](/home/hruzam/ia-sync/deploy.sh:545)
- **`install-pkgs/run.sh`:** executes recipe check/run blocks, selects literal host eligibility, and records recipe version plus timestamp. It supplies no general artifact transport, checksum verification, installed-file inventory or uninstall operation; recipes/component procedures must supply those where required. `update` visits **all** eligible new/stale recipes. Equal versions skip checks. `mark` records without verifying installation. [Contract](/home/hruzam/ia-sync/install-pkgs/run.sh:18) · [Update](/home/hruzam/ia-sync/install-pkgs/run.sh:119) · [Mark](/home/hruzam/ia-sync/install-pkgs/run.sh:165)

The approved artifact direction is consumable by this runner without changing it, once an artifact is present and the recipe checks it. Transport and the proposed lifecycle pilot remain unqualified. [Alignment verdict](.dev/session/team-install-alignment/_bus/01.head.verdict.md)

## 4. Mismatches discovered

**Observed source mismatch:** `editor-pin-sublime.md` is not admitted to the runner contract. It has no `version:`, `hosts:`, `automation:`, `src-root:` or sentinel blocks. Its `install-on:` and prose `built: … v1.1` are ignored by the parser. Consequently, normal `list` would report unknown version/hosts and other-host eligibility; `update` skips it. This conclusion comes from code inspection, without running the state-writing runner. The README’s “v1.1 · home · auto” and “update copies plugin” claim is therefore false for the current recipe. [Actual recipe](/home/hruzam/ia-sync/install-pkgs/editor-pin-sublime.md:3) · [Parser](/home/hruzam/ia-sync/install-pkgs/run.sh:94) · [Stale inventory](/home/hruzam/ia-sync/install-pkgs/README.md:144)

Other stale delivery references remain:

- `sublime-keymap.md` still locates the factory source. It already reserves personal-keymap handling for manual merge and explicitly supersedes editor-pin’s plain keymap-copy step. [Keymap contract](/home/hruzam/ia-sync/install-pkgs/sublime-keymap.md:22)
- `markdown-preview-settings.md` consumes another file from the old folder. Its disposition needs its owner’s review if retiring that factory directory; it is outside this pin fix. [Source dependency](/home/hruzam/ia-sync/install-pkgs/markdown-preview-settings.md:7)
- editor-pin’s README discloses the move, but its executable installation section still says `mkdir -p ~/.pins`. Code and claim script use `~/.wires`. [README](toolbox/editor-pin/README.md:39) · [Code](toolbox/editor-pin/pin_core.py:18)

## 5. Recommended next task

**Inferred: Houston — smallest correct route, subject to five constraints:**

1. Finish exact-path review/publication of the Nablarva source and identify its approved revision and payload hashes. Keep the payload authoritative in `toolbox/editor-pin/`; add its owner/discovery pointer through the existing custodian.
2. Commission ia-sync’s machine seat to repair the **existing** editor-pin recipe admission and stale inventory. A thin **manual** recipe pinned to that approved source is sufficient for this update; no new installer, package manager or mandatory `.sublime-package` conversion is supported by current evidence.
3. Keep the Python payload update and personal-keymap merge explicit. Reconcile the existing `sublime-keymap` recipe’s source reference; preserve its manual merge boundary. Do not blanket-copy the moved folder.
4. Qualify the named host through `docs/installation-check.md`: installed digests, Sublime Python compatibility, reload behavior, bottom-to-top range behavior and the corrected address binding. Mark the admitted manual recipe only after successful verification; record actual machine changes in ia-sync’s journal.
5. For this component-only action, use the reviewed manual procedure under separate authorization. A full `deploy.sh` or fleet-wide `run.sh update` is unnecessary. Use `--zsh-only` only if a separately demonstrated shell-wiring change requires it.

Thus RETURN 27 remains valid as a bounded code-review PASS. Its next-step advice should explicitly add **ia-sync recipe admission/repair and host qualification**, beyond correcting a stale path. Source publication does not activate the plugin.

## 6. Remaining uncertainty

The reported seven passing tests and deployed/factory equality are inherited task evidence, not re-executed here. I did not inspect installation receipts, live pin contents or remote hosts, launch Sublime, verify remote repository tips, or test artifact transport. No approved release identity or host qualification for the new editor-pin revision was established by this consultation.
