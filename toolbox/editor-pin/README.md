# editor-pin-sublime — experiment

> **Nablarva home (2026-12-08).** This folder is now the live source; Majkee moved the Sublime pin work
> here (hemisphere-c's pane, 2026-12-08: "go, toolbox/editor-pin/"). Copied unchanged, without
> `__pycache__`, from `~/www/elements-factory/applications-in-common/experiments/editor-pin-sublime/`
> (repo HEAD `c3bba24`, last change to that folder `cc1088a`). The factory copy is history and nobody
> edits it. The install recipe `~/ia-sync/install-pkgs/editor-pin-sublime.md` still names the factory
> path until its owner updates it. Neighbour: `toolbox/sublime-observer/` is a separate package (it
> keeps a shared view published), and the two share no code. Live store: `~/.wires/pins.jsonl`.
> Other mentions of `~/.pins` below are H5 history; the install step uses `~/.wires`.

```
hypothesis:  H5 → H6 — editor line-pin → agent context wire → read-time binding
experiment:  experiments/editor-pin-sublime/
engine:      Sublime Text Python plugin API (zero build step)
status:      H5 closed reshaped 2026-07-17 · H6 deployed 2026-07-18 — hand-test running
```

H5 confirmed the wire (Path D — pin → `~/.pins/pins.jsonl` → agent claims natively).
H6 tests read-time binding: pins carry only evidence (`file · root · ts`); scopes claim by
root match; no attach, no session name at write. Prediction gaveled 2026-07-17.

---

## Files  {updated}

```
editor_pin.py             ← plugin: all commands (store, undo/at-position, clear, clipboard, tmux, jump, address/target-file, range, open-target) + console echo
pin_core.py               ← pure transport core (build_pin / serialize_jsonl / append_to_store)
Default.sublime-keymap    ← suggested keybindings (copy to Packages/User/ or merge; operator may remap freely)
test_pin_core.py          ← unit tests for pin_core.py
skill/claim-pins.sh       ← consume pins for a project root (H6 — succeeds take-pin.sh)
skill/take-pin.sh         ← H5 clear-all consume script (left for provenance — do not use for H6)
__pycache__/              ← Python bytecache (auto-generated)
```

---

## Steps  {only actual steps}

> **WALL** — stop reading autonomously, ask majkee.
> STOP IF status = "hand-test running" AND H6 log table has no entries — plugin live, skip install.

1. Copy `editor_pin.py` and `pin_core.py` to your Sublime Text user packages dir:
   - Linux: `~/.config/sublime-text/Packages/User/`
   - macOS: `~/Library/Application Support/Sublime Text/Packages/User/`

2. Copy `Default.sublime-keymap` to the same dir (or merge if you have custom bindings).

3. Reload Sublime: Command Palette → `Package Control: Reload Package`, or restart.

4. Pre-create the global pin store directory:
   ```
   mkdir -p ~/.wires
   ```

5. Make the claim script executable:
   ```
   chmod +x skill/claim-pins.sh
   ```

6. Run `pinkeys` in your terminal to see the live chord-to-command table for your installed keymap.

7. To claim pins in an agent scope, run from your project directory:

   > **WALL** — stop reading autonomously, ask majkee.
   > STOP IF claim-pins.sh already ran in this agent scope this session — double-claim consumes pins already delivered.

   ```bash
   bash /path/to/skill/claim-pins.sh
   ```
   Pass explicit roots if needed:
   ```bash
   bash /path/to/skill/claim-pins.sh /home/you/projects/myproject
   bash /path/to/skill/claim-pins.sh /home/you/projects/alpha /home/you/projects/beta
   ```

---

## Guide  {user}

### Command names

Bindings are in the installed keymap — check live with `pinkeys` (never trust a static table here).
Command names are stable:

| Command | Action |
|---|---|
| `editor_pin_store` | Drop pin to global store (Path D) |
| `editor_pin_undo` | Undo last pin (removes last store line) |
| `editor_pin_clipboard` | Copy pin to clipboard with context (Path A) |
| `editor_pin_tmux` | Send pin to tmux pane (Path C — frozen path) |
| `editor_pin_jump` (prev/next) | Navigate pinned locations (player-style) |
| `editor_pin_address` | Address-only pin (path + prompt text, no snippet) |
| `editor_pin_tag_start` | Mark range START |
| `editor_pin_tag_end` | Range END / capture — or plain pin if no start |
| `editor_pin_open_target` | Open file path under cursor (follows file addresses in docs) |

`pinkeys` calls `_pinkeys` in `~/.config/zsh/ai/claude.zsh` — locates the installed keymap at call
time, prints the current chord-to-command table. No cache.

Installed keymap path on this machine:
`~/.config/sublime-text/Packages/User/Default.sublime-keymap`

Place cursor on that path and press the open-target binding (`editor_pin_open_target`) to jump there
directly.

### Dedup behavior

At write time the plugin reads the **last line** of the store (tail read, no full scan). If the
incoming pin has the same `file` and `line` as the last record, the append is skipped and the status
bar shows `pin duplicate — skipped`. The store is never rewritten — append-only integrity preserved.

The dedup window is last-record only. Two identical pins with a different pin between them are both
stored (prevents false positives; catches the common case of pressing the key twice in succession).

### Range-pin flow (start → end → blik)

1. Position cursor at the top of the region. Press the `editor_pin_tag_start` chord.
   Status bar confirms: `Pin range START marked  <file>:<line>`. A gutter dot appears.

2. Move cursor to the bottom of the region. Press the `editor_pin_tag_end` chord.
   Builds ONE pin spanning start to end, records `line` = start and `line_end` = end in the store,
   clears the gutter dot, flashes the captured region (the "blik").

3. If you press `editor_pin_tag_end` without a start set (or if the start was in a different file),
   it falls back to a plain 3-line context pin and notes `(no start tag — plain pin)` or
   `(cross-file — plain pin)` in the status bar.

Range records carry an extra `line_end` field. `claim-pins.sh` passes it through unharmed; the
renderer uses it to display a span label (`:12-27` instead of `:12`).

### Address-only pin

`editor_pin_address` drops a pin whose `snippet` is empty and whose `formatted` field is
`context sources are here: <abs_path>`. Use this to hand an agent a pointer to a file without
pasting code context. The formatted string is also copied to the clipboard for immediate paste.

### `ctrl+alt+c` — no feedback? Check this first

If pressing the clipboard chord produces no visible status bar update:

1. Open **View → Show Console** in Sublime Text.
2. Run `sublime.log_commands(True)` in the console input.
3. Press the chord — if no command appears in the log, the chord never reaches Sublime.
   This is an OS/DE-level shortcut conflict, common on Arch-based DEs (KDE, GNOME, and some
   window managers bind `ctrl+alt+c` or the full `ctrl+alt` layer for virtual console switching).
4. Fix: rebind the conflicting DE shortcut, or change the chord in `Default.sublime-keymap`
   to something the DE does not intercept (e.g. `ctrl+alt+shift+c`).

If the command appears in the log but the status bar is blank: check your Sublime theme — some
minimal themes suppress the status bar. The plugin also prints to the Sublime console
(`[editor_pin] Pin A → CLIPBOARD ...`) so you can confirm the command ran.

### Claiming pins

```bash
# Auto-detect git root from cwd:
bash /path/to/skill/claim-pins.sh

# Explicit root:
bash /path/to/skill/claim-pins.sh /home/you/projects/myproject

# Multi-root scope:
bash /path/to/skill/claim-pins.sh /home/you/projects/alpha /home/you/projects/beta
```

Output is JSONL to stdout — pipe to `jq` for readable display or feed to the agent.
Matched pins are consumed (removed from store); unmatched (other roots) are preserved.

### What changed vs H5 (v1)

| | H5 (v1) | H6 (this build) |
|---|---|---|
| Store location | `experiments/editor-pin-sublime/pins/<session>.jsonl` | `~/.pins/pins.jsonl` (one global file) |
| Binding | session ID at write time | none — binding is read-time |
| Root evidence | absent | `root` field = git-root, walk-up-to-.git |
| Session field | trusted for routing | vestigial annotation only; never used for claiming |
| Consume script | `skill/take-pin.sh` — clear-all | `skill/claim-pins.sh` — consume-by-content under flock |

`take-pin.sh` is still present and unchanged — it is the H5 artifact, left for provenance.

### Reality check (H5 — from majkee live test 2026-07-17)

> **WALL** — stop reading autonomously, ask majkee.
> STOP IF H5 findings not yet appended to H5 entry in .dev/hypotheses.md — H5 must be closed before H6 inference is drawn from it.

Path D wire confirmed live. `ctrl+alt+p` appends a pin; agent pulls natively via
`claim-pins.sh` and gets usable `file:line` + context without a paste. The clipboard
fallback (`ctrl+alt+c`) is a natural snapshot-with-routing tool — grep is the natural
primitive for pointing an agent at a pinned command.

What the clash revealed: the value is **ergonomic** (snapshot + routing + grep-pointing),
NOT token economy. The session-binding bent as expected — H6 is the active question.

### H6 hand-test protocol

> **WALL** — stop reading autonomously, ask majkee.
> STOP IF findings (supported/refuted) already appended to H6 entry in .dev/hypotheses.md — test closed, do not re-run.

*Self-sufficient — run without chat context. Hypothesis: H6 (gaveled 2026-07-17).*

**Minimum setup:**
- 2–3 concurrent agent scopes
- At least 2 distinct project git roots
- Sublime Text launched from the GUI application launcher (not `subl` from a terminal)

**Phase 1 — disjoint roots (main hypothesis)**

Run for several days of normal use:
1. Open two or more projects in Sublime.
2. Drop pins normally on interesting lines.
3. In each agent scope, trigger `claim-pins.sh`.
4. Log the five observables per pull (table below).

**Phase 2 — deliberate same-root collision (provoke failure mode 2)**

Arrange one session where two agent scopes share the same project root:
- Drop several pins while both scopes are running.
- Trigger `claim-pins.sh` from each scope in quick succession.
- Observe: first claimer wins all pins for that root; second gets nothing.
- This is a VISIBLE failure (empty pull), not a silent misattribution. Log whether it
  caused confusion.

**Topology note:** operator runs 2–3 terminal sessions per scope → observable (e) expected
non-trivial; same-root concurrency is a likely daily case.

### Observables to log per pull

| Observable | What to record |
|---|---|
| (a) Misattributed claims | Pins delivered to wrong scope (root mismatch) |
| (b) Lost pins | Pins that disappeared without being claimed by anyone |
| (c) Human binding acts | Times you manually declared scope, re-attached, or disambiguated |
| (d) Unclaimed strays | Pins still in `~/.pins/pins.jsonl` that no scope ever claimed |
| (e) Same-root scope-pairs | For concurrent scope-pairs, fraction that share a root |

Log table template:

```
| Date | Scope roots | Pins dropped | Claimed correct | (a) misattr | (b) lost | (c) binding acts | (d) strays | (e) same-root fraction | Notes |
|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |
```

### Support / refute criteria

**Supported** if across the multi-day run:
- (a) misattributed claims = 0 for disjoint-root scope-pairs
- (c) binding acts = 0 (no manual attach, no env var, no session naming needed)
- Same-root collision is VISIBLE (empty pull noticed), not silent

**Refuted** if ANY of these fire:
1. A misattribution that root evidence could not have prevented even in principle (evidence starvation)
2. Observable (e) shows same-root concurrency is the common case (≳1 in 3 scope-pairs share a root)

   > **WALL** — stop reading autonomously, ask majkee.
   > STOP IF condition 2 fires (same-root fraction ≳ 1/3) — escalation ladder required; do not auto-escalate without operator decision.

3. Observable (c) shows read-time routing costs MORE human acts than one attach per session would

**After the test:** append findings to `.dev/hypotheses.md` H6 entry (append-only; do not rewrite).
If refuted on condition 2, escalation: tmux pane-evidence first, declared attach (pin-mgr) last resort.

---

## Builder  {flight}

1. **Three-zone pattern** — Files / Steps / Guide. Files = inventory with provenance notes. Steps = exact install actions only, no explanation. Guide = everything else: behavior drops, troubleshooting, test protocol, criteria. Do not blur zones.
2. **WALL pattern** — add a stopper at any point where an agent acting autonomously could cause damage or duplicate work. Good condition: agent-evaluable without asking (check a file, inspect a field, test a boolean). Bad condition: vague ("if unsure") or requires human judgment to evaluate.
3. **Append-only for hypothesis content** — findings go to `.dev/hypotheses.md`, never back into the README prediction block. README records what was predicted; hypotheses.md records what happened.
4. **Staleness discipline** — static keybinding tables go stale within days; command names don't. Never put chord-to-key tables in the README. `pinkeys` is the live source; point to it.
5. **History vs. live** — old build artifacts (`take-pin.sh`, `token-report.md`) stay in Files with explicit provenance notes. Never silently drop them — provenance is the audit trail.
6. **TEMPORARY section lifecycle** — fill-in sections (e.g. Workflow feedback) serve one moment then get folded into Guide as a reality-check note. Delete the raw form once folded. Do not accumulate dead scaffolding.
7. **Chronology of this README** — H5 prediction block written → H6 restructure (three-zone, H6 hand-test protocol, observables table, support/refute criteria) → WALL stoppers + Builder/Guide hemisphere split (2026-07-18) → v1.1 live-tested: console logging, undo-at-position, clear, pinprompt, address target-file; noise reduction pass (2026-07-18).
8. **Two-hemisphere split** — Guide = user-facing reference (command names, troubleshooting, test protocol). Builder = process tracking (how the README was built, WALL pattern, evolution log). Keep them separate; never let process docs bleed into user docs.
