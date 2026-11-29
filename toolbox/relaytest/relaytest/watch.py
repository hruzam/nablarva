"""Offline loop: re-run the unittest suite whenever a file under toolbox/relaytest changes.

Polls modification times (inotifywait is not installed). Costs no tokens and starts
no server: it only runs `python3 -m unittest discover toolbox/relaytest/tests`.
"""
from pathlib import Path
import subprocess
import sys
import time

TOOL = Path("toolbox/relaytest")
IGNORED_DIRS = {"__pycache__", ".git"}
IGNORED_SUFFIXES = (".pyc", ".swp", ".swx", "~")


def test_command() -> list[str]:
    return [sys.executable, "-m", "unittest", "discover", str(TOOL / "tests")]


def snapshot(tool_root: Path) -> dict[str, tuple[int, int]]:
    """{relative path: (mtime_ns, size)} for every watched file; adds and deletes show as key changes."""
    state = {}
    root = Path(tool_root)
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if IGNORED_DIRS.intersection(relative.parts) or path.name.startswith(".#"):
            continue
        if path.name.endswith(IGNORED_SUFFIXES):
            continue
        try:
            info = path.stat()
        except FileNotFoundError:
            continue  # deleted between listing and stat
        if path.is_file():
            state[str(relative)] = (info.st_mtime_ns, info.st_size)
    return state


def run_tests(repo_root: Path) -> int:
    return subprocess.call(test_command(), cwd=repo_root)


def watch_tests(repo_root: Path, interval: float = 0.5, *, run=None, sleep=time.sleep,
                max_runs=None, out=None) -> int:
    """Run the suite now and after every settled change. Ctrl-C stops it.

    Returns the last suite exit code (130 if interrupted before the first run).
    `run`, `sleep`, `max_runs` and `out` exist for the offline tests.
    """
    if not interval > 0:
        raise ValueError("interval must be positive")
    repo_root = Path(repo_root)
    tool_root = repo_root / TOOL
    if not tool_root.is_dir():
        raise FileNotFoundError(f"no tool folder at {tool_root}")
    run = run or (lambda: run_tests(repo_root))
    out = out or sys.stderr
    last, runs = None, 0
    try:
        seen = snapshot(tool_root)
        while True:
            print("[watch] running the offline suite", file=out, flush=True)
            last = run()
            runs += 1
            state = "green" if last == 0 else f"RED (exit {last})"
            print(f"[watch] {state}; waiting for a change (Ctrl-C stops)", file=out, flush=True)
            if max_runs is not None and runs >= max_runs:
                return last
            while True:
                sleep(interval)
                current = snapshot(tool_root)
                if current == seen:
                    continue
                # Let a burst of saves settle: wait until two polls agree.
                while True:
                    sleep(interval)
                    again = snapshot(tool_root)
                    if again == current:
                        break
                    current = again
                seen = current
                break
    except KeyboardInterrupt:
        print("[watch] stopped", file=out, flush=True)
        return 130 if last is None else last
