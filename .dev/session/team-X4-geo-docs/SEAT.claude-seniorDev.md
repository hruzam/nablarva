# SEAT · claude-seniorDev · compaction rules and live state

`Claude Code, tmux %123 (window "claude-seniorDev"), cwd ~/ia-sync · role: senior dev, pen of team-X4 · updated 2026-12-10`
**After any compaction or restart, read this file first, then `CACHE.team.md` beside it. Ask before acting on a guess.**

## Rules for autocompact (mine)

1. **Before:** every open obligation is in a file. Rewrite "Live state" below when a task opens or closes. Do not wait for compaction.
2. **After:** read this file, then re-check each live item on disk (file present? frozen line? pane idle?). Do not trust the summary's
   wording for facts; trust files and `git log`.
3. **Watchers die with my memory, not with compaction.** Background tasks keep running, but I forget why. Each one is
   listed below with its purpose; the notification names its output file.
4. **Never re-send because of doubt.** If unsure whether a line was delivered, check the poke log or the target file. One send only.
5. **Messages to Majkee ≤ 15 lines.** He reads my pane remotely (monitor).
6. **Record identifying evidence per open operation** (from Cartan): POINT id, recipient, expected RETURN, deadline;
   watcher purpose, path, deadline; git target and revision. A watcher is replaced only for the same unresolved wait,
   within its original deadline.
7. **After compaction, start from Majkee's latest direction**, then confirm repo, worktree, host and the applicable AGENTS
   file before the next operation. Read only the passages that decision needs.
8. **Delivery has stages:** prepared → sent/queued → frozen RETURN → verified. Silence or an idle pane proves nothing.
   A retry needs evidence of failure and authority to retry; the same goes for a push or commit whose call timed out
   (check the receiving state first). Source: `raw/AUTOCOMPACT.cartan.md`.

## Routing (verified 2026-12-10)

- **Git (Majkee 2026-12-10): push|pull by `delta` subagent.** Give exact paths; stage foreign-touched files by `git apply --cached --unidiff-zero <my-hunk patch>`; verify staged set + origin == HEAD. Queued requests to supervisor-sync were silently not processed today (pane-view/roster sat uncommitted) — check `git status` after any handoff.

- Git: nablarva → `supervisor-nabl` (thread name works); ia-sync and reposoma → supervisor-sync, **thread
  `01a253e0-a2db-77c0-a615-c9332c0eff38`** (the name is ambiguous). Kit `docs/team-kit.md` opening rows.
- Partner: Cartan = `codex queue --thread cartan-head`. germline engineer = **`ing-germline`** (%114, thread `01a25465-a59c-7b82-b0cb-c1c7545ec675`); the old germline-lead thread `01a18b45…` is retired (its window is gone). Check eSharp.board.md roster before routing.
- Claude seats: typed send only after pane-look, exact read-back, one Enter. guides %148 · eSharp %77 · hemr %128 · seswin lead %80.
  Find others: kit `## Roster` command.
- Own-pane reminders: `toolbox/panewake` (`--pane %123`).

## Live state (open obligations) · cleaned 2026-12-10

- [x] `roster` + `pane-view` commands: committed f5b510f; home, office and monitor deployed; journals fffb011 (office), c4ea161 (monitor). (was: `roster` shell command deployed on home (temple-roster.zsh, palette rows for roster + pane-view; commit with supervisor-sync). Office: after nablarva pull to 90bd59c + zsh deploy.
- [x] doc-locate landed + indexed (ia-sync 09e1e41/7cd6618, kit row nablarva 11d04e0, report `raw/doc-locate/LANDED.germline-lead.md`).
- [x] Relative-launcher fix landed (ia-sync 34d76d6). Optional follow-up: regression test inside a git repo (ledger row). AGENTS clause: Majkee (K6).
- [x] Reminder acceptance case 3 passed 2026-12-10 (busy fixture: 3 tries, not delivered, nothing typed). No ledger duty of mine remains.
- [ ] **Watching, not mine:** germline-lead lands `doc-locate` (FULL PASS: launcher bcc2484 + geo_label.py 9535151; locate, --check, --pointers, --map, --geo) + Houston audit clause → `raw/doc-locate/LANDED.germline-lead.md`; then kit row under `## Germline programs`.
- [ ] **Majkee:** commit `documentation-X2-normalisation/raw/houston-addendum.fix.diff` (landed, not applied). Watching: X1 closing by its head (cartan-docs).
- [ ] **X2 start:** head + buddy not yet launched (Majkee's last checklist item); Cartan reviewing `RUNBOOK.draft.md`.
- [x] ia-sync entry-budget consult answered: `~/ia-sync/.dev/session/ia-sync-entry-budget/raw/RETURN.seniordev.md` (frozen; measured
  startup tokens: Claude AGENTS ≈4.0k, Codex ≈2.6k; Orient reads ≈1.9× AGENTS). Substrate from Cartan for the next trial:
  `~/ia-sync/.dev/session/germline-C0-loader/raw/OPINION.cartan.first-prompt.2026-12-10.md` (no reply needed).
- [x] X2 RUNBOOK draft: `documentation-X2-normalisation/raw/RUNBOOK.draft.md` (Cartan notes + Freehand opinion merged); final on Majkee's word.
- [x] `pane-view` shell function wired like tree-snapshot, deployed on home (zsh-only); human helpers in `~/reposoma/.majkee/helpers/` (doc-locate, tmux section).
- [x] Done today: X4 closed; CS cards vaulted; guide text published (reposoma `8e6ef49`); roster decided; X2 released; all my commits landed.

## Scars (do not repeat)

- zsh does not word-split `$VAR`. Use bash arrays for file lists (gave a false "all orphan" result once).
- Unquoted heredoc + backticks runs commands. Quote `<<'EOF'` when the text has backticks.
- `cp` is aliased `-i`. Use `command cp -f` for scripted overwrites.
- SIGINT to a PID is not Ctrl-C. In pty tests, write `\x03`.
- Scratch tests of Claude startup must run under `$HOME`. `/tmp` is untrusted, so nothing loads there.
- Before resending to a seat, check its window still exists (tmux roster, eSharp board). Messages to a retired thread are silent losses.
- A doorbell baselines what already exists. **Arm the watch before sending the request**, or check the file first.
- Arm watchers with the tool's background mode, never `&` in a shell call (no wake on exit).
- `pkill -f <pattern>` can kill my own shell (exit 144). Use `pgrep` first, then `kill <pid>`.
