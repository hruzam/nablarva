# Automations that could be lost: inventory and proposal, for Majkee

`from: head (flight · claude 4983b4d5) · to: Majkee · reply to his GO (decision block 12) · written 2026-12-01 ~02:10 UTC in chat; filed here 04:28 UTC on his word "give me whole output your last to file"`
`The text below is the chat reply, unchanged.`

---

Your GO is recorded word for word (decision block 12).

**The predecessor's transcript:** its last turn was Thursday, 26 November, at 04:48 UTC, not Sunday. I found no sentence that literally says "tests can be lost". The closest is its last report: its start scripts "are in `~/.cache/nablarva/session-window/`, outside Git, and have never been run." The same idea is in its saved lessons (G-51): "a receipt only its author can find is a diary."

**What in our session could be lost:**

| Helper | Where it lives now | Risk |
|---|---|---|
| `look.sh` (the look-first check before every message I type into a team window) | only in my temporary folder under `/tmp` | **high**: gone at the next reboot |
| the CACHE builders (`head-cache.js`, `developer-cache.js` and two small wrappers) | `~/.local/share/nablarva/continuity/`, not in any Git | **medium**: no history, no backup |
| the offline test loop (`run.py --watch`) | a background shell in my session | dies when my session ends; the code itself is safe in Git |
| the run evidence (6.8 MB, holds secrets) | `~/.local/share/nablarva/relaytest/runs/`, private on purpose | no backup; the auditor's check rests on it |
| the predecessor's start scripts | `~/.cache/nablarva/session-window/` | not ours; `~/.cache` can be wiped |
| `panewake`, the relaytest code | committed and pushed | safe |

**Important: the GitHub copy `hruzam/nablarva` is public.** Everything we push can be read by anyone. Tonight's pushes held no run secret (I checked each time). They do hold local paths, pane and session ids, and your words from the decision file. That has been the practice in this project all along, but you should know it.

**My proposal:** one small build before the close.
1. **Save the scripts in Git:** `look.sh` and the CACHE builders go into tracked folders under `toolbox/`, like `panewake`. A developer first checks them for private content, since the repo is public. Then @Assay reviews, and the controller commits.
2. **Evidence and the predecessor's scripts:** they stay where they are. I note the evidence folder in the closing record as "keep, never delete, never push", and send the other session one pointer to its scripts in `~/.cache`.
3. **The offline loop:** for it to outlive my session, it needs its own tmux window. Say yes if you want one, or it stays tied to my session.

Do you want me to go ahead with 1, and should the loop get its own window (3)?

---

## 2 · Where each helper belongs: the head's answer to decision block 13

`written 2026-12-01 ~04:45 UTC · after one challenge by @Janus (verdict: revise; its points checked on disk by the head)`

**Short answer:** code goes in `toolbox/`. The one-bed scripts stay in this bed as evidence. Add one pointer line in
the line ledger. No germline and no new guide.

### What goes where

| Helper | Where | Why |
|---|---|---|
| `look.sh` (read only: shows a pane before the head types into it) | **`toolbox/`**, after a duplicate check against `toolbox/panewake/` | It is generic: it takes any pane. But panewake already runs the same look-first checks in tested Python (its README, "Guards: look first"). Two copies of the same rule drift apart. The developer chooses between a `look` command inside panewake (one copy of the rule) and a small `toolbox/look/` folder. |
| The four CACHE builders (`head-cache.js`, `developer-cache.js`, two one-line wrappers) | **this bed: `.dev/session/relay-X3-tests/scripts/`**, unchanged | **Janus's catch:** they are not tools. They have this bed's session id, bed path, pane ids and scope text written into them, and a fixed "where we are" paragraph. In `toolbox/` they would look reusable. A copy in the next bed would produce a card with old scope, which is the loss of thread these files exist to prevent. There is already a precedent for this kind of folder: `relay-X0-carryover/scripts/`. A real reusable builder (session, bed and seat as arguments) is later work, only if needed. |
| The run evidence (secrets) | **stays private** in `~/.local/share/nablarva/relaytest/runs/` | Never pushed, never deleted. The ledger line names the folder, so it can be found. |
| The offline test loop | the code is in Git; the running loop is tied to my session | It needs your yes for its own tmux window (item 3 of the proposal, still open). |

### Your three ideas

1. **`.germline` shape:** **no, not for these.** The germline holds who an agent is and how it works (text, stamped,
   rendered for each vendor; the global part is written in `~/ia-sync` and deployed). It does not hold scripts.
   **A role file for the controller** (like `.germline/agents/convergence.md`, a role for any runtime) is a separate
   and bigger question. It defines a seat; it does not save scripts. If you want it, it is a design move for you,
   with @Houston. The head parks it and does not start it.
