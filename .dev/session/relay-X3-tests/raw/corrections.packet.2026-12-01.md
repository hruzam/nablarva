# Corrections to the packet, before GO or STOP

`from: head (flight · claude 4983b4d5) · written 2026-12-01 02:01 UTC · source: the Codex auditor's blind check, _bus/44.auditor.return.md`
`runs.md rows are never rewritten (its header says so). Corrections live here, and runs.md's header points here.`

## C1 · T2's token total: 38,519 was an earlier counter. The total at the freeze was 58,087

- **Row:** `20261130T132839Z-480a44c1` (T2), tokens column `38519`.
- **What the reader took:** the last `event_msg / token_count` event, at line 29 of the run's Codex record:
  38,519.
- **What the record says at the freeze:** the later `token_usage_record` at line 33 gives a cumulative
  `total_tokens` of **58,087**. It covers a third model call, the escalated request, that has no `token_count`
  event before the freeze.
- **Checked by the head** (2026-12-01 ~02:00 UTC), reading only the token fields of that record.
- **What it does not change:** T2's state and delivery facts. Tokens are not a gate fact.
- **Wider:** every Codex row's tokens column is "the last `token_count` event", which can be lower than the final
  cumulative total. Fixing the reader is a queue item (Q1/Q8 area), after the test loop.

## C2 · RUNBOOK, T2's row in the test table: "predicted, never measured here" is outdated

- **RUNBOOK line 64** says the status code in the raw terminal stream is "(predicted, never measured here)".
- **T2 measured it:** that run's `terminal.raw` holds OSC 7501 `state=blocked:app=codex:kind=permission` before
  the freeze. The auditor found it, and runs.md reports `stream: seen`.
- **The head does not edit the RUNBOOK.** It is the planning head's fixed launcher. This note records the
  mismatch for Majkee or the planning head.

## C3 · Not every live row had a T0 on the same code before it

The auditor recomputed every live row's source hash and found the passed same-code T0 before each one, except:
- **The early T1 rows** `b4f4266e` (commit `3861cf3`) and `6376d498` (commit `d661303`). These are T1 runs 1 and 2;
  run 1 stopped on the model chooser and run 2's read failed. **Neither carries the gate.** The gate's T1 row is run
  3, `d45468cf`, which had its same-code T0 (`6d5d913e`).
- **The first three T0 source hashes** do not reproduce from their named commits: those T0s ran on a working tree
  with uncommitted changes. That is historical; later T0s are clean.

**What this means:** the gate rows all had a same-code T0, but "every live run had one" would be false. The code does
not enforce it yet (`require_t0` accepts any passed T0). That is queue Q1, Majkee's choice B, after the test loop.
