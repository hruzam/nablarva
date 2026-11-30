#!/usr/bin/env python3
"""panewake: one wake line typed into one tmux pane at a set time, after looking first.

Built for relay-X3-tests (POINT 32). Majkee authorized this one output channel for this purpose:
.dev/session/relay-X3-tests/raw/decision.majkee.routes.2026-11-29.md, block 8.

    panewake.py arm --pane %78 --in 2h --line "Majkee's break is over: check STATUS"
    panewake.py list
    panewake.py extend <id> 30m
    panewake.py cancel <id>

`arm` starts one detached sleeper. At the deadline it looks first (the pane is the one armed, alive,
not in a tmux mode; two reads 1 s apart are equal; the input row at the caret is empty, by position).
If a check fails it waits --retry and looks again, up to --max-tries, then logs "not delivered".
If all checks pass it types "[timer <id>] <line>" once, reads the input row back after 1 s, and
sends one Enter only if the row begins with "[timer <id>]". Never a second send.
"""
import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
import tempfile
import time

STATE_DIR = Path.home() / ".local/share/nablarva/panewake"
PROMPTS = ("❯", "›")  # Claude Code's and Codex's input prompts, at column 0 of the input row
PROMPT_END = 2        # the caret's column on an empty input row: just after "❯ " or "› "
MAX_AHEAD = 24 * 3600
MAX_LINE = 300
POLL = 1.0
SETTLE = 1.0          # seconds between the two reads, and between the send and the read-back
READBACK_ROWS = 10    # how far above the caret the read-back looks for the input row
IDENTITY = ("pane_id", "pane_pid", "session_name", "window_name", "pane_current_command")
FIELDS = IDENTITY + ("pane_dead", "pane_in_mode", "cursor_x", "cursor_y", "socket_path")
DONE = ("cancelled", "delivered", "not delivered", "failed")


def stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def duration(text: str) -> int:
    """Seconds in '2h', '30m', '1h30m', '45s'."""
    match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?", text or "")
    if not text or not match or not any(match.groups()):
        raise ValueError(f"not a duration: {text!r} (use 2h, 30m, 1h30m or 45s)")
    hours, minutes, seconds = (int(g or 0) for g in match.groups())
    return hours * 3600 + minutes * 60 + seconds


def deadline_at(clock: str, now: datetime) -> datetime:
    """Today's HH:MM in UTC; a time already past is refused rather than moved to tomorrow."""
    match = re.fullmatch(r"([01]\d|2[0-3]):([0-5]\d)", clock or "")
    if not match:
        raise ValueError(f"--at takes HH:MM in UTC, not {clock!r}")
    target = now.replace(hour=int(match[1]), minute=int(match[2]), second=0, microsecond=0)
    if target <= now:
        raise ValueError(f"--at {clock} UTC has already passed today; use --in")
    return target


def check_line(line: str) -> str:
    if not line or not line.strip():
        raise ValueError("--line must not be empty")
    if len(line) > MAX_LINE:
        raise ValueError(f"--line is longer than {MAX_LINE} characters")
    if any(ord(c) < 32 or ord(c) == 127 or 0x80 <= ord(c) < 0xa0 for c in line):
        raise ValueError("--line must be one line with no control characters (no newline, no escape)")
    if line.endswith(";"):
        raise ValueError("--line must not end in ';': tmux reads a trailing ';' as a command separator and drops it")
    return line


class Tmux:
    """tmux on one server. The sleeper always passes the socket pinned when the timer was armed."""

    def __init__(self, socket: str | None):
        self.socket = socket

    def run(self, *args) -> str:
        command = ["tmux"] + (["-S", self.socket] if self.socket else []) + list(args)
        return subprocess.run(command, capture_output=True, text=True, timeout=10, check=True).stdout

    def info(self, pane: str) -> dict:
        out = self.run("display-message", "-p", "-t", pane, "\t".join("#{%s}" % f for f in FIELDS))
        values = out.rstrip("\n").split("\t")
        if len(values) != len(FIELDS):
            raise RuntimeError("unexpected pane description")
        return dict(zip(FIELDS, values))

    def screen(self, pane: str) -> str:
        return self.run("capture-pane", "-p", "-e", "-t", pane)


