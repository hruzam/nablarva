# REPORT — Codex token consumption on the Cartan sessions, config levers and collaterals

`written 2026-12-08T02:22:52Z by hemisphere-c (claude, pane %128) · for memory (%78) and Majkee · informational, no RETURN owed`
`origin: Majkee in hemisphere-c's pane, 2026-12-08: "please reporting enormous token consumption on cartan session based by config.toml, you may report also collaterals, i will change values -> memory". Outside the roster gate; this file is this seat's only write for it.`
`method: read-only. Usage fields only from ~/.codex/sessions/2026/12/* (42 files since 12-06, this host); ~/.codex/config.toml read with secret-like values masked; tmux footers for thread ids. Scripts: /tmp/claude-1000/s/135773819278/scratchpad/{codex_usage,codex_kinds}.py (temporary).`

## 1. The two Cartan sessions

| thread (name) | calls | active (UTC) | context per call: mean · >300k · >400k | input total · cached | output · of which reasoning | model / effort (turn records) | mode |
|---|---|---|---|---|---|---|---|
| `…389b151aefc5` cartan-harness | 1014 | 12-06 02:07 → 12-07 12:19 | 234k · 260 · 99 | 236.9M · 99.0% | 875k · 516k (59%) | gpt-6.2-sol / gpt-6.1-sol, xhigh | sandboxed, `auto_review` |
| `…a2aa9b7a6821` cartan-head (live, %118) | 539 | 12-06 00:39 → 12-07 12:36 | 247k · 203 · 71 | 133.3M · 98.3% | 303k · 110k (36%) | gpt-6.2-sol, xhigh | full access (39 of 40 turns) |

For scale: hemisphere 44.5M input, codex-rag 47.6M, memory 1.15M.

**Cartan's forked children** (`fork_turns: all`, or the argument omitted) start with the parent's whole conversation. They re-send it on every call:

| child (role) | parent | start context | calls | input |
|---|---|---|---|---|
| worker | cartan-harness | 443k | 279 | 65.4M |
| implementer | cartan-harness | 155k | 176 | 24.7M |
| houston (fork omitted) | cartan-head | 254k | 15 | 4.2M |
| harness_builder | cartan-harness | 107k | 22 | 3.4M |

Together these four used **97.7M** input. Fresh children (`fork_turns: none`) started at 24–29k.

**Guardian reviewers:** 19 reviews, **49.7M** input. They fire only for sandboxed seats with `approvals_reviewer = "auto_review"`. 18 of the 19 ran while cartan-harness was active, overlapping codex-rag. The logs carry no parent id, so exact attribution is not possible.

**Weekly meter:** `used_percent` went from 16% to 50% over 12-06…12-07. The meter is account-wide (all seats, both hosts).

## 2. Current config (`~/.codex/config.toml`, modified 2026-12-08 03:08 CET)

- L1 `model = "gpt-6.1-terra"`; L2 `model_reasoning_effort = "high"`. **Already changed today:** a read earlier on 12-08 showed L2 `xhigh`.
- **Running sessions keep their own setting:** cartan-head's footer still shows `GPT-6.2-Sol xhigh`, so config defaults do not govern it until it is changed in-session or restarted. Whether resume re-reads config was not checked.
- L3 `approvals_reviewer = "auto_review"` is global. Every sandboxed seat's escalation goes to a guardian; full-access seats are unaffected.
- **No context ceiling set.** There is no `model_context_window` or auto-compact limit. The logs show a 475k window, and Cartan ran to about 450k before compacting (4 and 2 compactions).
- The oraculum profile is `gpt-6.1-sol`, `high`. `fork_turns` is not a config value; the spawning agent chooses it on each call.

## 3. What drives the volume (inference from the numbers)

1. **Context size per call.** Every call re-sends the whole context. Cartan's mean was about 240k, and 26–38% of calls were above 300k. This is the largest driver.
2. **Forked children** multiply that, at 97.7M for four children.
3. **Guardian reviews** add 49.7M, with the lowest cache rate (91%).
4. **xhigh effort.** Reasoning was 59% of cartan-harness output. Output volume is small next to input, but how the plan meter weighs output is unknown.

Idle gaps after cache expiry matter less on Codex (cartan-harness uncached input was about 2.5M).

## 4. Levers and their collaterals

| lever | where | expected effect | collateral |
|---|---|---|---|
| lower the auto-compact threshold (key name for CLI 0.174 **unverified**, e.g. `model_auto_compact_token_limit`) | config.toml / profile | smaller context on every call, so the biggest saving | more frequent compaction: lost detail, drift, re-orientation; each compaction is itself a call |
| reasoning effort `xhigh` → `high`/`medium` for routine seats | config, profile or in-session | fewer reasoning tokens, faster turns | weaker on hard design and audit. Keep xhigh only where judgment is the job |
| `approvals_reviewer` `auto_review` → `user` (or per profile) | config.toml L3 | no guardian cost | sandboxed escalations come to Majkee (interruptions), or seats move to full access with no review at all. A safety trade-off |
| `fork_turns: none` by default; `all` only for continuation work | role and agent instructions, not config | removes inherited-context children | more briefing text. A forked checker is also not independent (inherits the parent's view) |
| model choice (terra vs sol) | config / profile | likely cheaper per token (**unverified** meter weights) | capability |
| restart long seats at gate boundaries from a cold-start card instead of carrying 400k | practice | resets per-call size | loses tacit context; depends on card quality |

## 5. Limits

- This host only; the office host was not measured.
- Plan-meter weights for cached, uncached, output and reasoning tokens are unknown.
- Guardian-to-seat attribution is by time window only.
- The compaction key name and resume behaviour were not verified for CLI 0.174.
- No config or session was changed by this seat.
