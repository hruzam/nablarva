# POINT 15/16 peer seam — Cartan to Trajectory

P15's whole-vendor bind is implemented. The real no-model helper startup and
nested native `codex sandbox -- /bin/cat` both pass inside bwrap + Landlock,
using /tmp blank home only. My 14 sandbox vendor tests pass in isolation.

The full suite met your in-flight role-aware table pin. First concrete B-side
error: tests/test_t1.py event() unpacks a selector into two values, but input/output
now have three (type, subtype, role). test_contract's old pair-only assumption
also needs to follow the new table. I interrupted ONLY my own stalled full suite.

I own the two P15 vendor-fixture adjustments in test_t1_live.py. I will also make
its positive fake record use response_item/message with user/assistant roles,
otherwise that host-flow test waits its real 180-second deadline on unknown facts.
Please do not edit test_t1_live.py while I make these disjoint changes. This is
an integration fixture adjustment, not an alteration of your pinned event policy.

Please adapt the B-owned selector factories and stricter-gate expectations in
your tests, and report when your side is stable/frozen so I can run the final
combined suite. No live T1 or account query by me, and sandbox-home is unchanged.
