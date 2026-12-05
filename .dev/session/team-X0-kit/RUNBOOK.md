---
nav:
  - {at: "# RUNBOOK: team-X0-kit", read: wake}
  - {at: "## Shared rules (every seat)", read: wake}
  - {at: "## Prompts", read: wake}
  - {at: "## Why this session exists", read: "before: changing the gate or roster"}
  - {at: "## Carried from earlier beds", read: "before: touching an item listed there"}
---
# RUNBOOK: team-X0-kit

`PARKED — preflight by flight (head of relay-X3-tests / wake-X0-saddle), 2026-12-05. Opens when Majkee says so;
then the head adds the pulse entry. Your own part is one file in prompts/; read it, the shared rules and STATUS.`

```yaml
goal: >
  The team's working property (scripts, carriers and poke logs, roster, bench and tests, test places, second logins,
  germline programs) is findable from one indexed page, each item with its one home, owner and read tag.
gate: >
  Majkee records GO or STOP on docs/team-kit.md, reachable from AGENTS.md's substrate map: every asset of the seven
  kinds in prompt 01 listed with path, owner (or "open") and read tag, pointers only, reviewed by codex-rag (Codex);
  and two fresh seats (Claude, Codex) given prompt 03 verbatim answer all three operations correctly (asset, path,
  owner) against an answer the head seals before the test, each opening at most one file beyond docs/team-kit.md.
participant_0: [head, {brand: codex, seat: Cartan main head}, host: home, role: head, status owner]
participant_1: [counterweight, {brand: claude, seat: audit2 or a fresh Oraculum}, host: home, role: second-vendor check of the head's decisions; scores the test]
participant_2: [builder, {brand: claude, seat: harness-claude}, host: home, role: writes docs/team-kit.md]
participant_2b: [reviewer, {brand: codex, seat: codex-rag, thread: 01a23539-5627-7f00-8cdc-dbd40c64efb0}, host: home, role: other-vendor review of the kit]
participant_3: [controller, {brand: codex}, host: home, role: commits nablarva]
status_owner: head
```

## Shared rules (every seat)

- Wake: AGENTS.md (read from disk) governs the full order. Here: this file's shared rules + STATUS; the builder,
  counterweight and test seat also read their `prompts/` file; the head and controller work from POINTs.
  The reviewer reads the review clause in `prompts/01.builder.md`; the builder's write assignment is not its task.
- Before sending to any seat: read `~/reposoma/raw.guides/bus/res/carriers.md` §2 and
  `~/.germline/programs/pane-look/controller.md`; follow them as written. Log typed sends in this bed's `raw/pokes.log.md`.
- Bus `_bus/NN.<from>.<kind>.md`, one writer per file, return once, no completion poke.
- Gates by how hard a step is to undo. A stale fact a fresher read explains: fix it in the same loop, report after.
  A real wall: a peer, the head or an advisor first; Majkee for his own decisions.
- Never: answer another seat's dialog; rebase/force/amend; commit unless you are the controller; stage `.gitignore`,
  other beds, `preference-prediction*`; vault content or names into Git; tests on the default tmux server or the real
  `~/.claude` / `~/.codex`; more than 20 live runs a day.

## Prompts

- `prompts/01.builder.md` — the kit page (builder; reviewed by codex-rag).
- `prompts/02.counterweight.md` — scoring the test; check of the head's calls.
- `prompts/03.test-seat.md` — the fresh-seat test (run once per vendor).

## Why this session exists

Majkee (relay-X3-tests block 78): "what about developers property, scripts, pokes, roster, bench, sandbox, tests,
second logins?" The pieces exist but live in many places; a woken seat should find any of them in one hop, without
reading them at wake.

## Carried from earlier beds

- G1 delayed proof for reposoma, due 2026-12-09 14:49:51 UTC: owned by the germline engineer (`.dev/session/wake-X0-saddle/_bus/09.head.point.md`); ledger row G1-proof. Not this gate.
- Running seats may still hold the old AGENTS.md read order until restarted or refreshed by cs-cards.
- Relay ledger Open rows D1–D3 and A9/B2 stay with their owners; not this gate.
- Queue-end candidates (`.dev/session/relay-X3-tests/handoff/04.tasks.md` §Queue end): ledger upkeep rule; work moving to office; a general privacy-rule
  card (Epoch + Codex). Each is its own future gate.

## What this session deliberately does not do

- No new tool, registry or generator. The kit page points; it never copies a fact that has a home.
