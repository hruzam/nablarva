# RUNBOOK: session-window-X1-surface

> A thin frame, written on 2026-11-25 by the eSharp manager at Majkee's request, so that the lead of group 1 does not start from
> an empty page. The lead owns this file from the moment Majkee gives it the pen, and may change it until it has read the plan
> back to him. From then on it is fixed. Where things stand is in `STATUS.md`, never here.
> The pen passed to lead.seswin on 2026-11-26 (`raw/decision.majkee.pen.2026-11-26.md`); its changes before the read-back
> answer its first read of the frame (`eSharp/_bus/07.lead.seswin.return.md`) and the manager's reply (`eSharp/_bus/09.manager.point.md`).
> **Reopened 2026-12-07.** The read-back sitting (S0 "yes" on 2026-12-01) was reopened by Majkee in the same sitting; he
> expanded the design (four routes, the relay pane, the pane title, Claude state hooks, a group notice, the timer, and the
> buddy/real-audit split). The lead folds that in here under the pen; the gate, roster, and the amendment section below
> carry it. The plan fixes again at the next read-back — sheet 2. His words: `raw/decision.majkee.shape.2026-12-07.md` and
> `raw/decision.majkee.readback-1.2026-12-01.md`.

```yaml
goal: >
  One witnessed packet that shows what a status surface for Majkee's CLI sessions can really display today, by which route,
  and what each route costs — so that the first small version of the session-window helper is chosen on evidence. It serves
  the decision recorded as T11 on 2026-11-21: a flexible, vendor-neutral status line that can grow to show the clock, alerts
  and other operator information comes first; session generation from a scheme is secondary.
gate: >
  Majkee records GO or STOP on a witnessed status-surface packet. Expanded on 2026-12-07 during the sitting
  (`raw/decision.majkee.shape.2026-12-07.md`): what the installed Claude status line really receives and shows; the same
  fields for one Codex session by reading only; FOUR display routes tried side by side on the tmux test server — (1) the
  CLI's own status line, (2) a second tmux status row, (3) a small relay pane under the CLI, (4) a one-line pane title —
  each checked at two widths and for whether inspection and one pointer line still reach the intended pane, the relay pane
  also checked for whether a sender reads it clearly; tried the way Majkee works, from two grouped terminals
  (`tmux new-session -t`); a reserved fifth slot (a restricted command line that calls named functions only, never a full
  shell) recorded, left empty, never built; one recommended smallest first version, with the place for the chess clock (the
  relay pane) and where a group notice would show (the status row). No helper is built yet.
participant_1: [lead.seswin, {brand: claude, model: claude-opus-5-5, effort: xhigh}, host: home, role: "head and status_owner — the flight build; tmux `$44 | 0 lead @78 | %80`; plans, writes the assignments, verifies, commits by file name; asks for every release"]   # model and effort as launched, own record 2026-11-26
participant_2: [audit.seswin, {brand: codex, model: gpt-6.1-sol, effort: high}, host: home, role: "the lead's BUDDY and witness — a Codex Oraculum seat, high thinking, profile oraculum; tmux `$44 | 1 audit @79 | %81`, thread 01a21585; the lead consults it, asks for honest opposition and for Codex facts, and it may help with the work, not only audit it; witness of the packet when the test-server part arrives; writes no code itself; pushes `core` on the lead's POINT (Majkee 2026-12-07: \"commit->push rather ask also codex buddy\")"]   # model read live 2026-12-07 as GPT-6.1-Sol (the earlier record said gpt-6.2-astra; same seat and thread; buddy role from raw/decision.majkee.readback-1.2026-12-01.md S3.2)
participant_3: [supervisorCli, {brand: codex, model: gpt-6.1-sol, effort: max}, host: home, role: "one fresh seat shared with the relay line and, later, with group 2; window `supervisorCli` in `helloWorld`; pushes on a head's poke, runs bounded work a POINT names, makes caches on request"]   # his roster says effort max; its footer showed high on 2026-11-26
participant_4: [majkee, {brand: human}, host: home, role: "every release; starts the seats and the sample sessions; trust and permission dialogs; GO or STOP"]
participant_5: [exec, {brand: codex}, host: home, role: "his decision desk, shared by all lines, window `exec`; takes him through a sheet and records his words"]
participant_6: [manager, {brand: claude}, host: home, role: "the eSharp manager; session `helloWorld` = `$36`, window `eSharp` @75, pane %77; carries what one group needs from another and orders the sheets to Majkee; holds no pen in this bed; the lead sends her the full sequence, not each step (majkee 2026-12-07)"]
participant_7: [audit.hello, {brand: codex}, host: home, role: "the REAL audit — Codex; tmux `$36 helloWorld`, window `auditor` %66, working dir nablarva; audits the whole work and may sit above several sessions; gets a short brief from the lead before the gate (majkee 2026-12-07, raw/decision.majkee.readback-1.2026-12-01.md S3.2)"]
status_owner: lead.seswin
schema_note: runbook GUIDE verified 2026-11-19 · status GUIDE verified 2026-09-05 · bus file-poke chapter verified 2026-11-19, provisional
```

