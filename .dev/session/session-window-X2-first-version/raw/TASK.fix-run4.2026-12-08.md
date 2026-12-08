---
kind: TASK — two small changes before run 4; for one delta child of lead.seswin
by: lead.seswin · 2026-12-08
worktree: /home/hruzam/unikuklatrix/nablarva.wt/seatrec (branch seatrec, at 84f3f11) — the ONLY tree you edit
owns: toolbox/seatrec/kit/start-claude.sh · toolbox/seatrec/seatrec.py (the state-set path only) · toolbox/seatrec/tests/test_kit.py · toolbox/seatrec/tests/test_seatrec.py · toolbox/seatrec/README.md (one line per change)
not_yours: toolbox/seatrec/seatrec_write.py — do not touch it (the ia-sync candidate copies it at 84f3f11)
---

# Two changes

1. **The sample starts in the asking permission mode.** `kit/start-claude.sh` execs the CLI with `--permission-mode
   "${SEATREC_KIT_PERMISSION_MODE:-manual}"` and writes the mode as a receipt line before the exec line. (Claude Code
   2.1.339's modes: acceptEdits, auto, bypassPermissions, manual, dontAsk, plan — `manual` asks.) Test with the
   existing stand-in: its argv carries `--permission-mode manual`, the receipt names it, the override works.
2. **A carrier is written whole with its checked time** (contract §8: the permitted carrier carries `checked_at`).
   In `seatrec.py state-set`, if any `carrier.*` key is given, `carrier.checked_at` must be given in the same call;
   otherwise exit 2, nothing written, one line on stderr. Test: a carrier without `carrier.checked_at` is refused and
   both parts stay byte-identical; with it, it is written.

Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/seatrec/tests` from the worktree root; all must
pass. Reply in three lines: what changed (files), the suite's last lines, anything else you noticed.

# Rails

Edit only the `owns:` files. No git writes. tmux only on private servers the tests create; never the default server,
never `-L sandbox-server`; never a real `claude` or `codex`. `SEATREC_STATE_DIR` always a temp dir. Never read or list
`.majkee/` or `.hlm/`. Synthetic values only.
