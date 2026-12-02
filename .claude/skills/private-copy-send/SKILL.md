---
name: private-copy-send
description: >
  Invoke as /private-copy-send in the nablarva checkout to copy approved private, Git-ignored files from this
  host to ONE other host (home, office, monitor) over SSH, never through Git. Dry run by default. A real copy needs
  --apply, one named host, a registry row approved by Majkee, and his word for that host and direction. It never
  moves login state (~/.claude, ~/.codex, the sandbox login, .majkee, .hlm, login files).
---

I run one program and report what it says. The program decides; I do not copy files by hand.

**Engine:** `toolbox/private-copy/private_copy.py`. **Rules, registry and reason codes:**
`toolbox/private-copy/README.md`. Read the README before the first run in a session.

## How I run

1. From the checkout root: `python3 toolbox/private-copy/private_copy.py --list`. It shows the rows and whether each
   is approved, without reading any cargo.
2. Dry run (the default): `python3 toolbox/private-copy/private_copy.py --to <host> --entry <id>`. Report the names,
   sizes and counts it prints, or its reason code.
3. Only with Majkee's word for this row, this host and this direction: the same command with `--apply`. Then report
   what was created, what was skipped as identical, and any code.

## Stop and report, never work around

- Any reason code (`UNAPPROVED`, `DENIED`, `CONFLICT`, …) ends the run. Do not edit the registry, rename, delete or
  chmod files to get past it. A row's `approved_by` is written only on Majkee's decision.
- Never print file contents or hash values, never copy a login between hosts, never use `scp`, `rsync` or Git for
  this cargo instead.
- The other host needs the same engine and registry checked out. If it does not, say so; do not bootstrap it.
