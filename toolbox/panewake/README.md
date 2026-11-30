# panewake: one wake line, typed once into one tmux pane, at a set time

**Purpose.** A seat (for example the session head) arms a timer for its own pane. At the deadline the timer looks
first, types one line, and presses Enter once, so the seat wakes up and reads it. Built for relay-X3-tests (POINT 32).
Python 3, standard library only.

**Authorization.** Majkee authorized this one output channel (pane input) for this purpose: waking a seat at a time
that seat set. See `.dev/session/relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md`, block 8. It is not the
deferred G10 "friendly reminder", which would check another seat's cycle. Its guards are copied from G10 (finite,
one send, logged), but not its scope. Arm it only on the pane it is meant for.

## Commands

```sh
python3 toolbox/panewake/panewake.py arm --pane %78 --at 16:45 --line "Majkee's break should be over: check STATUS"
python3 toolbox/panewake/panewake.py arm --pane %78 --in 2h --line "..." [--retry 30s] [--max-tries 10]
python3 toolbox/panewake/panewake.py list
python3 toolbox/panewake/panewake.py extend <id> 30m
python3 toolbox/panewake/panewake.py cancel <id>
```

- **`arm`** checks its arguments and the pane, pins the pane's identity and its tmux server, writes the state file,
  and starts one detached sleeper in its own session, so the sleeper outlives the shell that armed it. It prints the
  id (six hex digits).
  - `--at` is HH:MM in UTC, later today. A time already past is refused; use `--in`.
  - `--in` takes `2h`, `30m`, `1h30m` or `45s`. The deadline is at most 24 h away.
  - `--line` is one line, at most 300 characters, with no control characters. It must not end in `;`, because
    tmux reads a trailing `;` as a command separator and would drop it.
  - `--socket` names the tmux server. By default it is the server the pane is on when armed.
- **`list`** shows each timer: its status, pane, deadline, tries and line.
- **`extend <id> 30m`** moves an armed timer's deadline later. A finished timer is not extended: arm a new one.
- **`cancel <id>`** stops an armed timer. The sleeper notices within a second, exits, and types nothing.

**State and logs:** `~/.local/share/nablarva/panewake/` (mode 0700) holds `<id>.json` (id, pid, pane, server,
identity, deadline, line, retry, max tries, tries, status), `<id>.log` and `<id>.lock`. All are mode 0600, whatever
the umask. Each log line carries its UTC time from the clock. Every change to the state file after `arm` writes it
happens under the lock: the sleeper's claim, `cancel`, `extend`, and `arm` recording the pid. Each write goes through
its own uniquely named temp file. `--state-dir` moves all of this, and the tests use that.

## Guards: look first, send once

At the deadline, one try is one look first (`raw/look-first.checklist.2026-11-29.md`, rule zero: positions, not
patterns):

1. **It is the pane that was armed.** On the pinned server, its `pane_id`, `pane_pid`, session name, window name and
   `pane_current_command` are unchanged, and it is not dead.
2. **tmux is not in the way:** `pane_in_mode` is 0, so the pane is not in copy mode.
3. **The screen has settled.** Two reads, 1 s apart, are equal: the pane description and the whole styled screen.
   A spinner or a ticking "Working (…)" line fails this.
4. **The input row is empty, read by position.** On the caret's row (`cursor_y`):
   - column 0 holds `❯` (Claude Code) or `›` (Codex);
   - the caret is at column 2, just after the prompt and its space;
   - nothing after the prompt is undimmed. Codex's dim placeholder is allowed.
   - The row below holds no undimmed letter or digit, so a draft of several lines is refused.

   Typed text, even with the caret moved to the start, is refused. **It never types into a row that holds text.**

If any check fails, the timer waits `--retry` and tries again, up to `--max-tries`. Then it logs "not delivered"
and exits without typing anything.

When every check passes, the sleeper **claims** the timer under the lock. Only a timer whose status is exactly
`armed` can be claimed, and the claim sets it to `delivering`. Every other status refuses:
- `cancelled` or finished;
- `delivering` held by another sleeper on the same id;
- a `delivering` left stuck by a crashed sleeper, which is never retried.

Then it delivers exactly once:
1. `send-keys -l "[timer <id>] <line>"`;
2. after 1 s, it reads back the input row: the nearest row at or above the caret with a prompt at column 0, with
   its wrapped rows down to the caret's row joined. It must hold **exactly** `[timer <id>] <line>` and nothing
   before or after it, and the row below must hold no undimmed letter or digit. Each wrap may cut at a space or
   inside a word, so both joins are tried. Dim text, such as a suggestion, is not input and is left out;
3. **one** Enter.

If the read-back fails (for example, the human typed into the 1 s gap), it sends no Enter and logs it. **There is
never a second send.** Every step is logged.

**Limits (known, judged low risk by @Assay):**
- **A draft styled dim** passes as a placeholder, because dim text counts as empty.
- **A second draft line made only of punctuation** passes, because the row below is checked for letters and
  digits only.
- **Busy is read only as "the screen moves."** A seat that is working but shows nothing moving would get the line,
  and an agent takes it up after its turn.
- **The window name and the running program must stay as they were when armed.** If either changes, the timer does
  not deliver.

## Tests

```sh
cd toolbox/panewake && python3 -m unittest discover -s tests
```

The tests run on a **private tmux server only** (`-S` a socket in a fresh temp dir), against `tests/fake_prompt.py`,
a fake prompt that draws an input row and records what is submitted. `TMUX` is unset and `TMUX_TMPDIR` points into
the temp dir, so no call can reach the default server. They cover:
- delivery to an idle Claude-style prompt and to a Codex-style one with a dim placeholder;
- refusal for a draft, a draft with the caret at the start, copy mode, a changing screen, and a replaced pane
  program;
- a failed read-back (no Enter, no second send), text typed into the 1 s gap, and a long line that wraps;
- a second sleeper on the same id, which sends nothing, and the claim rule on its own;
- file modes under a hostile umask, and a trailing `;` refused at `arm`;
- `cancel`, `extend`, and an extended deadline waited for;
- the sleeper outliving the shell that armed it;
- the pure parsing rules.