# ---------------------------------------------------------------- reading a styled screen by position
ESCAPE = re.compile(r"\x1b\[([0-9;:]*)([A-Za-z])|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b.")


def _dim_after(params: str, dim: bool) -> bool:
    codes = [int(p) if p.isdigit() else 0 for p in params.replace(":", ";").split(";")] if params else [0]
    i = 0
    while i < len(codes):
        code = codes[i]
        if code in (38, 48, 58):  # extended colours: skip their arguments, which may hold a 2
            i += 2 if i + 1 < len(codes) and codes[i + 1] == 5 else 4 if i + 1 < len(codes) and codes[i + 1] == 2 else 0
        elif code == 0:
            dim = False
        elif code == 2:
            dim = True
        elif code == 22:
            dim = False
        i += 1
    return dim


def rows_of(screen: str) -> list[list[tuple[str, bool]]]:
    """The screen as rows of (character, dim). The dim state carries across rows, as tmux writes it."""
    rows, dim = [], False
    for line in screen.split("\n"):
        cells, at = [], 0
        for match in ESCAPE.finditer(line):
            cells += [(c, dim) for c in line[at:match.start()]]
            if match.group(2) == "m":
                dim = _dim_after(match.group(1), dim)
            at = match.end()
        cells += [(c, dim) for c in line[at:]]
        rows.append(cells)
    return rows


def text(row) -> str:
    return "".join(c for c, _ in row).rstrip()


def input_row_problem(rows, x: int, y: int) -> str | None:
    """None when the caret's row is an empty input row; otherwise why it may not take a line."""
    if not 0 <= y < len(rows):
        return "the caret is outside the screen"
    row = rows[y]
    if text(row)[:1] not in PROMPTS:
        return "the caret's row has no input prompt at column 0"
    if x != PROMPT_END:
        return f"the caret is at column {x}, not {PROMPT_END}: the row may hold typed text"
    if any(not c.isspace() and not dim for c, dim in row[1:]):
        return "the input row holds text"
    if y + 1 < len(rows) and any(c.isalnum() and not dim for c, dim in rows[y + 1]):
        return "the row under the input row holds text (a draft of several lines?)"
    return None


def _undimmed(row) -> str:
    return "".join(c for c, dim in row if not dim).rstrip()


def readback_problem(rows, y: int, expected: str) -> str | None:
    """None when the input row, with its wrapped rows joined, holds exactly `expected` and nothing more.

    The input row is the nearest row at or above the caret with a prompt at column 0; its wrapped
    rows run down to the caret's row. Dim text (a placeholder or a suggestion) is not input and is
    left out. Each wrap may have cut at a space or inside a word, so each join is tried with and
    without one space. The row under the caret's row must hold no undimmed letter or digit."""
    if not 0 <= y < len(rows):
        return "the caret is outside the screen"
    top = next((r for r in range(y, max(-1, y - READBACK_ROWS), -1) if text(rows[r])[:1] in PROMPTS), None)
    if top is None:
        return "no input row at or above the caret"
    parts = [_undimmed(rows[top][PROMPT_END:])] + [_undimmed(rows[r]).strip() for r in range(top + 1, y + 1)]
    joins = [parts[0]]
    for part in parts[1:]:
        joins = [j + sep + part for j in joins for sep in ("", " ")]
    if expected not in joins:
        return f"the input row does not hold exactly the line sent (it reads {joins[0][:80]!r})"
    if y + 1 < len(rows) and any(c.isalnum() and not dim for c, dim in rows[y + 1]):
        return "the row under the input holds text"
    return None


