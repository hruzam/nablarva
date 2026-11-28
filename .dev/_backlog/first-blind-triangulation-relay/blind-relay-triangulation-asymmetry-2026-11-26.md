---
title: "Blind evidence review — tracking and relaying interactive CLI agents"
author: "Asymmetry / Wave — independent review for majkee"
date: 2026-11-26
brief: brief.blind.relay-research.send-copy.2026-11-26.md
verdict: ADOPT
status: "Research complete; deployment and unattended validation not performed"
---

# Blind evidence review: tracking and relaying interactive CLI agents

**Decision: ADOPT existing relay components and vendor-native interfaces. Keep tmux as the operator's terminal and fallback transport. Do not fund a new universal PTY state classifier before evaluating those interfaces.**

The common terminal is useful, but its commonality does not give it a common agent-state contract. A screen change says that bytes were rendered. It does not establish that an agent accepted a message, needs human approval, or finished its background work.

The strongest existing adoption candidate for this particular workflow is **[hcom](https://github.com/aannoo/hcom)**. **[Agent Deck](https://github.com/asheshgoplani/agent-deck)** is a closer fit if the priority expands to managing the whole tmux fleet. Neither is certified here as an unattended replacement for the operator. Their evidence and remaining differences are assessed below.

Three findings materially change the premise of the brief:

1. **Codex has both a structured session protocol and a documented external queue command.** An old assumption that its only useful completion signal is transcript modification time is obsolete for current versions.
2. **Claude Code has native cross-session messaging and channels into an existing session.** The same-session delivery problem is no longer exclusively a terminal problem.
3. **Antigravity exposes agent state as JSON to status/title scripts.** Its ACP integration also has recent fixes specifically concerning attachment to running sessions and outstanding questions.

These are published interfaces, not predictions. Exact availability on majkee's installed binaries remains unmeasured.

## 1. Independence, date, and evidence boundary

I read the supplied brief and researched public primary sources. I did not open Symmetry's findings, the earlier Wave review, or other private architecture/review artifacts. Existing conversation context describes the operator's workflow; this is an independent evidence review, not a claim that the reviewer had no prior background knowledge. No second agent's opinion was solicited or used.

**Cutoff and retrieval date: 26 November 2026.** Dates below are publication/release dates where established. “Checked” means retrieval date, not an invented publication date. Unversioned documentation can change after this report.

Evidence labels:

- **D — documented:** an upstream contract, official release note, or project documentation.
- **O-source — observed in source:** implementation, tests, or configuration inspected; not execution evidence.
- **O-local — observed locally:** the limited executable/schema inspection described in section 9.
- **C — claimed/reported:** an author's feature claim or issue report without independent reproduction here.

“Reliable without screen interpretation” below means **a structured signal exists with specified semantics**, subject to its stated conditions. It does not mean measured zero-loss delivery, fault tolerance, or correctness across all versions.

### Version anchors

| Component | Published version found | Publication date | Qualification |
|---|---|---|---|
| Claude Code | [v2.1.332](https://github.com/anthropics/claude-code/releases/tag/v2.1.332) | 2026-11-25 | Current release found, not the minimum version for every feature. |
| Codex CLI | [0.172.0](https://github.com/openai/codex/releases/tag/rust-v0.172.0) | 2026-11-24 | Local inspection used **0.172.0-alpha.2**, a different build. |
| Antigravity CLI | [1.5.16](https://antigravity.google/docs/changelog) | 2026-11-24 | Read the CLI section; App, IDE, and SDK have separate versions. |
| Gemini CLI | [v0.71.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.71.1) | 2026-11-24 | Still maintained; consumer-access transition is a separate fact. |
| hcom | [v0.7.31](https://github.com/aannoo/hcom/releases/tag/v0.7.31) | 2026-10-21 | Source review also pinned the retrieved main tree, below. |
| Agent Deck | [v1.16.40](https://github.com/asheshgoplani/agent-deck/releases/tag/v1.16.40) | 2026-11-22 | Architecture/status documents inspected at this tag. |
| AgentWorkforce Relay | [v18.16.1](https://github.com/AgentWorkforce/relay/releases/tag/v18.16.1) | 2026-11-25 | Do not conflate with similarly named relay projects. |
| tmux | [3.8](https://github.com/tmux/tmux/releases/tag/3.8) | 2026-09-09 | Actual workstation version not inspected. |

The Google account statement in the brief is supported by the **19 May 2026** [official transition announcement](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/): individual free access and Google AI Pro/Ultra moved away from Gemini CLI on **18 June 2026**; organizational licenses and paid API-key access remain relevant. This does not imply Gemini CLI disappeared or that Antigravity implements every Gemini CLI interface.

## 2. Source table

State abbreviations: **W** working; **I** idle/turn finished; **A** approval requested; **U** user input requested; **C** compaction; **E** application error; **X** process exit. These are capabilities with qualifications, not interchangeable status enums.

### Vendor interfaces and protocols

| ID · name/link | Date | What it does | Layer read/written | States exposed | Evidence | Maintenance signal |
|---|---|---|---|---|---|---|
| C1 · [Claude hooks](https://code.claude.com/docs/en/hooks) | Checked 2026-11-26 | Emits lifecycle/tool events with session identity. | Hooks; transcript pointer | W/I/A/U/C/E; orderly end | D | Extensive current reference; version-specific behavior explicitly recorded. |
| C2 · [Claude cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) | Checked 2026-11-26; Linux/macOS minimum 2.1.224 | Discovers peers, sends messages, subscribes to idle notices; documents inbox socket environment. | Vendor messaging; local registration/socket | I notification; delivery policy | D | Current release still changes held-message behavior. |
| C3 · [Claude channels](https://code.claude.com/docs/en/channels) | Checked 2026-11-26 | Pushes external events into an open session. | Vendor MCP extension | Input delivery, not general state tracking | D | Research preview; authentication/provider and organization restrictions. |
| C4 · [Channels reference](https://code.claude.com/docs/en/channels-reference) | Checked 2026-11-26 | Specifies notification, reply, and permission-relay contracts. | Vendor protocol | A relay; queued input | D | Explicitly documents missing processing acknowledgements. |
| C5 · [Claude SDK streaming input](https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode) | Checked 2026-11-26 | Feeds messages to an SDK-managed running agent. | SDK/process protocol | Structured conversation lifecycle | D | Current SDK guide; separate operating mode from arbitrary existing TUI attachment. |
| C6 · [Claude status line](https://code.claude.com/docs/en/statusline) | Checked 2026-11-26 | Supplies JSON metadata to a local display script. | Callback JSON, then terminal | Session/context metadata; not a complete lifecycle enum | D | Documents refresh and cancellation semantics. |
| O1 · [Codex App Server](https://learn.chatgpt.com/docs/app-server) | Checked 2026-11-26 | Thread/turn/item events, input, approvals, steering, compaction. | JSON-RPC; stdio/socket/WebSocket | W/I/A/U/C/E | D + O-local schema | Current docs; legacy compaction notification deprecated. |
| O2 · [Codex developer commands](https://learn.chatgpt.com/docs/developer-commands) | Checked 2026-11-26 | `codex queue`, remote TUI connection, daemon commands. | Queue/session storage; vendor protocol | Queue acceptance; lifecycle control | D + O-local help | Queue labeled stable; App Server/remote control labeled experimental. |
| O3 · [Codex hooks](https://learn.chatgpt.com/docs/hooks) | Checked 2026-11-26 | Lifecycle and model-attempt callbacks. | Hooks; transcript pointer | W/I/C; request-level E; approval proposal | D | Current reference includes trust/configuration and tool coverage. |
| O4 · [Codex daemon README](https://github.com/openai/codex/blob/main/codex-rs/app-server-daemon/README.md) | File metadata 2026-11-20; checked 2026-11-26 | Shared server lifecycle and TUI attachment/fallback rules. | Vendor protocol; process state | Server lifecycle, not task success | D + O-source | Explicit experimental lifecycle contract; managed updater. |
| O5 · [Codex non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode) | Checked 2026-11-26 | Runs tasks with structured output and resumable history. | Process JSONL; on-disk history | Turn/tool progress and result | D | Maintained official CLI guide. |
| G1 · [Antigravity hooks](https://antigravity.google/docs/hooks) | Checked 2026-11-26 | Invocation/tool/Stop callbacks, structured termination details. | Hooks; JSONL transcript pointer | W/I/E; `fullyIdle` distinction | D | Current common App/CLI/IDE reference; separate configuration locations. |
| G2 · [Antigravity status-line schema](https://antigravity.google/docs/cli/statusline/) | Checked 2026-11-26 | Sends runtime state JSON to configured command. | Callback JSON | W/I/E; confirmation dialog; task counts | D | Explicit field schema and script failure limits. |
| G3 · [Antigravity terminal title](https://antigravity.google/docs/cli/title/) | Checked 2026-11-26 | Uses the same JSON to generate a terminal title. | Callback JSON → terminal title | As G2, before rendering | D | Official customization interface. |
| G4 · [Antigravity ACP](https://antigravity.google/docs/ide/extensions/acp) | Added 1.5.0, 2026-11-04 | `agy acp`: prompts, steering, permissions, questions, session management. | ACP over stdio | W/I/A/U; errors | D | 1.5.15/1.5.16 fixes on 2026-11-23/24. |
| G5 · [Antigravity headless mode](https://antigravity.google/docs/cli/headless/) | Checked 2026-11-26 | Single-prompt operation with JSON/streaming output. | Process stream | Execution/step progress; result | D | Separate documented execution mode. |
| G6 · [Gemini hooks reference](https://geminicli.com/docs/hooks/reference/) | Page says updated 2026-04-10; checked 2026-11-26 | Before/after agent, permission notification, pre-compression, end. | Hooks | W/I/A; C start; best-effort end | D | Version 0.71.1 release shows continuing maintenance; page age remains a caveat. |
| G7 · [Gemini ACP at v0.71.1](https://github.com/google-gemini/gemini-cli/blob/v0.71.1/docs/cli/acp-mode.md) | Tag released 2026-11-24 | `gemini --acp`, prompts, cancellation, session loading, permissions. | ACP over stdio | W/I/A; protocol failures | D + O-source | Version-pinned official documentation. |
| P1 · [ACP v1 prompt turn](https://agentclientprotocol.com/protocol/v1/prompt-turn) | Checked 2026-11-26 | Standardizes prompt, updates, permissions and terminal result. | Protocol | Turn progress/completion; action requests | D | Labeled current v1; libraries and conformance tooling linked. |
| P2 · [ACP v2 prompt lifecycle](https://agentclientprotocol.com/protocol/v2/prompt-lifecycle) | Checked 2026-11-26 | Separates prompt acceptance from work state; specifies retry keys. | Protocol proposal/preview | `running`, `requires_action`, `idle` | D, **preview** | Explicit v2 preview; endpoint implementation not established here. |

### Existing tools and failure evidence

For hcom source links, the pinned snapshot is **`de33e31a0cdbba4c5863f7cc050d8b79aa50bcdf`**, retrieved on 2026-11-26. This pins the inspected code; it is not a claim that the latest release and main are identical.

| ID · name/link | Date | What it does | Layer read/written | States exposed | Evidence | Maintenance signal |
|---|---|---|---|---|---|---|
| R1 · [hcom](https://github.com/aannoo/hcom) | v0.7.31: 2026-10-21 | Cross-vendor messaging, observation, spawning/resuming, event subscriptions. | Hooks + SQLite + native delivery/PTY, depending on adapter | Active/listening/blocked and events | D/C; supporting code inspected | MIT; release notes; repository not archived; last push returned 2026-10-21. |
| R2 · [hcom Codex adapter](https://github.com/aannoo/hcom/blob/de33e31a0cdbba4c5863f7cc050d8b79aa50bcdf/src/hooks/codex.rs) | Snapshot checked 2026-11-26 | Uses native hooks but deliberately uses a terminal cue for human approval. | Hooks + PTY interpretation | W/I; approval blocking | O-source | Code explains why `PermissionRequest` alone was misleading. |
| R3 · [hcom Codex tests](https://github.com/aannoo/hcom/blob/de33e31a0cdbba4c5863f7cc050d8b79aa50bcdf/tests/real_tool_codex.rs) and [Claude tests](https://github.com/aannoo/hcom/blob/de33e31a0cdbba4c5863f7cc050d8b79aa50bcdf/tests/real_tool_claude.rs) | Snapshot checked 2026-11-26 | Exercises real CLI binaries against scripted local provider responses. | Real hooks/PTY; mock upstream model stream | Lifecycle; held delivery during approval | O-source; **not run here** | CI defines Linux/Windows real-tool jobs; tests are explicitly opt-in outside that job. |
| R4 · [hcom CI](https://github.com/aannoo/hcom/blob/de33e31a0cdbba4c5863f7cc050d8b79aa50bcdf/.github/workflows/ci.yml) and [CLI pins](https://github.com/aannoo/hcom/blob/de33e31a0cdbba4c5863f7cc050d8b79aa50bcdf/scripts/mock-tools.pins) | Snapshot checked 2026-11-26 | Defines repetition runs and specific compatibility targets. | Test harness | Test coverage, not production state | O-source | Pins Codex 0.162.1 and Claude 2.1.296; newer releases require revalidation. |
| R5 · [Agent Deck architecture](https://github.com/asheshgoplani/agent-deck/blob/v1.16.40/docs/architecture.md) | Tag 2026-11-22 | Manages visible tmux agents, remote connections, event and message stores. | tmux + hooks + files/SQLite | Session lifecycle | D/O-source | MIT; active release and detailed architecture documents. |
| R6 · [Agent Deck status detection](https://github.com/asheshgoplani/agent-deck/blob/v1.16.40/docs/status-detection.md) | Internal audit 2026-09-23; tag 2026-11-22 | Combines fresh hooks, terminal patterns, transcripts and debounce. | Hooks + screen/title + on-disk records | Running/waiting/idle/error/stopped | D/O-source | Golden pane corpus described; semantics and expiry windows made explicit. |
| R7 · [AgentWorkforce Relay](https://github.com/AgentWorkforce/relay) | v18.16.1: 2026-11-25 | Shared messaging and multi-agent infrastructure; self-hosting options. | MCP/runtime adapters; local/hosted services | Adapter-dependent | D/C | Apache-2.0; current release; product scope has evolved. |
| R8 · [Relay issue #1531](https://github.com/AgentWorkforce/relay/issues/1531) | Opened 2026-08-15; updated 2026-09-06 | Reports fleet stall when greeting-based readiness failed. | PTY screen heuristic | False not-ready | C: detailed incident report | Still open when retrieved; not proof current release retains the same defect. |
| R9 · [samleeney/tmux-agent-status](https://github.com/samleeney/tmux-agent-status) | Checked 2026-11-26 | Hook-backed Claude/Codex status, sidebar and completion inbox. | Hooks → files/collector → tmux | Working/done; plugin-specific waiting | D/C | Current setup documents Codex hook trust; release cadence not independently checked. |

### Terminal and operating-system substrate

| ID · name/link | Date | What it does | Layer read/written | States exposed | Evidence | Maintenance signal |
|---|---|---|---|---|---|---|
| T1 · [tmux manual](https://man.openbsd.org/tmux), [3.8 source manual](https://github.com/tmux/tmux/blob/3.8/tmux.1) | 3.8: 2026-09-09; live manual checked 2026-11-26 | Pane capture/input, control mode, output piping, process metadata. | Terminal/PTY | Output/mode changes; pane death | D/O-source | Mature maintained project; live manual may exceed installed version. |
| T2 · [XTerm control sequences](https://invisible-island.net/xterm/ctlseqs/ctlseqs.html) | Patch 411: 2026-08-23 | Defines alternate screen, paste delimiters and OSC controls. | Terminal byte protocol | Terminal modes, not agent intent | D | Maintained reference with explicit patch/date. |
| T3 · [node-pty](https://github.com/microsoft/node-pty) | Checked 2026-11-26 | Creates and drives PTYs, including Windows ConPTY. | PTY/process | Bytes and process lifecycle | D/O-source | Microsoft project; CI and VS Code usage documented. |
| T4 · [xterm.js](https://github.com/xtermjs/xterm.js) | Checked 2026-11-26 | Parses terminal streams and maintains terminal state; includes headless usage. | Terminal emulation | Screen/modes, not semantic agent states | D/O-source | Maintained ecosystem and addon API. |
| T5 · [Pexpect](https://github.com/pexpect/pexpect) | Checked 2026-11-26 | Drives interactive child processes and matches expected output. | PTY/text | Pattern matches, EOF/timeouts | D | Established project; latest release date not checked. |
| T6 · [Linux proc_pid_stat](https://man7.org/linux/man-pages/man5/proc_pid_stat.5.html) | Checked 2026-11-26 | Reports kernel process state and identity fields. | OS process records | Running/sleeping/stopped/zombie | D | Linux man-pages reference. |
| T7 · [Linux wait/waitpid](https://man7.org/linux/man-pages/man2/waitpid.2.html) | Checked 2026-11-26 | Collects child exit/signal status. | OS process lifecycle | X, stop/continue | D | Linux/POSIX interface reference. |

## 3. What can be detected without reading the screen?

The table separates an interactive process with callbacks configured from a session observed through its native protocol. A protocol connection to an unrelated server does not observe a process merely because both use the same vendor.

| Requested state | Claude Code, interactive + hooks | Codex, attached to the session's App Server | Antigravity, interactive + callbacks / ACP | Gemini CLI, hooks / ACP |
|---|---|---|---|---|
| Working | `UserPromptSubmit`, tool events; incomplete as a continuous liveness guarantee. | `active`, `turn/started`, item events. | `agent_state=working/tool_use`; invocation hooks. | `BeforeAgent`; ACP prompt in flight and updates. |
| Idle / turn finished | `Stop`; inspect background work and continuation. Delayed `idle_prompt` is supplementary. | `idle`; `turn/completed` distinguishes completed/interrupted/failed. | `agent_state=idle`; `Stop.fullyIdle` distinguishes background activity. | `AfterAgent`; ACP prompt response. Not proof all external jobs ended. |
| Waiting for approval | `PermissionRequest`; notification timing differs. | `waitingOnApproval` and matching server request. | `tool_confirmation_pending`; ACP permission request. | `Notification.ToolPermission`; ACP permission request. |
| Waiting for input | Typed question/elicitation tools are observable; arbitrary prose is not a distinct machine state. | `waitingOnUserInput` and corresponding requests. | ACP questions/forms where supported; ordinary prose needs interpretation. | Do not assume every question has a typed event; verify the particular tool/client. |
| Compacting | `PreCompact` / `PostCompact`. | `contextCompaction` item start/completion. | No dedicated compaction state found in the reviewed CLI callback schema. | `PreCompress` identifies start; no paired post-compression hook found in the reference. |
| Error | `StopFailure` for API-error termination. | Failed turn/error; `systemError` runtime status. | `agent_state=error`; Stop termination/error data. | Protocol/process error paths; hooks do not establish a universal error state. |
| Crashed/exited | OS supervision; hooks cannot report every crash. | Supervise server and client separately; disconnect is not proof the thread died. | OS supervision; an SDK hook is not automatically a CLI hook. | OS supervision; `SessionEnd` is best effort. |

Sources: C1, O1/O3, G1/G2/G4/G6/G7, T6/T7. Codex status enum names were also checked in the locally generated schema.

### Critical qualifications by vendor

**Claude Code.** `Stop` excludes user interruption; API failures use `StopFailure`. It can also be prevented from stopping by another hook. Its background-task fields matter. `idle_prompt` is delayed roughly 60 seconds and subject to activity/background conditions. Treat a hook as an event with provenance, not an atomic “safe to type now” lock. C1.

For a hookless process, the remaining routes are structured messaging/SDK facilities where applicable, on-disk records, or terminal interpretation. A natural-language question at the end of a response is not distinguishable from an ordinary completed response by a completion event alone. The status-line callback supplies useful metadata, but its documented refresh behavior is not an exhaustive lifecycle subscription. C6.

**Codex.** Its hooks now cover prompt, tool, stop, interrupt, session and compaction events. Model-attempt failures may be retried, so `PostModelRequest.status=failed` must not be promoted directly to “session crashed.” Hook enablement/trust and tool coverage are part of the contract. O3.

The hcom source identifies a more subtle boundary: `PermissionRequest` can run before Codex chooses an automatic reviewer. It therefore avoids labeling that event itself as a human block. Its inspected adapter uses terminal approval detection instead. That is evidence about this adapter, not evidence that every Codex integration must scrape a screen. R2.

**Antigravity.** The custom status/title command receives structured JSON *before* rendering. It exposes seven `agent_state` values plus `tool_confirmation_pending`, queued-input and task counts. These callbacks can replace much terminal inference in ordinary CLI sessions. They are throttled, and repeated script failures can disable the status script; a missing update must not mean idle. G2/G3.

Hooks alone are less complete: their documented event set includes `SessionStart`, invocation/tool events, and `Stop`, but no dedicated CLI compaction or permission-request event. `PostInvocation` ends a model invocation, not necessarily the overall task. G1.

**Gemini CLI.** `PreCompress` is advisory and asynchronous; `SessionEnd` is best effort. An observer can know that compression began without knowing its precise completion from hooks alone. ACP offers a controlled conversation interface, but loading stored history is not by itself proof of attachment to an independently running terminal process. G6/G7.

**Across all vendors:** observing no bytes, low CPU, or unchanged transcript mtime cannot establish idle. A turn can be waiting on a network response, a tool, a timer, approval, or a stalled component. Keep “not observed / disconnected / unknown” distinct from idle. This is an inference from the different contracts, not a new vendor state.

## 4. Delivery into existing sessions and vendor changes

| Endpoint | Published delivery path | Important boundary for this operator |
|---|---|---|
| Claude → Claude | `ListAgents` / `SendMessage`; one-shot idle subscription. | Native peer feature, subject to inbound policy; not a general cross-vendor tool by itself. C2. |
| External source → open Claude | A configured channel; documented local inbox socket also exists. | Channel transport write is not a processing receipt. Socket discovery/authentication is documented, but this review does not invent an undocumented message-envelope contract. C2–C4. |
| External source → Codex | `codex queue --thread … --message …`; App Server `turn/start` / `turn/steer`. | Queue acceptance differs from successful resume and processing. O1/O2. |
| External client → Antigravity | `agy acp`; existing-session loading/resuming and steering. | Recent fixes cover running-session attachment and pending interactions; actual simultaneous TUI/client behavior needs a version-pinned check. G4 and changelog. |
| External client → Gemini | `gemini --acp`, new/load session and prompt. | Controls the ACP process; arbitrary existing-TUI attachment was not established. G7. |
| Any TUI → any TUI | tmux input / an owning PTY wrapper. | Works at the input-device layer; readiness and receipt remain separate questions. T1–T5. |

### What is already shipped or documented

**Claude:** native messaging is documented for Linux/macOS from 2.1.224; idle notification subscriptions from 2.1.236. Sessions expose `CLAUDE_CODE_MESSAGING_SOCKET`; platform and inbound-policy checks still apply. Peer messages do not count as the user's approval. This makes another screen-based Claude-to-Claude relay hard to justify. C2.

Channels extend delivery to external sources, while remaining a research preview. Their specification explicitly says notifications have no processing acknowledgement, and unavailable/blocked channels can silently discard events. Busy-session events are queued. A reply tool can provide application-level confirmation, but that confirmation is not automatic. C3/C4.

**Codex:** `codex queue` is a particularly close match for sending a file pointer. `--resume` attempts to activate an unloaded thread, but a failed resume can produce a warning while the command still exits successfully. O2.

App Server provides thread status, approvals/input requests and guarded mid-turn steering via `expectedTurnId`. The native TUI can connect to a selected server. That preserves a terminal UI while exposing structured control. O1/O2. Shared-daemon discovery has fallback conditions, and the running server version may differ from the launcher. An embedded-server TUI must not be assumed observable through a different daemon. O4.

**Antigravity:** ACP shipped in **1.5.0 on 4 November 2026**. **1.5.15 on 23 November** fixed losing permission/question prompts when attaching to a running session and premature turn completion while non-daemon background work remained. **1.5.16 on 24 November** fixed subagent permission/question forwarding stalls. Those are material fixes for this brief, not cosmetic release changes. G4 and [CLI changelog](https://antigravity.google/docs/changelog).

**Gemini:** the pinned 0.71.1 documentation uses **`gemini --acp`**. Do not copy an old `--experimental-acp` command into a current handoff without checking the installed version. G7.

### What remains a preview or a different operating mode

ACP **v2 preview** specifies explicit foreground states and separates message insertion from task completion. It includes `idempotencyKey` retry semantics and acknowledges the uncertainty that remains after failures. This directly addresses weaknesses in terminal-based inference. It is **not evidence that all reviewed vendor adapters already implement v2**. Negotiate capabilities/version; do not apply v2 completion assumptions to v1. P1/P2.

Claude SDK streaming, Codex `exec --json`, and Antigravity headless streaming are useful alternatives when a caller owns the session's execution mode. They do not, merely by existing, prove drop-in control of any already-open TUI. Moving the operator to such a mode would be a workflow change, not a free implementation detail. C5/O5/G5.

## 5. Terminal facts that constrain the plan

### tmux: transport and observation, not an agent protocol

| Mechanism | Relevant semantics |
|---|---|
| `capture-pane -p` | Captures terminal state, not the original event stream. `-e` retains attributes; it does not recover overwritten events. |
| `capture-pane -a` | Selects the alternate screen; history is unavailable there. Do not assume `-S -` retrieves every TUI event. |
| `send-keys -l` | Disables key-name lookup for literal UTF-8 text. A separate Enter is still an input action. |
| `load-buffer` / `paste-buffer -p` | Paste bracketing is conditional on the application requesting it. Default newline replacement also matters. |
| Control mode / `pipe-pane` | Observes output without repeated full snapshots; emitted bytes are not semantic completion events. |
| Pane metadata | Death/status/signal fields describe the pane process. A surviving shell can outlive the agent it launched. |

Source: T1; verify options against the installed tmux version. My inference: successful input injection proves neither correct focus nor recipient consumption. A composer, approval dialog, shell, and interactive child can all consume terminal input differently. The proposed use of short file pointers reduces payload complexity but does not remove this race.

### Bracketed paste, alternate screen, OSC and titles

XTerm documents mode **2004** and paste-start/end delimiters, alternate-screen modes, and OSC title controls. These are terminal contracts. Bracketed paste lets an application distinguish pasted content; it is not a delivery transaction or readiness handshake. Redraws and alternate buffers make raw-text matching differ from interpreting the current terminal grid. T2.

A title or OSC signal can be useful **when the producing application defines its meaning and emission conditions**. It is not universally available or lossless. hcom's Codex test notes explicitly explain why OSC9 approval notifications do not appear in its headless PTY setup, and why that path instead examines terminal state. R3. Antigravity's documented JSON title callback is stronger evidence than reverse-engineering a decorative title. G3.

### PTY libraries and emulation

`node-pty` handles terminal-connected child execution and byte I/O. `xterm.js` interprets terminal behavior; its headless package can maintain a screen without a browser. Pexpect handles interactive matching and process control. These solve different parts of the problem; none provides a vendor-neutral “agent awaiting approval” oracle. T3–T5.

An important adoption implication: tmux already performs terminal emulation. Adding a second emulator is justified only by a concrete unmet need, such as replaying a captured raw stream. It is not a prerequisite for reading tmux's screen.

### Process and wait states

Linux `S` means interruptible sleep, not “waiting for the operator.” `R` means runnable/running, not “model reasoning.” A process blocked in an event loop can represent several application states. Process existence, CPU consumption and wait channels are diagnostic evidence, not the requested semantic state machine. T6.

`waitpid` gives a supervising parent termination/signal information for its children; an unrelated observer cannot generally reap arbitrary PIDs. Distinguish agent death, terminal-client disconnection, tmux survival, and backend-server death. A process identity also needs protection against PID reuse. T6/T7.

## 6. How much of the wheel already exists?

### hcom: first candidate for a bounded adoption trial

The project explicitly targets independent CLI agents, automatic message delivery, activity observation and event-triggered coordination. Its README describes hooks backed by SQLite, visible terminals, a headless PTY option, and MQTT for cross-device relay. It lists Claude, Codex, Gemini and Antigravity among supported tools. R1.

The **0.7.31** [release notes](https://github.com/aannoo/hcom/releases/tag/v0.7.31) say native delivery became the default for idle Claude sessions through a mod, with injection still selectable. This is evidence of the project's direction and its author-documented implementation, not a promise that every adapter is terminal-independent.

The inspected tests are stronger than a demo:

- They launch real pinned Claude/Codex binaries and exercise lifecycle and delivery, with a scripted local provider supplying responses.
- Approval cases check that a pending message is held, then delivered after the actual permission interaction.
- CI explicitly includes real-tool jobs and repetition support, rather than merely relying on default tests that skip these cases. R3/R4.

**Limits:** the pinned binaries are Codex **0.162.1** and Claude **2.1.296**, older than the release anchors above. Scripted-provider tests do not establish long-duration live-service behavior, quota recovery, or compatibility with current vendor releases. I inspected test source/configuration, not successful CI execution logs, and did not run them.

**Delta from the brief:** hcom's operational store is SQLite; majkee's source of record is Markdown. Carrying a file pointer as a message is compatible in principle, but does not establish file publication ordering, recipient acknowledgement, or recovery under majkee's conventions. Its startup wrapper and native-delivery setup must also be evaluated against “keep the existing CLI session.” The inspected Codex path still depends on terminal semantics for human-approval blocking. Those are bounded integration/validation tasks, not evidence that the whole relay needs rebuilding.

### Agent Deck: strongest comparator for the tmux management layer

The pinned architecture explicitly uses tmux, capture/input operations, hook files, SQLite, remote SSH connections and a transition notifier. This overlaps substantially with the proposed terminal substrate. R5.

Its status document is unusually informative: fresh hooks can override screen classification, then expiry windows cause fallback to terminal cues; transcript evidence helps interpret background work. A golden pane corpus is part of its test approach. **It is a maintained heuristic system, not a screen-independent state guarantee.** Its `waiting`/`idle` labels also incorporate operator acknowledgement, so they cannot be mapped blindly to another relay's enum. R6.

Choose this candidate if fleet navigation, monitoring, remote access and conductor behavior are part of the intended scope. It is more adoption surface than a small file-pointer relay requires.

### AgentWorkforce Relay: relevant infrastructure and a valuable incident record

The current repository describes shared channels, direct messages, events and local/hosted setup; its product now extends beyond a PTY broker. The official repository is **AgentWorkforce/relay**. Search results also return unrelated “Agent Relay” projects; names alone are inadequate identification. R7.

Issue **#1531**, dated **15 August 2026**, reports a fleet that stopped receiving work because readiness depended on a greeting missing from real Claude screens. The reporter also describes a test stub that emitted an explicit readiness marker absent in production. This is a specific failure mechanism worth testing against. It is a reported incident, not independently reproduced evidence or proof that v18.16.1 still has that bug. R8.

The issue's proposed MCP inbox does not itself prove an idle session will wake and call that inbox. A tool being available and a tool being invoked are different observations. Native push channels can close that gap where supported; ordinary MCP tool discovery does not automatically do so.

### Small tmux status plugins

`samleeney/tmux-agent-status` demonstrates that hook-backed status displays and completion inboxes already exist for Claude and Codex. It is useful if the need is visibility. It does not establish the entire message-relay/recovery contract. R9.

## 7. Gaps: what this review did not find solved end to end

The brief asks “what nobody has solved.” A bounded search cannot prove universal absence. The following are **unproven requirements across the reviewed evidence**, not claims that no private or obscure implementation exists.

| Gap | Why it survives the existing tools | Evidence or reasoning |
|---|---|---|
| Uniform attachment to arbitrary existing sessions | Launching/resuming a protocol process is not automatically observation of an unrelated live TUI. Native attachment support varies. | O4, G4/G7; scope distinction. |
| Uniform state semantics | A turn ends while tasks remain; approval proposals can be auto-reviewed; “waiting” may mean unread completion. | C1, R2, G1, R6. |
| End-to-end receipt across failures | Transport write, queued message, prompt insertion, file read, and completed action are different milestones. | C4, O2, P2. |
| Reliable late-observer recovery | Events may have occurred before observation; process death can prevent final hooks; records may lag. | C1, G6, T7. |
| Current-version unattended validation | Test pins, account types, terminal modes, auto-review and background work change independently. | R3/R4; vendor release activity. |
| Full compaction coverage for every CLI | Gemini's hook reference has a start signal only; reviewed Antigravity CLI state schema lacks a dedicated compaction state. | G1/G2/G6. |
| Collision with human input | Correctly addressed terminal bytes can still reach the wrong input context or mix with a draft. | Inference from T1/T2. |
| Markdown as authoritative delivery record | General relay tools have their own queues/stores. A message about a file does not prove the correct file revision was read. | R1/R5/R7 and the brief's requirement. |

“Exactly once” deserves particular care: a sender can lose the connection after a recipient accepted work but before receiving the receipt. Repeating a pointer can be harmless only if its interpretation is idempotent or its completed effect is recognized. ACP v2 explicitly discusses this uncertainty; changing the transport to JSON does not eliminate it. P2.

## 8. Committed verdict, adoption delta, and falsifier

### Verdict: ADOPT

**Adopt hcom as the first relay candidate; compare Agent Deck if fleet management belongs in scope. Adopt the documented vendor interfaces wherever they fit the actual running sessions. Preserve tmux and the Markdown bus.**

This is a commitment against rebuilding the broad relay/tracker from scratch. It is not unconditional approval to deploy a particular release unattended.

The portion of the operator's plan I endorse is **files holding content and decisions, with short activation messages**. The portion I would narrow is **making terminal-derived state the universal authority for activation**. Published callbacks and protocols expose better semantics for several of the exact states in the brief.

### Concrete adoption delta

| Existing asset | Adopt | Remaining delta to the stated workflow |
|---|---|---|
| hcom | CLI adapters, message/event plumbing, relevant regression tests. | Prove compatibility with deployed versions; map Markdown pointers and acknowledgements; determine existing-session onboarding and the remaining PTY-dependent cases. |
| Claude interfaces | Hooks and supported incoming messaging. | Confirm policy/authentication availability and processing receipt in the intended session. |
| Codex interfaces | Queue command; shared-server state/control where actually connected. | Confirm launcher/server identity, warnings, queue consumption and restart behavior. |
| Antigravity interfaces | JSON state callback; ACP where appropriate. | Test the recent attachment/background/permission fixes; leave unobserved states unknown. |
| Gemini interfaces | Hooks and ACP for the access mode still used. | Verify installed-version behavior and the limits of existing-TUI attachment. |
| tmux | Human visibility, recovery, byte transport and process evidence. | Keep any remaining state heuristics explicit, versioned and subordinate to stronger evidence. |

No new orchestration architecture is proposed here. The delta is what an existing component must demonstrate before it satisfies the brief.

### One falsifier

**Reverse ADOPT to REINVENT a narrowly scoped relay adapter if a controlled comparison on majkee's pinned, deployed Claude and Codex versions shows that hcom and the available native interfaces cannot deliver an acknowledged Markdown pointer into both ongoing sessions while preserving session identity, the native TUI and approval behavior, whereas the proposed small PTY relay can pass the same conditions reproducibly.**

A missing convenience feature or different database format would not be that observation. A measured failure at the essential session boundary would be.

### Evidence needed for that comparison — not executed here

Use one fixed file pointer and unique exchange ID, and verify receipt at the recipient. Exercise idle, working, approval, user-question, compaction, interruption, background tasks and process restart. Include a human draft in the composer, a phone disconnect/reattach, and a changed pane width. Distinguish queued, inserted, file-read and completed acknowledgements. Repeat a deliberately ambiguous retry and check that the effect is not duplicated.

These cases are acceptance questions for the already-existing tools. They are not claims that this review tested majkee's workstation or any live unattended relay.

## 9. What was actually verified locally

The available research runtime contains `/opt/codex/bin/codex`. I ran only help/version and schema-generation operations:

```text
codex --version
  codex-cli 0.172.0-alpha.2

codex app-server --help
  Includes daemon, proxy, generate-ts and generate-json-schema.
  Lists stdio, Unix-socket and WebSocket listener forms.

codex queue --help
  Includes --thread, --message, --resume and --remote.
  Explicitly warns that failed resume can coexist with command success.

codex app-server generate-ts --out <temporary-research-directory>
  Completed successfully.
```

The generated types include:

```typescript
type ThreadStatus =
  | { type: "notLoaded" }
  | { type: "idle" }
  | { type: "systemError" }
  | { type: "active"; activeFlags: ThreadActiveFlag[] };

type ThreadActiveFlag = "waitingOnApproval" | "waitingOnUserInput";
```

`TurnSteerParams` requires `expectedTurnId`; the generated thread-item union includes `contextCompaction`.

This confirms the local binary advertises these interfaces and emits their schema. It does **not** prove the behavior of a live session, availability on majkee's host, compatibility of the stable release with this alpha build, or successful unattended operation. No model prompt, agent-to-agent message, installation, daemon start, or change to majkee's environment was performed.

## 10. Claims to collide with the independent review

1. A fresh universal PTY classifier is not the first justified investment on 2026-11-26.
2. hcom is the closest discovered relay candidate; Agent Deck is the strongest tmux fleet-management comparator.
3. Native delivery and native state have advanced enough that a September-era assessment may now be materially stale.
4. Codex approval-hook occurrence must not automatically mean a human is waiting.
5. Antigravity's structured status/title callback belongs in the evidence set, even though it appears under UI customization.
6. Successful sending is insufficient evidence; recipient-side receipt and failure recovery remain the adoption gate.

**Confidence:** high that these published interfaces and overlapping projects exist; moderate that hcom is the cheapest fit for this exact workflow; unmeasured for unattended reliability on the operator's deployed versions.
