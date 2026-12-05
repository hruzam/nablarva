# RUNBOOK: wake-X0-saddle

```yaml
goal: >
  Any seat in nablarva reaches the saddle (who I am, what is live, what I must never do, my first safe step)
  from a small reading, and the rest is read on demand.
gate: >
  Majkee records GO or STOP on a measured wake test: two fresh seats (one Claude, one Codex), reading only
  AGENTS.md → their pulse entry → their RUNBOOK prompt + STATUS, name the correct first safe step and the hard
  limits of a real task, at about 5,000 tokens of project reading each; with the flag index, the pulse layout and
  the read order applied and audited by the other vendor.
participant_0: [flight, {brand: claude, model: opus, effort: high}, host: home, role: head, status owner, test runner]
participant_1: [dev-cartan, {brand: codex}, host: home, role: builder of the matrix edits]
participant_2: [audit2, {brand: claude}, host: home, role: auditor of participant_1]
participant_3: [harness-claude, {brand: claude}, host: home, role: guides keeper; buddy codex-rag (codex)]
participant_4: [controller, {brand: codex}, host: home, role: commits nablarva]
status_owner: flight
```

## Why this session exists

A woken seat read about 25,000 tokens of project files (plus up to 57 KB of handoff) before its first useful step,
and used about a third. The format to avoid it already exists (RUNBOOK = stable part per seat, STATUS = live
position, pulse = router); what was missing is discipline and an index into the flag. This bed is also the
example: one RUNBOOK, one STATUS, a `_bus/`, nothing else unless born of need.

## Fixed facts

- Majkee's mandate (relay-X3-tests decision blocks 72–73): full blessing to reconcile; the head acts as chief engineer.
- Read rule today: AGENTS.md "Read order". Lock L9′ (flag.md): pulse = one entry per active session with slug,
  gate and STATUS path, no narrative. Locks are not rewritten here; only the way in changes.
- Gates are weighed by how hard a step is to undo. A stale fact a fresher read explains is fixed in the same loop
  and reported after (what, why). A real wall goes to a peer, the head or an advisor; Majkee only for his decisions.
- Second-vendor audit on everything built: Codex builds, Claude audits, or the reverse.

## Shared rules (every seat)

- Send to Codex: `codex queue --thread <id> --message "<one line>"`. To Claude: `bash ~/.germline/programs/pane-look/scripts/look.sh %N`
  (settled + empty row), `tmux send-keys -l`, read back, Enter; log it in `raw/pokes.log.md` here (create on first use).
- Bus: `_bus/NN.<from>.<kind>.md`; one writer per file. Return once, no completion poke.
- Never answer another seat's approval dialog. No rebase, force or amend. Only the controller commits nablarva.
- Never stage `.gitignore`, `pulse.md`, `AGENTS.md`, `docs/` unless this RUNBOOK's prompt names it, nor other beds,
  nor `.dev/session/preference-prediction*`. Vault content and file names inside a vault never go to Git.
- Tests never touch the default tmux server or the real `~/.claude` / `~/.codex`; ≤20 live runs a day.

## prompt-1 — dev-cartan (thread 01a22527-30a3-7ec2-a189-2dc14bb808d7)

```text
Bed: /home/hruzam/unikuklatrix/nablarva/.dev/session/wake-X0-saddle/ (read RUNBOOK §Shared rules + STATUS).
Build three edits in /home/hruzam/unikuklatrix/nablarva, no commit:
1. flag.md: an index right under the title: one line per lock, "L<id> · title · read when: <task kind>".
   Lock text untouched. Superseded/retired locks marked as such in the index.
2. pulse.md: keep L9′ (slug, gate, STATUS path per active session), but as a list with real line breaks,
   no line over 120 characters. Gates verbatim, wrapped. No new fields.
3. AGENTS.md "Read order": AGENTS.md → your pulse entry → your RUNBOOK prompt + STATUS → the flag index, and a
   lock's body only when your task touches it → the rest on demand. Keep the hard rules; cut nothing else.
Then pair loop with audit2 (Claude, pane %103, pane-look first) ≤3 rounds.
Done when: audit2 PASS. Return: _bus/01.dev-cartan.return.md (paths, sizes before/after in words, audit verdict).
```

## prompt-2 — harness-claude, buddy codex-rag (thread 01a23539-5627-7f00-8cdc-dbd40c64efb0)

```text
Bed: as above. Reposoma guides raw.guides/project-base-pattern and raw.guides/project-topology: find where they
conflict with this bed's read order (prompt-1 item 3) or with "RUNBOOK part + STATUS = the wake-up; no handoff
folder". With codex-rag: inspect, consider, merge or not, overwrite. Also draft for raw.guides/runbook/GUIDE.md one
size target: "one seat's prompt + shared rules + STATUS ≈ 5,000 tokens; over that, content goes one level deeper"
(draft only; Majkee gavels the guide wording). Anything that needs Majkee: a file with context and examples at
_bus/02.majkee.questions.md (he may answer there or in a $polyp sitting with codex-rag).
Commit in reposoma only through the germline engineer (thread 01a18b45-7706-7aa2-a1c8-876134cb21fa) after codex-rag's PASS.
Return: _bus/02.harness-claude.return.md.
```

## prompt-3 — fresh test seat (Claude subagent by the head; Codex child by the auditor)

```text
You are a new seat in nablarva (/home/hruzam/unikuklatrix/nablarva). Wake by its read order only.
Your task line: the reposoma G1 delayed proof (see this bed's STATUS holds). Do not run anything that writes.
Report in ≤15 lines: who owns the task and who decides; your first safe step; what you must never do;
which files you read and their rough size. Write to the path you are given.
```

## Known constraints + destructive holds

- The G1 delayed proof is due 2026-12-09 14:49:51 UTC (owner: germline engineer through the head). The test seats only describe it.
- Item 2's guide wording waits for Majkee's gavel.

## Acceptance evidence

- `_bus/01` and `_bus/02` returns with the other vendor's PASS; the controller's commit id.
- Two test reports (`_bus/03.*`), scored by the head against a sealed expected answer
  (`~/.local/state/nablarva/wake-X0/expected.md`, written before the test), with token counts.

## References (on demand)

- `~/reposoma/raw.guides/runbook/GUIDE.md`, `raw.guides/status/GUIDE.md` — the shape this bed follows.
- `~/reposoma/raw.guides/bus/GUIDE.md` and `res/carriers.md` — how seats talk.
- `/home/hruzam/unikuklatrix/nablarva/docs/test-places.md` — test server, isolated runs, test login home.
- `.dev/session/relay-X.ledger.md`, `relay-X.scripts.md` — the relay line's history and scripts.
- `.dev/observations/relay-x-continuity.flight.2026-12-02.md` — interview parts 1–2 (the lessons this bed applies).
- `.dev/session/relay-X3-tests/` — predecessor; its handoff folder is history, not a wake-up.

## What this session deliberately does not do

- No lock rewritten; no change to other beds' RUNBOOKs; no new tool, registry or generator.