## Why this session exists

The line's first bed gathered substrate under a provisional gate that Majkee never confirmed; it is closed for the record. Since
then his priority moved from launch recipes to the status surface (T11), the chess clock was deferred to this line (T6), and
three display routes stand side by side with one open conflict: the documentation promises a multiline status line with more
fields, and the installed one was seen to cut its text. This session finds out what is true before anything is built. It is
group 1 of the experimental shape `eSharp`; group 2 (the shared terminal) starts after this group has closed a cycle.

## Fixed facts

- **Opened on his word.** Bed name and the closing of the old bed: sheet 1, E1. Gate: sheet 1, E2 — "confirming". Both verbatim in
  `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp.decisions.majkee.2026-11-22.md`, section 7. Generation X, host home.
- **Roster, in his syntax** — `seat|who it may spawn`; `a-><b> : [task]` means a spawns b for that task. Three seats, and he wants
  no more for a bigger task. His file: `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/roster-proposal.eSharp.md`.
  - `lead.seswin|trajectory|delta|epoch|assay` — the posture in his roster, chapter 2. His pen word widens it: "you may spawn
    whoever you want-need. You can even spawn your `houston` and `oraculum`" (`raw/decision.majkee.pen.2026-11-26.md`). The
    children he lists are in chapter 5 of the roster.
  - `audit.seswin|houston|astrobley` — "Can provide tests" in his roster is the leave to commission tests from `astrobley`.
    Houston is vendor-neutral, so either seat may spawn it for a question; the one whose context window can take the load
    spawns it (pen word, point 2).
  - `supervisorCli|houston|astrobley|oraculum`
- **Where things run.** Every seat lives on the usual tmux server: this group in its own tmux session `seswin` (windows `lead`
  and `audit`, one pane each), the shared seats in `helloWorld` (`supervisorCli`, `exec`, `eSharp`). A window name carries no
  dot — tmux reads a dot in a target as the pane separator; the nicks keep theirs. The tree and its reasons are in the
  decisions record, section 10; Majkee's own map is in his roster.
- **Where things are tried.** On the separate tmux server Majkee made himself on 2026-11-26: `tmux -L sandbox-server`, session
  `sandbox` (`$0`), three shell windows — `codex-sample` (`@0`, `%0`), `claude-sample` (`@1`, `%1`), `session` (`@2`, `%2`).
  Group 2 has a session of its own on the same server, `sandbox-terwor` (`$1`, window `terminal`, `%4`); the earlier fourth
  window `terminal` of `sandbox` is gone (seen read-only 2026-11-26 02:44 UTC). The session `sandbox` therefore serves only
  this group; the lead has asked Majkee to confirm that in words. Window and pane ids there are local to that server and can
  repeat ids of the usual one, so every command names the server, targets the session as `=sandbox`, and checks its target
  there before it changes anything. The server is still shared with group 2, so only options of the session `sandbox` and its
  windows are set, nothing global. Of his real tmux settings, what is a session or window option is copied into the test
  setup; what is a server option is not copied but listed in the packet as a difference, together with every other one. The
  scratch folder is `~/.cache/nablarva/session-window/`. His map: chapter 6 of his roster.