2. **A pointer in the ledger:** **yes, one line**, under "Standing" in `relay-X.ledger.md`. The ledger holds only
   pointers, and every head that opens a relay session reads it first. That is the moment it is needed (my
   lineage's scar G-51: "a pointer at decision time, not a ledger" of everything). The line names the tools, where
   they are, and the private evidence folder: "keep, never delete, never push".
3. **A `/guide ledger` subchapter:** **not now.** There is no `ledger` guide in `~/reposoma/raw.guides/`. A guide is
   for a method used in more than one place. If session-window-X1-surface (H5) or another line adopts the look-first
   tools, one line in the bus guide (`bus/res/file-poke.md`, where POINT and pane poking are described) is the
   natural home. That is better than a new guide.

### Checked

- Privacy scan of the builders: no run secret and nothing from `.majkee/` or `.hlm/`. The word hits are links to
  this bed's decision files and a filter that hides sensitive words. They do carry local paths, pane ids and a
  session id, as this bed already does.
- **To watch:** the builders write their backups next to the script (`__dirname`). In `scripts/`, the backups stay
  out of Git only because their names match `CACHE.*.md` in `.gitignore`. The POINT will make the builder write
  its backups outside the bed, or check that the pattern holds.

### The work, after your OK (queue H7)

One POINT to a developer:
- the duplicate check and the `look` move;
- copy the builders into `scripts/`, plus the backup check;
- the ledger line (the head drafts it).

Then @Assay, and the controller commits on core. The bed scripts go in the closing bed commit (H6).

---

## 3 · After the germline consult (RETURN 45, Oraculum): the head's revised plan

`written 2026-12-01 16:26 UTC · source: _bus/45.germline-builder.return.md`

**What the head had wrong:** "germline holds only text." The accepted germline decision G06 (D1/D4) includes shared
**programs**: a `controller.md` (trigger, inputs, authority, stops, return) plus scripts. Only the README lags behind.
So Majkee's word "controller" meant that program shape, not the Codex controller seat.

| Helper | Revised plan | Needs |
|---|---|---|
| `look.sh` | first pilot of `nablarva/.germline/programs/pane-look/`: `controller.md` (it reports, it never authorizes typing) + `scripts/look.sh` + a test | **Majkee's word on the new layout** (the first `programs/` folder in this project) |
| `panewake` | stays in `toolbox/panewake/` during closure; moves whole (source, tests, docs) to germline only after the layout is accepted. One copy, never two | nothing now |
| CACHE builders | **stay private** in `~/.local/share/nablarva/continuity/` (not a cache folder; not public Git), plus a custody pointer. A reviewed version with arguments can later become `.germline/programs/continuity/` | the pointer only |
| the sibling bed's start scripts | its owner's (session-window-X1-surface); this bed does not adopt them. The head only reports that `~/.cache` is a disposable place | Majkee passes it on, or says who tells that bed |

**Two advisers disagreed on the CACHE builders.** Janus said to commit them unchanged into this bed's `scripts/`, which is
public Git. Oraculum said to keep them private and add a pointer. The head takes Oraculum's view: both repos are
public, and nobody needs these copies published. The pointer makes them findable.

**Ledger line (one line, under Standing in relay-X.ledger.md):** where `panewake`, `pane-look` (or `look.sh`), the
private CACHE builders and the private run evidence live, with "keep, never delete, never push" on the private ones.

---

## 4 · The head's own opinion on decision block 15

`written 2026-12-01 16:40 UTC`

### Your rule is right. One test makes it easy to apply

**If nablarva disappeared tomorrow, would the team still want this?** If yes, it goes to `.germline` (the team's).
If no, it goes to `toolbox/` (nablarva's own).

| Helper | Test | Home |
|---|---|---|
| `look.sh` | wanted in every project with panes | `.germline/programs/pane-look/` |
| `panewake` | wanted in every project with panes | `.germline`, moved whole later; `toolbox/` until then |
| the CACHE builder, made general | wanted in every long session | `.germline/programs/continuity/`, later |
| `relaytest`, the tests | about nablarva's relay | `toolbox/` |
| `relaytest`, the sandbox part (bwrap, Landlock, private tmux, cap, T0) | wanted by every group that tests a CLI safely | `toolbox/` now. It is the strongest candidate to become a team program later. |

### Where I would be careful

1. **"Self-learning" needs a pruner.** Laravel Boost works because maintainers curate it and version it. A germline
   that only grows becomes a registry nobody reads. Proposal: a tool enters germline only at a closure, promoted by
   the closing head with a `controller.md`, the same way observations promote. A tool leaves when no RUNBOOK names
   it for a set time. Growth happens at events, not automatically.
2. **Caches on all hosts: copy only what is worth it.**
   - **Code travels by Git** (germline in ia-sync, deploy to each host). It needs no cache mechanism.
   - **The CACHE cards should not travel.** They are rebuilt from a transcript that exists only on its own host, and
     they die with their session.
   - **What is worth copying:** the private run evidence (6.8 MB, used by audits), maybe later private observations.
   - **What must never travel:** sandbox logins. Each host signs in on its own.
   - **Mechanism:** one small bash script with a fixed allowlist of folders, a dry run by default, over tailscale
     ssh, never through Git. **First check the existing ones** (`@ferry`, ia-sync `SYNC_DISCIPLINE.md`) so we do
     not build a second copy.
3. **"All groups use the relay mechanism" makes findability concrete.** Every RUNBOOK that uses the relay already
   points to one chapter: `~/reposoma/raw.guides/bus/res/file-poke.md`. That is the place a group's head opens at
   the moment of need (G-51). **One short "tools" section there** finds everything: pane-look, panewake, the sandbox
   and how to get access. Add the ledger line, and the germline README gets the `programs/` layout it lacks.
4. **Sandbox access for several groups: three rules must travel with it.**
   - **The daily cap is already shared.** It is in code, in one private ledger on the host: 20 live runs a day for
     all groups together, not 20 each. Groups must know that.
   - **The T0 rule** is checked per bed today ("any passed T0"). With several groups, queue Q1 (T0 on the same
     code) stops being optional.
   - **The shared login:** every live run uses the same sandbox home (H4). Two groups running at once would share
     it. I have not seen a lock against that. It needs one, or one group at a time.

### What I would do next, in order

1. `pane-look` as the first germline program (H7), with its `controller.md`.
2. The "tools" section in the bus chapter, plus the ledger line: findability.
3. Sandbox access rules written into the relaytest README: shared cap, T0, one group at a time, no live run without
   your witness.
4. Later, each its own task: panewake moved to germline; the general continuity builder; the private-sync script;
   Q1 and the run lock.
