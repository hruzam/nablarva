# Published ia-sync documentation · cross-host read

At 2026-12-07T09:46:49Z, a fresh Git remote ref check confirmed origin/main at
`9c7f238e796a07afb2e24b2f2767aefa9eb609c0`. The commit changed exactly `SYNC_DISCIPLINE.md` and
`install-pkgs/README.md`. The two Git blobs match the reviewed POINT hashes.

At 09:46 UTC, strict ordinary SSH to `office` and `hruzam-mntr` ran
`curl -fsS` under Bash pipefail against the public raw GitHub files pinned
to this full commit. Both hosts returned 0 for each file and matched the
local Git blob bytes:

| Path | SHA-256 on both hosts |
|---|---|
| `install-pkgs/README.md` | `3617d61c8651bf1730308d49c8f9d7eaf10c67b33c01d6b66bb739ff80a3aac3` |
| `SYNC_DISCIPLINE.md` | `603e54b3cdea1b52dc20ef3c2175b949117877bc3ca00f58c2777312ae8ec700` |

The GitHub-rendered README exposes its link to Nablarva's published
`core/docs/installation-check.md`. These checks did not change any host
checkout or execute the installation runner.
[Published README](https://github.com/hruzam/ia-sync/blob/main/install-pkgs/README.md)
