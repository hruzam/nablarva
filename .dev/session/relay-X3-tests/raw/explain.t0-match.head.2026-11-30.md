# Should a live test check that T0 passed on the same code? An explanation for Majkee

`from: head (flight · claude 4983b4d5) · to: Majkee · written 2026-11-30 23:17 UTC`
`Nothing to decide tonight. dev-cartan answers the same question in POINT 37, and then you choose.`

## 1. What T0 is

T0 is the safety check of the sandbox. It uses no tokens and takes **under 1 second** (correction, 23:29 UTC: I first
wrote "about 35 seconds". 35 s is only its time limit; the real runs take 0.4–0.5 s). It proves three things:

- the tested CLI cannot see your real `~/.codex` and `~/.claude`;
- it cannot reach your normal tmux (your team panes);
- after the test, everything is cleaned up: no process is left, and the socket is gone.

T1, T2 and T2b are the live tests. They use tokens and your time as a witness. They are only safe if the sandbox
is safe. So the rule is: **no live test without a passed T0.**

## 2. What the code checks today

Before a live test starts, the code (`require_t0` in `t1.py`) asks one question:

> "Is there **any** row in runs.md where T0 passed?"

If yes, the live test starts.

## 3. The gap

The code does not ask **which version of the code** that T0 tested.

runs.md has 7 T0 rows now. Each one tested a different version of the code:

| T0 run | code commit | fingerprint of the test files |
|---|---|---|
| 2026-11-29 11:17 | c09bc38 | 8131488d |
| 2026-11-29 11:27 | 3defbf5 | 65c825b6 |
| 2026-11-29 11:37 | 7f09734 | b425c3b4 |
| 2026-11-30 02:38 | dcda9b1 | 1c47e034 |
| 2026-11-30 03:09 | 6803b91 | 4bf2c903 |
| 2026-11-30 03:38 | b7a1b64 | f515bc3d |
| 2026-11-30 14:29 | c682964 | 08ef388d ← the code tonight's run used |

The "fingerprint" is one number computed from the content of every file in `toolbox/relaytest/`. If any file
changes, even by one character, the fingerprint changes. Every row in runs.md records it, for T0 and for live
tests.

**An example of the risk.** On 2026-11-30, the commit for POINT 26 changed the sandbox for every test (it dropped
`CLAUDE_CONFIG_DIR`). Suppose nobody had run T0 after it. The code would still say "yes, T0 passed", because the
old rows passed. But those rows tested the **old** sandbox. The live test would then run in a sandbox nobody had
checked. In the worst case, the CLI could see your real home or your tmux. That is exactly what T0 exists to stop.

## 4. Why it has not gone wrong so far

Two hand rules protect us:

1. **After every commit, the controller runs one T0** (for example POINT 26, step 2).
2. **Before every live run, I compare by hand:** the commit and the fingerprint of the code in `relay-run` must
   equal the newest passed T0 row. Tonight: `c682964` + `08ef388d`, equal to the T0 row from 14:29. I did this
   check at 22:07 UTC, before you started.

## 5. Why a hand rule is weak

- It depends on me remembering. Today I wrote a wrong clock time twice. The same kind of slip could happen here.
- After an autocompact, a new head may not know the rule.
- If you run a live test alone, or a future session uses this tool, nobody checks.

## 6. The options

**A. Leave it as it is.** I keep checking by hand.
- Cost: nothing.
- Risk: it depends on discipline.

**B. The code checks it.** Before a live test, the code computes its own commit and fingerprint (the function
already exists; it writes them into every row). It accepts only a passed T0 row **with the same two values**. If
none exists, it stops before any token is spent, with a clear message: "run T0 first on this code".
- Cost: I first wrote "a small change in `t1.py`". **That was too optimistic; see §8.**
- Effect: every code change needs a new T0 before a live run. That is already our process, so nothing new for you.
  T0 uses no tokens, but it counts as 1 of the 20 runs a day.
- A bonus: the fingerprint also covers files changed but not committed. An uncommitted edit would also stop a live
  run.

