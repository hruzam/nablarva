# tmux-plan — write the tmux layout you want, check it, apply it

`toolbox · built 2026-12-10 by hemisphere-c (hemr) on Majkee's ask · co-brain review: heml · maintainer: open`

The third step after `roster-input`:
1. `list` shows what exists.
2. You write what you want as a few lines in Markdown.
3. **`tmux_plan.py check`** validates the lines against live tmux and prints the exact tmux commands.
4. **`tmux_plan.py apply`** runs those commands.

It covers the moves Majkee uses most (his `[mf]` marks in
`~/reposoma/.majkee/helpers/tmux-session-window-pane/HELP.md`): new windows, rename, kill, new session, and a
terminal of its own on one window (a grouped view).

```sh
T=~/unikuklatrix/nablarva/toolbox/tmux-plan/tmux_plan.py
python3 $T check PLAN.md            # dry run: syntax + live targets → numbered tmux commands, nothing runs
python3 $T apply PLAN.md            # runs them in order, printing [i/N] ok|FAIL live; stops at the first failure; writes a receipt
python3 $T apply PLAN.md --force    # also allows rename/kill of a window that runs claude or codex
python3 $T tree [SERVER …]          # the live tree: server → session → window, grouped views folded
```

## The plan

Any Markdown file; only its ` ```tmux-plan ` blocks are read (a plain file of plan lines also works). `#` starts a
comment. Indentation is only for your eyes.

````
```tmux-plan
server default                      # the normal server (default if omitted)
  session helloWorld                # an existing session
    window new 3                    # three windows, names fall back to helloWorld-w1, -w2, -w3
    window new lead dir ~/unikuklatrix/nablarva
    window rename sample-codex scratch-codex
    window kill @124                # by @id or by name
    view supervisorCli as view-supervisor-cli   # attach THIS terminal to that window (last step only)

server new lab                      # socket /tmp/tmux-<uid>/lab: test or lab use, never seats
  session new work                  # no name → s-<UTC time>
    window new 2
```
````

| line | does | tmux |
|---|---|---|
| `server NAME` · `server new NAME` | use a server, or start a new one (socket in `/tmp/tmux-<uid>/`) | `-S /tmp/tmux-<uid>/NAME` |
| `session NAME` · `session new [NAME] [dir D]` | use, or create detached with a first window `shell` | `new-session -d -s NAME -n shell` |
| `window new [NAME\|N\|-] [dir D]` | one window, N windows, or a fallback name `<session>-wN` | `new-window -d -t =S: -n NAME 'exec zsh -l'` |
| `window rename OLD NEW` | rename by name or `@id` | `rename-window` |
| `window kill NAME\|@id` | close the window and every pane in it | `kill-window` |
| `view WINDOW [as NAME]` | grouped view of the session, that window selected, this terminal attached; the view **removes itself when its terminal detaches** | `new-session -d -t =S -s NAME` · `select-window` · `attach-session ; set-option destroy-unattached on` |

## What `check` refuses (exit 2)

- **Bad syntax:** every word must be consumed. A wrong word count, a stray word, or `dir` without a path is an
  error.
- **Bad names:** a name with a dot, colon or space (tmux reads `.` and `:` as target separators).
- **Missing targets:** a session or window that does not exist, or a server that does not answer.
- **Name clashes:** a new name that is already taken; a server or session `new` that already exists.
- **Started seats:** `rename` or `kill` of a window that runs **claude** or **codex**, without `--force`. A started
  seat keeps its name. A window whose panes **cannot be read** is refused too (unknown is not safe). The guard is
  checked again right before each rename or kill runs.
- **Window identity:** windows are tracked by `@id` across a session group, so a grouped view and its base are
  one window, not two. A name that matches two windows must be given as `@id`.
- **Last window:** killing a session's last window would end the session, so it is refused.
- **Plan shape:**
  - a window line before any session;
  - more than one `view`, or a `view` that is not last;
  - `window new N` outside 1..20;
  - a `dir` that does not exist.
- **Warning only:** `server new` (a `-L` server is for tests and labs; seats do not live there).

## What it never does

- types into a pane;
- starts Claude or Codex: new sessions and windows get an explicit `exec zsh -l`, never the server's
  `default-command`; your zsh startup files still run, and starting agents stays yours;
- renames a session;
- touches another host.

Every `apply` writes a receipt to `~/.cache/nablarva/tmux-plan/RECEIPT.<host>.<UTC>.md` (private, never Git). It
is opened before the first change and written on every exit, including Ctrl-C. It holds the plan's sha256 and, for
each step, its status (done, failed, refused at apply, not attempted, interrupted, or deferred attach), its exact
argv and its stderr. `check` prints the tree the plan will make (+ = new); `apply` prints the live tree after it
runs.

**Exit codes:** 0 ok · 2 plan error (nothing ran) · 6 a step failed during apply (later steps not run; see the
receipt).

Inside tmux, `view` does not attach; it prints the attach command for a plain terminal.

## The leftover views it avoids

`tmux new-session -t helloWorld \; select-window -t :X` (HELP, `[mf]`) leaves a `helloWorld-NN` session behind
every time its terminal closes. Preparation on 2026-12-10 found about 30 leftover grouped views on home; later cleanup
is recorded in `.dev/session/team-X.ledger.md` · `## Roster tools`. `view` sets `destroy-unattached` on
its own view at attach, so it goes when its terminal goes. Old leftovers can be killed by plain
`tmux kill-session -t helloWorld-NN`, after checking that no terminal is attached to them.

## Tests

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/tmux-plan/tests   # from the repo root
```

22 tests: parsing (fenced blocks, names, order, bounds) and live runs against private tmux servers in a temporary
socket folder. The live runs cover create with fallbacks, rename and kill, target validation, started-seat
protection with and without `--force`, the unreadable guard, the explicit shell, grouped-alias identity, the
last-window refusal, the trees, stop-on-failure with not-attempted steps, and a receipt that survives Ctrl-C.
heml (other vendor) also checked the view's attach-and-detach lifecycle with a real terminal.
