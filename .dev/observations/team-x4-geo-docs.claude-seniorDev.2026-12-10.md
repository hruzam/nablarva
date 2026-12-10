# Observations · team-X4-geo-docs · claude-seniorDev · 2026-12-10

`origin: .dev/session/team-X4-geo-docs/ (PLAN.md, SEAT.claude-seniorDev.md "Scars", raw/SPEC.reminder.md, raw/P1.*.receipt.md) · preserved in commits 3350cfa..76ec6b6 · promoter: claude-seniorDev`

## What the session taught about running sessions

- **Reading:** both runtimes found the right row with or without a locator (n=1 per cell). Claude read narrow
  (3,162 → 799 bytes); Codex read wide (28,202 → 36,064). The locator steers where; narrow reading saves. `doc-locate` makes it one call.
- **Startup:** Claude Code 2.1.340 reads AGENTS.md natively; `CLAUDE.md → @AGENTS.md` adds no second copy. In `/tmp`
  (untrusted) nothing loads. Test startup under `$HOME`.
- **Reactive bed:** the doorbell on `raw/` woke the receiver every time a file landed. Arm it **before** sending the request,
  because it baselines what exists. Arm watchers with the tool's background mode, not `&`.
- **Reminder:** one own-pane wake per deadline worked (2/3 acceptance; the non-idle case is untested). No heartbeat needed today.
- **Buffer → release:** TEACH and BUFFER files from the partner, merged by the pen, then one release. It saved a round of questions.
- **Paperwork cost:** route questions and per-file pokes cost the time; decide-and-do (fix, `cmp`, mark, one journal line) moved fastest.
- **Delivery:** typed sends with exact wrapped read-back never misfired. Twice an operator draft sat in a target's input row;
  waiting, not typing, was right.

## Scars (verbatim from the seat file)

- zsh does not word-split `$VAR`. Use bash arrays for file lists (gave a false "all orphan" result once).
- Unquoted heredoc + backticks runs commands. Quote `<<'EOF'` when the text has backticks.
- `cp` is aliased `-i`. Use `command cp -f` for scripted overwrites.
- SIGINT to a PID is not Ctrl-C. In pty tests, write `\x03`.
- `pkill -f <pattern>` can kill my own shell (exit 144). Use `pgrep` first, then `kill <pid>`.
