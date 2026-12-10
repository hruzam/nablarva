---
line: session-window
generation: X
kind: uncanonical line ledger — points only; STATUS.md wins on conflict
read: stop at "## Solved" unless something strategic seems lost; "## Closed beds" holds one line per closed bed — read it only to find a bed
update: at session open and session close only
attach: ovitmugen organ (session helper / tmux beds) — majkee 2026-11-19; not yet a named sub-organ
naming: session-window-X{0,1,…}-<slug of the particular work>
updated: 2026-12-08 late (X2 closed: GO, refresh A; glue merged into ia-sync, not deployed; follow-ups below) · 2026-12-08 (closed beds in their own division; one-shot rows consumed and erased; X2 steps 0–1 done) · 2026-12-07 (X1 gate met: GO; next is a build session) · 2026-11-25 (X0 closed for the record, X1 opened) · 2026-11-22 (pointer row for the deferred friendly reminder, from relay-X0-carryover) · 2026-11-19 (line opened with X0 bed moved from ia-sync)
by: trajectory (claude, home) · majkee request 2026-11-19
---
# session-window · line X · ledger

Personal, operator-facing session-window helper: independent tmux views per CLI, usable
scrollback, per-CLI metadata (model/effort · CWD · context left · session name · session ID ·
transcript path), saved launch recipes. User ↔ CLI windows — not agent ↔ agent delivery.

## Open
- [ ] **Deploy of the seat-status glue** — ia-sync `d9fb725` + `4ef69cd` (the audit's F1/F3 fix): Majkee's release, then
  the ia-sync machine seat per host (`git pull`, `deploy.sh --dry-run` — full scope, there is no Claude-only scope — the
  real run, a journal entry); home first. Before it, **F2**: the live `~/.claude/settings.json` has an `autoMode` block
  ia-sync's lacks — carry it in or accept it is dropped. **Today a same-day backup without `autoMode` already exists (`settings.json.bak-2026-12-08`, 07:33 UTC) and deploy.sh keeps it, so a deploy on this date backs up nothing current: route 1, or copy the live file aside by hand first** (X2 `_bus/audit.shared.return-2.md`). **Majkee 2026-12-08: "autoMode yes"** — carry it into ia-sync (public: a privacy scan first), or hand-copy the local JSON to `office` and `monitor` over tailscale/SSH; his confirmation of the route before either (X2 `raw/decision.majkee.automode.2026-12-08.md`). After it: the live
  hashes against ia-sync, and one bound pane on the final revision with `refreshInterval: 30` (never run live) ·
  route: X2 `raw/NOTE.nablarva-promotion.claude-seniorDev.2026-12-08.md`
- [ ] **The Codex side** (Majkee 2026-12-08, "do not forget on codex side") — a Codex runtime producer (its terminal
  title or the status-line provider, each after its own check), a relay pane under Codex, a demonstrated Codex carrier.
  Today a Codex seat's record is the owned part only (X2 runs 3–4). Holder: this line's next head
- [ ] **Open from X2's runs and audit** (next increment, one live run on the final revision): C11 — liveness with a
  young record never reached (the CLI pauses its status line while a menu is open); the interrupt ("working" stays) and
  crash rows; the `/clear` cost (quit and relaunch to rebind); contract §5's word for an existing pane that is not the
  seat's (to the manager, §7); `binding.native_id` accepted without `binding.checked_at`; a nested CLI not named
  `claude` latches its parent; launchers must exec the CLI · X2 `_bus/audit.shared.return.md`, `raw/GATE.2026-12-08.md`
- [ ] **Merge and clean-up after the audit's second look:** worktrees `nablarva.wt/seatrec` and `nablarva.wt/seatrec-run`
  (supervisor-nabl removes them); the private run folders `~/.cache/nablarva/seswin/run-1 … run-4` (wipe); the kit
  follow-ups (start in a Git work tree refused; NO_COLOR unset — done; permission-mode value unvalidated; relay row 2
  cut; kit.made accumulation; bind.sh's running check) · holder: this line's next head
- [ ] **The readiness word in pane-look** (e28) now that real records exist — the manager commissions the germline engineer
- [ ] Holder **audit.seswin (%81)** (Majkee 2026-12-08): the X1 Claude sample's trust entry in `~/.claude.json` — X2's four runs are done (2026-12-08); keep or remove it now, with a backup, and record which
- [ ] Organ seam with ovitmugen: which part extends ovitmugen (`~/ia-sync/zsh/session/ovitmugen.*`, bed `ovitmugen-01-basement`) and which stays a separate helper — the X0 substrate names ovitmugen's fixed panes as the "cage" complaint
- [ ] Other hosts: office/monitor not probed; home tmux comfort profile never loaded on office
- [ ] Deferred here from the relay line (Majkee 2026-11-21 and 2026-11-22): the friendly reminder — a chess clock the operator can inspect, extend, pause and reset, with the helper window as its surface and workflow state shown apart from terminal output. Not built, not released, no owner until this line's group has its own lead. Definition and his words: `relay-X0-carryover/goals/G10.friendly-reminder.md` · `relay-X0-carryover/raw/decision.majkee.walkthrough.2026-11-21.md` (T6, T11) · `relay-X0-carryover/raw/decision.majkee.walkthrough-2.2026-11-22.md` (S5)
- [ ] Parked: zero-pane read mode (transcripts + `capture-pane`) · vendor adapters for Codex metadata. (The second tmux status row is no longer parked: it is one of the three routes X1 tries.)
- [ ] Seam to the terminal-workspace line, files only: X1 writes the one list of status fields; the shared terminal's "somebody tried while it was closed" notice may be shown on this line's surface (majkee 2026-11-25, `eSharp.decisions.majkee.2026-11-22.md` §8)

## Carry
- 2026-12-08 · session-window-X2-first-version · the head's own checks and gate sheet carried its blind spots (five check-design faults reached the runs; a gate-sheet sentence taken from runners' summaries over the raw rows, caught by the shared audit) — read the observations and the audit before writing checks or a gate sheet; the writer's identity rules (generation, the pane's own process, nested CLI, subagent `agent_id`) are the part to build on → `.dev/observations/session-window-X2-first-version.flight.2026-12-08.md`, `session-window-X2-first-version/_bus/audit.shared.return.md`

