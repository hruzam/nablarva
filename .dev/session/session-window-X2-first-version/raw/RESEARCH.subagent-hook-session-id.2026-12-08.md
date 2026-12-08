# Subagent hook input: session_id / agent_id / event set
Date: 2026-12-08 · Installed Claude Code: 2.1.339 · Researcher: @Epoch · Method: live fetch of official docs; no Claude Code run, no transcript or ~/.claude read.

## The four answers

1. **session_id of a subagent's tool hooks: NOT DOCUMENTED.** The hooks reference gives only "`session_id` | Current session identifier" in the common input fields table, with no subagent exception, and it never says a subagent gets its own id.
   Its wording is that PreToolUse/PostToolUse "fire the same configured hooks as in the main conversation" for subagent tool calls. This is the only support for "parent id", and it is an inference, not a statement.
   Source: https://code.claude.com/docs/en/hooks (fetched 2026-12-08). Confidence: L-M. Probe empirically before relying on it.

2. **Marker fields: YES, `agent_id` and `agent_type`, as common input fields. Version of introduction: NOT FOUND.**
   - Docs quote: "`agent_id` and `agent_type` tell your script which agent a hook fired in, such as a subagent, an in-process teammate, or the agent you chose with `--agent`."
   - Docs quote: "When a subagent calls a tool, tool events such as `PreToolUse` and `PostToolUse` fire the same configured hooks as in the main conversation, and the input carries the `agent_id` and `agent_type` common input fields that identify the subagent."
   - `agent_id` is the "Unique identifier for the subagent or in-process teammate the hook fires in".
   - `agent_type` is the agent name, "Present when the session uses `--agent` or the hook fires inside a subagent"; the subagent's type takes precedence over `--agent`.
   - Corollary: the main session has no `agent_id`, and `agent_type` appears there only under `--agent`.
   - Not verified: PermissionRequest was not read in the sections reached. It is a tool event, so the same fields are plausible, but this is inferred.
   - Version: the visible changelog (2.1.334 to 2.1.339) has no entry for it. A third-party report (GitHub issue on claude-code, seen only as a search snippet) says subagent PreToolUse stdin carried `agent_type` on 2.1.92. So the fields are at least that old, so well before 2.1.339.
   Sources: hooks reference above; https://code.claude.com/docs/en/changelog (only the first ~100k chars read); search snippet at https://claudeissues.com/issue/56168-stabilize-and-version-agent-type-agent-id-in-tool-event-hook-stdin (unfetchable, DNS failure). Confidence: H that fields exist now; L for the version.

3. **Event set for subagents.**
   - Docs say a subagent's frontmatter `Stop` hook "is converted to `SubagentStop`, the event it fires when a subagent completes" (hooks reference; https://code.claude.com/docs/en/sub-agents). Project-level `SubagentStart`/`SubagentStop` in settings.json can filter by agent name.
   - Not documented in the parts I could read: whether a user-level `Stop` also fires when a subagent finishes. The doc's wording implies SubagentStop is the subagent-completion event.
   - UserPromptSubmit: the docs say it also fires "when a background subagent reports back to the session that started it". That is the parent session receiving the result. Whether it fires for the subagent's own prompt is not stated.
   Confidence: M for SubagentStop; L for Stop and UserPromptSubmit on the subagent's own turn.

4. **Forked subagent (`subagent_type: "fork"`): no documented difference.** The subagents page says a fork inherits the parent conversation and tool pool, and fork mode is on by default in interactive sessions (`CLAUDE_CODE_FORK_SUBAGENT=0` disables it). It says nothing about hook input or session_id for forks.
   Changelog 2.1.336: "Fixed a forked subagent being unable to read web pages after it loaded the `claude-api` skill". It is unrelated to hooks.
   Sources: https://code.claude.com/docs/en/sub-agents; changelog. Confidence: M that no difference is documented; L on actual behavior.

## What is not documented (or not reached)
- Whether a subagent's tool events carry the parent's session_id or a new one. Neither the hooks reference nor the subagents page was seen to say.
- The SubagentStart/SubagentStop/Stop sections of the hooks reference (page is ~300k chars). I fetched them but the output was persisted into ~/.claude and I did not read it, per your rule. Whoever may read it can grep for `SubagentStop` in the page, or fetch https://code.claude.com/docs/en/hooks.md directly.
- The release that added agent_id/agent_type; the changelog beyond 2.1.334 was not read.
- Whether PermissionRequest carries the fields.

## Recommendation for the glue
Do not infer from docs. Treat `agent_id` presence as the subagent marker and ignore session_id changes on events that carry `agent_id` (do not pin or flip identity from them). Pin identity from events without `agent_id`. This is safe whichever way session_id behaves. A one-time probe (a hook logging session_id + agent_id during one Agent-tool call) would settle question 1 and cost nothing.

Sections to refresh: [hooks reference: common input fields, SubagentStart/SubagentStop/Stop; changelog: version that added agent_id/agent_type]
