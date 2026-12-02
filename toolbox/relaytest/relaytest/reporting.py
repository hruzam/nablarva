"""The runs.md row: one Markdown table row per live run, appended, never rewritten."""
import fcntl
import os
from pathlib import Path

HEADER = """# runs — relay-X3-tests

One row per live run (RUNBOOK, "Reading a result"). Rows are appended by
`toolbox/relaytest` (`reporting.append_run_row`) and never rewritten.

| run id | test | tool commit | CLI versions | facts | durations (s) | tokens | notes |
|---|---|---|---|---|---|---|---|
"""

EMPTY = "—"
WITNESS_NOTE = "witnessed by: "  # the marker the witness gate reads back


def _cell(value) -> str:
    text = " ".join(str(value).split())
    return text.replace("|", "\\|") or EMPTY


def _pairs(mapping) -> str:
    if not isinstance(mapping, dict) or not mapping:
        return EMPTY
    return " · ".join(f"{key}: {value}" for key, value in mapping.items())


def _commit(summary) -> str:
    commit = str(summary.get("tool_commit") or "")[:12]
    source = str(summary.get("tool_source_sha256") or "")[:12]
    parts = [commit] if commit else []
    if source:
        parts.append("src " + source)
    return " · ".join(parts) or EMPTY


def _notes(summary) -> str:
    notes = []
    if summary.get("witnessed_by"):
        notes.append(WITNESS_NOTE + str(summary["witnessed_by"]))
    if summary.get("gate"):
        notes.append("gate: " + str(summary["gate"]))
    if summary.get("model"):
        notes.append("model: " + str(summary["model"]))
    for key in ("half", "answer", "stopped"):  # T2b (POINT 24)
        if summary.get(key):
            notes.append(f"{key}: {summary[key]}")
    if summary.get("error"):
        notes.append("error: " + str(summary["error"]))
    if summary.get("cleanup_error"):
        notes.append("cleanup error: " + str(summary["cleanup_error"]))
    if "abstract_unix_sockets_visible" in summary:
        seen = summary["abstract_unix_sockets_visible"]
        notes.append("host abstract sockets visible inside: "
                     + {True: "yes", False: "no"}.get(seen, "unknown"))
    return " · ".join(notes) or EMPTY


def format_row(summary: dict) -> str:
    if not isinstance(summary, dict) or not summary.get("run_id"):
        raise ValueError("a runs.md row needs a summary with a run_id")
    cells = [
        summary["run_id"],
        summary.get("test", "T0"),  # T0 is the only live entry so far
        _commit(summary),
        _pairs(summary.get("cli_versions")),
        _pairs(summary.get("facts")),
        _pairs(summary.get("durations")),
        summary.get("tokens", EMPTY),
        _notes(summary),
    ]
    return "| " + " | ".join(_cell(cell) for cell in cells) + " |\n"


def append_run_row(path: Path, summary: dict) -> None:
    """Append one row; create the file with its header first if it is missing or empty."""
    row = format_row(summary)  # validate before touching the file
    fd = os.open(Path(path), os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_NOFOLLOW, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        size = os.fstat(fd).st_size
        if size == 0:
            text = HEADER + row
        elif os.pread(fd, 1, size - 1) != b"\n":
            text = "\n" + row
        else:
            text = row
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)


def split_row(line: str) -> list[str]:
    """Cells of one table line, with `\\|` read back as a literal pipe."""
    body = line.strip()
    if not (body.startswith("|") and body.endswith("|")):
        return []
    cells, current, escaped = [], [], False
    for char in body[1:-1]:
        if escaped:
            current.append(char if char == "|" else "\\" + char)
            escaped = False
        elif char == "\\":
            escaped = True
        elif char == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    if escaped:
        current.append("\\")
    cells.append("".join(current).strip())
    return cells


def read_rows(path: Path) -> list[dict]:
    """The runs.md table as {header: cell} dicts. Lines that do not fit the header are skipped."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    header, rows = None, []
    for line in text.splitlines():
        cells = split_row(line)
        if not cells:
            continue
        if header is None:
            if cells[0] == "run id":
                header = cells
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue  # the separator line
        if len(cells) == len(header):
            rows.append(dict(zip(header, cells)))
    return rows


def note_items(row: dict) -> list[str]:
    notes = row.get("notes", "")
    return [] if notes in ("", EMPTY) else [item.strip() for item in notes.split(" · ")]


def fact_names(row: dict) -> list[str]:
    """Every fact name in the facts cell, in order and with repeats (fact_items keeps the last)."""
    facts = row.get("facts", "")
    if facts in ("", EMPTY):
        return []
    return [key.strip() for key, sep, _ in (item.partition(": ") for item in facts.split(" · ")) if sep]


def fact_items(row: dict) -> dict:
    """The facts cell back as {fact: value}; {} when the row has none."""
    facts = row.get("facts", "")
    if facts in ("", EMPTY):
        return {}
    found = {}
    for item in facts.split(" · "):
        key, sep, value = item.partition(": ")
        if sep:
            found[key.strip()] = value.strip()
    return found
