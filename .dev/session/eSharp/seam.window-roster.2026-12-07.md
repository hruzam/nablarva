---
kind: the manager's seam page — what the window helper's build and the roster line share. Orientation, not a plan and not canon.
by: eSharp manager · trajectory · claude · home (session helloWorld, window eSharp, pane %77) · 2026-12-07 13:05 UTC
authority: Majkee, decisions record sections 18, 19, 22 (`eSharp.decisions.majkee.2026-11-22.md`) — "finish 'window tasks' with cordinated `hemisphere` run"
read_from: session-window-X1-surface/packet.status-surface.2026-12-07.md (witnessed; audit "ready") · ~/reposoma/raw.guides/runbook/res/roster.md (published, reposoma c2ee754) · team-X2-roster/STATUS.md (gate complete)
corrected: 2026-12-07 13:05 UTC, on both heads' notes — `_bus/26.lead-seswin.note.md` (what the kit really writes; 8 characters of the session id) and `_bus/24.hemisphere.notice.md` (the carrier belongs to the binding; the source gives observations, not the roster's evidence). Neither note accepts a schema or a home for the readiness word.
status: nothing here is released. The window gate is Majkee's GO or STOP on the packet. A build after it is a new session.
---

# Window helper and roster — one page for the session that builds

## 1. Where each line stands

| Line | State on 2026-12-07 13:00 UTC | What it produced |
|---|---|---|
| window helper (group 1, `lead.seswin`) | packet written, witnessed, audited "ready"; waits for Majkee | a tested answer to "what can a seat's surface show": one **source** and four views, of which only the relay pane passed |
| roster (`hemisphere`) | gate complete, bed kept, no task open | a guide chapter: what must be knowable about every living seat — it asks for the information, and builds nothing |

## 2. The overlap, exactly

The roster chapter asks, per living seat, for two things that are hard to keep true by hand:

- **Current binding** — host, tmux server where it applies, pane, native session or thread, the **permitted carrier**, and
  "when and how checked";
- **Availability and reach** — separate dated checks of *agreed availability* and of *demonstrated delivery*.

The packet's **source** holds observations that bear on both. What the kit writes today, per Claude pane: `@seat_sid` (the
**first 8 characters** of the session id), `@seat_model`, `@seat_ctx_used` and `@seat_ctx_full`, `@seat_seen_at`, and
`@seat_state` with `@seat_state_at` from the hooks. It does **not** write the working directory or the whole session id;
those arrive in the status-line input and were recorded only in the private scratch folder. Beside the pane fields stands
one owned state file per seat (task, message state, wake mode, timer — each with its time).

So the two lines can meet in **one owned observation source per seat**, for the fields it actually demonstrates. What it
gives a roster is an observation with its age. It does **not** give the roster's evidence: working or idle, a heartbeat's
age and an owned state file can inform an availability check, but they prove no agreement, no permission, no delivery, no
consumption and no accepted work. A dated observation kept by hand stays valid for its declared time; the chapter asks
for no continuous monitoring and no machine record.

Nothing else overlaps. Who owns what, who accepts what, who may delegate, and the evidence of a route stay where they are —
in a RUNBOOK, a POINT, a poke log — reached by pointer. No helper should try to hold them.

## 3. The one contract to fix before anything is built

**What a seat is called and how its record is found.** Today three keys are in use and they do not agree:

| Key | Used by | Weakness the trial showed |
|---|---|---|
| pane id (`%80`) | every send; the packet's rule "address by pane id only" (P3) | not stable across a restart of the pane |
| window name (`lead`) | Majkee's coordinate line, the rosters | a send by name lands in whatever pane is active once a window has two (P3); the same name exists in several sessions |
| seat name (`a-z0-9-`, the kit's `state/<seat>.state`) | the owned state file | chosen by hand; nothing ties it to a pane |

The contract is one page. It has to say:

- **the key.** My proposal: the seat name is the record's key. It is a proposal — the roster chapter has not chosen a live
  directory of seats, or an owner for one;
- **what the record carries as checked facts, each with its time:** the tmux server, the pane id, the native session or
  thread id — **whole or the first 8 characters**: the kit writes 8 today, and writing the whole id (and the working
  directory, if wanted) is a small change in the status-line script that the build should make once — and the carrier;
- **that a record is a lookup hint, not a route.** Sends do not all go through the pane: a Codex seat is reached by
  `codex queue --thread <native thread>`, a Claude seat by guarded pane input after a fresh look. Whatever the record
  says, the sender still makes the carrier's own identity and readiness checks at the moment of sending.

Until both heads agree on it, neither a source nor a roster reader is written.

## 4. What must be built once, not twice

| Piece | Home proposed in the packet | Who would otherwise build it again |
|---|---|---|
| the per-seat record (pane fields + owned state file) | the window line | a roster reader that keeps its own table of bindings |
| "is it ready to talk to me" — one word: ready, busy, reactive, waiting, unknown with its age | an extension of `pane-look` (`~/.germline/programs/pane-look/`, the germline engineer's) | every sender, by eye, as today; a roster's availability check |
| enumeration of seats on a tmux server | not placed yet | the helper's layout and a roster listing |

`pane-look` reports what it observes at a pane, by position, for the sending seat to judge; it certifies neither native
identity nor readiness. The packet proposes that the readiness word lives there too. That makes three owners for one function — window line, germline engineer, roster — which is the reason it comes to
the manager first (contract of notice e18: work across lines is commissioned by the manager).

## 5. What the build must not promise — from the witness's rows

- **"working" can be stale.** After an interrupt, Claude's Stop hook does not fire (H3). The record's age is the only
  honest signal after a crash (M5: `unknown` 127 s after the last heartbeat).
- **"waiting" was never observed** (H2 NOT RUN: auto mode approved without a prompt).
- **Codex is not covered.** No relay pane under Codex, no working or approval transition, no status-line provider
  (declared NOT RUN). Its title carries data and no state word (C4).
- **Timer expiry and wake: NOT RUN.** The chess clock is a display so far (M8).
- So a roster may print "last seen, with age" from this source. It may not print "available", and it may not cite the
  source as proof of delivery.

## 6. Order, if Majkee says GO

1. The contract of section 3: drafted by the window lead, read by the roster head, opposed by `seniorDev`. One page.
   A source schema, its owner and any roster reader stay a commissioned experiment until then.
2. The source under Claude, and the relay pane as its first view (the packet's recommendation).
3. The readiness word — only after Majkee has said where it lives (below).
4. A roster listing from the record. Last, and only if a session then still wants it.

Coding goes to `seniorDev` on the manager's POINT, or stays inside the window bed when it touches nothing else. Every push
and every risky shell command goes to a supervisor seat (decisions, section 21).

## 7. Majkee's, at the gate — beyond GO or STOP

- **Where the helper's code lives** (the packet leaves it to him): the project's `toolbox/`, or germline. By his own rule
  of 2026-12-01 — germline is the team's, `toolbox/` is the project's — the source and the relay pane are project tools
  until a second project uses them.
- **Whether the readiness word goes into `pane-look`.** It is the germline engineer's program; his word on that home too.
- **Whether a roster listing is wanted at all**, now that the chapter exists and the roster line has no task open.

## 8. Not mine, noted for their owners

- The test server's pane `%0` has a broken terminal after a signal-ended Codex (packet, "Not restored").
- The session `sandbox` on the test server stays a group of one.
- `docs/team-kit.md` still names the old guides keeper; the guides seat (`%61`) holds that pen now.
