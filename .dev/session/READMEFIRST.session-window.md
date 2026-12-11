# READ ME FIRST — session-window (for Majkee, after a few days away)

`what: one page to pick the line up again — where things are, what is closed, what waits for you. UNCANONICAL.`
`rule: the newest dated evidence wins. X2's STATUS is its closing snapshot of 2026-12-08 (history); the ledger's dated rows and the receipts are newer.`
`checked: 2026-12-11 15:30–15:45 UTC by lead.seswin (X2's head); preflighted by audit.seswin ("developer-auditor"), _bus/37 RETURN in X2's bed — 7 fixes, all taken`

## 1 · Where to start (in this order)

X3's bed exists since 2026-12-11 (`.dev/session/session-window-X3-bound-seat/`), holding only its moved sources and a
note; its RUNBOOK and STATUS are the framing head's.


1. This page.
2. The card for the next session: `~/reposoma/_cold-start/card/CS.session-window-X3.flight.2026-12-11.md` — give it to a
   fresh Flight with prompt-0. Its first action re-checks everything below against the live state.
3. The ledger: `.dev/session/session-window-X.ledger.md` · `## Open` (with holders) and `## Carry` (what to read first).
4. The partner's custody table — why each deferred item matters and when it returns:
   `.dev/session/session-window-X3-bound-seat/raw/BUFFER.audit-seswin.md` · the table after "Continuity is part of the
   X3 gate". **X3's head folds it into the ledger's `## Open` rows as its first framing step.**
5. For understanding, not for doing: `.dev/session/GLOSS.session-window.md` · `## Big picture (read once)`.

## 2 · X2 — closed and finalized

- **Closed 2026-12-08 at your GO, refresh A** (`session-window-X2-first-version/raw/decision.majkee.gate.2026-12-08.md`).
- **Closed in the guide's form:** its STATUS says `in_flight: none` and `next: none — gate closed 2026-12-08`; its row is
  off `pulse.md`; the **ledger knows** — X2 sits under `## Closed beds` and has its line under `## Carry`; the process
  lessons are in `.dev/observations/session-window-X2-first-version.flight.2026-12-08.md`.
- **Added after the close, on purpose:** the GLOSS; the partner's TEACH and BUFFER for X3 (revised 2026-12-11); contract
  amendment 1, the new word `cli absent`; the notes to the manager on the Codex trial and the word; this page. All of
  them are committed with this page's commit (see the bed's last `_bus/*.supervisor-nabl.return.md`).
- **Not committed on purpose:** the newest rows of the bed's `raw/pokes.log.md` and the newest RETURN — a log always
  gains a row after its own commit.
- **Closed X2 does not mean later work is done:** the final revision is not yet witnessed live (X3).

## 3 · What exists now (checked 2026-12-11, not remembered)

- **The code:** `toolbox/seatrec/` in nablarva core, 81 tests.
- **The glue:** ia-sync `d9fb725` + `4ef69cd`, **deployed on home 2026-12-10** (receipt: `~/ia-sync/journal.host-cleanup.md`
  · `## HOME — 2026-12-10 · Cartan / supervisor-sync · seat-status glue deployment`; your `autoMode` kept). Monitor's
  journal lists the hooks; **office is unverified**.
- **No seat is bound** — at 15:33 UTC the seats directory was empty and no pane on the default or the test tmux server
  carried a seat name. So the glue does nothing yet.

## 4 · The cards (in `~/reposoma/_cold-start/`)

| Card | Where | State |
|---|---|---|
| `CS.session-window-X3.flight.2026-12-11.md` | `card/` | **the one to use** — committed |
| `CS.session-window-X2-first-version.flight.2026-12-08.md` | `card/` | X2's, marked CLOSED at the top — do not resume from it; committed |
| `CS.session-window-X3.audit-seswin.2026-12-11.md` | `card/` | the partner’s current **Flight** handoff — replaces the obsolete December 8 audit card, deleted on Majkee’s word; new card not yet committed |
| ~~`CS.session-window-X2-first-version.flight.2026-12-07.md`~~ | ~~`archive/`~~ | **erased 2026-12-11 15:48 UTC on your word** (never committed; superseded by the 12-08 card) |
| `CS.session-window-X0.office.2026-11-19.md` | `card/` | X0's (closed 2026-11-25) — committed; stale, belongs in `archive/` |

**Partner handoff:** `~/reposoma/_cold-start/card/CS.session-window-X3.audit-seswin.2026-12-11.md` — current-role Flight buddy; read its prompt-0 and follow the head’s bounded POINT.

## 5 · What waits for you

- **Who heads X3** — the partner recommends a fresh Opus Flight for framing and the first gate, Sonnet for bounded
  execution after. **Which seats to bind** first. **Q4** — whether you want a seat-record listing at all; the question with its context and options is the
  ledger's row "Q4 — is a seat-record listing wanted at all?".
- **The Codex trial** (`session-window-X4-codex-runtime`, framed by the manager, beside X3): on your page as **A4** — its
  head, its witness, and your word on two test-server releases (Codex with hooks on; with the status-line provider
  selected).
- **Office** — the deploy there, when you want it (the ia-sync machine seat; dry run first).

## 6 · Who holds what (ledger `## Open`)

| Open item | Holder |
|---|---|
| X3 — one bound Claude seat on home, witnessed on the final revision; **custody of the line's deferred items** (the BUFFER's table: the §5 readiness, the reminder and pane-view seams, other hosts, the residual identity and launcher defects) until a named successor accepts each | the fresh head you start |
| The Codex side — the trial X4 (custody moved there by the manager's frame, e100) | the manager, until you name X4's head (A4) |
| The readiness word in pane-look, on the new word `cli absent` | the manager → the germline owner |
| The X1 Claude sample's trust entry in `~/.claude.json` — back it up, keep or remove it, record which (ledger) | audit.seswin |
| Clean-up after the audit: worktrees `nablarva.wt/seatrec` and `nablarva.wt/seatrec-run`, branch `seatrec`, run folders `~/.cache/nablarva/seswin/run-1…4` | X3's head |

## 7 · Loose ends — the orphan sweep of 2026-12-11 (yours first)

Two seats swept the line independently (the head and the partner) and merged: X3 `session-window-X3-bound-seat/raw/ORPHANS.lead.2026-12-11.md` ·
X2 `_bus/39.audit-seswin.return.md`. Every item now has a holder in the ledger (`## Open`, the rows "The file-poke bridge"
and "Loose ends from the orphan sweep"). The two that need **you**:

- ~~Run 3's Codex sample~~ — **ended 2026-12-11 15:48 UTC on your word.**
- **X0's old card** in `~/reposoma/_cold-start/card/` belongs in `archive/`; X3's head moves it on your word.

Found and fixed by the sweep: the line's dependency on the shared file-poke bridge was not carried at X2's close — it is
now a ledger row for X3; a broken locator in the ledger; holders named on six older rows.
