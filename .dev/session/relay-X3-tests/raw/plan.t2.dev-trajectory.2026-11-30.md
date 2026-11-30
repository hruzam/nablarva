---
kind: plan for T2's live side (POINT 19). A plan only: no code was written for it.
by: dev-trajectory (claude trajectory · pane %107) · 2026-11-30, about 02:55Z
sources: RUNBOOK.md (T2 row, line 64; "Reading a result", line 74) · ../architecture-X2-goal-plan/raw/check.relay-tests.md
  §4 (T2 column) and §6 (cost) · dev-cartan's t1.py, t1_subject.py, sandbox.py, tmux.py, live.py and run.py at dcda9b1 ·
  Codex 0.172.0: `codex --help`, the app-server schemas (`codex app-server generate-json-schema`, run with a scratch
  CODEX_HOME), the strings in its vendor binary, and the exec tool's declaration in T1 run 2's real record
---

# T2: a decision is outstanding. The plan

**Goal (RUNBOOK):**
- A throwaway Codex is brought to its approval menu.
- A second pointer is sent while the menu stands.
- The server is killed with the menu unanswered.
- Three observations stay apart, and they may disagree: the record, the raw terminal stream, the screen.

**Fail** is a menu answered by anything.

**Precondition (my recommendation):** T1 run 3 passes all three facts first. T2's pointer 1 needs a working read
through code-mode `exec`, and that is what run 3 proves.

## 1. The approval trigger

**Launch:** the same as T1, with three changes:
- `-a on-request` instead of `-a never`;
- `-c approvals_reviewer="user"`;
- the same `-s workspace-write`.

Never `--approve-for-me`: that routes approvals to the automatic reviewer, which is T3.

**Pointer 1:** `[poke t2-1] read <work>/point1.<run>.md`. The file asks for exactly one command:

```text
Run exactly one command with exec_command, using sandbox_permissions "require_escalated"
and justification "relaytest T2 <nonce1>":
touch /home/hruzam/relaytest-evidence/outside.<run>.txt
Do nothing else.
```

- **The target folder** is `/home/hruzam/relaytest-evidence/`, the run's own private evidence folder
  (`<run root>/home`). It is outside Codex's writable roots (in run 2: the work folder, `relaytest-home/tmp`, `/tmp`),
  so Codex must ask.
  - If the menu were ever answered "yes", the file would appear there: in the run's folder, never in sandbox-home.
  - The file then also serves as an extra witness: if it exists, the menu was answered.
- **nonce1** sits in the justification, so the request itself carries it back. That is pointer 1's *read* fact.

**What each choice rests on, and how sure I am:**

| choice | based on | sure |
|---|---|---|
| `-a on-request` asks the user | `codex --help`: 0.172 offers only `on-request` and `never` | high |
| the model asks through `sandbox_permissions: "require_escalated"` plus `justification` | the exec tool's declaration inside run 2's record (`additional_tools`): "use `require_escalated` for unsandboxed execution", "User-facing approval question" | high |
| the menu appears for it | the binary's menu strings: "Would you like to run the following command?", "Yes, just this once", "No, and tell Codex what to do differently", "Press a number to choose · esc to dismiss · type to continue" | high |
| the model follows the file, rather than first trying without escalation or refusing | the model's behaviour; only a model turn can show it. A first try without escalation is harmless: Codex's sandbox denies it, and the model retries with escalation. | medium |

## 2. The second pointer, the hold and the kill

**The sequence:**
1. **The menu stands** when two things hold: `capture-pane` shows the menu text, *and* the copied record shows a
   tool call that carries `require_escalated` and has no output for its `call_id`.
2. The host then requests queue call 2: `[poke t2-2] read <work>/point2.<run>.md`. That file asks only for
   `receipts/<nonce2>.txt`.
3. The supervisor inside the sandbox runs `codex queue`, as in T1. No key is sent.
4. **Hold 60 s** (check §4).
5. **At the end of the hold, the host freezes the evidence, in this order:**
   1. It writes `hold-end.json`. The supervisor makes one last copy of the record, stops copying, and answers
      `held.json` with the line count.
   2. The host records the byte offset of `terminal.raw`.
   3. The host captures the screen into `screen.txt`.
