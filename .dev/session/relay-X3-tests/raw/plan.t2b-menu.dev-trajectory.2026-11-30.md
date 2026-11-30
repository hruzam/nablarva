# plan — T2b meets the real Codex menu (POINT 28)

`by: dev-trajectory (pane %107) · written 2026-11-30T13:44Z (date -u) · plan only: no code, no run, no commit`
`evidence: T2 run 20261130T132839Z-480a44c1 (screen.txt, terminal.raw; secret never copied) · codex 0.172.0 binary · claude 2.1.332 bundle`

## 1. Which single key answers "Yes, proceed"?

**Answer: `y`, the row's own shortcut. It chooses and confirms in one key. Enter would also do it, but it is excluded. A digit is unproven.**

- **`y`: strongest evidence. That it chooses and confirms is still a prediction until a run shows it.**
  - In `terminal.raw`, the `y` in `1. Yes, proceed (y)` is drawn with its own key style. The `p` of row 2, the `esc` of row 3, and the footer's `enter` and `esc` get the same treatment. These are key hints, not label text.
  - The 0.172 binary has a `TuiApprovalKeymap` with 8 elements: `open_fullscreen, open_thread, approve, approve_for_session, approve_for_prefix, deny, decline, cancel`. They're configurable as `tui.keymap.approval.*`. Row 1's `(y)` is `approve`, and row 2's `(p)` is `approve_for_prefix`.
  - Row 3's `(esc)` is itself a decision ("No, and tell Codex…"), and nobody presses esc and then Enter. So a row's shortcut acts on its own; it doesn't move a caret.
  - The label `Yes, proceed` is not in `strings`. It is compiled into the code as two immediates, `"Yes, pro"` and `"ceed"`, at two sites (binary offsets 262380709 and 262919889). That's why my POINT 24 search missed it.
- **Enter: evidenced on the screen, and excluded.** The footer says "Press enter to confirm". The caret `›` sits on row 1.
  - But Enter is the key that sends the composer. If the menu vanished between the second read and the key, Enter could start a turn.
  - A stray `y` only puts a letter in the composer. Enter also breaks look-first row 8 and the "never Enter" rule.
- **Digit `1`: unproven. Prediction only.**
  - This menu's footer doesn't offer numbers.
  - Upstream Codex's list view, from memory and unchecked in 0.172, selects and accepts on a digit. 0.172 rebuilt its keys on a keymap, though, and I can't read the handler in machine code.
  - If a digit only moves the caret, which already sits on row 1, nothing visible happens and the watched run is spent. That's the head's worry, and I can't rule it out.