## Shared principles, separate organ
- Sibling line [terminal-workspace](terminal-workspace-X.ledger.md) — shared human-and-agent task terminal. Shares tmux ground and principles (bind to the real session not the newest file, mark stale/estimated values, never `kill-server`, trust dialogs by hand). Different organ: do not merge beds or gates without majkee.
- Agent delivery stays VIST's (L21); this line meets it only at data (window labels, session IDs).

## Solved
- [x] Home of the helper — code: `toolbox/`; the readiness word: `pane-look` (majkee 2026-12-07, "GO, helper in toolbox, readiness word in pane-look" — eSharp decisions, section 23; notice e28). Its `scheme-*.json` files: open, if ever needed
- [x] Bed moved verbatim from `~/ia-sync/.dev/session/helper-utils-00-tmux/` (sha256 checked; ia-sync MOVED.md tombstone) — nablarva@f5ca6a1, 2026-11-19
- [x] Cold-start card for office: `~/reposoma/_cold-start/card/CS.session-window-X0.office.2026-11-19.md`
- [x] Deployed Claude status line stays in ia-sync (`claude/hooks/statusline.sh`) — deploy surface, not moved

## Closed beds
- X2 `session-window-X2-first-version` — GO, refresh A 2026-12-08 (`raw/decision.majkee.gate.2026-12-08.md`); the seat record `toolbox/seatrec/` (branch `seatrec`, merged into core at closing); the glue in ia-sync `d9fb725` + `4ef69cd` (the audit fix), not deployed; four witnessed runs; the shared audit narrow fail, fixed · STATUS closing snapshot
- X1 `session-window-X1-surface` — GO 2026-12-07; closed off the router 2026-12-08 with a late closing snapshot (`18b8e64`); packet `session-window-X1-surface/packet.status-surface.2026-12-07.md`
- X0 `session-window-X0-substrate` — closed for the record 2026-11-25, gate never confirmed (majkee E1, "FLR")