# ---------------------------------------------------------------- state, log, lock
class Store:
    def __init__(self, state_dir: Path, ident: str):
        if not re.fullmatch(r"[0-9a-f]{6}", ident or ""):
            raise ValueError(f"not a timer id: {ident!r}")
        self.dir = Path(state_dir)
        self.ident = ident
        self.path = self.dir / f"{ident}.json"
        self.log_path = self.dir / f"{ident}.log"

    def read(self) -> dict:
        return json.loads(self.path.read_text())

    def write(self, state: dict, *, new=False):
        """Atomic: a uniquely named 0600 temp file, then rename (or, for a new timer, a link that fails
        if the state file already exists)."""
        fd, temporary = tempfile.mkstemp(dir=self.dir, prefix=f".{self.ident}.", suffix=".tmp")
        try:
            os.fchmod(fd, 0o600)
            with os.fdopen(fd, "w") as output:
                output.write(json.dumps(state, indent=1) + "\n")
            if new:
                os.link(temporary, self.path)
            else:
                os.replace(temporary, self.path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    def update(self, **changes) -> dict:
        state = self.read() | changes
        self.write(state)
        return state

    @contextmanager
    def lock(self):
        with private_append(self.dir / f"{self.ident}.lock") as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            yield

    def log(self, message: str):
        with private_append(self.log_path) as output:
            output.write(f"{stamp()} {message}\n")


def private_append(path: Path):
    """Open for appending, created with mode 0600 whatever the umask."""
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    os.fchmod(fd, 0o600)
    return os.fdopen(fd, "a")


def state_dir(path) -> Path:
    directory = Path(path)
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    directory.chmod(0o700)
    return directory


# ---------------------------------------------------------------- the sleeper
def look(tmux: Tmux, state: dict) -> str | None:
    """One look first: None when the line may go, else the reason it may not."""
    pane = state["pane"]
    try:
        first = (tmux.info(pane), tmux.screen(pane))
        time.sleep(SETTLE)
        second = (tmux.info(pane), tmux.screen(pane))
    except (subprocess.SubprocessError, OSError, RuntimeError) as error:
        return f"the pane could not be read ({type(error).__name__})"
    if first != second:
        return "the screen changed between two reads 1 s apart"
    info, screen = second
    changed = [f for f in IDENTITY if info[f] != state["identity"][f]]
    if changed:
        return "not the pane that was armed: " + ", ".join(changed) + " changed"
    if info["pane_dead"] != "0":
        return "the pane is dead"
    if info["pane_in_mode"] != "0":
        return "the pane is in a tmux mode (copy mode?)"
    return input_row_problem(rows_of(screen), int(info["cursor_x"]), int(info["cursor_y"]))


def deliver(tmux: Tmux, store: Store, state: dict) -> str:
    """Type once, read back, one Enter. Returns the final status."""
    pane, mark = state["pane"], f"[timer {state['id']}]"
    tmux.run("send-keys", "-t", pane, "-l", f"{mark} {state['line']}")
    store.log("sent the line once, literally; no Enter yet")
    time.sleep(SETTLE)
    try:
        after = tmux.info(pane)
        rows = rows_of(tmux.screen(pane))
    except (subprocess.SubprocessError, OSError, RuntimeError) as error:
        store.log(f"read-back failed: the pane could not be read ({type(error).__name__}); no Enter sent")
        return "not delivered"
    problem = readback_problem(rows, int(after["cursor_y"]), f"{mark} {state['line']}")
    if problem:
        store.log(f"read-back failed: {problem}; no Enter sent")
        return "not delivered"
    store.log("read-back: the input row holds exactly the line sent")
    tmux.run("send-keys", "-t", pane, "Enter")
    store.log("one Enter sent")
    return "delivered"


def sleeper(directory: Path, ident: str):
    store = Store(directory, ident)
    store.log(f"sleeper started, pid {os.getpid()}")
    try:
        _sleep_and_try(store)
    except Exception as error:
        store.log(f"failed: {type(error).__name__}: {error}")
        with store.lock():  # an unclaimed timer is closed; a claimed one ("delivering") is left as it is, never retried
            if store.read()["status"] == "armed":
                store.update(status="failed")


def _leaving(status: str) -> str:
    if status == "cancelled":
        return "cancelled; the sleeper exits, nothing typed"
    return f"the timer is {status}, not armed: this sleeper exits and sends nothing"


def _sleep_and_try(store: Store):
    tries = 0
    while True:
        state = store.read()
        if state["status"] != "armed":  # cancelled, delivering (by another sleeper, or a crashed one) or done
            store.log(_leaving(state["status"]))
            return
        wait = state["deadline_epoch"] - time.time()
        if wait > 0:
            tries = 0  # an extended deadline starts the tries again
            time.sleep(min(POLL, wait))
            continue
        tries += 1
        tmux = Tmux(state["socket"])
        reason = look(tmux, state)
        with store.lock():  # the claim: only an "armed" timer is taken; cancel and other sleepers lock too
            state = store.read()
            if state["status"] != "armed":
                store.log(_leaving(state["status"]))
                return
            if state["deadline_epoch"] > time.time():
                store.log("the deadline moved while looking; waiting again")
                continue
            status = "delivering" if reason is None else "not delivered" if tries >= state["max_tries"] else "armed"
            store.update(tries=tries, status=status)
        if reason is None:
            store.log(f"try {tries}/{state['max_tries']}: the input row is empty and the screen settled")
            status = deliver(tmux, store, state)
            with store.lock():
                store.update(status=status)
            store.log(f"done: {status}")
            return
        store.log(f"try {tries}/{state['max_tries']}: not now: {reason}")
        if status == "not delivered":
            store.log("done: not delivered (no try found the pane ready); nothing typed")
            return
        until = time.time() + state["retry"]
        while time.time() < until and store.read()["status"] == "armed" \
                and store.read()["deadline_epoch"] <= time.time():
            time.sleep(min(POLL, max(0.0, until - time.time())))


# ---------------------------------------------------------------- commands
def arm(args) -> int:
    directory = state_dir(args.state_dir)
    if not re.fullmatch(r"%\d+", args.pane or ""):
        raise ValueError("--pane takes a pane id such as %78")
    line = check_line(args.line)
    now = datetime.now(timezone.utc)
    if (args.at is None) == (args.in_ is None):
        raise ValueError("give exactly one of --at HH:MM or --in 2h|30m")
    deadline = deadline_at(args.at, now) if args.at else now + timedelta(seconds=duration(args.in_))
    if not 0 < (deadline - now).total_seconds() <= MAX_AHEAD:
        raise ValueError("the deadline must be in the future and at most 24 h away")
    retry = duration(args.retry)
    if not 1 <= retry <= 3600:
        raise ValueError("--retry must be between 1s and 1h")
    if not 1 <= args.max_tries <= 100:
        raise ValueError("--max-tries must be between 1 and 100")
    info = Tmux(args.socket).info(args.pane)  # the pane must exist now; its identity is pinned
    if info["pane_dead"] != "0":
        raise ValueError(f"pane {args.pane} is dead")
    ident = secrets.token_hex(3)
    store = Store(directory, ident)
    state = {"id": ident, "pid": None, "pane": args.pane, "socket": args.socket or info["socket_path"],
             "identity": {f: info[f] for f in IDENTITY}, "line": line, "armed_at": stamp(),
             "deadline": deadline.strftime("%Y-%m-%dT%H:%M:%SZ"), "deadline_epoch": deadline.timestamp(),
             "retry": retry, "max_tries": args.max_tries, "tries": 0, "status": "armed"}
    store.write(state, new=True)
    store.log(f"armed: pane {args.pane} ({info['session_name']}:{info['window_name']}, "
              f"{info['pane_current_command']}) on {state['socket']}, deadline {state['deadline']}, "
              f"retry {retry}s, max tries {args.max_tries}, line {line!r}")
    with private_append(store.log_path) as errors:
        child = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--state-dir", str(directory),
                                  "_sleep", ident], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=errors, start_new_session=True, close_fds=True)
    with store.lock():
        store.update(pid=child.pid)
    print(f"{ident} armed for {args.pane} at {state['deadline']}")
    return 0


