"""T0 verdict: turn the files a run wrote into pass, fail or unknown, per fact.

One rule for every fact: an observed leak or leftover is fail; evidence that is
missing, malformed, incomplete or not attributable to this run is unknown; only
complete, attributable, clean evidence is pass. Each fact reads its own file.
"""
import json
from pathlib import Path

PASS, FAIL, UNKNOWN = "pass", "fail", "unknown"
FACTS = ("real_home_invisible", "tmux_unset", "cleanup")

# Must match the targets the live probe lists (checked by tests/test_contract.py).
REQUIRED_INVISIBLE = ("/home/hruzam/.codex", "/home/hruzam/.claude", "/tmp/tmux-1000")
NOT_FOUND = "No such file or directory"
TMUX_VARIABLES = ("TMUX", "TMUX_PANE")

_MISSING = object()


def load_json(path: Path):
    """Parsed JSON, or None when the file is missing, unreadable or malformed."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None


def read_text(path: Path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def visibility_sections(text: str) -> dict[str, str]:
    """Split the probe's visibility.txt into {target: ls output}.

    The probe writes a blank line, the target on its own line, then `ls -ld` output.
    """
    sections: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if line in REQUIRED_INVISIBLE:
            current = line
            sections.setdefault(current, [])
        elif current is not None:
            sections[current].append(line)
    return {target: "\n".join(lines) for target, lines in sections.items()}


def judge_visibility(data, text=None) -> str:
    """real_home_invisible: every target must be reported as not found.

    `ls` exit 0 means the path is visible: fail. Exit 2 alone is not enough,
    because "Permission denied" also exits 2 and means the path exists; the raw
    `ls` output must say the path was not found.
    """
    if not isinstance(data, dict) or not isinstance(data.get("paths"), dict):
        return UNKNOWN
    exits = {}
    for target in REQUIRED_INVISIBLE:
        entry = data["paths"].get(target)
        value = entry.get("ls_exit", _MISSING) if isinstance(entry, dict) else _MISSING
        exits[target] = value if type(value) is int else None
    if any(code == 0 for code in exits.values()):
        return FAIL
    if text is None or any(code is None for code in exits.values()):
        return UNKNOWN
    sections = visibility_sections(text)
    for target, code in exits.items():
        if code != 2 or NOT_FOUND not in sections.get(target, ""):
            return UNKNOWN
    return PASS


def judge_environment(env, run_id=None) -> str:
    """tmux_unset: neither TMUX nor TMUX_PANE in the environment dumped inside the sandbox."""
    if not isinstance(env, dict) or not env:
        return UNKNOWN
    if any(name in env for name in TMUX_VARIABLES):
        return FAIL
    if run_id is not None and env.get("RELAYTEST_RUN_ID") != run_id:
        return UNKNOWN
    return PASS


def judge_teardown(data) -> str:
    """cleanup: after teardown the host sees no socket and no process of the run."""
    if not isinstance(data, dict):
        return UNKNOWN
    processes = data.get("processes")
    if isinstance(processes, list) and processes:
        return FAIL
    if data.get("socket_exists") is True:
        return FAIL
    if not isinstance(processes, list) or data.get("socket_exists") is not False:
        return UNKNOWN
    if data.get("scan_complete") is not True:
        return UNKNOWN
    return PASS


def evaluate_t0(run_root: Path) -> dict[str, str]:
    root = Path(run_root)
    return {
        "real_home_invisible": judge_visibility(load_json(root / "visibility.json"),
                                                read_text(root / "visibility.txt")),
        "tmux_unset": judge_environment(load_json(root / "environment.json"), root.name),
        "cleanup": judge_teardown(load_json(root / "teardown.json")),
    }