- **The sandbox release is proposed, not given.** Its wording (sheet 2, A3): "Inside its own tmux server and its own scratch
  folder (`~/.cache/nablarva/<line>/`), with harmless commands, the group may build, run and stop what it needs without asking —
  including typing into its own test panes there. Everything outside — `helloWorld`, any seat's pane, your daily shell, ia-sync
  and its deploy, office — returns to you. Sample CLI sessions are started by you from a prepared script, as in the relay
  probes." Until his yes is in a decision file in this bed's `raw/`, steps 3 and 4 below are NOT RUN and nothing is run or typed on that server.
- **What needs no release:** reading, the field list, the plan, the sheets, the spawns the roster names, and coordination pokes —
  those are the lead's own call (`/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X1-probes/raw/decision.majkee.pokes-and-continuity.2026-11-22.md`).
  Reading includes read-only tmux queries on both servers: `list-*`, `display-message -p`, and `capture-pane -p` of the
  sandbox's own panes; a seat's pane is looked at only in its bottom rows, before a pointer line. The start script for the
  samples and the release sheet may be written before the release, never run (the manager's correction of his brief,
  `eSharp/_bus/09.manager.point.md`, point 3).
- **Never into Git** — this repository's GitHub remote is public: caches, raw pane captures, transcripts, raw status-line input
  records, personal notes. They stay in the scratch folder. The bed gets field names, types, cleaned examples and a pointer line.
- **Caches** (sheet 2, B2): made by `supervisorCli` on request, at `~/.cache/nablarva/seswin/CACHE.<window name>.md` — named by the tmux window,
  as his roster asks. A cache
  is never authority — STATUS wins — and it does not travel to another host.
- **Text that must be read or copied is written whole and wrapped, never cut at the pane edge** (his E6). Every route is checked for it.
- **The seam to group 2 is files only.** This group writes the one list of status fields; group 2 reads it for its own status
  line. Majkee also wants to be told when somebody tries to send a command to a shared terminal that is closed, or not expected
  to be open for that sender (decisions, section 8). The packet says where such a notice would be shown; it builds nothing for it.
- Versions, read on 2026-11-26 at the bind: Claude Code 2.1.332, codex-cli 0.172.0 (the frame had 0.171.0), tmux 3.7c. Read
  them again on the day of every try.

## 2026-12-07 — the sitting expanded the design

His words are in `raw/decision.majkee.shape.2026-12-07.md` and the Q3/Q4 answers in
`raw/decision.majkee.readback-1.2026-12-01.md`. His blessing for this pass: bureaucracy has his instant yes; strategy and
his login still come to him; running tests needs him only where a tool limit or his own hand (the samples, the dialogs)
requires it. These extend steps 1, 3, 4 and 5; they do not replace the original text below, and build nothing.

- **The shape he aligned on — one source, two views.** The truth lives in files and tmux pane options; an agent reads it
  with one command, a person reads the same data in the pane. Agents never scrape a screen; the person never reads the raw
  line. Each seat's own information rides in its pane; group-wide information rides in the bottom status row.
- **Four routes (step 4), per CLI pane, tried side by side:** (1) the CLI's own status line (Claude's line, the Codex
  footer); (2) a second tmux status row; (3) a small relay pane under the CLI (2–3 rows); (4) a one-line pane title. The
  recommendation may combine them; the trial checks each alone.
- **The relay pane (route 3)** runs a read-only program, never a shell: it shows the seat's current task (from the bus — a
  POINT to that seat without its RETURN), its unanswered-pointer count, what is running (the process tree under the pane),
  the wake mode (reactive, doorbell armed on its own CLI · or manual), and the timer. In the recommended shape it would
  wake its own CLI (allowed — its own pane); **in this trial it wakes nothing** (see "This trial's limits"). It **never
  takes input; the connection point stays a file.** The chess clock sits here. A pass needs a sender
  to read it clearly at both widths, and the screen and the data behind it must agree, or the route fails.
