#!/usr/bin/env python3
"""tee.py <producer> [--display] <glue args...> — the kit's producer wrapper (status line and, with a tee, the hooks).

1. Reads the producer's stdin whole: the exact bytes Claude gave (a bounded wait, as the glue's own).
2. When $SEATREC_TEE_DIR is set: appends one JSON line to $SEATREC_TEE_DIR/inputs.jsonl (directory 0700, file 0600):
       {"at": "<UTC, ms>Z", "producer": "<producer>", "args": [<glue args>], "raw": "<the bytes, as text>"}
   under an exclusive flock, so concurrent producers never interleave. Unset: no tee, nothing written.
3. Runs python -B seatrec_write.py <glue args> in the FOREGROUND (this process waits for it) with the same bytes on stdin. The
   glue is then a descendant of the CLI, as the writer's ancestry check requires.
4. With --display: prints one short line, model · effort · ctx N% · id (the status line's display).
Always exits 0 and is silent apart from the display line: a producer must never fail its CLI.
"""
import datetime
import fcntl
import json
import os
import select
import subprocess
import sys
import time

WRITER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "seatrec_write.py")
STDIN_WAIT = 1.0
GLUE_TIMEOUT = 3.0


def read_stdin(wait=STDIN_WAIT, limit=1 << 20):
    if os.isatty(0):
        return b""
    end, chunks, size = time.monotonic() + wait, [], 0
    while size <= limit:
        left = end - time.monotonic()
        if left <= 0:
            break
        r, _, _ = select.select([0], [], [], left)
        if not r:
            continue
        b = os.read(0, 65536)
        if not b:
            break
        chunks.append(b)
        size += len(b)
    return b"".join(chunks)


def tee(producer, args, raw):
    d = os.environ.get("SEATREC_TEE_DIR")
    if not d:
        return
    d = os.path.abspath(d)
    os.makedirs(d, mode=0o700, exist_ok=True)
    os.chmod(d, 0o700)
    at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    line = json.dumps({"at": at, "producer": producer, "args": args,
                       "raw": raw.decode("utf-8", "surrogateescape")}, ensure_ascii=True) + "\n"
    fd = os.open(os.path.join(d, "inputs.jsonl"), os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_CLOEXEC | os.O_NOFOLLOW,
                 0o600)
    try:
        os.fchmod(fd, 0o600)
        fcntl.flock(fd, fcntl.LOCK_EX)
        data = line.encode("ascii")
        while data:
            data = data[os.write(fd, data):]
    finally:
        os.close(fd)


def display(raw):
    def get(d, *keys):
        for k in keys:
            d = d.get(k) if isinstance(d, dict) else None
        return d
    try:
        d = json.loads(raw.decode("utf-8"))
        used = get(d, "context_window", "used_percentage")
        parts = [get(d, "model", "display_name") or "?", get(d, "effort", "level"),
                 "ctx %s%%" % (used if used is not None else "?"), str(d.get("session_id") or "")[:8] or "no id"]
        line = " · ".join(str(p) for p in parts if p)
    except Exception:
        line = "seatrec"
    return "".join(c for c in line if c.isprintable())[:120]


def main(argv):
    if not argv:
        return
    producer, rest = argv[0], argv[1:]
    show = bool(rest) and rest[0] == "--display"
    glue_args = rest[1:] if show else rest
    raw = b""
    try:
        raw = read_stdin()
    except Exception:
        pass
    try:
        tee(producer, glue_args, raw)
    except Exception:
        pass
    if glue_args:
        try:
            subprocess.run([sys.executable, "-B", WRITER] + glue_args, input=raw, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=GLUE_TIMEOUT)
        except Exception:
            pass
    if show:
        sys.stdout.write(display(raw) + "\n")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    finally:
        try:
            sys.stdout.flush()
        except Exception:
            pass
        os._exit(0)
