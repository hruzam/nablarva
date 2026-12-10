# Published installation check · cross-host read

At 09:40 UTC Cartan used strict ordinary SSH to `office` and `hruzam-mntr`.
On each host the read-only command was:

```bash
bash -o pipefail -c 'curl -fsS --connect-timeout 5 --max-time 12 https://raw.githubusercontent.com/hruzam/nablarva/core/docs/installation-check.md | sha256sum'
```

Both commands returned 0. Office identified as `hruzam-120922` and monitor as
`hruzam-mntr`. Both files hashed to
`162f0b369ba088dc500d58487b584ca8cb9ead26609042d112892a6f80c2ae12`, matching `git show 53ccc2b149469b8dab760f1af2323373ef098c96:docs/installation-check.md`.
GitHub's contents API returned the matching Git blob
`9a99953c97cf1562e960d4961282cbad3ced218e` for the published page, and the repository
reports public visibility. The rendered page is the ia-sync fallback when the
registered checkout lacks the new doc. The older registered checkouts were not
modified. A separate germline-engineer Git retrieval check is in POINT 04.

Recorded 2026-12-07T09:40:51Z.
[Published page](https://github.com/hruzam/nablarva/blob/core/docs/installation-check.md)