- **Claude's working state (step 3)** comes from Claude Code's own hooks on the test samples only (a prompt in → working;
  stop → idle; a permission prompt → waiting), writing a pane field — not a watcher. Exact hook names verified before the
  sample scripts are written. Codex already shows activity; whether a reader can take it cleanly is a route check.
- **The group notice (route 2 / the "alerts" field).** One shared notice file for the group; a seat appends one line
  (who · what · which file) and it shows in the second tmux status row, which every grouped terminal sees. Kept rare — for
  "I am stuck on you" or "something broke", not "I finished". A Claude session can also push a phone notification; the
  packet records where this would sit. Builds nothing.
- **The timer** (step 1 "clock and timers" row): a budget Majkee gives a seat ("you have 30 minutes") or a wake time, shown
  with the time left, in the relay pane.
- **The reserved fifth slot:** a restricted command line that calls named functions only, never a full shell. In the trial
  it stays empty; the packet records its intended shape and the space it costs. Its own check comes with its own demand.
- **New field-list rows (step 1):** working/idle/waiting; current task; what is running; wake mode; timer (budget or wake,
  with remainder); group notice. Each with where Claude gives it, where Codex gives it, freshness, and known/not-known.
- **Tested the way he works (step 4):** two terminals grouped on the same session (`tmux new-session -t <session>`),
  change focus in one and send from the other — because a split and the active pane belong to the window, shared by all
  his terminals, while which window shows belongs to each terminal.
- **The auditor split (roster):** `audit.seswin` %81 is the lead's buddy and the packet's witness; `audit.hello` %66 is
  the real audit over the whole work, briefed before the gate. The offered Claude Fable seat %61 is **declined**: its
  working directory is inside `~/reposoma/.majkee/` (L22), so it is not used; a clean Claude auditor would be started in
  nablarva if ever wanted.
- **Owned state, not inferred** (buddy, `_bus/15.audit.return.md` point 5, taken). Task, message acceptance, completion
  and wake policy are project-owned records, written at each transition; every display renders them with their age. A
  POINT without a RETURN, or a process tree, is a hint, never the state, and "unknown" is a valid result. "Ready" reports a
  runtime condition; it never grants permission to deliver (L20, L21). For the trial the owned state is one small file
  per sample seat in the scratch folder, written by the lead by hand during the sequence below.
- **A predeclared message sequence (step 4):** queued → accepted → awaiting operator → completed, then a crash or
  disconnection. Every route is checked on each state, its age, and on showing "unknown" after the crash. One more
  check: program output that contains apparent control text must not trigger a wake.
- **Working state, as verified** (`raw/facts.claude.2.1.337.2026-12-07.md`, buddy point 1). The OSC 7501 lifecycle
  signal that both CLIs emit has no case in tmux 3.7c's OSC handler (buddy, source-cited), so it is not expected to reach
  tmux; the sample confirms. Claude's state comes from its hooks on the samples: `UserPromptSubmit` → working, `Stop` →
  idle (not fired on a user interrupt — the trial records what an interrupted seat shows), `PermissionRequest` → waiting.
  Codex's comes from its terminal title (tmux `pane_title`, `allow-set-title` on in the session `sandbox` only) and its
  configured footer, read-only.
- **The kit's own lessons** (trajectory, `_bus/17.trajectory-kit.return.md`; the lead's decisions). Grouped terminals are
  separate sessions and do not inherit the session's options, so `layout.sh group <name>` applies them to each.
  "Unknown" should come from evidence that the seat is alive, not from the age of a record written only at transitions;
  the trial uses a heartbeat (`state-set.sh <seat>`), and the packet recommends liveness. `PostToolUse` → working brings
  a seat back from "waiting"; `Stop` does not fire on an interrupt and a pane's state survives a crash, so the relay
  pane shows the pane's current command beside it. Task ids stay short, so they fit whole in a three-row relay pane.
  Values in a pane title are escaped (`#{q/h:…}`). Majkee's Codex title uses `activity`, a spinner; the parseable item
  is `run-state` — the packet recommends it, his everyday config is not touched.
