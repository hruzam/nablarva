---
kind: design card — the shared services of the one body (one-body ruling, flag L21). Uncanonical input. Nothing here is built, activated, released or locked.
by: Nabla (claude-opus-5-5 · claude.ai project Nabla.Tmux) · 2026-11-28
authority: majkee, in that chat, 2026-11-27/28. His decisions are marked `said: majkee`; everything else is `inferred: nabla`, a proposal for him to kick, bend or veto.
for: nablarva/.dev/session/architecture-X2-goal-plan/raw/ — read beside the goal plan's six keys
companion: draft.flag-lines.nabla.2026-11-28.md (same folder)
read first: docs/ARCHITECTURE.md §1–§4 and §9 · flag L3, L4, L13, L17, L20, L21 · relay-X2-research/research-verdict.md · relay-X2-research/roster.md
sources not in this repo: majkee's hand drawings of 2026-11-28 (photos in the chat); his voice notes of the same day; trajectory's teaching notes of 2026-11-14 on the pointer syntax, relayed by majkee
---

# Shared services — classes without a framework

## 0. The frame

nabLarva is one body (one-body ruling, L21). It is read in two directions.

- **Vertical organs** are capabilities with a cultural label: frame, composer, observatory, phone, eyes, skin.
- **Horizontal services** are the shared layers every organ calls: identity, store, bell, parse, guard, events, library. They carry plain factory names and belong to no organ.
- **Adapters** sit at the edges and translate one outside surface (a vendor CLI, an editor, the browser, tmux, the phone) into service calls.

The @ words in the hand drawings are mostly these services: "shared service through the whole Nablarva … differing a little bit on a purpose, on exact place" — and "not each time": some belong to one organ only (said: majkee, voice, 2026-11-28).

## 1. Decided in the chat (said: majkee, 2026-11-28)

- Cultural names stay as labels; the parts under them get factory-standard names by function, so coders "see the words which they already know".
- `lexicon` is the home for syntaxes: "Taking: lexicon".
- `relay` keeps its name and keeps growing as the direct way: "I'd like to use relay as is and develop also this branch, because working".
- `courier` names the part in the middle that acts on its own; any later extension is its own line or a sibling under one umbrella: "courier is also fine" (his picture, §5).
- `stridulatrix` retires as a word; `stridularium` stays the phone.
- Identity is a seat in a working-group roster, named by the tmux window; `CACHE.<seat>.{md,json,jsonl}` carries its memory; the CLI behind a seat can change ("fresh head (tired), thinking (de)escalation, different brand").
- Termpanum's observation, tracking and draining run through nablarva's pipes.
- The Zellij observer is parked, not retired. Zellij is installed on home and office; monitor lacks it, "a couple of minutes" to add.
- The service list may grow: "then can be more".
- The order: this card and the flag drafts, then the goal plan's keys, then the organs, termbrana first: "agree".

## 2. The class model (`inferred: nabla`)

| PHP | nablarva |
|---|---|
| class | a service with a plain name: `bell`, `store` |
| method | a verb: `bell ring`, `store put` |
| object | a file with a schema: markdown with a YAML head, or one JSONL line |
| instance | a namespace, `--ns terminal/out`: the same service with a different purpose at each place |
| interface | the service's `CONTRACT.md`: verbs, inputs, outputs, files written, exit codes, who may call |
| driver | the implementation behind the contract: zsh, Python stdlib or Rust, swappable |

Laravel's Contract → Facade → driver has the same shape. There is no Service Provider: services are found by their folder. Prior art: git's plumbing (stable verbs for scripts) and porcelain (commands for humans); ports and adapters for the edges.

## 3. Rules (`inferred: nabla`)

1. **Born on the second caller.** A service exists only once a second organ needs it; until then its code stays private inside its organ. This follows the earned-ceremony rule (L16.7).
2. **One entry; nothing else wakes.** Agents and scripts call `nablarva <service> <verb> …`; commands stay ASCII `nablarva` (October naming ruling, L13, as ARCHITECTURE §9 reads it). The dispatcher executes exactly one file, so a tool never wakes the whole animal (L21). Human command families (`ov-` …) stay, derived under the claviature rule, "derive, don't register".
3. **State is plain files** in the configured homes, `<project>/.nablarva/` and `~/.nablarva/`, never a literal path in a script (ARCHITECTURE §4.8). One serialized writer per file (§4.1, constraint 1).
4. **Programs, not daemons.** A service is a short-lived program over files. A watcher is allowed only where something must wait, such as the courier's timer.
5. **A driver per service.** "Python computes, zsh acts" (ARCHITECTURE §3); Rust only for a measured hot path. This answers docket 2 (v1 language) service by service, and reversibly. tmux is the default terminal driver; Zellij is an optional one.
6. **Contracts are tested mechanically** (documentation law, L16.10). Each `CONTRACT.md` names its verbs, files and exit codes, and its tests prove them.
7. **No service grants authority.** Observation never becomes delivery authority (composer ruling L17; VIST ruling L20). Permission belongs to `guard`. Building or activating any service needs its own release (L21, part 2).

