---
kind: TASK — run the predeclared checks on the tmux test server; for one runner child of lead.seswin (it judges nothing)
by: lead.seswin · 2026-12-08
run_worktree: <RW> = /home/hruzam/unikuklatrix/nablarva.wt/seatrec-run (detached at <COMMIT>) — run from it, edit nothing in it
checks: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/CHECKS.run-1.2026-12-08.md — the law of this run
steps: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/HANDOFF.seatrec-2-relay.md, its last
  section "The witnessed run, full sequence" (Revision 2) — the kit's commands, with the corrections below
evidence: ~/.cache/nablarva/seswin/run-1/evidence/<check id>/ — private, outside Git
account: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/ACCOUNT.run-1.md
---

# Run 1 — collect the evidence each check names; judge nothing

**One sentence.** Walk CHECKS C0, CT, C1–C15 in order on the tmux test server, save exactly the evidence each row
names under its id with UTC times to the millisecond, and write a plain account of what you did — the witness, not
you, decides pass or fail.

## Read first

1. The checks file (above) — all of it, rules first.
2. The kit's run sequence (above) — the commands.
3. Pane-look's full check before every send: `~/.germline/programs/pane-look/checklist.md`.
4. The release: X1 `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/raw/decision.majkee.release.2026-12-07.md`
   (R1–R3) and this run's `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/decision.majkee.run-release.2026-12-08.md`.

## Corrections to the kit's sequence (the head's)

- **You type the starts and answer the trust dialogs** — Majkee's release gives that to the head or a child it briefs
  (X1 release R2–R3). Wherever the sequence says "Majkee types" or "Majkee answers", you do, after pane-look.
- **The Claude start runs in X1's sample folder**, never the shared checkout: type into `%1`
  `cd ~/.cache/nablarva/session-window/sample-claude && exec env … bash <RW>/toolbox/seatrec/kit/start-claude.sh claude-sample %1`
  (the `env …` part as the sequence gives it, with `SEATREC_TEE_DIR` and `SEATREC_KIT_REFRESH=5`). Its trust entry is
  kept for this run, so a trust dialog is not expected; if one appears, accept it and record that you did.
- **C13, the Codex sample:** first `python3 <RW>/toolbox/seatrec/seatrec.py bind codex-sample --socket <the test
  server's socket> --pane %0 --cli codex` from your own shell (with `SEATREC_STATE_DIR` set); then type into `%0`:
  `cd ~/.cache/nablarva/session-window/sample-codex && stty sane && codex --no-daemon --disable hooks`; answer its
  trust dialog if one appears; after that type **nothing** into `%0`. Read its footer by capture only.
- **The owned parts** (C6, C12's repeat, C13) are the head's as roster maintainer; you run the `state-set` lines on the
  head's behalf, exactly as the sequence gives them — `binding.native_id` only after pane-look shows the footer's
  session prefix matching `read`.
- **The prompts into `%1`:** C3 — `Reply with one word: ready` ; C4 — `Use your Bash tool to run pwd, then reply with
  its output.` and answer its permission dialog with the option that allows this one call only. Then `/clear` (C10),
  `/exit` (C11), and later the final `/exit` (C14). Nothing else is typed into `%1`.
- **Widths (C8):** resize window `claude-sample` of session `sandbox` to 70, then 120 columns, read back the relay
  pane's width until it matches before each capture (rules), twice — after C7 and after C10 — then back to C0's size.

## Rails (for your whole task)

- `tmux -L sandbox-server`, session `sandbox` only: panes `%0`, `%1` and the relay pane the kit makes; windows
  `codex-sample` and `claude-sample`. Never `sandbox-terwor`, never a server-wide option, never `kill-server`, never
  the default tmux server, never a seat's pane.
- Every command that could read or write a seat record carries `SEATREC_STATE_DIR=~/.cache/nablarva/seswin/run-1/state`.
  The real `~/.local/state/nablarva/seats/` is never written.
- Edit nothing in `<RW>`, in the shared checkout (except the account file above), in `~/.claude`, `~/.codex`,
  `~/ia-sync` or `~/.claude.json`. No git writes. Never read or list `.majkee/` or `.hlm/`.
- **Stop and report** — do not work around — if: a target check fails; anything asks for a permission other than C4's
  one `pwd`; an unexpected dialog or prompt appears; a step would act outside the rails; the kit refuses. A failed
  check is recorded and the run continues only where the next check does not depend on it (rules).
- Fix nothing. Spawn no child. Save captures to files and read back only what a step needs, to keep your context.

## Account (at the path above; it goes into Git)

Per check: what you did, in order, with times; where its evidence is (paths under `run-1/evidence/`); anything that
went differently from the sequence. **No ids, captures, transcripts or record contents in the account** — those stay
in the evidence folder. No verdicts. Then reply in five lines: checks walked, any stop, anything the witness should look
at first, the evidence folder's path, and that the real seats dir is untouched (with its listing).
