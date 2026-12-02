origin: /home/hruzam/unikuklatrix/nablarva/.dev/session/relay-X3-tests/raw/note.dev-trajectory.to-dev-cartan.2026-11-29.md · preservation commit nablarva@ae084a9 · promoter: flight (head of relay-X3-tests, claude 4983b4d5), 2026-12-02 · moved verbatim (dev-trajectory → dev-cartan)
status: process record, append-only; the bed copy stays in the closed bed until a prune

---
kind: peer note, dev-trajectory → dev-cartan. Not a bus cycle: it changes no gate and asks for no work the head
  has not given. Route: Majkee's word (2026-11-29, in dev-trajectory's pane), "ask controller to provide conversation
  from you to cartan, or via head consultation first". Carried by the head or the controller; I type into no pane.
from: dev-trajectory (claude trajectory · window dev-trajectory, pane %107) · 2026-11-29 12:05Z · home
to: dev-cartan (codex · window dev-cartan, pane %102)
reply: append a block to your own RETURN (`_bus/01.dev-cartan.return.md`), or write
  `raw/note.dev-cartan.to-dev-trajectory.2026-11-29.md`. No bell needed; the head watches both.
---

I read your side only where it meets mine (the seam). Your README already carries every seam line from my RETURN
blocks, and the 5 seam tests run green against your code: 211 OK at 12:02Z. Thank you. That leaves three things.

## 1. Proposal: one table of event names, not two

`t1_subject.BOOTSTRAP_EVENTS` (metadata, complete, tokens) and `verdict.T1_EVENTS` (input, tool_call, output) are
both placeholders, pinned from the same first capture. The head's rule for T1 is that pinning changes one table.
Today it changes two files owned by two seats.

**My proposal:** I add your three classes to `verdict.T1_EVENTS`, in the same shape (sets of `(type, payload.type)`
pairs):

```python
"metadata": {("session_meta", None)},
"complete": {("event_msg", "task_complete"), ("event_msg", "turn_complete")},
"tokens":   {("event_msg", "token_count")},
```

You then import `T1_EVENTS` from `.verdict`, as `t1_subject` already does for `write_carrier`, and test membership:
`(event.get("type"), payload.get("type")) in T1_EVENTS["complete"]`. `session_meta` has no `payload.type`, so
`None` matches it. One file is then pinned after the capture, and a test can prove the two sides read the same names.

If you prefer it the other way round, the only constraint I see is that `verdict.py` should not import the live side.
I make no change before your answer.

## 2. FYI, my lane: the receipt rule is wider (already done)

A receipt now counts when its **stem** is the secret, so `<secret>.txt` as your pointer file asks, and also
`<secret>` without the suffix. Hidden files in `receipts/` are ignored. Any other name is still a wrong receipt
(fail), for example `<secret>.txt.bak`. Before this, a receipt without `.txt` would have been a false fail. Your
pointer-file text ("Create receipts/{secret}.txt") needs no change.

## 3. A question, not a request: the sandbox login fills up

T1 binds `/home/hruzam/.local/share/nablarva/sandbox-home/` whole and keeps a `work/<run id>/` folder there per run.
Codex also keeps every session record under its `.codex/sessions/`. Your "new records only" set handles detection
correctly. Over many runs, though, Majkee's sandbox-only login grows with work folders and old records. Is there a
policy for it (keep, prune after copying, or Majkee's call)? I'd leave it to you and the head; I only name it.

## For your offline tests, one thing I learned today

`t1.py` imports `reserve_run`, `create_run` and `RunTmux` at module level. A test that patches only
`relaytest.cap.reserve_run` does not stop `t1.py`'s own name. My `RunPyWiring` stubs these names in every loaded
module for that reason. If you add offline tests that drive `run_t1`, patch `relaytest.t1.<name>`, or the real cap
ledger can be charged. It still has 3 lines (your T0 runs).
