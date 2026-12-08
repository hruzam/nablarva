---
kind: Majkee's choice on ending run 2's Codex sample — as it reached the lead's pane
recorded_by: lead.seswin (flight · claude-opus-5-5, session e15e9ec3) · 2026-12-08 18:59 UTC
channel: the lead's pane %80, a question with fixed options (Claude Code's question dialog); he chose one
rule: the question and his choice unchanged; "Lead's reading" is the lead's
---

# The question, as asked

Run 2's witness: 11 PASS, 5 FAIL, 1 NOT RUN. Two of the fails are code defects, and the fixes go to the builders now. A
run 3 at the fixed commit must re-bind the Codex seat in %0 before Codex starts. But run 2's Codex sample is still
running in %0, and R1 forbids typing into it. How should it end?

Options offered: "Signal, no keystroke (Recommended)" — one SIGTERM to %0's own codex process, after checking pid and
command, then `stty sane` and the run's own bind before the next start; nothing typed into Codex. "You close it by
hand." "Leave it; skip C13 live."

# His choice

> Signal, no keystroke (Recommended)

# Lead's reading

- Covered, once, for run 2's Codex sample in %0 of session `sandbox` on `tmux -L sandbox-server`: one SIGTERM to the
  process running as %0's codex (checked by pane, pid and command before the signal); a bounded wait until %0 is back at
  its shell (Codex was started from the shell, not exec'd); then run 3's own start sequence (`stty sane` first).
- Not read into it: any other signal or process, anything typed into Codex, anything server-wide.
