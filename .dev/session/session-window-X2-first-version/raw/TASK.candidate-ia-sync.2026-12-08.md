---
kind: TASK — write the ia-sync merge candidate for the seat-status glue (RUNBOOK step 4); for one implementing child of lead.seswin
by: lead.seswin · 2026-12-08
source: /home/hruzam/unikuklatrix/nablarva.wt/seatrec at 84f3f11 — toolbox/seatrec/ (read; change nothing there)
target_read_only: ~/ia-sync at its HEAD — claude/hooks/statusline.sh, claude/settings.json, deploy.sh (read; change nothing)
out: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/candidate.ia-sync.2026-12-08/ — the ONLY place you write
---

# The ia-sync merge candidate — a patch with a note, never applied

**One sentence.** Write, as a patch against ia-sync's HEAD plus a note, the glue his everyday Claude would load to
publish a bound seat's runtime record — the status-line block, the state hooks and the deployed copy of the writer —
and prove on copies that it changes nothing for an unbound session.

## Read first

1. The contract: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/raw/contract.seat-record.2026-12-08.md`
2. The RUNBOOK's "The split" (Fixed facts): `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/RUNBOOK.md`
3. `toolbox/seatrec/README.md` at 84f3f11 (the glue's wiring rules: foreground, declared refresh, `-B`), and the kit's
   `kit/statusline.sh` and `kit/claude.settings.template.json` — the shape proven in run 3.
4. ia-sync, read-only: `git -C ~/ia-sync show HEAD:claude/hooks/statusline.sh`, `…:claude/settings.json`, and
   `deploy.sh` (how `claude/hooks/*` reach `~/.claude/hooks/`).

## Fixed by the head

1. **Files the candidate adds or changes in ia-sync** (all under `claude/`):
   - `claude/hooks/seatrec_write.py` — a byte copy of `toolbox/seatrec/seatrec_write.py` at 84f3f11 (sha256 in the note).
   - `claude/hooks/seatrec-glue.sh` — a small gate: exits 0 at once unless `$TMUX` and `$TMUX_PANE` are set and the
     pane's `@seat_name` is non-empty (one `tmux display-message` with a timeout ≤ 500 ms, on the socket from `$TMUX`);
     only then `exec python3 -B ~/.claude/hooks/seatrec_write.py "$@"` with the same stdin. Silent, always exit 0.
   - `claude/hooks/statusline.sh` — one block: read stdin once, pass the same bytes to `seatrec-glue.sh statusline
     --refresh <D>` **in the foreground**, then run the existing script's logic on the same bytes. **Its output must stay
     byte-identical** to today's for every input, bound or not.
   - `claude/settings.json` — hooks `UserPromptSubmit`→working, `Stop`→idle, `PermissionRequest`→waiting,
     `PostToolUse`→working, each `bash ~/.claude/hooks/seatrec-glue.sh hook <state>`; nothing else in the file changes
     except item 2.
2. **The refresh cadence is Majkee's call — write both, recommend one.** Option A (recommended): `statusLine`
   gains `"refreshInterval": 30` and the block declares `--refresh 60` (2R), so a silent status line becomes `glue
   silent` within a minute. Option B: no `refreshInterval`; the block declares the status line's refresh honestly as
   event-only, so status-line fields never age into `glue silent` and a reader needs a current look. The patch carries
   A; the note shows B's one-line difference and what each costs.
3. **Nothing else:** no change to deploy.sh, no Codex glue, no relay pane or reader (they stay in nablarva's toolbox),
   no state directory setting (the default `~/.local/state/nablarva/seats/` is the product's).

## Outputs in `out/`

- `glue.patch` — `git diff` format against ia-sync's HEAD (state the commit), applying with `git apply --check` to a
  copy of those files.
- `NOTE.md` — for Majkee and supervisor-sync: what it adds and why (contract §2); each file, its deployed path, its
  dependencies (python3 version found here, tmux); **inertness** (no `@seat_name` → nothing written, nothing printed);
  measured cost for an unbound and a bound session (status line and one hook); options A and B; who binds a seat (the
  group's launcher, never the glue); how to verify after deploy; how to roll back (revert the commit, `deploy.sh`);
  the known limits carried from the assays and runs (to be filled by the head from the witness rows — leave a heading).
- `verify.sh` — runs in a temp dir only: copies the four ia-sync files (from `git show HEAD:`) into a throwaway Git
  repo, applies the patch, and checks with `SEATREC_STATE_DIR` set to the temp dir and a fake `HOME` whose
  `.claude/hooks/` holds the patched files: (a) outside tmux — status-line output byte-identical to the unpatched
  script for three sample inputs, no file written; (b) in a private tmux pane without `@seat_name` — the same;
  (c) in a private tmux pane bound with the toolbox's `seatrec.py bind` and a stand-in CLI as the pane process — the
  output still byte-identical and a runtime record written; (d) the four hooks in the same three conditions; (e) the
  times of (a)–(c). It prints PASS/FAIL per item.

## Rails

- Write only in `out/` (and temp dirs you remove). Never `~/ia-sync`, `~/.claude`, `~/.codex`, the real
  `~/.local/state/nablarva/seats/`, the shared nablarva checkout outside `out/`, or the worktrees. No git writes
  anywhere except inside your throwaway temp repo.
- tmux: private servers only (`-S` a socket in your temp dir, `-f /dev/null`, panes under `env -i` with a stand-in
  first on PATH) — never the default server, never `-L sandbox-server`, **never a real `claude` or `codex`**.
- Synthetic values only in `out/` (the remote is public). Never read or list `.majkee/` or `.hlm/`.
- No child of your own. A refused action is reported, never worked around.

Reply in five lines: the files in `out/`, `verify.sh`'s result, the measured costs, the ia-sync commit the patch is
against, anything the head got wrong.
