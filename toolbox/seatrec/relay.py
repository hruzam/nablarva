#!/usr/bin/env python3
"""relay: the read-only relay pane under one Claude seat's pane.

    relay.py <seat> --expect-gen N [--interval 2]

Finds the seat by its name through seatrec's reader (never by a pane id) and draws at most three rows, none wider
than its own pane:
    1  task · message state · the caption's job word, only where it fits
    2  the reader's unknown words · seat · generation · state · native id, short · wake mode
    3  timer: budget or wake time and time left (display only), or "no timer"
Every value carries its age. Every record value is stripped of escape and control characters.

Exits 3 at once on "rebound" (generation N is no longer the record's). Exits 0 on "pane absent" (the seat's CLI is
gone, including a dead pane kept by remain-on-exit, which the reader reports from #{pane_dead}) only once it has held
for 3 consecutive reads; meanwhile it is shown like any unknown. "tmux call failed" is shown and the relay keeps going. It reads its own width at every render and
re-renders at once on a resize. stdin is /dev/null. It never sends keys, never wakes anything, and writes no file.
"""
import argparse
import os
import re
import select
import signal
import sys
import time
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seatrec_write as w  # noqa: E402
import seatrec  # noqa: E402

EXIT_GONE, EXIT_USAGE, EXIT_REBOUND = 0, 2, 3
ABSENT_READS = 3  # consecutive "pane absent" reads before the relay exits
ROWS = 3
SEP = " · "

# Escape sequences: CSI, OSC, DCS/SOS/PM/APC, any other two-byte ESC, and their 8-bit C1 forms.
ESC_RE = re.compile(
    r"\x1b\[[0-?]*[ -/]*[@-~]?"
    r"|\x1b\][^\x07\x1b\x9c]*(?:\x07|\x1b\\|\x9c)?"
    r"|\x1b[PX^_][^\x1b\x9c]*(?:\x1b\\|\x9c)?"
    r"|\x1b.?"
    r"|\x9b[0-?]*[ -/]*[@-~]?"
    r"|[\x90\x98\x9d\x9e\x9f][^\x07\x1b\x9c]*(?:\x07|\x1b\\|\x9c)?",
    re.S)


def clean(value):
    """A record value as plain printable text: escape sequences removed, then every other non-printable dropped
    (C0, C1, DEL, format characters such as bidi overrides, line and paragraph separators)."""
    s = value if isinstance(value, str) else ("%g" % value if isinstance(value, float) else str(value))
    s = ESC_RE.sub("", s)
    return "".join(ch for ch in s if ch.isprintable())


def char_width(ch):
    if unicodedata.combining(ch) or unicodedata.category(ch) in ("Mn", "Me", "Cf"):
        return 0
    return 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1


def text_width(s):
    return sum(char_width(ch) for ch in s)


def cut(s, width):
    """s cut to width display columns, ending in … when anything was cut."""
    if text_width(s) <= width:
        return s
    if width <= 0:
        return ""
    out, used = [], 0
    for ch in s:
        c = char_width(ch)
        if used + c > width - 1:
            break
        out.append(ch)
        used += c
    return "".join(out) + "…"


age = seatrec.fmt_age


def field(r, key):
    """(clean value, age in seconds) of a reader field, or (None, None)."""
    f = (r.get("fields") or {}).get(key)
    if not isinstance(f, dict) or f.get("value") in (None, ""):
        return None, None
    return clean(f["value"]), f.get("age")


def with_age(label, value, a):
    if value is None:
        return "%s -" % label if label else "-"
    return ("%s %s %s" % (label, value, age(a))) if label else ("%s %s" % (value, age(a)))


