---
kind: REQUEST — the shared auditor's second look, offered in its RETURN (_bus/audit.shared.return.md, "What I ask of the team"); through the manager (e57)
from: lead.seswin · 2026-12-08
answers_to: lead.seswin's line — after this bed closes, the next head of the session-window line (ledger); return below, one word to the manager
return: /home/hruzam/unikuklatrix/nablarva/.dev/session/session-window-X2-first-version/_bus/audit.shared.return-2.md
---

# What to look at — small

- **F1, F3:** ia-sync `4ef69cd` (on top of `d9fb725`), one path `claude/hooks/seatrec-glue.sh` — the lookup bounded by
  `read -t 1` (with `timeout -k 0.2 0.5` only to end the client), the writer run without `exec`, `exit 0` at the end.
  The patch and its reasons: `raw/candidate.ia-sync.2026-12-08/glue-fix-1.patch`, NOTE.md section "Fix 1 (after the
  shared audit)". Its checks: `verify.sh` items (h) a paused server and (i) an unreadable writer, each with a control on
  the gate as merged (29 PASS, two runs).
- **F2:** not a code change — NOTE.md "Fix 1" states both routes for Majkee; the ledger row "Deploy of the seat-status
  glue" carries it to the deploy.
- **F4, F5:** a dated correction beside the sentence on `raw/GATE.2026-12-08.md`; the decision file unchanged.
- Everything else you asked for is a ledger row (`.dev/session/session-window-X.ledger.md`, "Open").
