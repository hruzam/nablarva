# private-copy: approved private files from this host to one other host, never through Git

**Purpose.** Some files are Git-ignored because they are private: the relay run evidence, for example. They exist on
one host only. `private-copy` copies such files, row by approved row, from the host it runs on to **one** other host
(`home`, `office`, `monitor`) over SSH. Git never carries them. Python 3, standard library only.

**Authority.** Majkee, decision block 26 in
`.dev/session/relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md` (POINT 60). Every row ships unapproved. The
first real copy to another host needs his word for that row, that host and that direction.

## Commands

From the checkout root:

```sh
python3 toolbox/private-copy/private_copy.py --list                                 # rows and their approval; reads no cargo
python3 toolbox/private-copy/private_copy.py --to office --entry run-evidence       # dry run: what would be created
python3 toolbox/private-copy/private_copy.py --to office --entry run-evidence --apply
```

- **The dry run is the default.** It plans on this host and sends the other host the list only: names, sizes, modes,
  times and checksums, **no file bytes**. The other host checks everything it would write, and writes nothing.
- **`--apply`** sends the bytes and writes. It needs one host named in the registry and one approved row.
- Before either, the sender asks the other host who it is (`--probe`): its host name, and the digests of its registry
  and engine. Any difference stops the run with `HOST`, and nothing is sent.
- `--probe` and `--receive` are the other end. The sender starts them over SSH; do not run them by hand.

Output is one JSON line: `{"names": [{"name", "size"}], "counts": {"nodes", "bytes", "existing", "created"}}`, or
`{"error": "<CODE>"}` with exit 1. `--list` prints `{"names": [{"name", "approved"}]}`.

## The registry: `registry.json`

Paths only, never contents. The repository is public.

```json
{"version": 1, "machines_file": "ia-sync/machines.json",
 "hosts": {"office": {"ssh": "office", "project": "unikuklatrix/nablarva"}},
 "entries": [{"id": "run-evidence", "base": "home", "path": ".local/share/nablarva/relaytest/runs",
              "approved_by": null,
              "children": {"pattern": "^[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$", "requires": "summary.json"},
              "link_targets": ["/home/hruzam/relaytest-bin/codex"]}]}
```

- **`machines_file`** is `~/ia-sync/machines.json`, relative to the account home. Host names and Tailscale node ids
  come from there; the registry does not repeat them. Each end checks its own hostname and Tailscale `Self.ID`
  against it.