- **This trial's limits** (buddy, `_bus/20.audit.return.md` points 3 and 5, taken). The kit makes a relay pane only under
  the Claude sample, and the relay pane wakes nothing. So route 3 for Codex and every wake behaviour (delivery at a
  timer's expiry, a doorbell waking its CLI) are NOT RUN in this trial; the doorbell has its own tests in
  `toolbox/doorbell/`. Showing a wake mode and a countdown is checked as display only. The packet names every NOT RUN
  and does not call the broader shape witnessed from checks that did not run. A relay pane under Codex is the first
  candidate for the next run. During the message sequence the lead writes a heartbeat (`state-set.sh <seat>`) at least
  every 60 s while a state holds, so a valid state is not shown as "unknown" only because no transition happened.
- **The Codex status-line provider** (buddy points 2 and 5: try native first) needs Majkee's hand (`/experimental`, a
  restart, `/statusline`) and a small provider fixture. It is a run of its own, outside this trial's release: if Majkee
  wants it, the lead prepares that plan — which files change and how they are restored — with its own approval. Its
  snapshot carries no bus task, pointers, wake mode or timer; those come from the owned state either way.
- **Parked, each with its own later check:** an overview window across several seats; saving the transcript before
  compaction (Claude has native hooks before compaction and at session start after it; the Codex side is a buddy
  question); the "is it ready to talk" check as an extension of pane-look (germline engineer's); the durable home of the
  sample start scripts. nabLarva's messenger-app end state is stage 3 (stridularium) — known, not this bed.

## The order of work

0. **Bind.** Majkee starts the seats and gives the lead the pen, written into a decision file in this bed's `raw/`. The lead
   checks the party against live tmux, writes its roster with the real models, and rewrites `STATUS.md` as its own.
1. **Read, and write the field list** — no release needed. `raw/fields.<date>.md`, one row per field: model and effort, working
   directory, context left, session name, session id, transcript path (his order), then the slots he wants it to grow into —
   clock and timers, poke status, alerts. For each: where Claude gives it, where Codex gives it, how fresh it is, known or not
   known. Sources, by reading: the deployed `/home/hruzam/ia-sync/claude/hooks/statusline.sh`, the official documentation with
   its date (an `epoch` spawn), and for Codex what a session shows without anything typed into it. A row read from
   documentation or from a script is marked provisional until a sample has shown, separately, that the field is received and
   that it is displayed.
2. **Read back, then ask.** One sheet through the exec desk: the plan read back, the sandbox release as worded above, and the
   script that starts the sample sessions. `audit.seswin` reads the sheet first, once.
3. **Capture what is really received** — needs the release. Majkee starts one sample Claude session in the window
   `claude-sample` and one sample Codex session in `codex-sample`, from the prepared script. The Claude sample gets its own settings file from the scratch folder
   (`claude --settings <file>`), whose status-line command also writes its input there; the deployed hook is not touched.
   `--settings` adds to the layers Claude loads; it replaces none of them. Seen on 2026-11-26: no layer (user, user local,
   project, project local) holds a hook, and the live `~/.claude/hooks/statusline.sh` is byte-identical with the ia-sync copy.
   Installed plugins and the account's connectors still load. The start script names its choice on them (`--setting-sources`,
   `--strict-mcp-config`, or neither) and the sample's permission mode, and the packet lists both as differences from his
   everyday session. Chosen in the prepared script (`~/.cache/nablarva/session-window/`, outside Git): neither, and no
   `--permission-mode` flag, so the CLI starts in its own start mode. Four facts the sheet states plainly:
   - Effort is read from the raw record, never from the pane: the deployed script falls back to `effortLevel` from his
     settings when no effort arrives, so the pane can show an effort the session never sent.
   - The samples are not clean of his everyday context: Claude loads the global `~/.claude/CLAUDE.md` and the instruction
     files on the path above its folder; Codex loads `~/.codex/AGENTS.md` and `~/.codex/hooks.json`, so his Codex hooks fire.
   - A trust answer writes into his everyday files: Codex adds a project entry to `~/.codex/config.toml`, Claude records it in
     `~/.claude.json`. That is his hand at his dialog; the closing step lists such entries and he decides whether they stay.
   - Each start script leaves a start marker in the scratch folder before it starts its CLI. At closing,
     `find ~/.claude ~/.claude.json ~/.codex -newer <marker>` lists candidate changes in the searched places. Only what a
     sample-specific identifier ties to a sample is attributed to it: another live CLI can write there in the same interval,
     and a file outside those places, or one made and removed in between, is missed. Other sessions' file names stay out of
     the packet (audit.seswin, `_bus/11.audit.seswin.return.md`, point 4).
   - Plain Codex runs his global SessionStart hook, a `git pull` in `~/.remote` that can read a task file into the sample.
     The Codex start script therefore defaults to `codex --disable hooks`; `plain` is his choice on the sheet, and the packet
     records which ran (her point 1).
   - Both start scripts also pin the original pane id (`%1` Claude, `%0` Codex), so a split window cannot redirect a start.
   The Codex sample is read only: nothing is typed into it, and what it would receive stays NOT RUN.
