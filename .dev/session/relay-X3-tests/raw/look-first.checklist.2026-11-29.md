---
kind: look-first checklist: before any seat pastes one line into a living agent pane (Claude Code or Codex, in tmux)
by: head (flight · claude 4983b4d5), merged 2026-11-29 from two answers to POINT 09, plus Majkee's caret check
sources: raw/ask-yourself.auditor.2026-11-29.md (Codex seat) · raw/ask-yourself.audit2.2026-11-29.md (Claude seat;
  says itself its independence was partly broken, because it saw the other's closing lines on a pane)
status: working practice of this bed, not canon. Majkee's helper window may make parts of it mechanical.
---

**Rule zero: every check reads a position, never a pattern found anywhere on screen.** A pane can show a picture of
another pane, or of itself a minute ago, inside a transcript. `❯`, `›`, `[poke`, "esc to interrupt": all of them can
be pictures.

| # | Ask | How to read it (tmux) | Send only if |
|---|---|---|---|
| 1 | Is it the seat I mean? | `display -p -t %N '#{window_name} #{pane_id} #{pane_current_command} #{pane_dead}'`, **always with `-t`**. Without it, tmux answers for the attached client's pane. | window name + pane id match the roster (Majkee, 13:05 UTC: windows and agents stay stable); program is `claude` / `codex`; not dead |
| 2 | Is tmux itself in the way? | `#{pane_in_mode}` | 0. In copy mode the keys go to tmux |
| 3 | Where is the input row? | the row at `#{cursor_y}`. In Claude it starts `❯ ` between two horizontal rules, just above the footer. In Codex it starts `› ` above the footer | that row is the input box. A received message (`❯ [poke …]` with a grey background in Claude, `› [poke …]` in Codex) is transcript, not input |
| 4 | Is a dialog there instead? | the same row and the rows around it | it is a plain input row. A Claude dialog draws its choice as `❯ 1. Yes`, and a line typed there answers the dialog |
| 5 | Is the row empty? | `capture-pane -p -e` (plain `-p` drops the dim attribute) on that row only, plus `#{cursor_x}` | nothing after the prompt, **or** only dim text with the caret at the start (Claude: x=2). Caret past the start means typed text: **send nothing**. Caret at the start does **not** prove empty either: a draft's caret can be moved to the start, and a multi-line draft wraps |
| 6 | Is it busy? | Claude: a spinner line in the present tense ("Choreographing… (1m 20s …)") above the box, "esc to interrupt" in the footer. Idle is past tense ("Cooked for 38s · done 13:27"). Codex: "Working (… esc to interrupt)" | idle. The input row and caret look the same busy or idle. A line sent into a busy Claude pane may be taken up between tool calls and steer the running turn (audit2, ~60% sure). A `codex queue` line to a busy Codex seat starts a new turn after the current one (seen today) |
| 7 | Is the screen settled? | the whole read twice, at least 1 s apart | both reads are equal |
| 8 | After sending | paste, 1 s, read the row back (all wrapped rows), one Enter, read again | **never a second paste or Enter**. An unsure result is reported, not retried |

**Known limits:**
- Not seen today: a live dialog, copy mode, or a suggestion under the caret check. These rows come from the
  seats' knowledge, not from observation.
- The lead's pane (%70) shows `alternate_on=1` and an empty title, unlike the other Claude panes. This list is not
  checked there.
- A footer can hide the session id. `#{pane_title}` and the box's top-rule label carry names the seat sets itself,
  not the id.
