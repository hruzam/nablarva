"""
test_pin_core.py — plain assert tests for pin_core.py
No pytest dependency. Run with: python3 test_pin_core.py
Exit 0 on pass, non-zero (unhandled exception) on failure.
"""

import json
import os
import sys
import tempfile

# Allow running from anywhere by inserting the experiment dir on the path.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pin_core


# ── helpers ────────────────────────────────────────────────────────────────────

def make_text(n_lines):
    """Return a buffer string with n_lines, each 'line N'."""
    return "\n".join(f"line {i}" for i in range(n_lines))


# ── 1. Line-number correctness ─────────────────────────────────────────────────

def test_line_number_correctness():
    text = make_text(20)          # lines 0–19
    pin  = pin_core.build_pin("/f.py", text, 10, context_lines=3)
    assert pin["line"] == 11, f"expected line 11, got {pin['line']}"
    # snippet should contain cursor line
    assert "line 10" in pin["snippet"], "cursor line missing from snippet"
    print("PASS test_line_number_correctness")


# ── 2. Context clamp at file head ──────────────────────────────────────────────

def test_context_clamp_head():
    text = make_text(20)
    # cursor at line index 1 — 3 lines above would go negative
    pin  = pin_core.build_pin("/f.py", text, 1, context_lines=3)
    # snippet must start from line 0 (no negative index)
    first_snippet_line = pin["snippet"].split("\n")[0]
    assert first_snippet_line == "line 0", \
        f"expected snippet to start at 'line 0', got '{first_snippet_line}'"
    # line number must be 2 (1-based)
    assert pin["line"] == 2, f"expected line 2, got {pin['line']}"
    print("PASS test_context_clamp_head")


# ── 3. Context clamp at file tail ──────────────────────────────────────────────

def test_context_clamp_tail():
    text     = make_text(10)       # lines 0–9, last index = 9
    last_idx = 9
    pin      = pin_core.build_pin("/f.py", text, last_idx, context_lines=3)
    last_snippet_line = pin["snippet"].split("\n")[-1]
    assert last_snippet_line == "line 9", \
        f"expected snippet to end at 'line 9', got '{last_snippet_line}'"
    assert pin["line"] == 10, f"expected line 10, got {pin['line']}"
    print("PASS test_context_clamp_tail")


# ── 4. JSONL shape ─────────────────────────────────────────────────────────────

def test_jsonl_shape():
    text    = make_text(10)
    pin     = pin_core.build_pin("/src/foo.py", text, 5, context_lines=2)
    jsonl   = pin_core.serialize_jsonl(pin, "my-session", "2026-07-16T00:00:00Z")

    # must be parseable as JSON
    record  = json.loads(jsonl)

    # all five keys present
    required = {"ts", "session", "file", "line", "snippet"}
    missing  = required - record.keys()
    assert not missing, f"missing keys in JSONL: {missing}"

    # spot-check values
    assert record["session"] == "my-session"
    assert record["file"]    == "/src/foo.py"
    assert record["line"]    == 6          # line_idx=5 → 1-based=6
    assert record["ts"]      == "2026-07-16T00:00:00Z"

    # single line — no embedded newlines
    assert "\n" not in jsonl, "JSONL line must not contain newlines"
    print("PASS test_jsonl_shape")


# ── 5. Append-not-truncate ─────────────────────────────────────────────────────

def test_append_not_truncate():
    with tempfile.TemporaryDirectory() as tmpdir:
        store = os.path.join(tmpdir, "subdir", "pins", "test.jsonl")

        text = make_text(5)
        pin1 = pin_core.build_pin("/a.py", text, 2)
        pin2 = pin_core.build_pin("/b.py", text, 4)

        line1 = pin_core.serialize_jsonl(pin1, "s", "2026-07-16T00:00:01Z")
        line2 = pin_core.serialize_jsonl(pin2, "s", "2026-07-16T00:00:02Z")

        pin_core.append_to_store(store, line1)
        pin_core.append_to_store(store, line2)

        with open(store, encoding="utf-8") as fh:
            lines = [l for l in fh.read().splitlines() if l]

        assert len(lines) == 2, f"expected 2 lines in store, got {len(lines)}"

        r1 = json.loads(lines[0])
        r2 = json.loads(lines[1])
        assert r1["file"] == "/a.py", f"first entry wrong: {r1['file']}"
        assert r2["file"] == "/b.py", f"second entry wrong: {r2['file']}"
        print("PASS test_append_not_truncate")


# ── 6. Compact formatting with file collapsing ─────────────────────────────────

def test_format_pins_compact_collapses_same_file():
    pins = [
        {"file": "/src/main.py", "line": 10, "snippet": "line ten"},
        {"file": "/src/main.py", "line": 20, "snippet": "line twenty"},
        {"file": "/src/other.py", "line": 5,  "snippet": "other file"},
        {"file": "/src/main.py", "line": 30, "snippet": "back to main"},
    ]
    result = pin_core.format_pins_compact(pins)

    # first main.py pin should have full path
    assert "/src/main.py:10" in result
    # second main.py pin should have (same file) marker
    assert "  :20  (same file)" in result
    # other.py pin should have full path (new file)
    assert "/src/other.py:5" in result
    # third main.py pin should have full path (file changed then came back)
    assert "/src/main.py:30" in result

    # switch off — all pins show full path
    result_full = pin_core.format_pins_compact(pins, collapse_repeated=False)
    assert result_full.count("/src/main.py") == 3  # all three main.py pins show full path
    assert "(same file)" not in result_full

    print("PASS test_format_pins_compact_collapses_same_file")


# ── 7. Range normalization ─────────────────────────────────────────────────────

def test_normalize_range():
    assert pin_core.normalize_range(3, 7) == (3, 7), "a<b must keep order"
    assert pin_core.normalize_range(7, 3) == (3, 7), "a>b must swap"
    assert pin_core.normalize_range(5, 5) == (5, 5), "a==b must be unchanged"
    print("PASS test_normalize_range")


# ── run all ────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    test_line_number_correctness()
    test_context_clamp_head()
    test_context_clamp_tail()
    test_jsonl_shape()
    test_append_not_truncate()
    test_format_pins_compact_collapses_same_file()
    test_normalize_range()
    print("\nAll tests passed.")
