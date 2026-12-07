# Nablarva installation check

Open this check before adopting a Nablarva tool on a host, before installing or
upgrading it, and after an authorized deployment. Reopen it when the documented
version, installed files, discovery route, or runtime behavior disagrees with
what you observe.

Start at [AGENTS.md](../AGENTS.md), then the [team kit](team-kit.md#scripts-and-tools).
This is the same procedure for a human, Claude, or Codex. A session brief can
trigger it explicitly:

> Read AGENTS.md from disk. Run the Nablarva installation check for this
> component on the named host. Record what you can verify.

## Check one component on one host

1. **Resolve the host and scope.** Confirm the hostname, the project checkout
   and revision, and the shell or agent that will actually use the tool. Resolve
   logical SSH labels through the existing machine map or the documented route.
   For a remote audit, use the existing trusted SSH binding. Record the UTC time
   on each host.
2. **Read the source and delivery contract.** Open the component README and the
   exact recipe or deployed-file mapping. Record the approved source revision,
   recipe version, host eligibility, and required runtime capabilities. Compare
   summary documentation with the actual recipe and script. The recipe and
   installed files are checked separately.
3. **Check installation and use.** Compare actual installed paths and file
   digests against the approved source or release artifact. Inspect the host's
   local receipt for the named recipe. Check dependency versions and executable
   lookup in the intended environment. A receipt records a recipe version and
   timestamp. It does not show file integrity, discoverability, or runtime
   permissions. Use a scoped smoke test when the task authorizes one and record
   the runtime and tested target.
4. **Record the result.** Give the commands, exit results, and evidence paths
   for each host. Mark each leg matched, stale, absent, blocked, or unverified.
   The owning task keeps raw evidence and its STATUS. When available, use
   `.dev/session/team-X.ledger.md` to link cross-host results.
   Record actual changes to the machine layer in ia-sync's host journal.

For a read-only check, inspect files and the existing receipt directly. The
recipe runner may initialize local state even for `list`. Its receipt is
`ia-sync/installed.json` under `XDG_STATE_HOME` (default
`~/.local/state`).

## Choose the authorized delivery route

| What the host needs | Entry point |
|---|---|
| Reviewed shell or agent files, including shared germline programs | `bash ~/ia-sync/deploy.sh` with the applicable scope. Read the actual flags and preview with `--dry-run` before an authorized copy. |
| A host installation recipe | `bash ~/ia-sync/install-pkgs/run.sh list` shows eligibility and recorded versions. `update` applies all eligible new or stale automatic recipes and reports manual steps. Follow the specific task for a manual installation and record it only after verification. |

For host actions, read `SYNC_DISCIPLINE.md` and `install-pkgs/README.md` in the
local ia-sync checkout. The published copies are the
[ia-sync receiving procedure](https://github.com/hruzam/ia-sync/blob/main/SYNC_DISCIPLINE.md#steps--deploy-only-receiving-the-other-machines-work)
and [recipe runner documentation](https://github.com/hruzam/ia-sync/blob/main/install-pkgs/README.md). The component owner owns payload and dependency
expectations. The ia-sync machine seat owns host activation and local settings.
Nablarva's build/install direction and component boundaries are recorded in
[architecture §4.7](ARCHITECTURE.md#4-seam-ledger).

The check is triggered by the operation or the session brief. A future native
controller can point to this page once its route is reviewed. The procedure
works today as a direct disk read and requires no controller registration.
