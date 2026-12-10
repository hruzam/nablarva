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

## Routing (verified 2026-12-10)

- Git: nablarva → `supervisor-nabl` (thread name works); ia-sync and reposoma → supervisor-sync, **thread
  `01a253e0-a2db-77c0-a615-c9332c0eff38`** (the name is ambiguous). Kit `docs/team-kit.md` opening rows.
- Partner: Cartan = `codex queue --thread cartan-head`. germline-lead = thread `01a18b45-7706-7aa2-a1c8-876134cb21fa`.
- Claude seats: typed send only after pane-look, exact read-back, one Enter. guides %148 · eSharp %77 · hemr %128 · seswin lead %80.
  Find others: kit `## Roster` command.
- Own-pane reminders: `toolbox/panewake` (`--pane %123`).

## Live state (open obligations)

- [x] Cartan's Houston ALIGN (stretches) applied 2026-12-10: runbook paragraph, kit rows, doc-locate H1 + rescoped rule, substrate, ledger.
- [ ] germline-lead: land `doc-locate` + Houston audit clause (`team-X4-geo-docs/raw/doc-locate/`).
- [ ] guides keeper %148: adopt guide-writing draft A/B (`team-X4-geo-docs/raw/DRAFT…`).
- [ ] supervisor-nabl / supervisor-sync: commits queued 2026-12-10 (kit, ledger, X2 substrate; runbook GUIDE).
- [ ] Cartan → `team-X4-geo-docs/raw/AUTOCOMPACT.cartan.md` (his compaction rules; asked 2026-12-10). Watcher: doorbell on X4 raw/. Merge the useful ones here.
- [ ] supervisor-nabl + supervisor-sync: Houston-fix commits queued 2026-12-10.

## Scars (do not repeat)

- zsh does not word-split `$VAR`. Use bash arrays for file lists (gave a false "all orphan" result once).
- Unquoted heredoc + backticks runs commands. Quote `<<'EOF'` when the text has backticks.
- `cp` is aliased `-i`. Use `command cp -f` for scripted overwrites.
- SIGINT to a PID is not Ctrl-C. In pty tests, write `\x03`.
- Scratch tests of Claude startup must run under `$HOME`. `/tmp` is untrusted, so nothing loads there.
- A doorbell baselines what already exists. **Arm the watch before sending the request**, or check the file first.