## 4. The services (`inferred: nabla` unless marked)

| service | covers (the @ words) | draft verbs | first callers |
|---|---|---|---|
| **identity** | who · session identity · window name · roster | `resolve` `list` `hand` `check` | ovitmugen (at spawn) · bell · courier · termpanum |
| **store** | cache · database · reusable prompts · cleanup | `put` `get` `list` `expire` | shared terminal · termpanum · transcript view |
| **bell** | doorbell · messenger (bad file, syntax error, no rights, done) | `ring` `look` | relay agents · courier · shared terminal |
| **parse** | packet grammar · command container · message head | `check` | composer · shared terminal · relay · courier |
| **guard** | trezor · levels A and B · black and white lists · internal police | `ask` `allow` `deny` | shared terminal · courier · ovitmugen's sandboxes |
| **events** | events of terminal, relay, termpanum · ladder of proof | `append` `tail` | all of the above |
| **library** | parts · templates · roster templates · lists | `list` `get` `add` | eyes · composer · guard |

Plus one home that is not a service: **`lexicon`** (§4.8).

### 4.1 identity

- A seat, not a process. The address is `host:seat`, as in `from: home:cartan`. The current pane is looked up, never stored as truth.
- The roster file is the truth; the window name is the seat's label (said: majkee). Whoever creates the window stamps the tmux user options `@seat`, `@vendor` and `@id`; in the design that is ovitmugen. The vist run already used them: `tmux list-windows -t <session> -F '#I #W seat=#{@seat} vendor=#{@vendor} id=#{@id} pane=#{pane_id}'`. If the window name and `@seat` disagree, `identity check` reports drift and never guesses.
- `CACHE.<seat>.{md,json,jsonl}` is the seat's continuity file: "local entity memory, experiences and catching orphans" (said: majkee). Markdown is preferred, "under some syntactical order".
- A new CLI taking a seat is an explicit `identity hand` event, never a silent reuse. This answers the Sublime brief's warning that a reused name must not silently reconnect.
- Home: the spine slice's address registry (`nablarva-X5-spine-slice`, "one seat-addressed entry per pane"). Its interim steward stays the X5 head (ARCHITECTURE §4.1).

### 4.2 store

