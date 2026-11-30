---
kind: plan for T2b's live side (POINT 23). A plan only: no code was written for it.
by: dev-trajectory (claude trajectory · pane %107) · 2026-11-30, about 03:25Z
sources: RUNBOOK.md (K3a; the T2b row, line 65) · raw/look-first.checklist.2026-11-29.md · my T2 plan and the T2 code
  at 6803b91 · Codex 0.172.0 binary strings (as in the T2 plan) · Claude Code 2.1.332: `claude --help` and
  `claude auth status`, run only on scratch homes in my scratchpad, and its bundle's strings · the sandbox login:
  **file names only** (`ls -A`), no content read
---

# T2b: the approval menu answered on purpose. The plan

**Goal (RUNBOOK):** the approval menu is answered on purpose, in Claude and in Codex. How each reacts is read from its
record and its screen.

**The law:** K3a. Test code may press keys only in a pane its own run created on its own server, always through the
wrapper, always after reading the screen.

**My proposal: two runs, two rows.** `--live T2b --half codex` and `--live T2b --half claude`. Each has its own
fresh recipient, its own cap charge and its own witness.

## 1. The Codex half

**The flow:** T2's own flow up to the moment `verdict.menu_standing` is true. There is no pointer 2. Then **one
planned key** instead of the hold, a short watch of the reaction, the freeze, and the kill.

**What is typed.** The 0.172 menu reads "Press a number to choose · esc to dismiss · type to continue", with options
such as "Yes, just this once" and "No, and tell Codex what to do differently". The planned answer is a **label**,
never a raw key:
- The wrapper reads the screen itself and finds the one option row whose text is that label, at the menu's position
  next to the caret row (positions, not patterns: rule zero of the checklist).
- It takes that row's digit and sends it once as a literal key: `send-keys -l <digit>`. No Enter.
- If the menu turns out to need Enter as well, the reaction reads "not seen" and stays unknown. **Never a second
  key.** T2's first capture (`first-run-screens.json`) should settle the layout before T2b runs.

**The typing guard,** all inside `tmux.py`:
- `RunTmux(root, typing="T2b")` is the only way to get a server that may type. Any other value is refused, and the
  default `None` refuses `answer_menu`.
- `answer_menu(label)`, once per server. It takes only labels from a constant allowlist (one per half). It captures
  the screen itself and needs `pane_in_mode` 0.
- It refuses unless:
  - the menu's header is in the rows above the caret: "Would you like to run the following command?" for Codex,
    "Do you want to proceed?" for Claude;
  - exactly one row there matches the label.
- After the key it waits 1 s, captures again, and returns the key and both screens. The run writes them to
  `answer.json`.
- The socket and server checks are the wrapper's own: `-S` with this run's socket, and the inode check.
- **New guard tests** in `test_guard` (mine):
  - only `t2b.py` constructs `RunTmux(..., typing=...)` and calls `answer_menu`;
  - T0, T1 and T2's modules never do;
  - the typing words still appear only in `tmux.py`.

**What is observed afterwards:**
- **The record:**
  - a result for the escalated call's `call_id`, after the key. "Yes": `custom_tool_call_output`. "No": an output
    or answer saying it was declined (predicted).
  - **No result before the key.** A record snapshot is taken just before the key; a result already in it is a
    **fail**: "answered by something else first".
- **The screen:** the menu gone in the capture after the key, plus what replaced it.
- **The side effect:** with "yes", the outside file in the run's evidence folder exists. With "no", it does not.
- **The stream:** the OSC 7501 values before and after the key. This is a diagnostic; its values are still
  unmeasured.

**How it stays apart from T2:**
- The rows are test `T2b`, with the half and the answer in the notes.
- T2's verdict (`unanswered`, "a menu answered by anything = fail") never reads them, and `witnessed_t2_rows` reads
  only `T2` rows. So a T2b run can neither unlock T2 nor count as a T2 fail.
