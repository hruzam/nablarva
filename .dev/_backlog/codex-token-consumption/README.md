# Codex token consumption — follow-up

Source: `.dev/session/team-X2-roster/raw/REPORT.codex-token-consumption.hemisphere-c.2026-12-08.md` (hemisphere-c's read-only investigation). Its session-bed path may be pruned; preserve or promote evidence before that happens if this issue remains open.

## Reported observations

- On this host, the report attributes 49.7M input tokens to 19 automatic reviews; their parent seats could not be established from the records. It reports 97.7M input tokens for four children inheriting parent context, and 236.9M for cartan-harness. Most main-thread input was cached. These are reported token totals, not verified shares of the account usage meter or cost.
- The account-wide weekly meter moved from 16% to 50% over December 6–7; the report did not measure the office host or establish causal attribution.
- The global config had already changed to gpt-6.1-terra and high reasoning; running sessions may retain prior model and effort settings. Resume behavior was not verified.

## Project configuration action

The project `.codex/config.toml` sets `approvals_reviewer = "user"`. Eligible approval requests route to Majkee instead of the automatic reviewer, avoiding those reviewer calls when the setting is effective. Sandbox and approval policy remain governed by their existing settings; manual prompts may interrupt work. Verify behavior in a new session and check resumed sessions separately. The briefly installed full-access configuration was removed after Majkee clarified the goal.

## Remaining work

- Measure usage with a reproducible time window across both hosts. Distinguish cached and uncached input, output/reasoning, reviewer calls and plan-meter changes. Establish actual reviewer-to-thread attribution where possible; avoid assuming token totals equal meter cost.
- Test supported auto-compaction settings against installed CLI and observe continuity, reorientation, invocation cost and any savings before choosing a threshold. The report's suggested key was not verified.
- Evaluate fresh children with bounded briefs versus inherited-context forks, including quality and independence; `fork_turns` is chosen per spawn rather than a global configuration value.
- Consider restarting long seats at gate boundaries with a valid continuity handoff. Compare information lost and re-entry cost.
- Measure reasoning-effort and model changes on comparable work, including task quality; the plan meter's weighting was not established.
- Check whether changed project settings take effect on new, resumed and already-running sessions, separately. Review project and per-session security boundaries with the operator.
