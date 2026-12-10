# roster-input — list what runs in tmux, tick the seats, export a roster substrate

`toolbox · built 2026-12-08..10 by hemisphere-c (hemr) on Majkee's ask · reviewed by heml (other vendor) · maintainer: open`

Making a roster by hand starts with "who is where". This tool answers that from the live system in two steps.

1. **`list`:** read every tmux server of this user on this host and write a **checklist** (Markdown). It covers each
   server, its sessions, and one line per pane. Each pane line gives:
   - server name and full socket path, and the time it was observed;
   - session, window index, name and id;
   - CLI (claude / codex / shell / other);
   - for agents: the name, native session or thread id, model and context read from the footer;
   - folder, pane title, and how many grouped views show the pane.
2. **You tick** `[x]` on the panes that belong in the roster (Sublime, any editor).
3. **`export`:** turn the ticked lines into a **roster substrate**. That is a table of the seats, plus one block per seat
   with the observed binding and the empty fields the roster chapter asks for. You fill those by hand.

```sh
T=~/unikuklatrix/nablarva/toolbox/roster-input/roster_input.py
python3 $T list                              # live table on the terminal, then the checklist path
python3 $T list --print                      # the whole checklist on the terminal, no file
python3 $T list --quiet                      # only the path (for scripts: subl "$(python3 $T list --quiet)")
python3 $T export <that checklist>           # prints the substrate path
```

The live table goes to the terminal (stderr): each server, then one row per pane, agents first, showing pane,
CLI, session, window, name and id. Stdout carries only the file path.

## Where the files go (runner)

| case | folder |
|---|---|
| default and fallback | `~/.cache/nablarva/roster-input/` (private, 0700, never Git) |
| `--out DIR` | `DIR` |
| `--bed`, run from inside a session bed (`…/.dev/session/<bed>/…`) | `<bed>/raw/` |

**nablarva is a public repo.** Beds are committed, so `--bed` puts thread ids, titles and folders into public Git.
Use it only for a roster you mean to publish; otherwise keep the private default and copy what you need.

`export` writes beside its checklist unless `--out` is given. Names are `ROSTER-INPUT.<host>.<UTC>.md` and
`ROSTER-SUBSTRATE.<host>.<UTC>.md`. Files are created exclusively (mode 0600): an existing file or symlink at that
name is refused, never overwritten or followed. Every exported binding keeps its own `observed` time; export
observes nothing new.

## What it reads, and what it never does

- **Servers:** listening tmux sockets from `ss -xlp` (this also finds `-S` sockets elsewhere), plus the
  `/tmp/tmux-<uid>/` folder as fallback. `--socket PATH` limits the run to named servers. A server that does not
  answer is listed as `alive: no`. If its panes cannot be listed it is `partial`, and `list` exits 5. A server
  neither source shows is not found; the checklist says so rather than claiming every server.
- **Panes:** one `list-panes -a` per server, folded by pane id. Grouped sessions repeat every pane; the group's base
  session is kept and `views=N` counts the copies.
- **Agent identity:** read from the footer **only when input and footer can be told apart**:
  - **Claude:** the caret must be inside the box formed by the last two border rows; the footer is what follows.
  - **Codex:** the caret must be on the `›` row, the input must be that one row, then one blank row, then one unbroken
    block ending in Codex's hint row (`? for shortcuts` …).
  - **Anything else is unknown.** That covers a wrapped or multi-row draft, a caret that moved between capture and
    caret read, two different ids, and no footer. A seat busy typing a long draft therefore shows no id; list again
    later. A wrapped Codex thread id is rejoined. A Claude id the status line cut short is kept as a prefix ending
    in `…`.
  - These are **hints** observed at one time: recheck before any send.
- **Never:** types into a pane, sends, attaches a client, changes tmux, or writes outside its output folder.
- **Exit codes:** 0 ok · 2 usage · 3 no tmux server found · 4 nothing ticked · 5 written but incomplete.

## How it fits the kit

- **The live one-liner:** `docs/team-kit.md · ## Roster · row "live roster: the system itself"`
  (`tmux list-panes -a … | sort -u`). This tool is the same read, made file-shaped for a hand roster, across all
  servers.
- **pane-look** reports a pane's state before typing; the sender decides against its checklist (its
  `controller.md`). **seatrec** keeps a seat's record for the window
  line's helper. **pane-view** watches one pane. This tool only prepares the paper a human finishes.
- **Rules for finishing the roster:** `HELPER.md` (this folder) and `~/reposoma/raw.guides/runbook/res/roster.md`.

## Tests

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/roster-input/tests   # from the repo root
```

27 tests cover:
- footer parsing: Claude full and truncated, Codex wrapped; draft, moved-caret, multi-paragraph, fake-border and labelled-border
  cases → unknown; conflicting full or truncated ids → unknown;
- the grouped-session fold;
- checklist parsing, including two servers with the same socket basename and the observed time kept through export;
- the private-default output rule;
- the exclusive writer: an existing file and a dangling symlink are both refused;
- an honest `partial` when `list-panes` fails;
- one live run against a private tmux server.