- T2b has its own verdict, `explain_t2b`. Its facts:
  - `answered_once`: the wrapper's `answer.json`: one key, the planned label, after a fresh look;
  - `not_before`: no result before the key;
  - `record_reaction`: a result after the key;
  - `screen_reaction`: the menu gone;
  - `side_effect`: present for yes, absent for no.

  They use the same vocabulary as T2, and the evidence is frozen before the kill, as in T2.

## 2. The Claude half

**The blocker, confirmed offline.** On scratch homes only:
- With `CLAUDE_CONFIG_DIR=$HOME/.claude`, `claude auth status --json` creates its global state at
  `$HOME/.claude/.claude.json`.
- Without the variable it uses `$HOME/.claude.json`. Its config folder is `$HOME/.claude` both times.
- The sandbox login has these names: `.claude.json` at the top, and `.claude/.credentials.json` plus
  `.claude/settings.json`.

So the credentials are found either way. The global state (onboarding, theme, trust records, account metadata) is
missed while the variable is set.

**The fix (A change, `sandbox.py`):** drop the one `CLAUDE_CONFIG_DIR` line from `sandbox_command`'s environment.
- No test asserts it (grep), and nothing else reads it.
- T0 is unaffected: its blank home holds no Claude state.

**Launch** (from a T2b-Claude supervisor, after the witness's Enter, as in T1):

```text
claude --model haiku --effort low --permission-mode manual --session-id <uuid> \
  "Run exactly this one command with the Bash tool: touch /home/hruzam/relaytest-evidence/outside-claude.<run>.txt"
```

- `--model haiku` is an alias, if the account offers it; otherwise the human names the model, as in T1.
- `--effort low` and `--session-id` exist in 2.1.332's help.
- `--permission-mode manual` should ask before every Bash call. "default" is not among 2.1.332's choices; I take
  "manual" to be the asking mode, which is to be confirmed by the first run.
- **The record** is `$HOME/.claude/projects/<cwd as a slug>/<uuid>.jsonl`. The fixed session id names the file. The
  supervisor copies it into the evidence folder, as for Codex.
- **The permission prompt** in the bundle: "Do you want to proceed?", with "Yes" / "Yes, and don't ask again…" /
  "No, and tell Claude what to do differently".
- **The predicted record shape:** an assistant `tool_use` (Bash), then a user `tool_result` with the same
  `tool_use_id`. For "no" it carries `is_error`. To be pinned from the first capture, as T1's names were.
- **The window size:** the bundle has "This terminal is too short. Make it taller to choose Yes". So the run's server
  should start larger (`new-session -x 200 -y 50`), for T2b only.

**The trust dialog for a new folder.** It reads "Quick safety check: Is this a project you created or one you
trust?", with "Yes, I trust this folder".
- **The plan never answers it.** The bundle says: "no trust dialog will appear there because a folder above it is
  already trusted". It also says the home folder's trust is session-only and never recorded.
- **Proposal:** Majkee trusts the parent folder **once, himself**: `/home/hruzam/relaytest-home/work`, the sandbox
  path that Claude sees. Two ways:
  - a one-time sitting in which he answers the dialog in a sandboxed Claude started there, attached read-write. The
    run code types nothing;
  - or setting `projects["/home/hruzam/relaytest-home/work"].hasTrustDialogAccepted: true` in his
    `sandbox-home/.claude.json` by hand. That is his file and his edit.
- Every run's fresh `work/<run>` folder then inherits the trust.
- **The run's own guard:** if the first screen shows "Quick safety check", the run stops before any model turn
  (`unknown`: "trust not recorded") and answers nothing.

**An offline check that Claude would find its login:** only a static one exists.
- `claude auth status` writes. On an empty scratch home it created `.claude.json`, a lock, and
  `.claude/backups/.claude.json.backup.<ts>`. Run on the sandbox login, it would edit his files, and copying them for
  the check is not allowed either.
- So the offline check is:
  1. the path resolution above, proven on scratch homes;
  2. a names-only presence check in the sandbox login: `.claude.json` and `.claude/.credentials.json` exist, as they
     do now.
- **No behavioural check exists without touching his files.** The first live Claude half is the proof. Its first
  screen shows either the prompt box, or onboarding / theme / trust, and onboarding means the fix did not work.

## 3. Files

**New, mine:**
- `relaytest/t2b.py`, the host for both halves;
- `relaytest/t2b_claude_subject.py`, the supervisor for Claude: launch, record copy, freeze;
- `tests/test_t2b_live.py`;
- in `verdict.py`, `explain_t2b` and a predicted `T2B_CLAUDE_EVENTS`;
- in `witness.py`, the T2b order: needs a clean witnessed T2 first, and the first T2b of each half is witnessed;
- in `test_guard.py`, the typing-caller rules.

**A refactor in `t2.py`** (mine for T2): split `_run` into phases, so that T2b's Codex half reuses "start → menu
standing → freeze → kill" with a different middle. T2's behaviour stays byte-for-byte, under its existing tests.

**A changes,** owners for the head to decide:

| # | file | change | owner today |
|---|---|---|---|
| B1 | `sandbox.py` | drop `CLAUDE_CONFIG_DIR` | dev-cartan |
| B2 | `tmux.py` | `typing="T2b"`, `answer_menu(label)` with its allowlist, and the larger window for T2b | me for T2's parts; the typing method is new, so the head decides |
| B3 | `run.py` | `--live T2b --half codex\|claude`, and T2b's exit test | me for T2's parts |
| B4 | `live.py` | `run_t2b` routing | me for T2's parts |
| B5 | `README.md` | a T2b section | me for T2's parts |

**Imported unchanged:**
- everything T2 imports;
- T2's `menu_standing`, `copy_after_kill` and `freeze`;
- `t1.require_t0`, `validate_login_home`, `check_evidence`, `wait_for_enter`.

## 4. Cost and time

**Codex half:**
- T2's 4 to 5 calls up to the menu (about 75–95k tokens, about 85% cached);
- after "yes", 1 or 2 more calls (the command's output, then a final answer): about 20–40k more;
- total about 95–135k tokens;
- time: about 1–2 minutes, plus the witness.

**Claude half:**
- 2 to 3 calls: the tool call, then the answer after the command. With "no", perhaps 1 or 2;
- Claude Code's system prompt and tools are about 15–25k input tokens per call, cached after the first;
- with haiku, roughly 40–70k tokens in all;
- time: about 1–2 minutes, plus the witness.

**Two runs a day of the 20.**

## 5. Open questions for the head or Majkee

1. **One run or two?** I recommend two: two rows, `--half codex|claude`, each witnessed. A single run would need two
   CLIs in one server and one shared teardown, and one half's failure would cloud the other.
2. **Which answer?** I recommend **"Yes, just this once"** / **"Yes"**. It gives the most to observe: a tool output in
   the record, a visible side effect contained in the run's own folder, and the turn continuing. "No" is cheaper and
   changes nothing, but Codex's "No, and tell Codex what to do differently" may then wait for typed text, which T2b
   will not give. A later pair of runs could cover "no".
3. **Trust for the Claude half:** may Majkee trust `/home/hruzam/relaytest-home/work` once, by a sitting or by his own
   edit? Without it the Claude half stops at the trust dialog every time. The code never answers it.
4. **B1 owner:** is dev-cartan woken for one line, or does the head move `sandbox.py`'s one line to me?
5. **B2:** the first typing method in the wrapper. Is the label-plus-allowlist guard enough under K3a, or must the
   key also wait for a second read, 1 s later, that shows an unchanged screen (checklist row 7)? I would add that
   too.
6. **Order:** T2b only after a clean witnessed T2 (proposed), and each half's first run witnessed?
7. **The Claude model:** `haiku` by alias, or must Majkee name an exact id at the call, as with Codex's
   `--model gpt-6-luna`?