4. **The three routes side by side** — needs the release. Before the first check the lead writes down the two everyday paths —
   how a seat inspects a pane and how it sends a pointer line, by name and by id — the pane each check expects to reach, and
   two fixed widths. The text of the pointer line is fixed in the same note: one labelled line naming a file in the scratch
   folder whose only request is a one-word reply, so that the Claude sample needs no tool beyond reading that file. The same checks for each route: what it shows at both widths, and whether long text is wrapped or cut;
   which pane the inspection really read; which pane the pointer line really reached — sent to the Claude sample or to a
   disposable shell, never to the Codex sample; which window tmux marked as active; how it refreshes and what that costs.
   For the metadata pane the checks are repeated while that pane holds the focus and prints fresh output and the sample is
   idle. A route that reaches the wrong pane is out for the first version. If every route fails a required check, STOP is a
   useful result. Every command names the test server and checks the server and its own target together before it changes anything.
5. **The packet.** `packet.status-surface.<date>.md`: one row per check — PASS, FAIL or NOT RUN — written by the witness from her
   own look, before she reads the lead's account. For each check the lead sends her the check id, the expected target, the
   widths and a time to look, with the result blank. It holds the state for her read-only look, or keeps the original,
   unannotated evidence in the scratch folder. She gives a reason for every NOT RUN, and a known mismatch is FAIL (her point 6). The recommendation is the lead's: it cites her rows, and she does not sign
   it. One recommended smallest first version, which answers: where the chess clock would sit — its place only; its timing and
   controls are not tried here; the helper as a window of its own, started from scratch, and what the old zsh helper keeps as a control window;
   how the helper knows which CLI it serves (the manager's view: from the launch recipe, not by reading the pane — the lead
   may disagree); how the record grows (timers, poke status, context left per vendor); where a shared-terminal notice would show;
   which spare places the surface keeps, and where the controls of a shared terminal would sit — connect, attach, release,
   its settings (decisions, section 10, point 6; the UI question is open for Majkee). One helper per CLI or one dashboard is
   not settled by this packet — no check here keeps two independent views open side by side — so the sheet names it as open,
   with the trial that would settle it.
6. **The gate.** One sheet takes the packet to Majkee for GO or STOP. Sample sessions are closed by the hand that started them.

## prompt-0 — lead.seswin

