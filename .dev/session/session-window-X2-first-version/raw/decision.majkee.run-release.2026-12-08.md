---
kind: Majkee's release for X2's witnessed run, beyond sheet 2's R1 — his choice as it reached the lead's pane
recorded_by: lead.seswin (flight · claude-opus-5-5, session e15e9ec3) · 2026-12-08 16:48 UTC
channel: the lead's pane %80, a question with fixed options (Claude Code's question dialog); he chose one
rule: the question and his choice unchanged; "Lead's reading" is the lead's
---

# The question, as asked

X2's witnessed run on the tmux test server (session `sandbox`, Claude sample pane %1 only, each send after pane-look's
full check) needs more typing than the X1 release (sheet 2 R1) allows. R1 allows only the fixed pointer line into the
Claude sample, and says you close the samples. To test the contract's waiting state, identity latch, rebind and
liveness, may the run also type: (1) a short prompt that makes the sample call a tool, then the answer to its permission
dialog; (2) `/clear` in place; (3) `/exit`, then a restart by the kit (a new binding)? The Codex sample stays
start-and-trust only, with nothing typed.

# His choice

> Yes, all three (Recommended)

# Lead's reading

- Covered, for X2's run only, in pane %1 of session `sandbox` on `tmux -L sandbox-server`, each send after pane-look's
  full check: a short tool-calling prompt and the answer to its permission dialog; `/clear`; `/exit` and a restart by
  the kit — a new binding. A restart needs the pane to outlive the CLI: the pane option `remain-on-exit` on %1 (a pane
  option, inside R1) and a respawn of that same pane by the kit — read as part of "a restart by the kit".
- Unchanged: sheet 2's R1 otherwise; nothing typed into the Codex sample after its start and trust dialog; nothing
  server-wide, never `kill-server`, never `sandbox-terwor`, never a seat's pane or the usual tmux server.
