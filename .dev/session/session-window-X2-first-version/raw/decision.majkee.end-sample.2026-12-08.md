---
kind: Majkee's choice on ending run 1's Claude sample — as it reached the lead's pane
recorded_by: lead.seswin (flight · claude-opus-5-5, session e15e9ec3) · 2026-12-08 18:04 UTC
channel: the lead's pane %80, a question with fixed options (Claude Code's question dialog); he chose one
rule: the question and his choice unchanged; "Lead's reading" is the lead's
---

# The question, as asked

Run 1 stopped correctly before its first prompt. The tmux test server's global environment has NO_COLOR=1, so the
Claude sample in %1 draws no dim styling, and pane-look's row 5 can't prove its input row empty. To restart it cleanly
(new start line with `env -u NO_COLOR`, then run 2 from C0), the current sample must end first. How should it end?

Options offered: "Signal, no keystroke (Recommended)" — set remain-on-exit on %1 (a pane option, inside R1), send
SIGTERM to the sample's claude process, then respawn.sh and teardown; nothing typed into an ambiguous row. "One /exit by
exception" — a one-time exception to pane-look row 5. "You close it yourself."

# His choice

> Signal, no keystroke (Recommended)

# Lead's reading

- Covered, once, for run 1's Claude sample in %1 of session `sandbox` on `tmux -L sandbox-server`: the pane option
  `remain-on-exit on` on %1, one SIGTERM to that pane's own claude process (checked by pid, command and pane before
  the signal), then the kit's `respawn.sh` and `teardown.sh`, and `remain-on-exit` back to its C0 value.
- Not read into it: any other signal or process; any server-wide change — the server's global `NO_COLOR=1` stays;
  the cure is per process, `env -u NO_COLOR` in run 2's start line. pane-look's row 5 is not relaxed.