```text
You are lead.seswin, the lead of the session bed /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface —
group 1 of the eSharp shape. Start with your working directory in /home/hruzam/unikuklatrix/nablarva. Read AGENTS.md there and
its read chain, then this bed's STATUS.md, then this RUNBOOK, then section 7 (the read-first list) of
/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/brief.session-window.2026-11-22.md.
You do not hold the pen until Majkee says so and his words are in a decision file in this bed's raw/.
You write STATUS.md, the assignments in _bus/, your verdicts and the commits (by file name; supervisorCli pushes on your poke).
You may spawn any child you need — the roster's chapter 5, houston and oraculum included (raw/decision.majkee.pen.2026-11-26.md)
— and you do not work alone: long reads, sweeps and checks go to a child.
Nothing is built, started or typed on the sandbox server until Majkee has given the sandbox release in his own words; you ask
for it on one sheet through the exec desk, after audit.seswin has read the sheet. Coordination pokes are yours to send.
Nothing private goes into Git — the remote is public. Never read .majkee/ or .hlm/.
What you need from another group, or it from you, goes through the eSharp manager (session `helloWorld`, window `eSharp`): a file and one pointer line.
Done when Majkee has recorded GO or STOP on the packet.
```

## prompt-1 — audit.seswin

```text
You are audit.seswin, the auditor of /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface — an Oraculum
session of the other brand. Working directory /home/hruzam/unikuklatrix/nablarva. Read AGENTS.md there and its read chain, then
this bed's STATUS.md and RUNBOOK.md. While the work is conceptual you think with the lead and criticise honestly: the lead asks
by a POINT in this bed's _bus/, and you answer with one file at the path it names — your verdict first, then your points with
file and line, strongest first. When the sandbox part arrives you are the witness: you look yourself, you do not read the lead's
account before yours is written, and you write PASS, FAIL or NOT RUN for each check of the packet. You write no code; a test you
want is commissioned from your child astrobley and named in your file. You may spawn houston and astrobley. You read each sheet
that asks Majkee for a release, once, before it goes to the desk. No pane input except one reply bell after a look. Git
read-only queries are allowed. Nothing a person or a project wrote on a screen goes into a file in the repository.
Never read .majkee/ or .hlm/.
```

## prompt-2 — supervisorCli

```text
You are supervisorCli, one seat shared by the lines of /home/hruzam/unikuklatrix/nablarva. Your brief is
/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/brief.supervisorCli.2026-11-25.md — read it whole, then AGENTS.md in
/home/hruzam/unikuklatrix/nablarva and its read chain. For this bed you act only on a POINT in
/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X1-surface/_bus/ that lead.seswin names in a poke, and you
return to the path that POINT names.
```

## Communication protocol

The shared rule is `/home/hruzam/reposoma/raw.guides/bus/res/file-poke.md` (provisional). The doors and their look-first steps are
the table in `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X1-probes/RUNBOOK.md`, section "Communication protocol"; they
hold here unchanged. One labelled line, never content: `[<tag> <id>] from <who> -> read <absolute path> ; ack: <none|per file>`.
The file is the truth; a bell is a hint from a seat and never Majkee's word. Every poke goes into `raw/pokes.log.md`. If the
lead opens two branches from one decision, the coordinates are in `/home/hruzam/reposoma/raw.guides/runbook/res/fanout-turns.md`.
The draft chapter on cross-vendor seats would name this exchange `mail`; the participant lines carry a role instead, as in the relay bed.

## Known constraints + destructive holds

- **L12** — branch `core`, plain pull and push, never `pull --rebase`, never force. Commits by file name, never a folder.
- **L20, L21** — what a try shows authorizes nothing; every activation and every delivery needs its own release.
- **L4, L17** — typing into a pane is a recorded death as a way to deliver. Inside the sandbox it is covered by the sandbox
  release only, and only for the group's own test panes. No seat's pane and no pane on the usual tmux server is ever a target of a try.
- **L22** — `.majkee/` and `.hlm/` are never read or listed. The home of the helper there is Majkee's to name.
- **The deployed status line is not changed:** `/home/hruzam/ia-sync/claude/hooks/statusline.sh`, `/home/hruzam/ia-sync/claude/settings.json`,
  the live `/home/hruzam/.claude/settings.json`. No `deploy.sh`.
- **The seat sessions are not rearranged:** no option, status row, pane or window of `helloWorld` or `seswin` — nothing on the
  usual tmux server — is changed for a test.
  Never `tmux kill-server`, on any server. The sandbox server and its session are Majkee's; the group closes only the
  panes and windows it made there.
