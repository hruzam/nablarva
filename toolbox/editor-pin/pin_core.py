"""
pin_core.py — pure pin logic, zero editor-framework dependency
Experiment : H5 / H6 — editor line-pin → agent context wire
Path       : D (append-only store)

Pure Python. No editor SDK imports. Import freely from tests or scripts.

H6 note: this is the LOCAL experiment copy — the bricks/python/pin_core/ brick is
FROZEN until H6's reality check. Extensions here (root evidence, global store path)
are disposable experiment code; they do NOT touch the brick.
"""

import json
import os
from typing import Optional, Tuple


GLOBAL_STORE = os.path.expanduser("~/.wires/pins.jsonl")  # wiring truth: ~/.wires/README.md card


def find_git_root(file_path: str) -> Optional[str]:
    """
    Walk up from file_path's directory to the first directory containing a .git
    entry (file or directory).  Returns the absolute path of that directory, or
    None if no .git is found before the filesystem root.

    Called by the editor plugin at pin time — H6 root evidence.
    Unsaved buffers pass "(unsaved buffer)" as file_path; the sentinel is detected
    and None is returned so the caller can omit root from the record.
    """
    if not file_path or file_path == "(unsaved buffer)":
        return None
    directory = os.path.dirname(os.path.abspath(file_path))
    while True:
        if os.path.exists(os.path.join(directory, ".git")):
            return directory
        parent = os.path.dirname(directory)
        if parent == directory:
            # reached filesystem root without finding .git
            return None
        directory = parent


def normalize_range(a: int, b: int) -> Tuple[int, int]:
    """Return (start, end) with start <= end, whatever order a and b were given in."""
    return (min(a, b), max(a, b))


def build_pin(file_path: str, text: str, line_idx: int, context_lines: int = 3) -> dict:
    """
    Build a pin dict from raw buffer text and a 0-based line index.

    Mirrors _build_pin's math:
      - line_num = line_idx + 1  (1-based)
      - context window clamped to [0, last_line]

    Args:
        file_path     : absolute path (or "(unsaved buffer)")
        text          : full buffer content as a single string
        line_idx      : 0-based index of the cursor line
        context_lines : lines of context above and below

    Returns dict:
        file      — file_path as supplied
        line      — 1-based line number
        snippet   — context window text (joined lines, no trailing newline added)
        formatted — "file:line\n---\nsnippet\n---"
    """
    lines = text.split("\n")
    last_line = len(lines) - 1

    top = max(0, line_idx - context_lines)
    bot = min(last_line, line_idx + context_lines)

    snippet = "\n".join(lines[top : bot + 1])
    line_num = line_idx + 1
    formatted = f"{file_path}:{line_num}\n---\n{snippet}\n---"

    return {
        "file": file_path,
        "line": line_num,
        "snippet": snippet,
        "formatted": formatted,
    }


def serialize_jsonl(
    pin: dict,
    session: str,
    ts: str,
    root: Optional[str] = None,
    **extra_fields
) -> str:
    """
    Serialize a pin to a compact single JSON line (no trailing newline).

    Mandatory keys: ts, file, line, snippet.
    Optional keys:
        session — vestigial annotation (H5 origin); kept for traceability; NEVER
                  used for binding or claiming (H6 read-time thesis).
        root    — git-root path computed by find_git_root(); the primary claim
                  predicate in H6.  Omitted from the record when None (unsaved
                  buffer, or no .git found).

    H6 evidence schema is OPEN: extra keyword args can be added in future
    (e.g. line_end, tmux_session, pane) without redesigning the claim predicate —
    any tag=value pair is valid; claim-pins.sh filters by conjunction.
    Extra kwargs are appended after root, in the order supplied.

    Args:
        pin          : dict returned by build_pin
        session      : agent session label (vestigial — see above)
        ts           : ISO-8601 timestamp string
        root         : absolute path to git root, or None
        **extra_fields : open-schema extension fields (e.g. line_end=42)

    Returns:
        One-line JSON string (no trailing newline).
    """
    record = {
        "ts": ts,
        "session": session,
        "file": pin["file"],
        "line": pin["line"],
        "snippet": pin["snippet"],
    }
    if root is not None:
        record["root"] = root
    record.update(extra_fields)
    return json.dumps(record, separators=(",", ":"), ensure_ascii=False)


def read_last_line(store_path: str) -> Optional[str]:
    """
    Read the last non-empty line from store_path without loading the whole file.
    Returns None if the file does not exist or is empty.

    Used by dedup check: cheap tail read avoids full store scan.
    """
    if not os.path.exists(store_path):
        return None
    # Read up to 4096 bytes from the end — enough for any single JSONL record.
    try:
        with open(store_path, "rb") as fh:
            fh.seek(0, 2)
            size = fh.tell()
            if size == 0:
                return None
            read_size = min(size, 4096)
            fh.seek(-read_size, 2)
            tail = fh.read(read_size).decode("utf-8", errors="replace")
        lines = [l.strip() for l in tail.splitlines() if l.strip()]
        return lines[-1] if lines else None
    except OSError:
        return None


def append_to_store(store_path: str, jsonl_line: str) -> None:
    """
    Append one JSONL line to store_path, creating parent directories if needed.
    Never truncates — always appends.

    Args:
        store_path : absolute path to the .jsonl file
        jsonl_line : a single JSON line (without trailing newline; one is added here)
    """
    os.makedirs(os.path.dirname(store_path), exist_ok=True)
    with open(store_path, "a", encoding="utf-8") as fh:
        fh.write(jsonl_line + "\n")


def format_pins_compact(pins, collapse_repeated=True):
    """
    Format a list of pin dicts for agent consumption.

    Args:
        pins (list[dict]): list of dicts with keys: file, line, snippet.
        collapse_repeated (bool): when True (default), subsequent pins from the same
            file show only line number with "(same file)" marker — address processed once.
            When False, every pin shows its full file path regardless of repetition.

    Returns:
        str: formatted multi-pin block.
    """
    out = []
    last_file = None

    for pin in pins:
        f = pin.get("file", "?")
        l = pin.get("line", "?")
        s = pin.get("snippet", "")

        if collapse_repeated and f == last_file:
            header = f"  :{l}  (same file)"
        else:
            header = f"{f}:{l}"
            last_file = f

        out.append(f"{header}\n---\n{s}\n---")

    return "\n\n".join(out)