**C. The code only warns, and does not stop.**
- Weak: a warning on a busy screen is easy to miss.

## 7. My recommendation

**B.** It turns a hand rule into a code rule, it is small, and it reuses what already exists.

But it changes when a live test is allowed to start, so it is your decision. I wait for dev-cartan's answer in
POINT 37 (what exactly it would touch). Then I put the choice to you in `ASK.majkee.md`, A7.

Nothing changes for the next run. I have checked it by hand, as before.

## 8. dev-cartan's answer (POINT 37, 2026-11-30 23:19 UTC). It corrects my cost estimate

dev-cartan agrees with the idea: the code should check a T0 for **this** code, not any old T0. It adds four points
I had missed:

1. **What exactly must match?** Today the fingerprint covers **all** files in `toolbox/relaytest/`, including the
   tests and the README.
   - **Strict:** any edit, even a typo in the README, needs a new T0. T0 uses no tokens and takes under 1 s, but
     it counts as 1 of 20 runs a day.
   - **Narrow:** a fingerprint of the running code only, without tests and README. Fewer T0s, but a new
     fingerprint to define.
   - **The commit alone is not enough:** it misses files that are changed but not committed.
2. **Use the full fingerprint.** runs.md shows only the first 12 characters. The full value is in the T0 run's
   private `summary.json`.
3. **Record which T0 opened the gate,** in the live run's evidence, so it can be checked later.
4. **A CLI update** (a new Codex or Claude version) or a new sandbox setup could also make an old T0 stale. A rule
   is needed: must the CLI versions match too?

**What it touches:** `require_t0`; the shared fingerprint function; the T1, T2 and T2b callers (or one shared
launcher); reporting; and their tests. That is **not small**. It also touches `t2b.py`, which dev-trajectory is
changing right now.

## 9. My recommendation now (2026-11-30 23:21 UTC)

- **Still B, but not now.** Build it after T2b is finished, as its own task, so it does not collide with the T2b
  fix.
- **Strict fingerprint** (all files), plus the same CLI versions. It is the simplest rule to trust. Extra T0s are
  cheap; only the daily count of 20 is a real limit.
- **Until then, I keep checking by hand** before every live run, as tonight.

--- 

>from-majkee-01:
>It can wait untill end of test loop -> separate `dev*` side-quest.
> . I agree with your lean and also order. Please for adding to line (workflow queue). Do you have anythink, or runnng from `memory`?
> Do we need special part of development in general as skill or let's say special working plan| RUNBOOK plan| any your own solution?
> Does it require new buddy, skill? 
> from-majkee-01-END

---
>from-head-01 (2026-12-01 00:05 UTC):
>
>**Agreed:** B, later, as a separate dev side-quest after the test loop. Strict fingerprint plus the same CLI
>versions.
>
>**"Do you have anything, or running from memory?"** Honestly, mostly from memory. The deferred items lived in
>STATUS lines and in my compaction summary, and there was no queue file. That is weak: an autocompact can drop an
>item silently.
>
>**Now there is one:** `queue.md` in this bed: a plain list, one line per item. (First named `program.pulse.md`;
>renamed after your note that the `/program-pulse` skill has not been used for a long time. Only its line shape is
>borrowed.)
>- One line per task, with its status, the files it owns, its gate, and a pointer to its detail.
>- This item is Q1. Three more dev items (Q2–Q4) and the head's closure steps (H1–H6) are there too, all
>  **parked**.
>
>**"Special plan, RUNBOOK, own solution? A new buddy or skill?"** No new buddy and no new skill. What exists is
>enough:
>- **Small side-quest** (Q1–Q4, a few tasks): run from `queue.md` in this bed after the test loop, with the
>  same flow (POINT, build, @Assay, commit, T0).
>- **If it grows** (more than a handful of tasks, or a new goal), the planning-head writes a RUNBOOK for its own
>  bed with `/runbook`, and the parked lines move there.
>
>from-head-01-END
