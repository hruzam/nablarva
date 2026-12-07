---
kind: the witnessed status-surface packet — the gate's evidence (RUNBOOK step 5)
by: lead.seswin (head of session-window-X1-surface) · 2026-12-07 · home
gate: Majkee records GO or STOP on this packet (RUNBOOK gate, expanded 2026-12-07)
witness: audit.seswin (%81) — her rows were written from the raw evidence before she read the account
  (_bus/26.audit.return.md, run 1–3; _bus/27.audit.return.md, run 4). The rows below are hers; the recommendation is the
  lead's, cites her rows, and she does not sign it.
release: raw/decision.majkee.release.2026-12-07.md · checks declared before the first run: raw/checks.2026-12-07.md
evidence: private, outside Git — ~/.cache/nablarva/session-window/raw/evidence/ (310 files, INDEX.txt maps each to a check)
versions: Claude Code 2.1.337 · codex-cli 0.174.0 · tmux 3.7c
runs: K3 (_bus/24.trajectory-run.return.md): run 1 stopped at an unexpected Codex dialog · run 2 the Claude side · run 3
  the Codex side · run 4 route 2 again, notice first
---

# The witness's rows

| Check | Result | What the evidence shows (her reason, shortened) |
|---|---|---|
| S0 | PASS | versions, 13 kit hashes, four plain shell panes, option snapshots |
| S1 | PASS | Claude sample started, folder trusted, first status-line record |
| S2 | FAIL | `codex --disable hooks` met a shared-daemon dialog, not the expected path |
| S2b | PASS | a fresh `codex --no-daemon --disable hooks` start reached its footer with no dialog |
| S3 | PASS | layout, the receive-only window, the grouped sessions |
| C1 | PASS | the keys Claude's status line receives, effort, both widths, context fields (percentages null at first, filled after turns) |
| C2 | PASS | Claude's own line is one clipped line: path shortened at W1, later fields lost at W2 |
| C3 | PASS | Codex footer: four of his six items (no thread name, no profile); at W2 it wraps into two rows, id whole |
| C4 | PASS | Codex title is readable data (project, thread, context) but carries no state word |
| C5 | PASS | Claude multiline rows and pane fields at both widths; long rows clip at W2 |
| P1 | PASS | one pane: id and window name both reach the CLI |
| P2 | PASS | after the split, CLI active: both forms still reach the CLI |
| P3 | PASS | predicted misroute confirmed: by id → CLI; by window name → the relay pane; nothing executed there |
| P4 | PASS | session targets work only as `=name:` and follow each grouped session's current window |
| R1 | FAIL | native lines: Claude loses required text; Codex footer wraps intact |
| R2 | FAIL | the notice reaches all three sessions and refreshes within 15 s; at 70 columns it is cut, no wrap, no `…` |
| R3 | PASS | the relay pane: three rows, short ids whole, owned fields with ages, `unknown` without a file — at both widths |
| R4 | FAIL | pane title: Claude fields render; the Codex border is cut at the narrow width |
| H1 | PASS | a turn shows working, then idle, in the pane fields, the border and the relay |
| H2 | NOT RUN | auto mode read the outside file without a permission prompt; "waiting" is unobserved |
| H3 | PASS | after an interrupt the hook state stays "working" (Stop does not fire); the current command alone can't tell |
| H4 | PASS | the sampled tmux fields don't change except those the hooks set (sampled fields only) |
| M1–M4 | PASS | queued, accepted, awaiting-operator, completed — each with its age, both widths |
| M5 | PASS | after the crash, stale pane state beside the shell command; owned state `unknown` 127 s after the last heartbeat (104 s after death) |
| M6 | PASS | control text stripped from task and notice; titles unchanged |
| M7 | PASS | a notice shows in all three sessions |
| M8 | PASS | a budget and a wake time count down (display only) |
| X1 | PASS | teardown, named closes, samples ended |
| X2 | PASS | trust entry: Claude sample yes, Codex sample none |
| X3 | PASS | candidate changes counted; only sample-tied paths attributed (not a full write audit) |
| X4 | FAIL | options and sizes back to S0; the session `sandbox` stays a group of one |

**Declared NOT RUN for this trial:** Codex working and approval transitions, the Codex status-line provider, a relay pane
under Codex; any timer expiry or wake; hostile text in a pane title.

**Her corrections to the run's account** (the packet follows her): `rate_limits` already arrives at startup; the
`unknown` after the crash follows the record's age (127 s after the last heartbeat), not time since death; H4 holds for
the sampled fields only; X3's first, wider pass was replaced and cannot be re-examined.

# What the trial showed (the lead's account, on her rows)

