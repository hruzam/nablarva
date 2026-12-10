# Pane-look receipt evidence pilot

This read-only script extracts event-line evidence for the three deployed
pane-look files and completed `observe_once` events. Its input is saved Codex
JSONL. It recognizes the simple command forms in the two proofs and runs
none of the recorded commands. It emits neither command output nor screen
content.

From the Nablarva root:

```sh
python3 .dev/session/team-sitting-X1-brainstorm/raw/receipt_evidence.py \
  .dev/session/team-X1-host-install/raw/office-reader-rerun.events.jsonl \
  .dev/session/team-X3-monitor-proof/raw/monitor-reader.events.jsonl
```

| Saved proof | Controller/checklist content read | Checksums of deployed files | Completed one-look item |
|---|---|---|---|
| Office rerun | Both at 18 | All three at 23 | 28 |
| Monitor | No supported read in this extractor | All three at 15 | 20 |

The assertions passed on both traces. A synthetic started item and a failed
content-read command produced no content-read evidence. A source `git show`
piped to a checksum was outside the deployed-file observation, and a direct
read plus checksum produced distinct entries. The original monitor verdict
independently identified the read-versus-hash mismatch.

Empty fields mean this extractor found no supported command evidence in its
limited grammar. They do not prove an action never happened. A completed
tool event alone does not establish target identity, permission or that the
reader interpreted the output. The verifier still checks those against the
original evidence. This pilot is local to the sitting and tests replay of
saved traces only.

[Office proof](../../team-X1-host-install/_bus/10.head.verdict.md) ·
[Monitor verification](../../team-X3-monitor-proof/_bus/03.head.verdict.md).