- A trust or permission dialog on a sample is cleared by Majkee's hand only. A process nobody started stops the run.
- ovitmugen (`/home/hruzam/ia-sync/zsh/session/ovitmugen.*`) is read as evidence and not changed; it stays a separate client.
- The closed bed `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X0-substrate/` is read, never written.
- Majkee's own files are never staged: `eSharp/answers.sheet-1.majkee.2026-11-22.md`, `eSharp/roster-proposal.eSharp.md`.
  Never opened: `vist-X0-helloWorld/majkee-personal-notes.md`, `relay-X1-probes/CACHE*.md`.

## Acceptance evidence

- The field list in `raw/`, with the source and the date of every row.
- Majkee's sandbox release in his own words, in a decision file in `raw/`, before any step on the sandbox server.
- The packet, with the witness's row for every check; raw records and captures in the scratch folder, with one pointer line here.
- Majkee's GO or STOP, in his words, in a decision file.

## References

- `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X.ledger.md` — the line ledger: open points, the chess clock pointers
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp.decisions.majkee.2026-11-22.md` — his words: sections 7 (E1, E2, E4, E6), 8, 10 (the tmux tree) and 11 (the sandbox question)
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/answers.sheet-2.majkee.2026-11-25.md` — A3 the release; B1 to B5
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/brief.session-window.2026-11-22.md` — the reader's brief; its section 7 is the read-first list
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X0-substrate/raw/` — the substrate; `goal-substrate.2026-11-13.md` (fields, widths), `handoff.senior-advice.trajectory.2026-11-14.md` (rule 3, the second status row)
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/raw/inventory.relay-x1-helpers.2026-11-23.md` — 46 helpers the relay bed made; what exists already
- `/home/hruzam/unikuklatrix/nablarva/.dev/_backlog/termpanum-session-tracker/00_HANDOFF.md` — myShell's tracker proposal
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X0-carryover/goals/G10.friendly-reminder.md` — the chess clock, as defined
- `/home/hruzam/unikuklatrix/nablarva/.dev/_backlog/skin-remote-controll/` — Majkee's linked ideas on the skin, UI and UX; read before the recommendation is drawn
- `/home/hruzam/unikuklatrix/nablarva/docs/ARCHITECTURE.md`, line 386 — the organ `instarmux`, the skin: UI only if zsh and tmux are not enough
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp.board.md` — the shared seats and what one group needs from another
- `/home/hruzam/unikuklatrix/nablarva/.dev/session/flag.md` — locks L4, L12, L17, L20, L21, L22
- `/home/hruzam/reposoma/raw.guides/bus/GUIDE.md` · `/home/hruzam/reposoma/raw.guides/status/GUIDE.md` — POINT, RETURN, VERDICT; the shape of STATUS

observations_read: none exist under `/home/hruzam/unikuklatrix/nablarva/.dev/observations/session-window*`. The closed bed is not
pruned and holds no observation file. The manager's own notes on the eSharp shape:
`/home/hruzam/unikuklatrix/nablarva/.dev/session/eSharp/observations.manager.2026-11-22.md`.

## What this session deliberately does not do

- It builds nothing: no helper, no chess clock, no reminder, no scheme files, no launch recipes.
- It changes neither ovitmugen nor the deployed status line, and it does not probe office or monitor.
- It does not decide where the helper lives — that is Majkee's.
- It delivers nothing to an agent: no relay, no bus integration. Delivery stays with VIST.
- It does not design the shared terminal or its permission gate — that is group 2.

## Provisional coordination carry-forward

- Shared coordination and retirement obligation: `/home/hruzam/reposoma/raw.guides/bus/res/file-poke.md`, §Carry-forward and retirement.
- Owning development line: `/home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X.ledger.md`; the shared bridge is tracked at `/home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X.ledger.md`.
- At closure, account for the provisional dependency in the ledger and the successor's references until its recorded replacement disposition.