1. **Only one view passed everything it was asked: the relay pane (R3).** Whole short ids, every owned state with its
   age, `unknown` when the record is missing, control text stripped (R3, M1–M6, M8).
2. **The other three views lose text at 70 columns.** Claude's own line clips (R1, C2, C5); the pane title is cut
   (R4); the status row cuts a long notice hard (R2). Codex's footer is the exception: it wraps, id whole (C3).
3. **The data underneath works.** Claude's status-line command and hooks fill the pane fields every render and every
   turn (C1, C5, H1); the owned state file carries what no CLI knows — task, message state, wake mode, timer.
4. **Addressing is where things go wrong** (P3, P4, and the runs' notes): a send by window name lands in whatever pane is
   active — the relay pane, once it exists. Session targets need `=name:`. A read-only attached client makes every
   `send-keys` fail ("client is read-only"). Claude's input box can hold text nobody sent — a dim suggestion of the next
   prompt, or an interrupted prompt put back — so a bare Enter would send it.
5. **State has blind spots:** an interrupt leaves "working" (H3); a stale state crosses a restart in the same pane;
   "waiting" was never seen under auto mode (H2); a crash is shown only by the record's age (M5).
6. **Codex:** start samples with `codex --no-daemon --disable hooks` — plain `--disable hooks` offers to restart the
   shared daemon for every Codex seat (S2). Its title has data but no state word, because his title list has no
   `run-state` item (C4).

# Recommendation — the smallest first version

**One source, two views; build the source first and one view.**

- **The source** (CLI first): the pane fields that Claude's status-line command and hooks already write, plus one owned
  state file per seat (task, message state, wake mode, timer; each with its time), written at each transition. A sender
  reads it with one command — the "is it ready to talk to me" check, best as an extension of pane-look (the germline
  engineer's) — and gets one word: ready, busy, reactive, waiting, or unknown with its age. **Liveness comes from the
  process** (is the CLI still the pane's command), not from the record's age (M5, H3).
- **The one view:** the small relay pane under each CLI (route 3, the only full pass). **The chess clock sits in its
  timer row** (M8).
- **Not in the first version:** the pane title (R4) and the status-row notice (R2) need a compact format with the part
  that matters first — at 70 columns the notice prefix alone takes about 30. They are the second increment. The CLIs' own
  lines stay as they are; they are not the carrier (R1).
- **Rules for every sender, now** (no build needed): address by pane id only; never by window name once a window has two
  panes; `=name:` for session targets; look before every send — Majkee's caret rule decides "empty": caret at column 0–2
  means the row is empty, whatever dim text follows — and never a bare Enter; a watcher attaches read-write, or senders
  check for read-only clients first.

**The RUNBOOK's questions, answered:**
- *Where the chess clock sits:* the relay pane's timer row (M8; display only — expiry and wake NOT RUN).
- *How the helper knows which CLI it serves:* from the launch recipe — the layout passes the CLI's pane id; it never reads
  the pane to find out (as the relay pane did here). The manager's view, confirmed.
- *How the record grows:* new keys in the owned state file, each with its own time; liveness from the process.
- *Where a shared-terminal notice would show:* the second status row, every grouped terminal sees it (M7) — compact,
  important part first (R2).
- *Spare places:* the reserved fifth slot (a restricted command line, named functions only) is recorded and empty; the
  relay pane's three rows are full when ids stay whole, so task ids stay short.
- *A helper window of its own, and the old zsh helper as a control window:* not tried; Majkee's 2026-12-07 shape moved the
  helper into the seat's window as a pane. Open.
- *One helper per CLI, or one dashboard:* not settled — no overview across several seats was tried. Open; the next trial.
- *Controls of a shared terminal:* group 2's.

# Kit fixes for the next run (not made now)

The start script refuses once grouped sessions exist (it reads the session name; it should check the window);
`teardown.sh` leaves the `@seat_*` pane fields behind; a CLI ended by a signal leaves its pane's terminal broken, so a
start should run `stty sane` first; a resize must come before `window-size` is unset; a relay pane under Codex; a compact
title and notice format.

# For Majkee, apart from GO or STOP

- **The trust entry** for the Claude sample's folder is in `~/.claude.json`: keep or remove (Codex wrote none).
- **The Codex sample pane** on the test server has a broken terminal (output processing and Ctrl+C off) — the lead's typed
  fix was refused by its permission check; his choice is pending (he types `stty sane` there, or the start scripts heal
  it, or a permission rule).
- **The session `sandbox`** stays a group of one; only recreating it would undo that. The lead's view: leave it.
- **His Codex title:** adding `run-state` would make Codex's state readable from outside (C4) — his everyday config, his
  call.
- **His Claude login** expires in about 3 days (the sample's banner, 2026-12-07).
