# RUNBOOK (DRAFT) · documentation-X2-normalisation

`draft by claude-seniorDev from raw/WORKFLOW.md (merged with Cartan) · the head adopts it as ../RUNBOOK.md and writes ../STATUS.md`

```yaml
goal: Normalise Nablarva's entry routes and documentation pointers so a seat reaches owner, evidence and first safe action with less reading.
gate: Majkee records GO or STOP on the independently reviewed X2 packet. GO requires both named routes to reach the
  correct owner, evidence and first safe action; fewer measured project bytes across both routes in each tested runtime;
  a recorded disposition for each verified in-scope finding; and a reviewable disposition for K6.
participant_0:
- flight
- brand: claude
  model: fable
  host: home
  role: head and STATUS owner; orchestrates its subagents (roster task roles)
participant_1:
- codex-flight
- brand: codex
  host: home
  role: buddy; executes the cycles and can carry the head's work from this RUNBOOK and STATUS
status_owner: flight
observations_read:
- .dev/observations/team-x4-geo-docs.claude-seniorDev.2026-12-10.md
inputs:
  release: raw/decision.majkee.md · ## 02
  baseline_checkout: 74e6209 (core) — the head records the live HEAD at wake
  routes:
    - AGENTS.md → .dev/session/pulse.md → .dev/session/architecture-X2-goal-plan/STATUS.md → owner, evidence, first safe action
    - AGENTS.md → docs/team-kit.md · ## Ledgers → .dev/session/documentation-X.ledger.md → X2 row
  cards: ~/reposoma/_cold-start/card/CS.docs-x2-normalisation-{seniordev,cartan}.2026-12-10.md
```

## Shared rules

- **Read once, fully, then short cycles.** First read = the cards' lists. Afterwards read by locator only.
- **Pointers are findable:** every pointer you write is one backticked span, `` `<path> · ## <H2> · row "<label>"` ``. After writing a
  file, run `locate.sh --pointers <file>` (doc-locate candidate:
  `.dev/session/team-X4-geo-docs/raw/doc-locate/scripts/locate.sh` until the germline program lands). 0 missing, or fix it.
- **Decide and do** inside your scope (kit opening rows). Git through the repo's supervisor. AGENTS.md and flag.md: drafts only (K6, Majkee).
- **STATUS owns the next step** (L9′). Ranked findings are frozen in `raw/`; STATUS points to them.

### Only when more than one seat is active (not solo)

These bus tools apply as soon as the buddy or another seat is in play. A solo head can skip them.

| Need | Kit row | One-line use |
|---|---|---|
| look at a pane before typing | `docs/team-kit.md · ## Germline programs · row "pane-look"` | `look.sh %N`, then the checklist |
| send / queue | `docs/team-kit.md · ## How seats talk, and poke logs · row "carriers"` | Claude: paste, exact read-back, one Enter · Codex: `codex queue --thread <name>` |
| report back when a file arrives | `docs/team-kit.md · ## Scripts and tools · row "doorbell"` | receiver arms it on the expected file **before** the request goes out |
| own-pane reminder | `docs/team-kit.md · ## Scripts and tools · row "panewake"` | one wake at a phase deadline, own pane only |
| watch another host's pane | `docs/team-kit.md · ## Scripts and tools · row "pane-view"` | read only |

One send per POINT; typed sends go in `raw/pokes.log.md`.

## Phases (planning bounds; STATUS carries the live step)

1. **Wake (~20 min):** adopt this draft as `../RUNBOOK.md`, write `../STATUS.md`, publish the slug, verbatim gate and STATUS path in
   pulse. Each seat drains its card after re-entry.
2. **Preflight A (~45 min):** replay both routes per runtime, with fixed prompts, host, runtime and byte method. Record the reads for the first safe
   action, startup text where observable, and what is unmeasured. Buddy: checkout baseline. Head: guide-owned vs project-owned map.
3. **Strategic check (~45 min, parallel):** Q1 fresh `assay` (blind routes, then each staleness catch in
   `architecture-X2-goal-plan/raw/walk.fresh-reader.md`) · K6 reconcile (the signed patch no longer applies cleanly) · X1's two
   carried items (navigation owner, smallest organ-entry prototype). The output is one ranked finding receipt in `raw/`.
4. **Cycles (~20–30 min each):** one checkable outcome per cycle → independent check → `--check` and `--pointers` →
   supervisor git → head updates STATUS. Outside owners get a POINT.
5. **Gate (~30 min):** matched replays, then independent verification, then Houston where a lock is touched, then Majkee GO/STOP + K6 apply or hold.
6. **Close:** runbook GUIDE `## On gate closure`, plus one line to eSharp.

## Parts

- **0 · flight (head):** phases 1, 3 (orchestration), 5; STATUS after every verified outcome.
- **1 · codex-flight (buddy):** phase 2 baseline, phase 4 execution; carries the head's work from this file if the head stops.
