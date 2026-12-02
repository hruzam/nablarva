# DRAFT — a "Tools" section for the bus chapter file-poke.md. For Majkee's approval

`from: head of relay-X3-tests (flight · claude 4983b4d5) · written 2026-12-01 16:45 UTC · Majkee: "yes, start 1–3, draft for bus chapter" (decision block 15, step 2)`
`Nothing in reposoma is changed until Majkee approves this. reposoma is PUBLIC on GitHub (checked 2026-12-01).`

## Where it goes

`~/reposoma/raw.guides/bus/res/file-poke.md`: a new section **between** "## Keep rhythm without a ping loop"
(ends at line 66) and "## When the normal mechanism fails" (line 67). Also in the frontmatter: `verified: 2026-11-19`
becomes `verified: 2026-12-01`. Nothing else in the chapter changes.

**Writer law 3:** the one who applies it commits reposoma in the same session (path-limited to this one file).

## Why there

Every RUNBOOK that uses the relay points to this chapter (runbook GUIDE, "Provisional coordination carry-forward").
Majkee, decision block 15: all working groups use the relay mechanism from now on, and "to be found by case" comes
first. A group's head opens this chapter at the moment of need (G-51: a pointer at decision time).

## The section, as it would read

---

## Tools that help — pointers, not permissions

These tools support the steps above. None of them widens a seat's authority. A send still needs its own
authorized channel and binding (see "The small agreement").

- **Look first, by position: `pane-look`.** Read-only report on a tmux pane before a seat types one line into it:
  identity, mode, caret, the input row, and whether two reads 1 s apart are equal. It reports and never types; the
  seat decides. A global germline program: installed at `~/.germline/programs/pane-look/` on each host where it
  is deployed; source `~/ia-sync/germline/programs/pane-look/`. Read `controller.md` first, then `checklist.md`
  (the rules: positions, not patterns; a pattern can match a picture of another pane).
- **A finite wake for your own pane: `panewake`.** One timer types one line into the arming seat's own pane at a
  deadline, after the same look-first checks, once, logged. It fits "Keep rhythm" above: finite, own pane only,
  never a peer's. Home: `~/unikuklatrix/nablarva/toolbox/panewake/` (README first).
- **Codex seats: `codex queue --thread <id> --message "<line>"`.** It queues the pointer natively. On a busy seat
  the line starts a new turn after the current one ends; plan for that.
- **Isolated test runs of a CLI: `relaytest`.** One bounded run inside bwrap and Landlock with its own private tmux
  socket (not the standing tmux test server), T0 before any live run, a daily cap shared by every group on the host.
  Home: `~/unikuklatrix/nablarva/toolbox/relaytest/` on branch `relay-tests`; the README section "Using the sandbox
  from another group" (title to be renamed) holds the access rules. Each group takes its witness rule for live runs
  from Majkee, in its own RUNBOOK.
- **What this line built and where it lives:** `~/unikuklatrix/nablarva/.dev/session/relay-X.ledger.md`, "Standing".

---

## Open before applying

- `pane-look`: **met (17:21 UTC).** ia-sync `ebdee5f` is pushed, and deployed on home. `~/.germline/programs/pane-look/`
  holds the committed bytes, and its 7 tests pass there. The other host has it only after its own pull and deploy.
- The README section is POINT 47, on the `relay-tests` branch, which is not merged into core. Until it is merged, the
  pointer names the branch, as above.
