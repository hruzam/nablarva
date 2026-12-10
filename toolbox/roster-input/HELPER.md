# HELPER — finish a roster by hand (one page)

Use this with a `ROSTER-SUBSTRATE.*.md` from `roster_input.py export`. Project rules here are pointers to their
owners' current records; when a record changes, it wins over this page. The method is
`~/reposoma/raw.guides/runbook/res/roster.md`; this page is what the roster line learned using it (team-X2, Dec 2026).

## 1 · Pick the shape, then the seats

- **One agent + subagents.** A temporary subagent gets no row; it stays under its parent. A child that becomes an
  independently addressed, continuing participant does get one (chapter, `## Declare the relationships`).
- **Head + buddy.** The buddy is the other vendor; it opposes and checks the head's own claims.
- **Head + task groups.** The head accepts the groups' work.
- **Orchestrated multisession.** Each session accepts its own work; the orchestrator accepts the joins.
- A seat that only answers one question is consulted, not recruited.

## 2 · Fill each seat's fields: point, don't copy

| field | write | do not write |
|---|---|---|
| role / label | any word (head, lead, buddy, executor …) | a label as if it granted authority |
| owns · STATUS pen | the exact bed, or `none` | "the team" |
| coordination contact · accepts output | two names; they may differ from the pen | one name for all three by habit |
| assignment pointer | the POINT, RUNBOOK part or card | its content |
| delegation allowance | a pointer to the grant, with caps and an end | "may recruit" without limits |
| permitted carrier | Codex `codex queue --thread <id>` · Claude typed after pane-look; **declared** or **demonstrated** + evidence | a pane id alone, a window name, a tmux session id |
| availability · reach | dated ticks; unchecked = unknown | "available" from a quiet pane |
| ask me for | current job + domain, cleared when the job ends | a class word that outlives the job |

## 3 · Things that bit us (keep them)

- **The binding is a hint.** Recheck right before a send: Claude with pane-look and the footer's session id; Codex
  with the thread id in the footer.
- **Grouped tmux views share pane and window ids.** `tmux display` may name any session of the group, so route by
  server + pane or native id, never by session id.
- **A reply path must be free** when you write a POINT. Check the RETURN filename too, not only your own.
- **A file showing up is not acceptance.** Match a RETURN to its POINT by content; a VERDICT closes it.
- **Renamed windows and new threads happen.** Read titles and ids at the time of use, never from an old list.
- **Who keeps rows nobody's group owns** (manager, supervisors, shared auditor): eSharp. This is Majkee's word of
  2026-12-08 for this project, not general law.
- **Git goes to the repo's supervisor**, chosen by working directory: nablarva → supervisor-nabl,
  `~/ia-sync` → supervisor-sync.
- **The shared auditor:** a team head or the manager may release it, one audit at a time, after appending a row to
  `.dev/session/eSharp/audit-queue.md` (eSharp notice e86). It is for builds and logic rails, not single steps.
- **A team cache** (private, one writer) keeps operator questions from getting lost. What is still open at
  hand-over goes into the line ledger.

## 4 · Where the finished roster lives

Beside the substrate, in the bed's `raw/`, or as the bed's `roster.md`. One maintainer reconciles it (not
necessarily the head). A recruiter records its own recruit. A coordinator, acceptor or maintainer who changes is
replaced in every row before the next assignment goes out.
