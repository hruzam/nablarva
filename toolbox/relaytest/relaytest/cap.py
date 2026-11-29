"""Daily cap on live runs, charged by the launcher before a run starts.

State is one append-only ledger in the private runs folder (outside Git): one UTC
timestamp per charged run. A day is the UTC calendar day, the same clock as run ids.
"""
import fcntl
import os
from datetime import date, datetime, timezone
from pathlib import Path

LEDGER_NAME = "live-runs.ledger"


class CapReached(RuntimeError):
    """The day's live-run budget is spent; no run was charged."""


def _utc(now) -> datetime:
    if now is None:
        return datetime.now(timezone.utc)
    if not isinstance(now, datetime) or now.tzinfo is None:
        raise ValueError("now must be a timezone-aware datetime")
    return now.astimezone(timezone.utc)


def _counts_today(line: str, today: date) -> bool:
    # Fail closed: a line that cannot be read as an earlier day counts against today.
    try:
        day = datetime.strptime(line.strip()[:10], "%Y-%m-%d").date()
    except ValueError:
        return True
    return day >= today


def _count(text: str, today: date) -> int:
    return sum(1 for line in text.splitlines() if line.strip() and _counts_today(line, today))


def _check_limit(limit) -> int:
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
        raise ValueError("limit must be a non-negative integer")
    return limit


def count_today(runs_root: Path, now=None) -> int:
    """Live runs already charged today. Reads only; a missing ledger is zero."""
    ledger = Path(runs_root) / LEDGER_NAME
    try:
        fd = os.open(ledger, os.O_RDONLY | os.O_NOFOLLOW)
    except FileNotFoundError:
        return 0
    with os.fdopen(fd, "r", encoding="utf-8", errors="replace") as handle:
        fcntl.flock(handle, fcntl.LOCK_SH)
        return _count(handle.read(), _utc(now).date())


def reserve_run(runs_root: Path, limit: int = 20, now=None) -> int:
    """Charge one live run against today's budget and return today's count including it.

    Raises CapReached, charging nothing, when `limit` runs are already charged today.
    The check and the charge happen under one exclusive lock, so parallel launchers
    cannot both take the last slot.
    """
    limit = _check_limit(limit)
    stamp = _utc(now)
    root = Path(runs_root)
    if not root.is_dir():
        raise FileNotFoundError(f"runs root does not exist: {root}")
    fd = os.open(root / LEDGER_NAME, os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_NOFOLLOW, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        os.lseek(fd, 0, os.SEEK_SET)
        chunks = []
        while chunk := os.read(fd, 65536):
            chunks.append(chunk)
        existing = b"".join(chunks).decode("utf-8", errors="replace")
        used = _count(existing, stamp.date())
        if used >= limit:
            raise CapReached(f"daily live-run cap reached: {used} of {limit} used on {stamp.date()} (UTC)")
        prefix = "" if not existing or existing.endswith("\n") else "\n"
        os.write(fd, (prefix + stamp.strftime("%Y-%m-%dT%H:%M:%S.%fZ") + "\n").encode())
        os.fsync(fd)
        return used + 1
    finally:
        os.close(fd)