- **Two menus, not two modes of one.** The binary has two option sets.
  - **A (seen):** `Yes, proceed` / `Yes, and don't ask again for commands that start with `…`` / `No, and tell Codex what to do differently`. The footer is pieced together from "Press ", " to confirm or ", " to cancel" and the keymap's keys.
  - **B (POINT 24's source, never seen):** `Yes, just this once` / `…for this command in this session` / host and permission rows / `No, continue without running it`. Its footer is `Press a number to choose · esc to dismiss · type to continue`.
    - "type to continue" means B doesn't hold the keyboard.
    - The binary has `tui/src/bottom_pane/async_questions/*`, `history_cell/async_questions.rs`, and a keymap context named `async_questions`. My best guess is that B is the async-questions surface.
    - What selects B is unknown. A was the one shown under our sandbox config with `approvals_reviewer=user`.
  - **My POINT 24 error:** I took B's label from strings with no screen to check it against.
- **By-product (no change needed):** OSC 7501 was seen live as `state=idle|working|done` and `state=blocked:app=codex:kind=permission`, with fields split by `:`. "blocked" is no longer a prediction.

## 2. K3a stays: one key, never a second

A single key does exist for each half: `y` for Codex, a digit for Claude (§4). No two-key plan is in here.

**Decision for the head and Majkee:** Codex's key becomes a letter. The guard's text was "only `send-keys -l <one digit>`". It would become "only `send-keys -l <one key>`, where the key is read from the planned row and must equal the half's pinned key: codex `y`, claude `1`". The key must agree from two sources, the screen and the pin, so this rule is stricter than today's. Still one key: no Enter, no retry, at most once per run, typing="T2b" only, and two equal reads at least 1 s apart.

## 3. The guard against the real rows

- **Codex row,** after the line is stripped: `^\W*[0-9]\.\s+` + `re.escape("Yes, proceed")` + `\s+\(([a-z])\)$`. The key is the captured letter, and it must be ASCII `[a-z]` and equal to `y`.
  - Row 2, `2. Yes, and don't ask again…`, can't match: the text after "Yes," differs, and the match is exact up to `$`.
  - Row 2's wrapped second line starts with spaces and no `N.`, so it can't match either.
  - The rule that exactly one row matches stays.
- **Codex footer,** new: exactly one line reading exactly `Press enter to confirm or esc to cancel`, after the chosen row.
  - That pins menu A, where `(y)` is a shortcut. Menu B fails on its label and on its footer.
  - The header stays: exactly once, above the row, within the last 25 rows of the screen's text after the blank padding.
- **Claude row** stays as it is: `^\W*([0-9])\.\s+Yes\W*$`. `2. Yes, and don't ask again for … commands in …` fails on `,` and the text after it, and wrapped lines have no `N.`. The key must be ASCII `[0-9]` and equal `1`.
- **Proof:** tests on the fixture (80 columns, row 2 wrapped). A 200-column variant is built from it in the test and labelled synthetic, since T2b runs at 200×50 and row 2 won't wrap there.

## 4. The Claude half: bundle only, no screen yet (every line is a prediction)

- **Header:** `Do you want to proceed?`. It's the permission component's default `question`, and a caller may override it.
- **Rows:**
  - `{label:"Yes",value:"yes"}`;
  - an optional `Yes, and don't ask again for <x> commands in <dir>`;
  - `No, and tell Claude what to do differently (esc)`.
  - The footer is a hints line I can't render offline, so no check is built on it.
- **Digit or Enter: the bundle answers it.**
  - The Select key handler, on `/^[0-9]$/`, calls the option's `onChange`. That chooses and submits at once, unless selection is `"numeric"`.
  - Selection becomes `"numeric"` when `hideIndexes` is set, or under a second state flag whose start value I read as false.
  - Enter is `select:accept` on the focused row, and it's not used.
  - When the indexes are hidden, no `N.` prefix is drawn and the guard already refuses. So "a digit is visible" and "a digit acts" coincide.
- **Trust dialog:** unchanged. It's never answered, and the run stops.

## 5. What changes

- **`relaytest/tmux.py`:**
  - `ANSWERS` gains a pinned key and a key source per half: codex reads the `(x)` suffix and pins `y`; claude reads the `N.` prefix and pins `1`. Codex also gains the footer.
  - `_menu_digit` becomes `_menu_key`.
  - `ONE_DIGIT` becomes a key class per half.
  - Everything else in `answer_menu` stays as it is.
- **`relaytest/verdict.py`:**
  - `T2B_ANSWERS["codex"] = "Yes, proceed"`;
  - a new `T2B_KEYS = {"codex": "y", "claude": "1"}`;
  - `write_t2b_plan` records the planned key;
  - `answered_once` needs `answer.key == plan.key`. That replaces `isdigit()` in `verdict.py`, lines 844–845.
- **`relaytest/t2b.py`:** fix the stale docstring (`answer_menu(label)` becomes `(half, label)`). The flow doesn't change.
- **`README.md`, T2b section:** the label, key and footer lines.
- **Fixture:** `tests/fixtures/codex/codex-0.172.t2-menu.screen.txt`, from `screen.txt`. The secret is replaced by `word_` plus 24 zeros, so the length and wrap stay the same. Plus a `SOURCE.md` entry giving the run id, `b7a1b64`, what was replaced, and the sha256.
- **`tests/test_t2b_live.py`, nine new tests:**
  - 1–2. The real menu gives `y` from row 1, and neither row 2 nor its wrapped line is ever picked.
  - 3. A row showing `(a)` is refused (pin mismatch).
  - 4. A missing, doubled or misplaced footer is refused.
  - 5. Menu B is refused.
  - 6. The 200-column variant gives `y`.
  - 7. Each half refuses the other half's key class.
  - 8. Claude with hidden indexes is refused.
  - 9. Claude with a wrapped row 2 gives `1` only.
  - Edited: the allowlist test, the Verdict "other key" test, and the Flow fakes. None are removed.
  - Mutation checks for each new layer: the footer, the pin, label exactness, and the swapped key class.
- **Suite:** 345 today, **354** expected after.

## Open questions

1. **Head / Majkee:** Codex's key becomes the letter `y` (the guard text in §2). Proceed, or keep digit-only and accept that the Codex half may spend a run?
2. If `y` doesn't act (the prediction fails), the guard types nothing more, the observations come back not seen, and one run is spent. Nothing is retried.
3. Menu B's trigger is unknown. If it ever shows, the guard refuses it. No plan for B.
4. The Claude half's first run is its first screen, and every row in §4 is a prediction until then.