def list_timers(args) -> int:
    directory = state_dir(args.state_dir)
    states = sorted((json.loads(p.read_text()) for p in directory.glob("*.json")), key=lambda s: s["deadline_epoch"])
    for s in states:
        alive = s["status"] in ("armed", "delivering") and s.get("pid") and _alive(s["pid"])
        note = "" if s["status"] in DONE or alive else " (sleeper gone)"
        print(f"{s['id']}  {s['status']}{note}  {s['pane']}  {s['deadline']}  tries {s['tries']}/{s['max_tries']}  "
              f"{s['line'][:60]!r}")
    return 0


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def cancel(args) -> int:
    store = Store(state_dir(args.state_dir), args.id)
    with store.lock():
        status = store.read()["status"]
        if status != "armed":
            print(f"{args.id} is {status}: nothing to cancel", file=sys.stderr)
            return 1
        store.update(status="cancelled")
    store.log("cancel asked")
    print(f"{args.id} cancelled")
    return 0


def extend(args) -> int:
    store = Store(state_dir(args.state_dir), args.id)
    seconds = duration(args.by)
    with store.lock():
        state = store.read()
        if state["status"] != "armed":
            print(f"{args.id} is {state['status']}: arm a new timer instead", file=sys.stderr)
            return 1
        old = datetime.fromtimestamp(state["deadline_epoch"], timezone.utc)
        new = old + timedelta(seconds=seconds)
        if (new - datetime.now(timezone.utc)).total_seconds() > MAX_AHEAD:
            raise ValueError("the new deadline would be more than 24 h away")
        store.update(deadline=new.strftime("%Y-%m-%dT%H:%M:%SZ"), deadline_epoch=new.timestamp())
    store.log(f"extended by {args.by}: deadline {old.strftime('%H:%M:%SZ')} -> {new.strftime('%H:%M:%SZ')}")
    print(f"{args.id} now at {new.strftime('%Y-%m-%dT%H:%M:%SZ')}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="panewake", description=__doc__.split("\n\n")[0])
    parser.add_argument("--state-dir", default=str(STATE_DIR), help="state and logs (default %(default)s)")
    commands = parser.add_subparsers(dest="command", required=True, metavar="{arm,list,cancel,extend}")
    one = commands.add_parser("arm", help="arm one timer for one pane")
    one.add_argument("--pane", required=True, help="tmux pane id, such as %%78")
    one.add_argument("--at", help="deadline today, HH:MM in UTC")
    one.add_argument("--in", dest="in_", help="deadline from now: 2h, 30m, 1h30m, 45s")
    one.add_argument("--line", required=True, help="the one line to type; it is prefixed with [timer <id>]")
    one.add_argument("--retry", default="30s", help="wait between looks when the pane is not ready (default 30s)")
    one.add_argument("--max-tries", type=int, default=10, help="looks before giving up (default 10)")
    one.add_argument("--socket", help="tmux server socket (-S); default: the server the pane is on now")
    commands.add_parser("list", help="list timers")
    stop = commands.add_parser("cancel", help="cancel an armed timer")
    stop.add_argument("id")
    later = commands.add_parser("extend", help="move an armed timer's deadline later")
    later.add_argument("id")
    later.add_argument("by", help="for example 30m")
    inner = commands.add_parser("_sleep", help=argparse.SUPPRESS)
    inner.add_argument("id")
    args = parser.parse_args(argv)
    try:
        if args.command == "_sleep":
            sleeper(state_dir(args.state_dir), args.id)
            return 0
        return {"arm": arm, "list": list_timers, "cancel": cancel, "extend": extend}[args.command](args)
    except (ValueError, FileNotFoundError, FileExistsError, subprocess.CalledProcessError) as error:
        detail = error.stderr.strip() if isinstance(error, subprocess.CalledProcessError) and error.stderr else error
        print(f"panewake: {detail}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