- **`hosts`**: only the SSH target and the project folder (relative to that host's home).
- **`entries`**: `id`; `base` (`home` or `project`); `path` (a plain relative path: no `..`, no glob, not absolute);
  `approved_by`.
  - **`approved_by`** is `null` until Majkee approves the row. Then it reads `"majkee · <decision reference> · <date>"`.
    Planning and copying refuse a row without it. It is a review gate: write it only on his recorded word.
  - **`children`** (optional) copies only the child folders whose names match `pattern` and that hold the `requires`
    file. For run evidence, that means finished runs only. The per-host cap ledger (`live-runs.ledger`) and lock files
    at the root never travel. A run still being written can have no `summary.json` yet, but nothing locks a run for
    its whole life: choose quiet, finished runs.
  - **`link_targets`** (optional): a symlink inside the cargo travels as a link, unfollowed, only if its literal
    target is listed here. Run evidence holds links to sandbox-only paths, so its row lists them.

## What never moves, whatever the registry says

- the account's real `~/.claude/` and `~/.codex/` (each host signs in on its own), and other key and cloud
  folders such as `~/.ssh/` and `~/.gnupg/`;
- the test login home `~/.local/share/nablarva/sandbox-home/` (the one nablarva fact kept in the code on purpose);
- any path with a `.git`, `.majkee` or `.hlm` component (`.majkee` and `.hlm`: lock L22);
- login, token and key files by name, such as `auth.json`, `.credentials.json`, `*token*.json`, `*.pem` or
  `id_ed25519*`, anywhere in the cargo.

The full list is `_deny` in `private_copy.py`; that is its only copy.

Evidence folders named `home/.codex/` inside a run are not the account's CLI home, and they may travel. The deny list
recognises known paths and names; it does not claim to find a renamed credential by its contents.

Also refused: a symlinked row root or any symlinked folder above it, and a link whose target is not listed
(`LINK`); folders not `0700`, files not `0600` or `0700`, hardlinked files, and anything not owned by you (`MODE`);
special files and a missing row root (`PATH`). Project cargo (`base: project`) must be Git-ignored and untracked on
**both** hosts.

**The plan is a snapshot.** Each file is read once, while planning, and checked not to change during that read
(`CHANGED`). A change after planning is not sent: the next run sees it.

## On the target

- The whole selection is checked before anything is written.
- Missing files are created. Identical files are skipped. **Any existing file that differs stops the run**, whether
  it is older or newer: there is no overwrite in this version.
- Nothing is ever deleted.
- New files appear atomically, never over an existing one. A race can leave part of a batch of new files written, but
  never an overwrite; a second run skips what is already there and identical.
- Modes (`0700` / `0600`) and modification times are kept.
- **Linux only on the target:** each new file is written as an anonymous `O_TMPFILE` and then linked into place
  with `linkat` through `/proc/self/fd`, which fails rather than replaces. A filesystem or kernel without these
  stops with `ATOMIC`.

**Both hosts need the same engine and the same registry**, checked out from Git, before a copy. The probe and the
packet both carry the registry and engine digests, and the packet a protocol version; either end refuses on any
difference. The tool never uploads itself. The checksums travel to the other host inside the packet; they are
never printed.

Each end checks who it is from its own account: `HOME` must be the account home, its short hostname must map to a
logical name in `~/ia-sync/machines.json`, and `tailscale status --json` must report that row's `Self.ID`.

SSH runs with `BatchMode=yes` and strict host-key checking. Limits per run: 64 MiB of file bytes, 10,000 nodes,
a 1 MiB manifest.

## Output and reason codes

Names, sizes, counts and one fixed code. Never file contents, never hash values, never raw errors from SSH.

| Code | Meaning |
|---|---|
| `REGISTRY` | the registry or a row is malformed (bad paths included), or the row does not exist |
| `UNAPPROVED` | the row has no `approved_by` (or no path yet) |
| `HOST` | unknown host, the same host as the source, an identity that does not match `machines.json`, or a probe answer that does not match |
| `PATH` | a missing row root, a special file, or a name that is not a plain relative name |
| `DENIED` | a path or file on the deny list above |
| `LINK` | a symlinked root or parent, or a link whose target is not listed |
| `MODE` | a folder not `0700`, a file not `0600`/`0700`, a hardlinked file, or a file not owned by you |
| `TRACKED` | project cargo tracked by Git |
| `NOT_IGNORED` | project cargo not Git-ignored (on either host) |
| `CONFLICT` | an existing target file differs, or something else stands at that name |
| `CHANGED` | a source file changed while it was being read |
| `PROTOCOL` | a damaged, truncated or mismatched packet (version, engine or registry) |
| `TRANSPORT` | SSH or the remote end failed |
| `LIMIT` | over a size or count limit |
| `ATOMIC` | the target filesystem cannot publish files atomically without overwriting |

## Tests

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s toolbox/private-copy/tests
```

Offline only: two temporary account homes, a temporary Git project in each, and a fake runner in place of SSH that
plays `--probe` and `--receive` in process. The CLI is run only where it touches nothing (`--list`, refusals before
any identity check). The tests never use SSH, tmux or `tailscale`, never read the real private folders, and never
reach another host.

## Later

When germline programs are settled, this can become one (Majkee's lean). Nablarva's facts already live in
`registry.json`; the sandbox-login deny is the one that would move to a registry deny that can only add.
