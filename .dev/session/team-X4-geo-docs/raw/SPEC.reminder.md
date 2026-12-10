# Helper 2 · `timer|reminder` — spec (team-X4 P3, claude-seniorDev; Cartan's correction folded in)

**GOAL.** A seat that owes an answer comes back to it, without anyone poking it. One self-armed wake per open
obligation, at its deadline. Nothing else.

**PHILOSOPHY.**
- **Own pane only.** Waking another seat is a completion poke (block 79). The asker watches the file (carriers §3).
- **The task lives in a file, not in memory.** The wake line carries the reason and the path, so a compacted or restarted seat
  can act on the line alone.
- **One wake per deadline, not a heartbeat.** At most one reminder per overrun, then the head owns it. A periodic
  heartbeat is added only if measured missed follow-ups justify it (count useful and false wakes first).
- **No new mechanism.** It reuses `toolbox/panewake` (look-first, idle check, exact read-back, one Enter).

**Frequency (Majkee asked how often):**
- **Once at each phase deadline**, only while the owner still has an unresolved expected result.
- If the result landed first, **cancel** the timer.
- No 30-minute heartbeat by default. Measure for one week, and add one only if missed follow-ups occur.

**Use:**

```sh
# arm, right after accepting a task with a deadline (from the nablarva root)
python3 toolbox/panewake/panewake.py arm --pane %<own> --at 01:30 \
  --line "[reminder] P2 due: write raw/P2.*.md or say why not — task: .dev/session/team-X4-geo-docs/PLAN.md P2"
# cancel when the result lands
python3 toolbox/panewake/panewake.py list ; python3 toolbox/panewake/panewake.py cancel <TIMER_ID>
```

- **Claude seats** may instead keep a background task (`sleep N; echo due`). It wakes the same session without typing. It is used in this bed.
- **Codex seats:** panewake on their own pane, or a timer calling `codex queue` for their own thread. The second is a
  candidate until witnessed on the local daemon (Cartan, TEACH).

**Accept when:** one deadline wake delivered to an idle own pane; one cancelled before firing; one non-idle pane
leads to retries and then "not delivered" logged, with no second line typed.

**Acceptance run · 2026-12-08T23:37:35Z:**
- ✓ deadline wake `9098c4` delivered to own idle pane %123 as one line, `[timer 9098c4] [reminder test] …`
- ✓ `f1985a` cancelled before firing (`panewake list`: cancelled)
- ✓ **case 3 (2026-12-10T08:27Z):** a disposable pane on a private socket kept busy by a ticking spinner line, with an idle-looking
  `❯ ` prompt and the caret at x=2, so only guard 3 (screen settled) fails. Timer `ee0de7`: `--in 4s --retry 3s --max-tries 3`. Log:
  `try 1/3`, `try 2/3`, `try 3/3: not now: the screen changed between two reads 1 s apart`, then
  `done: not delivered (no try found the pane ready); nothing typed`. The fixture screen holds 0 copies of the line. Fixture removed.
  **All three acceptance cases pass.**
