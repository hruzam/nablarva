# Codex record fixtures

Two kinds live here.

**termbrana's four fixtures** (`codex-0.166.synthetic.jsonl`, `codex-approval.synthetic.jsonl`,
`codex-native-0.167.jsonl`, `codex-native-source-derived.jsonl`). They were copied byte for byte from commit 91ce741,
`.dev/session/termbrana-M0-markdown-test/implementation/termbrana/fixtures/` (POINT 03, part B1). They are synthetic or
source-derived test fixtures, not a capture of T1. They are shape checks only: the reader accepts real-looking shapes,
including a cut-off final line. **No event name is fixed from them.**

**The first real T1 record** (`codex-native-0.172.t1-run2.jsonl`, the section below). The event names in
`relaytest/verdict.py`, `T1_EVENTS`, **are pinned from it** (POINT 16). The only exception is the two older tool-call
pairs kept by the head's word. One of them, `exec_command_begin`, also occurs in termbrana's 0.166 synthetic
fixture, but it is not pinned from there.

## codex-native-0.172.t1-run2.jsonl — the first real T1 record (POINT 16, 2026-11-30)

The session record of witnessed T1 run 2 (`20261130T020601Z-6376d498`, tool `d661303`, codex-cli 0.172.0,
gpt-6-luna), copied from the sandbox-only login
(`.codex/sessions/2026/11/30/rollout-2026-11-30T03-07-21-01a22a34-edee-7ca2-a1cd-2acc6c2114e7.jsonl`, sha256
`a5ee653e6d2aa62cf340efd0ac1148754b92bfdf2ce8bca3814b9e3749d09dc3`, unchanged) and scrubbed. `T1_EVENTS` is pinned from it.
All 39 lines are kept in order, with their types, roles, the pointer, both tool calls and outputs, both `task_complete`
records and every token entry. Scrubbed: `creator_user_id`, `creator_account_id`; the `rate_limits` block of each
`token_count` (plan type, credits, limits); response, message, item, client and call ids (`id`, `message_id`,
`revision`, `response_id`, `client_id`, `call_id`), mapped one to one, so a call still meets its output. Shortened:
the long texts of `session_meta`, developer messages, `additional_tools` (names only), `world_state` (its connector
list replaced), `turn_context` and `thread_settings_applied`. Kept: thread, session and turn ids, paths, timestamps.