- `store put --ns <ns> <file>` · `get` · `list` · `expire`. A cache is a namespace with an expiry. Cleanup works like `/tmp` (majkee's cleanup question).
- Formats: markdown with a YAML head preferred (said: majkee); JSONL for streams; SQLite only later, by import (docket 5's working default).
- Open: one writer per namespace file, or per-writer files merged on read (§4.1, constraint 3).

### 4.3 bell

- Rings one seat to read one file. The line's grammar lives in `lexicon`: `[<tag> <id>] from <who> -> read <absolute path> ; ack: <none|per file>`.
- Door order (trajectory's notes): a vendor's own door first, such as Codex's `codex queue --thread <id> --message "<line>"`. A pane only after the look: agent in the foreground, input box empty, no dialog open. Then paste-buffer, then a separate Enter.
- Exit codes, as used in the vist run: `0` sent · `20` unknown seat · `21` dead · `22` agent not pane root · `25` already sent · `27` uncertain: stop, never retry · `29` screen not recognised · `31` waited too long.
- A `[manual …]` line never counts as mechanism delivery. The pane route rests on flag draft 1 until majkee commits it.

### 4.4 parse

- `parse check <file> [--as <lexicon entry>]` answers valid, or invalid with the reason.
- The first implementation exists: the composer's Phase 0 parser, grammar v4 (L17). Lifting it into a shared service needs its own release (L17, L21).

### 4.5 guard

- Holds the trezor (Czech *trezor* = a safe): config, settings, the libraries' black and white lists, registries (said: majkee, drawing).
- Levels (said: majkee, drawing). A, like Codex permissions: 1 always ask · 2 potential risk, decided by the lists · 3 full access ['user']. B, future design: 4 admin, can scale the trezor · 5 root, full control · 6 mechanic, like root but asks for a password.
- Muticula's new job is the internal police (said: majkee, voice). Proposal: it starts as a witness that only logs to `events`, and gets teeth after its qualification tests.
- Proposal: ovitmugen builds a sandbox; guard decides what is allowed in it.
- Open: the role model majkee asked for on 2026-10-22, "admin|user|super admin| + agentive layer" (ARCHITECTURE §4.8).

### 4.6 events

- Append-only, past tense, one writer per file; readers merge (§4.1, constraints 1 and 3).
- The first words are the ladder of proof: `sent` < `submitted` < `consumed` < `verified` (trajectory's notes). The vocabulary lives in `lexicon`.
- Open: docket 8 (at most 20 basic events; four candidate envelopes, ARCHITECTURE §4.5). From the goal plan: states may overlap, because a question can be outstanding while work goes on.

### 4.7 library

- Named reusable things: web parts (payments, shipping, layouts, CSS), templates, roster templates, guard's lists.
- Not called "registry": that word already means the address registry.

### 4.8 lexicon — a home, not a service

One home for the languages nablarva speaks. `parse` checks files against it.
- The pointer line, and the message head `msg · from · to · shape · return_to`, with the body in this order: who → what you may touch → what to do → when to stop → how to report (trajectory's notes).
- The shapes: POINT · RETURN · VERDICT · BRIEF · DECISION · read-back.
- Packet grammar v4, by pointer: it stays the composer's (L17).
- The shared terminal's command container template.
- Event words (docket 8).
- Alien code, "CLI natural understanding" (`relay-X2-research/roster.md`), and optional compressed codecs such as BabelTele (`alienCode-X0-protocoles-syntax/raw/LLM-esperanto.md`).

The bed `alienCode-X0-protocoles-syntax` rewires to it at the organ step.

## 5. Organs and their calls (`inferred: nabla`)

| organ | label | calls |
|---|---|---|
| frame | ovitmugen | identity (writes seats at spawn) · guard (sandbox rules). Generates sessions, servers and windows from a roster and a session scheme (said: majkee, voice) |
| composer | termbrana | parse · library · identity · lexicon. Ends at a packet file and never writes into a session (said: majkee, split of 2026-10-24) |
| shared terminal | open | parse · guard · events · store · bell |
| communication | open (stridulatrix retires) | `relay`, the direct way: agents ring `bell` themselves · `courier`, the part in the middle, not built: bell · events · identity · guard · store · later siblings, each its own line |
| observatory | termpanum | events · store · identity. An ordinary line with recurring lab beds; usable alone, writing its own files when nablarva is absent; producers need their own release (§4.1, constraint 5) |
| eyes | ommatermia? | adapters for browser, editor and screen. Pins and snapshots stay inside; projection and mapping may later serve screen control too (said: majkee, voice) |
| phone | stridularium | identity · events · store, through its host backend |
| skin | instarmux | the keys grammar (ARCHITECTURE §5) · the UI over everything |

majkee's picture of the communication umbrella (said: majkee, 2026-11-28):

```
relay:    [agent1] <--|-------------|--> [agent2]
courier:  [agent1] <--| courier + @ |--> [agent2]
```

The relay verdict (REFUSE, majkee GO 2026-11-27) keeps the middle empty until its falsifier shows a need.

Parked: termbrana's Zellij observer. Record it in `toolbox/termbrana/DECISIONS.md` at the termbrana step (decision homes, L19).

## 6. Adapters — the start of a philosophy (`inferred: nabla`)

- An adapter translates one outside surface into service calls and back. It keeps no state except a cache, and it decides no authority.
- Kinds:
  - vendor harness: Claude Code, Codex (doors, hooks, status lines, transcripts);
  - editor: one thin adapter per editor, Sublime first, then Zed, maybe Lite XL (Sublime brief, 2026-10-18);
  - browser: the Firefox pin;
  - terminal: tmux, with Zellij optional;
  - phone: the session-console host;
  - later, design tools: an AI-first designer layer above the browser, parked until this philosophy exists (said: majkee, 2026-11-28).
- A vendor's own door first; typing into a screen last.
- Open: the adapter contract's shape, and where adapters live.

## 7. One scenario

Codex, seat `seat2`, wants to run `npm test` in the shared terminal:
1. It drops `cmd-0142.md` into the terminal's inbox.
2. `nablarva parse check cmd-0142.md` → valid.
3. `nablarva guard ask seat2 "npm test"` → level A2, on the white list.
4. The terminal runs it.
5. `nablarva events append terminal/ran …` → exit 0.
6. `nablarva store put --ns terminal/out …` → the output file.
7. `nablarva bell ring seat2 …` → Codex reads the result.

A Claude-to-Codex message through a future courier would reuse steps 2, 3, 5 and 7. Termpanum reuses 5 and 6.

## 8. Not decided here

- The labels of the communication umbrella and of the shared terminal.
- Ommatermia as the eyes.
- The permanent owner of the shared record (identity and events); the interim steward stays the X5 head.
- Docket 2 (language) beyond rule 5 · docket 5 (store) beyond its working default · docket 8 (event vocabulary).
- The role model behind guard's levels.
- The adapter contract.
- Any release. Every service is built only under its own release (L21).

## 9. Next, in the agreed order

1. majkee commits or strikes the four drafts in `draft.flag-lines.nabla.2026-11-28.md`, in one commit with flight's key-6 lines.
2. The goal plan's keys: key 1 yes, as `relay-X5-tests` · key 4 yes (closing the bookkeeping bed frees the spine slice, which builds `identity` and `events` first) · key 6 yes · keys 2, 3 and 5 are his own.
3. The organs one by one, termbrana first. Each ledger gets an `organ:` line and, where a bed moves, a "rewired from" line.
