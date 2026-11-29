"""Tolerant reader for Codex session records (`$CODEX_HOME/sessions/**/rollout-*.jsonl`).

It assumes no event names. Every line is kept: a JSON object becomes a Record
(with its 1-based line number), anything else becomes a Malformed entry with the
reason. A final line without a newline may still be mid-write, so it is flagged.
Names such as `type` and `payload.type` are read only as found, never required.
"""
from collections import Counter
from dataclasses import dataclass, field
import json
from pathlib import Path


@dataclass(frozen=True)
class Record:
    line: int
    data: dict
    raw: str

    @property
    def kind(self):
        value = self.data.get("type")
        return value if isinstance(value, str) else None

    @property
    def payload(self):
        value = self.data.get("payload")
        return value if isinstance(value, dict) else None

    @property
    def subtype(self):
        value = (self.payload or {}).get("type")
        return value if isinstance(value, str) else None

    @property
    def timestamp(self):
        return self.data.get("timestamp")

    def strings(self):
        return walk_strings(self.data)

    def contains(self, needle: str) -> bool:
        return any(needle in text for _, text in self.strings())


@dataclass(frozen=True)
class Malformed:
    line: int
    raw: str
    error: str
    unterminated: bool = False  # the file's last line, with no newline after it


@dataclass
class Rollout:
    path: str | None
    records: list = field(default_factory=list)
    malformed: list = field(default_factory=list)
    unterminated_tail: bool = False

    def kinds(self) -> Counter:
        """How often each (type, payload.type) pair occurs, as found."""
        return Counter((record.kind, record.subtype) for record in self.records)

    def where(self, pairs) -> list:
        """Records whose (type, payload.type) is in `pairs`."""
        wanted = set(pairs)
        return [record for record in self.records if (record.kind, record.subtype) in wanted]

    def search(self, needle: str) -> list:
        return [record for record in self.records if record.contains(needle)]


def walk_strings(value, path=()):
    """Yield (path, text) for every string inside nested dicts and lists."""
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from walk_strings(item, path + (key,))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from walk_strings(item, path + (index,))


def parse_jsonl(data: bytes | str, path=None) -> Rollout:
    if isinstance(data, str):
        data = data.encode("utf-8")
    rollout = Rollout(path=None if path is None else str(path))
    lines = data.split(b"\n")
    terminated = data.endswith(b"\n")
    if terminated:
        lines.pop()  # the empty string after the final newline
    rollout.unterminated_tail = bool(data) and not terminated
    for number, chunk in enumerate(lines, start=1):
        last_open = rollout.unterminated_tail and number == len(lines)
        try:
            text = chunk.decode("utf-8")
        except UnicodeDecodeError as error:
            rollout.malformed.append(Malformed(number, chunk.decode("utf-8", "replace"),
                                               f"not UTF-8: {error.reason}", last_open))
            continue
        if not text.strip():
            continue
        try:
            value = json.loads(text)
        except ValueError as error:
            rollout.malformed.append(Malformed(number, text, f"not JSON: {error.msg}", last_open))
            continue
        if not isinstance(value, dict):
            rollout.malformed.append(Malformed(number, text, "not a JSON object", last_open))
            continue
        rollout.records.append(Record(number, value, text))
    return rollout


def read_rollout(path: Path) -> Rollout:
    return parse_jsonl(Path(path).read_bytes(), path)


def find_rollouts(codex_home: Path) -> list[Path]:
    """Regular `rollout-*.jsonl` files under `<codex_home>/sessions`, sorted.

    Symlinks are skipped, and so is anything that resolves outside `codex_home`:
    a run's records must never lead the reader into a real home.
    """
    home = Path(codex_home)
    sessions = home / "sessions"
    if not sessions.is_dir() or sessions.is_symlink():
        return []
    root = home.resolve()
    found = []
    for path in sessions.rglob("rollout-*.jsonl"):
        if path.is_symlink() or not path.is_file():
            continue
        if any((home / parent).is_symlink() for parent in path.relative_to(home).parents
               if parent != Path(".")):
            continue
        if not path.resolve().is_relative_to(root):
            continue
        found.append(path)
    return sorted(found)
