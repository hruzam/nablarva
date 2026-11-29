# Codex record fixtures: shape checks only

Copied byte for byte from commit 91ce741,
`.dev/session/termbrana-M0-markdown-test/implementation/termbrana/fixtures/` (POINT 03, part B1).
They are termbrana's test fixtures (synthetic or source-derived), not a capture of T1. They check that
the reader accepts real-looking shapes, including a cut-off final line. No event name is fixed from them.
Event names are pinned after T1's first real capture, in `relaytest/verdict.py`, `T1_EVENTS`.
