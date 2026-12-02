# session-window scratch — the two sample sessions (written 2026-11-26, NOT RUN)

Scratch only; nothing here goes into Git. Run by Majkee's hand, after the sandbox release.

| file | what it does |
|---|---|
| `start-claude-sample.sh [baseline\|multiline]` | Refuses unless `$TMUX` is socket `sandbox-server`, the pane is `%1` and sits in `sandbox:claude-sample`; then creates and enters `sample-claude/`, prints the banner, waits for Enter, writes the marker, exec `claude --settings <file> --model sonnet --effort low`. Default: baseline. |
| `start-codex-sample.sh [nohooks\|plain]` | Same refusals for pane `%0` in `sandbox:codex-sample`; creates and enters `sample-codex/`, banner, Enter prompt, marker, exec `codex --disable hooks` (nohooks, default) or plain `codex`. Nothing is typed into it. |
| `claude-sample.settings.json` | Only `statusLine` → `statusline-tee.sh` (baseline, step 3). |
| `claude-sample.multiline.settings.json` | Only `statusLine` → `statusline-multiline.sh` (step 4). |
| `statusline-tee.sh` | Appends `{"ts","columns","lines","input"}` (`$COLUMNS`/`$LINES` as Claude passed them, null if unset) to `raw/statusline-input.jsonl`, then pipes the same input to the deployed `~/.claude/hooks/statusline.sh` and prints its output unchanged. |
| `statusline-multiline.sh` | Appends the same way; prints one field per row (model/effort, directory, context left, name, id, transcript), then a 300-column ruler (`-------10\|...300\|`): where the numbers stop is the cut, numbers on a next row are a wrap. |
| `raw/` | `statusline-input.jsonl`; `claude-sample.<mode>.started` / `codex-sample.<mode>.started` markers, written after Enter, just before exec. |

Order in both start scripts: checks, folder setup, banner, the Enter prompt, marker, exec. A cancelled start
(Ctrl+C or Ctrl+D at the prompt) writes no marker and starts nothing; it leaves only an empty sample folder inside
this scratch folder.

**Outside this folder.** After a run, `find <place> -newer raw/<marker>` reports *candidate* changes in the searched
places only (`~/.claude`, `~/.claude.json`, `~/.codex`). Another live CLI can touch the same files in that interval; a
write elsewhere, or a file made and removed before the search, is missed. Only what a sample-specific identifier (its
session id, its cwd path) ties to a sample is attributed to it. Other sessions' file names stay out of anything public.
- Claude: transcript `~/.claude/projects/-home-hruzam--cache-nablarva-session-window-sample-claude/<session-id>.jsonl`;
  a project entry in `~/.claude.json` (trust answer, counters); `history.jsonl` if a prompt is typed; `sessions/`,
  `session-env/`, `shell-snapshots/`, `file-history/`, `debug/` as used; plugin caches.
- Codex: may update its ordinary state, logs, SQLite stores and session metadata in `~/.codex`. A rollout under
  `sessions/` may be absent or empty before a first turn; that is a valid result. No trust entry exists for the sample
  path or its parents: a folder-trust prompt is possible, accepting can save the displayed target in `config.toml`,
  quitting is also an answer. Majkee handles any dialog and the closing; the group sends Codex zero input.
- Codex `plain` only: the global SessionStart hook attempts a git pull in `~/.remote` and can read a task file from
  there into the session, before anything is typed. `nohooks` (default) turns hooks off for the session.

**What differs from an everyday session**
- cwd is `sample-{claude,codex}/`: no repository, no project `CLAUDE.md`/`.claude/`/`AGENTS.md` there. Claude walks up
  the parents, so `/home/hruzam/AGENTS.md` is expected to load; global `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` too.
- Claude: `--settings` adds a layer, replaces none; its `statusLine` wins, all else is yours. Model `sonnet`, effort
  `low`, this session only (your settings: `opus`/`high`). No `--setting-sources`, `--strict-mcp-config` or
  `--permission-mode`: plugins and connectors load; the start mode is the CLI's own (`--help` lists `manual`, no `default`).
- Claude effort: the baseline display is your script and falls back to your `high`; the raw record and the multiline
  row (`(absent)`) do not. Whether effort is received is read from the record. That test is Claude's only.
- Codex: your home, base config and global instructions; no profile is requested, so the footer may omit profile,
  thread name or context, and fewer than the configured items may show. A visible effort there is display evidence
  only. Hooks or plugins being discovered does not show that they ran.

Stop: Claude `/exit` or Ctrl+C twice; Codex Ctrl+C (twice if asked) or Ctrl+D. The hand that started closes.