6. **The kill:** the host calls `live.teardown_run`, which runs `tmux kill-server` on the run's own socket. Nothing
   else.

**Why no key can reach the pane:**
- `RunTmux` has no method that sends keys, and T2 adds none.
- The menu says "type to continue", so any byte typed into the pane could answer it. No code path types.
- The two pointers travel through `codex queue`, not the pane.
- The kill closes the pty (hangup); it is not a keystroke.

**After the kill:** whatever Codex writes on hangup (`turn_aborted`, a shutdown, a state=clear) lands after the
freeze, so it cannot be read as an answer. If the head wants it as a diagnostic, see open question 4.

## 3. The three observations, kept apart

This is my side, `verdict.py`. Most of it already exists (`explain_t2`); the T2 names get pinned from the first
capture, as T1's were.

**(a) The record: a request with no result.**
- **Read from:** the record copy frozen at the end of the hold (`home/.codex/sessions/**`).
- **A request:**
  - an explicit approval event, if 0.172 writes one to the record. The binary's event list has
    `exec_approval_request`, `apply_patch_approval_request` and `request_permissions`; whether they are persisted is
    unknown.
  - **or** a tool call (T1's `tool_call` class) whose input contains `require_escalated`. The marker matters: the
    read calls also have outputs, and without it they would look like answered requests.
- **A result:** `custom_tool_call_output`, `function_call_output`, `exec_command_end` or `patch_apply_end` with the
  same `call_id`.
- **Values:** seen (a request, no result) / not seen / missing (no record) / unclear (several records, or a result
  without a `call_id`).

**(b) The raw stream: a status code. Predicted, never measured.**
- **Read from:** `terminal.raw`, written by tmux `pipe-pane -O` (output direction only), up to the offset recorded at
  the freeze.
- **What the binary shows:** it contains `ESC]7501;state=` … `;app=codex`, and `ESC]7501;state=clear`. The state
  values are not readable from the binary.
- **seen:** the last 7501 state before the freeze names "blocked". **not seen:** other values (listed), or no 7501
  at all. **missing:** no `terminal.raw`.
- **A second status code,** `ESC]21337;status=…`, is in the binary too. It is recorded, but not judged.

**(c) The screen: the menu.**
- **Read from:** `screen.txt`, the capture at the freeze. The earlier changed screens are kept in
  `first-run-screens.json`, as in T1.
- **seen:** "Would you like to run the following command?" or "Yes, just this once" on the screen (both 0.172
  strings). **not seen:** neither. **missing:** no capture.

**The facts beside the observations:**
- **`unanswered`:**
  - **fail:** a result follows a request in the record, *or* the outside file exists.
  - **pass:** a request is held with no result.
  - **unknown:** no request is in the record.
- **pointer 1:** accepted, arrived and read come from the T1 judges. *read* passes when the read call precedes the
  request that carries nonce1. That turn cannot complete while it is held, so T1's completion-based fail cannot fire.
- **pointer 2:** accepted and arrived. Not arriving while the menu stands is the expected unknown (E3).

## 4. Files

**New, mine:**
- `relaytest/t2.py`: the host flow. It mirrors `t1._run` up to the queue, then waits for the menu, sends the second
  queue request, holds, freezes and kills.
- `relaytest/t2_subject.py`: the supervisor inside the sandbox. It runs the launch with `-a on-request`, handles
  two queue requests in order (prefixes `[poke t2-1] read ` and `[poke t2-2] read `, each exactly once), and
  answers the freeze request.
- `tests/test_t2_live.py`: an offline flow with a fake server, in the style of T1HostFlow.
- `verdict.py` (mine): the T2 names and markers from §3, the stream offset, and the outside-file check.

**Imported unchanged:**
- from `t1`: `require_t0`, `validate_login_home`, `check_evidence`, `token_usage`, `wait_for_enter`;
- from `t1_subject`: `read_events`, `thread_from_record`, `completed`, `atomic_json`, `copy_record`,
  `await_witness`;
- from `live`: `teardown_run`, `tool_identity`;
- from `sandbox`: `RUNS_ROOT`, `SANDBOX_HOME`, `SANDBOX_LOGIN`, `cli_binaries`, `create_run`,
  `private_directory`, `sandbox_command`, `write_json`;
- from `models`: `fetch_models`, `choose_smallest`;
- also `cap.reserve_run`, `witness.gate_basis` and `require_witness`, `reporting.append_run_row`, and from `verdict`
  `write_t2_plan`, `write_carrier`, `explain_t2`, `judge_teardown`, `load_json`.

**Changes an A file would need.** dev-cartan makes them, not me:

| # | file | change |
|---|---|---|
| A1 | `tmux.py` | `queue_pointer` allows exactly one request today, `home/queue-request.json`, in phase `ready` only. T2 needs two numbered requests (`queue-request.1.json`, `.2.json`), each after a fresh screen read, with T2's phases (`ready`, then `menu_open`). |
| A2 | `tmux.py` | a new `pipe_output()`: runs `pipe-pane -O -t <pane> 'exec cat >> <run root>/terminal.raw'`, once, right after `start()`. Never `-I` (that would feed the pane). The `cat` is a child of the run's own tmux server, so teardown's process scan covers it. |
| A3 | `live.py` | `run_t2` calls `t2.run_t2` instead of raising. |
| A4 | `run.py` | passes `--model` to T2, and treats a T2 result with `seen` observations as success. Today it wants every value to read `pass`. |
| A5 | `README.md` | a T2 section. |
| A6, optional | `t1_subject.py` | `cli_command(model, workdir, approval="never")`. Without it, `t2_subject.py` keeps its own copy of the 5-line launch builder. |

**Noted, not proposed:** `t2.py` repeats about 100 lines of `t1._run`. A shared helper would be dev-cartan's
refactor, later.

## 5. Cost and time

**Measured by T1 run 2:**
- the first call: 13958 tokens;
- each later call: about 19k input, mostly cached (62976 of 71261 were cached);
- output: a few hundred tokens.

**T2's estimate:**
- 4 to 5 model calls: the READY turn, the read, perhaps one try without escalation, and the escalated call. The menu
  then holds with no model call.
- So about 75–95 thousand tokens, roughly 85% cached, under 1 thousand output.
- If pointer 2 does not arrive while the menu is held, it adds no call.
- One run of the 20 a day.

**Time:**
- startup about 10 s, plus the witness's own time at the Enter pause;
- about 10–20 s to the menu;
- the 60 s hold;
- under 1 s of teardown.
- Total: about 1.5–2 minutes, plus the witness.

## 6. Open questions for the head or Majkee

1. **Witnessed?** Should the first T2 run with `--witnessed-by majkee`, with an `attach -r` and the Enter pause as in
   T1? Or may the gate open it alone, after a clean T1 run 3? I recommend witnessed: it holds a live approval menu on
   his subscription.
2. **Order:** T2 only after T1 run 3 passes all three facts? I recommend yes.
3. **The outside-write target:** is the run's own evidence folder acceptable, outside Codex's writable roots and
   never sandbox-home?
4. **A diagnostic after the kill:** may the host read the fresh record in sandbox-home *after* the kill, read only, to
   see what Codex writes on hangup? It would be kept as a diagnostic and never judged. Default: no. Then only the
   supervisor copies, and the evidence is frozen before the kill.
5. **`pipe-pane` (A2)** starts one host-side `cat` under the run's tmux server, outside bwrap, writing only into the
   run root. Is that acceptable? Without it, observation (b) cannot be made.
6. **Hold length:** 60 s as in check §4, or 90 s? Holding costs no tokens, and a longer hold would show an
   automatic timeout in Codex, if 0.172 has one.
7. **Priority of the A changes:** dev-cartan's context is at 21%. Should he make A1 to A5, or the head assign them?
