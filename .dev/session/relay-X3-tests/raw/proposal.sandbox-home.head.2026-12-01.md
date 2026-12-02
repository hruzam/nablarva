# The sandbox login folder: what it collects, and a cleanup rule to decide. A proposal for Majkee

`from: head (flight · claude 4983b4d5) · to: Majkee · written 2026-12-01 16:26 UTC · queue H4`
`Draft only. Nothing in the sandbox login was changed, moved or deleted. Read: names, sizes and dates only; no login or token file was opened (one exception: the list of names in .claude/mcp-needs-auth-cache.json).`

## What it is

`/home/hruzam/.local/share/nablarva/sandbox-home/` holds the sandbox's own Claude and Codex logins. Every live run
(T1, T2, T2b) mounts **this same folder** as the tested CLI's home (`home_source=SANDBOX_LOGIN` in t1.py, t2.py,
t2b.py). T0 uses a fresh empty home per run. Size today: **335 MB**, mostly CLI caches (`.cache` 86 MB, `.config`
65 MB, `.npm` 57 MB).

## What it collects from every run (facts, 2026-12-01)

1. **Each run's own traces stay here:** Claude project folders (`.claude/projects/-home-hruzam-relaytest-home-work-<run>`,
   692 KB in all), Codex session rollouts (`.codex/sessions/`, 864 KB), both CLIs' `history.jsonl`, Codex's
   databases (`state_5`, `logs_2`, `goals_1`, `queue_1`, `memories_1.sqlite`).
2. **The runs are not fully independent.** A later run starts with the earlier runs' history and Codex's databases,
   including a **memories** database (44 KB, last changed 2026-11-30 03:06 local time). No run so far showed an effect.
   But "a clean sandbox" is not literally true for T1–T2b.
3. **Account-side connectors are visible inside the sandbox.** The sandboxed Claude showed "4 MCP servers need
   authentication" (run `20261201T012453Z-530f4c79`). Its `mcp-needs-auth-cache.json` lists 16 names, such as
   `plugin:design:linear`, `plugin:design:notion` and `plugin:design:slack`. They come with the account login, and
   a `.claude/plugins` folder exists there. **None is authenticated**, so none can reach your accounts today. If one
   were ever signed in there, a test run could reach it.
4. **The first-run screen:** the login had not finished onboarding, and one Claude run stopped on the theme screen.
   You ran `sbx claude` once to pass it. Nothing checks it before a run (queue Q6).

## Proposed rule (for you to decide; nothing is built)

- **R1 · Login only.** The folder keeps the logins, the CLI settings and caches. Nothing else is meant to live there.
- **R2 · Each run takes its traces with it.** After its evidence is copied, a run moves its own project folder,
  rollout and `work/<run>` into its private run folder. Histories and Codex's databases: reset, or moved per run.
  Builder: a developer, after the test loop (a queue line). It touches the run code, so it needs @Assay and a T0.
- **R3 · Connectors stay signed out in the sandbox.** No one signs in to an account connector inside `sbx`. Whether
  they can be switched off there entirely is a fact to check first (with @claude-code-guide), then your choice.
- **R4 · A check before every Claude run** that onboarding is finished (Q6), so no run is spent on the first screen.
- **R5 · Nobody deletes anything there without your word**, the head included. That is the rule today; R1–R4 do not
  change it.

## Your answer

Which of R1–R5 you want, and when (now as queue lines, or later with the reserved chapters).
