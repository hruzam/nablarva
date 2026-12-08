---
kind: contract — FINAL (2026-12-08); code may start on it (RUNBOOK, Fixed facts)
opposed: the buddy, _bus/05.audit-seswin.return.md — "agree with changes", five points, all taken
read: the roster line (hemisphere-c, eSharp/_bus/50.hemisphere-c.return.md, on DRAFT 2) and the orchestrator
  (_bus/06.manager.return.md) — three changes and three points, all taken in this final
by: lead.seswin (head of session-window-X2-first-version) · 2026-12-08
settles: RUNBOOK.md, Fixed facts ("The contract must settle…" and the three bullets after it); eSharp seam page, section 3
first_consumer: this session's relay pane; its check is this session's witnessed run
---

# The seat record — one page

**1 · The key is the seat name** — lower case, `a-z 0-9 . -`, unique among the living seats of one host. The roster
maintainer of the seat's group assigns it; nothing derives it from a window name, model or process.

**2 · One record, two parts, one writer each** — kept privately in `~/.local/state/nablarva/seats/`, never in Git:

| part | file | writer | carries — each field with its own time `…_at` and its source |
|---|---|---|---|
| runtime | `<seat>.runtime` | the seat's own CLI glue (Claude: the status-line command and the state hooks), through **one serialized writer** | generation · host · tmux server socket · pane id · native session or thread id, **whole** · working directory · model · effort · context used / full window · state (working / idle / waiting) |
| owned | `<seat>.owned` | **the session's roster maintainer, per the roster chapter** (not necessarily the head; never the seat itself), by `state-set`, through the same serialized writer | generation · **permitted carrier** — kind, target, scope, provenance (`declared` or `demonstrated`, with the evidence path), `checked_at` · caption — current job · "ask me for" · assignment pointer · task · message state · wake mode · timer · deferral ("awaiting until T, answer at <path>") |

The glue learns its seat name from its own pane's option `@seat_name`, set by the binder. **In the first version the
binder is the group's own launcher, for its own seats** (on the tmux test server: the kit's start scripts) — not a
duty of Majkee's. No name, no runtime file. **Writes are serialized and merged**: one writer per part takes a lock, reads the current part,
changes only the fields it observed — each with its own source and time — and replaces the file atomically. The status
line and the hooks publish concurrently; a plain replace would lose the other's fields. The pane options `@seat_*` may
mirror the runtime part for display; the file is the record.

**3 · Finding and sending.** A reader finds a seat by its name, reads the runtime part where one exists — otherwise the
owned part's checked binding (§8) — and routes only through the **permitted carrier the owned part names** (today:
Codex — `codex queue --thread <native id>`; Claude — guarded input into the pane after pane-look's full check). Never by a pane id alone, a window name, or a tmux session id (grouped views resolve those
differently). **A record is a lookup hint, not a route and not a permission**: who may send what stays with the
assignment and the carrier rules.

**4 · Rebinding.** Every binding has a **generation**, shared by both parts. Binding a seat (a new incarnation, a restart,
a resume, a name reused) starts a new generation with `bound_at`; the previous one is retired explicitly
(`prev_generation`, `retired_at`), and the writer rejects any publication carrying a retired generation. A native id
is not enough: a resumed Codex keeps its thread id, and an old thread can stay queueable. A reader that holds an older
generation (from its assignment or its last POINT) treats the mismatch as **rebound**: it reads again and does not
deliver on the old assumption. **Immediately before any delivery** the sender rechecks: the pane exists on that server,
its current command is the CLI, the generation is unchanged, and — for Claude — the footer's session prefix matches the
record (pane-look). **Remaining race, stated:** the Codex queue cannot check a generation, so between that recheck and
the send a rebinding can still slip through; the recheck narrows it, it does not close it.

**5 · Liveness and "unknown".** Liveness comes from the process — the pane exists and runs the CLI — never from the
record's age; and a running process confirms neither working, idle nor waiting. Each producer declares its expected
refresh (the status line: every render and its `refreshInterval`; a hook: only on its event), and a field older than
its producer's refresh is unknown even while the CLI runs. A reader says which unknown it met, in these words:
`pane absent` (a lookup that succeeded and did not resolve to the pane) · `tmux call failed` (one failure, carrying
the failed stage and tmux's own text for a human — not a further class) · `glue silent` (a producer past its declared
refresh) · `runtime unavailable` (no producer exists for this CLI) · `identity unconfirmed` (no checked binding, or a
seat with no group) · `unnamed` · `rebound`. The first two follow pane-look's diagnostic as its owner accepted it —
one failure code, no parsing of tmux's wording (eSharp/_bus/36.germline.return.md, field 4).

**6 · What the record does not carry.** Agreed availability, a queued message's receipt, its consumption, accepted
work — these stay in the task and BUS evidence, linked by path where needed. An unchecked item means unconfirmed;
busy or idle needs a current look; a caption is no evidence of availability or acceptance. **A "last seen" row prints
its age and its producer, and never stands for liveness or availability.**

**6b · Seats with no group.** The roster chapter leaves a global live directory and its owner undecided; this page
names that gap as open. A seat that belongs to no group has **no owned part** and reads `identity unconfirmed`; it
never writes an owned part for itself (that would grant itself a carrier).

**7 · Field names** follow the field list (`../session-window-X1-surface/raw/fields.2026-12-07.md`); a name changed
here is told to the manager, who carries it.

**8 · Scope of the first version.** One host. Claude writes the runtime part; Codex's runtime part comes with its own
check (its terminal title and the status-line provider are candidates). Until then a Codex seat's record is **valid but
limited**: an owned part only, lookup and readiness `runtime unavailable`. Its owned part must carry a checked binding
and the permitted carrier, each with `checked_at`, revalidated before delivery; a saved thread id alone does not
establish the current seat. Cross-host lookup is later.

**Consumers.** First: the relay pane under Claude (this session). Then the readiness word in pane-look, after real records
exist (eSharp e28). Team-X's rank-4 tools only if its rank-3 trial shows the hand step repeating.
