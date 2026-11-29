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