def clock(seconds):
    s = abs(int(seconds))
    text = ("%d:%02d:%02d" % (s // 3600, s % 3600 // 60, s % 60)) if s >= 3600 else ("%02d:%02d" % (s // 60, s % 60))
    return ("%s left" % text) if seconds >= 0 else ("over by %s" % text)


def timer_row(r, now):
    kind, kage = field(r, "owned:timer_kind")
    until_f = (r.get("fields") or {}).get("owned:timer_until") or {}
    until, uage = until_f.get("value"), until_f.get("age")
    if kind in (None, "none"):
        return "no timer" if kind is None else "no timer %s" % age(kage)
    a = min(x for x in (kage, uage) if x is not None)
    if not isinstance(until, (int, float)) or isinstance(until, bool):
        return "timer %s · no time set · set %s" % (kind, age(a))
    try:
        hhmm = time.strftime("%H:%M", time.localtime(until))
    except (OverflowError, ValueError, OSError):
        return "timer %s · time unreadable · set %s" % (kind, age(a))
    head = ("timer wake at %s" % hhmm) if kind == "wake" else ("timer budget until %s" % hhmm)
    return "%s · %s · set %s" % (head, clock(until - now), age(a))


def unknown_words(r):
    seen = []
    for u in r.get("unknowns") or []:
        word = u[0] if isinstance(u, (tuple, list)) else u.get("word")
        if word not in seen:
            seen.append(word)
    return seen


def render_rows(r, width, height=ROWS):
    """At most min(3, height) rows from one reader report, none wider than width display columns."""
    now = r.get("checked_at") or time.time()
    task, task_a = field(r, "owned:task")
    msg, msg_a = field(r, "owned:msg_state")
    job, job_a = field(r, "owned:caption.job")
    row1 = SEP.join(["no task" if task is None else with_age("task", task, task_a), with_age("msg", msg, msg_a)])
    if job is not None:
        longer = row1 + SEP + with_age("job", job, job_a)
        if text_width(longer) <= width:  # the job word only where it fits whole
            row1 = longer

    parts = list(unknown_words(r))  # in the contract's words, before the values they affect
    seat = clean(r.get("seat", "?"))
    if r.get("generation") is None:
        parts.append("%s no record" % seat)
    else:
        bound = r.get("bound_at")
        parts.append("%s gen %s %s" % (seat, clean(r["generation"]), age(now - bound) if bound else "-"))
    state, state_a = field(r, "state")
    parts.append(with_age("", state, state_a) if state is not None else "state -")
    sid, sid_a = field(r, "native_id")
    if sid is None:
        sid, sid_a = field(r, "owned:binding.native_id")
    parts.append(with_age("id", sid[:8] if sid else None, sid_a))
    wake, wake_a = field(r, "owned:wake_mode")
    parts.append(with_age("wake", wake, wake_a))
    row2 = SEP.join(parts)

    rows = [row1, row2, timer_row(r, now)]
    return [cut(x, width) for x in rows[:max(0, min(ROWS, height))]]


def stop_rows(word, width, height=ROWS):
    return [cut("relay stopped: %s" % word, width)][:max(0, min(ROWS, height))]


def size():
    try:
        s = os.get_terminal_size(1)
        return max(1, s.columns), max(1, s.lines)
    except OSError:
        try:
            return max(1, int(os.environ.get("COLUMNS", "80"))), ROWS
        except ValueError:
            return 80, ROWS


def draw(rows, height):
    """Redraw in place: each line addressed and cleared, never a newline, so the pane never scrolls."""
    buf = ["\x1b[?25l"]
    for i in range(max(height, len(rows))):
        buf.append("\x1b[%d;1H\x1b[2K" % (i + 1))
        if i < len(rows):
            buf.append(rows[i])
    data = "".join(buf).encode("utf-8", "replace")
    while data:
        n = os.write(1, data)
        data = data[n:]


def run(seat, expect_gen, interval):
    devnull = os.open(os.devnull, os.O_RDONLY)
    os.dup2(devnull, 0)  # never reads input, whatever the pane is given
    os.close(devnull)
    wake_r, wake_w = os.pipe()
    os.set_blocking(wake_r, False)
    os.set_blocking(wake_w, False)
    signal.set_wakeup_fd(wake_w)
    signal.signal(signal.SIGWINCH, lambda *_: None)  # the byte on wake_w ends the wait: a resize re-renders
    absent = 0
    try:
        while True:
            width, height = size()
            try:
                r = seatrec.evaluate(seat, expect_gen)
            except (w.Refused, OSError, ValueError, TypeError, AttributeError) as e:
                draw([cut("cannot read %s: %s" % (seat, clean(str(e))), width)][:min(ROWS, height)], height)
                r = None
            if r is not None:
                words = unknown_words(r)
                if "rebound" in words:
                    draw(stop_rows("rebound", width, height), height)
                    return EXIT_REBOUND
                absent = absent + 1 if "pane absent" in words else 0
                if absent >= ABSENT_READS:
                    draw(stop_rows("pane absent", width, height), height)
                    return EXIT_GONE
                draw(render_rows(r, width, height), height)
            try:
                select.select([wake_r], [], [], interval)
            except InterruptedError:
                pass
            try:
                while os.read(wake_r, 256):
                    pass
            except BlockingIOError:
                pass
    finally:
        try:
            os.write(1, b"\x1b[?25h")
        except OSError:
            pass


def main(argv=None):
    ap = argparse.ArgumentParser(prog="relay.py", description="The read-only relay pane for one seat.")
    ap.add_argument("seat")
    ap.add_argument("--expect-gen", type=int, required=True,
                    help="the generation the pane was laid out for; another one is 'rebound' and ends the relay")
    ap.add_argument("--interval", type=float, default=2.0, help="seconds between renders (default 2)")
    a = ap.parse_args(argv)
    if not w.NAME_RE.match(a.seat):
        sys.stderr.write("relay: bad seat name %r\n" % a.seat)
        return EXIT_USAGE
    if not 0.1 <= a.interval <= 3600:
        sys.stderr.write("relay: --interval must be between 0.1 and 3600 seconds\n")
        return EXIT_USAGE
    try:
        return run(a.seat, a.expect_gen, a.interval)
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
