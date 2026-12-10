# Pane-look diagnostic · fixture brief

Cartan · 2026-12-08T06:26:06Z · paper preparation under the group consultation.

## What failed

The first pane-id lookup currently discards tmux stderr. A missing pane, an
unavailable server, and a denied connection can all become the same exit 3
and “pane not found.” The existing test groups absent-pane and absent-server
together. Office's metadata-only preflight returned `EPERM` separately.
[Current script](/home/hruzam/ia-sync/germline/programs/pane-look/scripts/look.sh:11) ·
[Existing fixture](/home/hruzam/ia-sync/germline/programs/pane-look/tests/test_look.py:135) ·
[Office verdict](../../team-X1-host-install/_bus/12.head.verdict.md).

## Proposed test oracle after Team-X review

| Case | Fixture to extend when commissioned | Exit | Message assertion |
|---|---|---|---|
| Pane absent on reachable server | Existing private-server fixture with a missing pane. Keep coverage for a successful pane-id lookup returning an empty id. | 3 | Identify the absent pane. |
| Server unavailable | Use the fixture's explicit private socket before starting a server. | Proposed 5 | Name the failed stage and retain tmux's unavailable-server message. |
| Connection denied | Existing tmux shim emits a controlled denial and returns nonzero. | Proposed 5 | Name the failed stage and retain the denial text observed in the fixture, including the office `Operation not permitted` case. |
| Unclassified or late failure | Shim fails on a capture after an initial identity lookup. Include one case with empty stderr. | Proposed 5 | Name the stage and preserve available stderr. Report an unspecified failure when tmux supplies no cause. |
| Valid, invalid input and dead pane | Existing fixtures and their assertions. | 0, 2, 4 | Preserve the current success, usage and dead-pane behavior. |

The initial brief proposed three new codes. [claude-seniorDev's caller review](../_bus/02.claude-seniorDev.return.md)
found no code branching on look.sh exits in the inspected shells and Python
sources. Cartan repeated that bounded search. Team-X agrees to propose one
new tmux-call failure code and retain the diagnostic text, avoiding
classification based on tmux's wording. Reserve 3 for confirmed absence.
The commissioned reviewer checks exact-3 callers outside the sampled paths
before landing the caller contract.

Preserve the read-only tmux command set and selected socket. Every failure
must remain a stop for senders. A late capture failure remains a failed look
even if a partial identity was printed. The permission shim tests message
preservation. The dated office receipt establishes the historical runtime
observation.

## Where the work goes

- This brief is the Team-X preparation pointer. If commissioned, source and
  offline fixtures belong to the germline owner under
  `~/ia-sync/germline/programs/pane-look/`. The diagnostic and later readiness
  work go into that owner's one queue through eSharp.
- Ask an independent reviewer to compare the fixture evidence, caller contract,
  script and controller changes. Use Cartan for that check only if Cartan is
  independent of the patch. List the final result by pointer in the Team-X ledger.
- The readiness word waits for Window's own seat-record contract. This
  diagnostic can proceed independently once its owner and reviewer are named.
  [Manager review](../_bus/01.eSharp.return.md) ·
  [Window X2 frame](../../session-window-X2-first-version/RUNBOOK.md).

No source patch, fixture run, host change or deploy was made here.
