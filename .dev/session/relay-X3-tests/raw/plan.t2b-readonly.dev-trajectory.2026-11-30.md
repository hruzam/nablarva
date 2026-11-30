# T2b: the one key while the witness is attached read-only (POINT 35, plan)

`from: dev-trajectory (pane %107) · for: head · written 2026-11-30T23:06:41Z (date -u) · plan only: no repo code, no live run, no commit`

## 1. Delivery: `set-buffer` + `paste-buffer`, the witness left as it is

**Probes.** tmux 3.7c, on private servers only:
- every call carries `-S` a socket in a fresh `/tmp/rt35-*` and `-f /dev/null`;
- `TMUX` is unset and `TMUX_TMPDIR` points inside that folder.

Server A runs the subject pane: a raw-mode recorder that logs every byte it gets and echoes it. Server B is the
witness's terminal: its pane runs `tmux -S A attach -r`, the line `tmux.py:267` prints. "Witness types" means
`x` sent into B's pane, as if a human pressed a key in the witness's terminal. The log is in scratch only
(`…/scratchpad/p35/probes.log`, 23:04:40Z); it will not last.

| # | way of sending the key | exit, stderr | the pane got | witness's `x` arrived |
|---|---|---|---|---|
| C0 | `send-keys -t %0 -l 1` (today's code) | 1 `client is read-only` | nothing | no |
| C1 | the same, with no client attached | 0 | `1` | (no witness) |
| C2 | witness on a grouped session (`new-session -t relaytest -s witness`, then `attach -r -t witness`) | 1 `client is read-only` | nothing | no |
| C3 | `send-keys -c <the read-only client>` | 1 `client is read-only` | nothing | no |
| C4 | `send-keys -H 31` | 1 `client is read-only` | nothing | no |
| C9 | witness attached with `attach -f read-only` (no ignore-size) | 1 `client is read-only` | nothing | no |
| **C5** | **`set-buffer -b relaytest-key -- 1`, then `paste-buffer -d -b relaytest-key -t %0`** | **0, 0** | **`1`** | **no** |
| C6 | C5 into a pane that asked for bracketed paste | 0, 0 | `1`, with no brackets | no |
| C7 | C5 with `-p` (for contrast) | 0, 0 | `ESC[200~1ESC[201~` | no |
| C12, C14 | C5 into a pane that asked for kitty keys; C14 also with `extended-keys always` | 0, 0 | `1`. After `-d`, `show-buffer` exits 1: `no buffer relaytest-key` | no |
| C11, C13 | `send-keys`, no client, the same kitty and extended-keys settings | 0 | `1` | (no witness) |
| C15 | C5 with no client attached | 0, 0 | `1` | (no witness) |
| C16 | C5 while the pane is in copy mode | 0, 0 | **`1`** | no |
| C17 | `send-keys` while the pane is in copy mode, no client | 0 | nothing (the mode took it) | (no witness) |
| C10 | check of the check: the witness attached **without** `-r` | (nothing sent) | `x` | **yes** |

After every probe with a witness, `list-clients` still showed `client_readonly` 1. In C5, C6, C12 and C14 the
witness's own screen showed the pane's reaction.

**Chosen.** `answer_menu` sends its one key as `set-buffer -b relaytest-key -- <digit>`, then
`paste-buffer -d -b relaytest-key -t <pane>`. The flags matter:
- no `-p`: the key would arrive as a paste (C7);
- no `-S`: tmux keeps cleaning control characters out of the buffer;
- no `-r` and no `-s`.

Proof: C5 exits 0 and 0, and the pane receives exactly `1`. The witness stays read-only and cannot type.

**The same key.** The pane receives the same byte, `1`, from `paste-buffer` as from `send-keys` (C1 and C5). It is
still the same with kitty keys requested and `extended-keys always` (C13 and C14), so the program cannot tell the
two apart. **Prediction:** Codex 0.172 answers menu A on this byte as it did on Majkee's hand-pressed `1`. That
still rests on his hand check until the witnessed run.

**Why `send-keys` fails** (my reading of these results, not of tmux's source). `send-keys` looks for a target
client. A command run from a shell has no client of its own, so tmux picks an attached one: here the read-only
witness, so it refuses. With no client attached there is nothing to refuse (C1). A grouped session does not help
(C2). `paste-buffer` writes to the pane without looking for a client.

**New risk (C16).** A paste reaches the program even in copy mode, where a `send-keys` key is taken by the mode.
So the `pane_in_mode == 0` read just before the key is now the only guard against copy mode. Nothing else can put
the pane into copy mode:
- the server is private;
- the wrapper never sends `copy-mode`;
- a read-only client's keys do nothing except `detach-client` and `switch-client` (man tmux).

The check stays where it is: the last read before `set-buffer`.

**Rejected.**
- Detaching the witness, or making it writable: the POINT forbids both.
- A second, writable client (control mode `-C`) named with `-c`: it adds a writable client to the run's server.
  Not tested.
- `pipe-pane -I`: tmux closes the pane's existing pipe first (man), which would end `terminal.raw`.
- TIOCSTI into the pane's tty: off on this host (`dev.tty.legacy_tiocsti = 0`), and it goes around tmux anyway.

**Real-shape prototype**, run on a scratch copy of c682964 (`test_t2b_witness_proto.py` and `fake_menu.py`):
- `RunTmux(typing="T2b")` starts a fake menu (CODEX_SHORT) under bwrap;
- the witness runs `server.readonly_attach_line()` on its own pty;
- the test calls `answer_menu("codex", "Yes, proceed")`.

Results:
- On today's code: ERROR, `CalledProcessError … send-keys … exit status 1`.
- With the two-line paste change: OK, 3 runs out of 3, about 3.3 s each.
- The scratch copy's full suite then has 9 failures, all of them tests the build updates: 7 expect `send-keys`, and
  2 check the source's shape. It also has the known long-path baseline error.

**Trap for the build.** The refusal tests check `keys_sent() == []`, which counts only the `send-keys` word. After
the switch they would pass without testing anything. `keys_sent()` must count `set-buffer`, `paste-buffer` and
`send-keys`.

## 2. Keep the stderr

**Today.** `_call` uses `check=True`. The `CalledProcessError` it raises has no stderr in its text, and
`summary.json` and the `runs.md` row kept only that text.

**Change.**
- `_call` runs with `check=False`.
- Any non-zero exit, or a timeout, appends one line to `<run root>/tmux-failures.jsonl` (mode 0600). The line holds
  the UTC time from the clock, the args, the exit code and up to 500 characters of stderr. `check=False` calls such
  as `kill` are logged too.
- With `check=True`, it raises `TmuxFailed`, a subclass of `CalledProcessError`, so callers need no change. Its text
  is `tmux <command> exited <n>: <stderr>`.
- `summary["error"]` and the `runs.md` note then read like `TmuxFailed: tmux paste-buffer exited 1: can't find
  pane: %0`.

tmux's args and stderr carry no run secret: the pointer goes through `codex queue`, not tmux. The 500-character cap
applies anyway.

## 3. A test in the real shape

New files `tests/test_t2b_witness.py` and `tests/fake_menu.py`, built like the prototype:
- a real private run server, started through `RunTmux.start` (`bwrap --dev-bind / /`);
- a short temp folder under `/tmp`, because of the socket path's length limit;
- the witness runs exactly `readonly_attach_line()` on its own pty. The test never names tmux, because the guard
  scans `tests/`.

It checks three things:
- the pane got exactly `1`;
- an `x` written into the witness's terminal never arrives;
- the witness's own screen shows the reaction.

There is one test per half: Codex's menu A and Claude's prompt. It fails on today's code and passes with the fix
(both shown above). Each costs about 3.5 s. It needs `/usr/bin/tmux` and `/usr/bin/bwrap`, which every live run
needs too, so it is never skipped.

## 4. Viewing hold (`t2b.py`)

- **`HOLD_BEFORE_KEY = 10` s.**
  - Once the menu stands, the run keeps watching for 10 s: screens, `check_evidence`, any supervisor error.
  - Then it writes `before-key.json`. The record snapshot moves to after the hold, so `not_before` still judges the
    line count just before the key.
  - Then it calls `answer_menu`. Its two equal reads, 1 s apart, are inside it, so they always come after the hold.
- **`HOLD_AFTER = 15` s.** When the watch ends (the result seen plus 5 s, or 30 s), the run keeps capturing for
  15 s more. Then it freezes and tears down.
- **No hold on an error.** A failure still tears down at once, as today.
- **Recorded:** `summary["holds"] = {"before_key": 10, "after": 15}`.
- **Flags (proposed):** `--hold-before-key S` and `--hold-after S`, for T2b only, from 0 to 60. Majkee could then
  change them at the call, without a commit, Assay and a new T0. Without flags they are constants, and there is one
  test less. Your call.
- **Cost.** 25 s more per run. No model tokens: before the key Codex waits for approval, and after it nothing is
  asked of it. No extra live run. A longer wait before the key leaves more time for something else to answer the
  menu, and `not_before` judges exactly that. T2 held the menu 90 s and nothing else answered it.
- **What Majkee missed.** This run died 2 s after the menu showed: `to_menu` took 11.3 s, then came the refusal and
  a 0.11 s teardown. The thinking before the menu took about 11 s, and the holds do not change it.

## 5. Tokens

The reader reads the run's own rollout. The evidence for that:
- each run's evidence holds exactly one rollout;
- the session ids differ: T2 `01a22ca5-…`, T2b `01a22ea9-…`;
- each `session_meta` time falls inside its own run (13:29:05Z and 22:53:12Z);
- each `cwd` names its own run;
- `cached_input_tokens` differ (26880 and 30336), so these were separate API calls, not one copied file.

The total matches because both runs made the same two model calls: 19180 in + 5 out, then 19241 in + 93 out,
38519 in all. The prompts had the same length (the same template, with a run id and a secret of fixed length), and
the model proposed the same command. Nothing here needs a fix.

Latent, and outside this POINT: `t1.token_usage` walks every rollout in no fixed order and keeps the last event it
sees, so two rollouts would give the total of whichever file came last. Proposal: count tokens only when
`find_rollouts` finds exactly one, otherwise report unknown (one more test). Your call.

## 6. What changes

**Files, in relay-tests:**
- `relaytest/tmux.py`: `answer_menu`, plus `_call`, `TmuxFailed` and `tmux-failures.jsonl`;
- `relaytest/t2b.py`: the holds;
- `run.py`: the hold flags, if you take them;
- `README.md`: T2b typing, the holds, the failures file;
- `tests/test_t2b_live.py`: `keys_sent()` counts all three words; 7 tests that expect a key and 2 source-shape
  tests are rewritten for the two paste calls; new flow tests;
- `tests/test_t2b_witness.py` and `tests/fake_menu.py`: new;
- `tests/test_guard.py`: outside the wrapper, `set-buffer` and `load-buffer` (and their aliases `setb` and
  `loadb`) become typing words. That makes it stricter.
- `relaytest/t1.py`: only if you take the token fix.

**Suite.** Today 357 OK (c682964, run at about 23:00Z). Expected after:
- 357 + 2 (real shape) + 2 (stderr: `_call`, then `summary.json` and `runs.md`) + 2 (holds) + 1 (guard words) = **364**;
- 365 with the flags, and 366 with the flags and the token fix.

**Mutation checks for the build:**
- `send-keys` put back;
- `-p` added;
- the mode check dropped, or moved after the paste;
- a refusal path that still pastes;
- the stderr dropped from the error, or from the failures line;
- the hold placed after the reads.

**After the commit:** a new T0 stamp, and the head moves relay-run. Then the witnessed Codex T2b again (one live
run).

## Open questions

1. Holds as flags (0 to 60 s), or as constants?
2. Which "thinking phase" did Majkee mean? Before the menu, which the holds do not change, or the reaction after the
   key, which the 15 s after-hold covers?
3. The token-reader fix: in this build, or later?
4. Optional evidence: should `answer.json` record the attached clients when the key went (`list-clients`,
   `client_readonly`)? It is one more read, and the record would then show that a read-only witness was attached at
   the key.
