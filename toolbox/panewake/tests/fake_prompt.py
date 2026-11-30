"""A fake agent prompt for panewake's tests, run inside a private tmux server's pane.

It draws an input row between two rules near the bottom, keeps the caret on it, and appends every
submitted line (Enter) to --record. Options make it hold a draft, keep the screen moving, or
swallow typed keys without showing them.
"""
import argparse
import os
from pathlib import Path
import select
import sys
import termios
import time
import tty


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", required=True)
    parser.add_argument("--prompt", default="❯")
    parser.add_argument("--placeholder", default="")
    parser.add_argument("--draft", default="")
    parser.add_argument("--caret-start", action="store_true", help="the caret sits before the draft")
    parser.add_argument("--busy", action="store_true", help="a working line that changes every 0.2 s")
    parser.add_argument("--swallow", action="store_true", help="typed keys are not shown")
    parser.add_argument("--extra", default="", help="text a human adds 0.3 s after the first typed key")
    args = parser.parse_args()
    out = sys.stdout
    buffer, received, started = args.draft, [], time.monotonic()
    extra_at = None

    def at(row, col=1):
        return f"\x1b[{row};{col}H"

    def draw():
        cols, rows = os.get_terminal_size()  # read each time: tmux may resize after the start
        shown = "" if args.swallow else buffer
        width = cols - 3  # the input wraps hard, its rows indented under the text, and grows upward
        chunks = [shown[i:i + width] for i in range(0, len(shown), width)] or [""]
        input_row = rows - 2 - (len(chunks) - 1)
        parts = ["\x1b[2J", at(1), "transcript"]
        for index, line in enumerate(received[-(rows - 6):]):
            parts += [at(2 + index), f"got: {line}"]
        if args.busy:
            parts += [at(input_row - 2), f"Working ({time.monotonic() - started:.1f}s · esc to interrupt)"]
        parts += [at(input_row - 1), "─" * (cols - 1)]
        body = chunks[0] if shown else (f"\x1b[2m{args.placeholder}\x1b[22m" if args.placeholder else "")
        parts += [at(input_row), f"\x1b[1m{args.prompt}\x1b[22m ", body]
        for index, chunk in enumerate(chunks[1:], 1):
            parts += [at(input_row + index), "  " + chunk]
        last = input_row + len(chunks) - 1
        parts += [at(last + 1), "─" * (cols - 1)]
        parts += [at(rows), "\x1b[2m  ? for shortcuts\x1b[22m"]
        if args.caret_start or args.swallow:
            parts += [at(input_row, 3)]
        else:
            parts += [at(last, 3 + len(chunks[-1]))]
        out.write("".join(parts))
        out.flush()

    fd = sys.stdin.fileno()
    saved = termios.tcgetattr(fd)
    tty.setraw(fd)
    pending = b""
    size = os.get_terminal_size()
    try:
        draw()
        while True:
            ready, _, _ = select.select([fd], [], [], 0.1)
            if extra_at is not None and time.monotonic() >= extra_at:
                buffer, extra_at, args.extra = buffer + args.extra, None, ""  # once only
                draw()
            if not ready:
                if args.busy or os.get_terminal_size() != size:
                    size = os.get_terminal_size()
                    draw()
                continue
            pending += os.read(fd, 1024)
            try:
                chunk, pending = pending.decode("utf-8"), b""
            except UnicodeDecodeError:
                continue
            for char in chunk:
                if char in "\r\n":
                    with Path(args.record).open("a") as record:
                        record.write(buffer + "\n")
                    received.append(buffer)
                    buffer = ""
                elif char == "\x03":
                    return
                elif char.isprintable():
                    buffer += char
                    if args.extra and extra_at is None and not received:
                        extra_at = time.monotonic() + 0.3
            draw()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, saved)


if __name__ == "__main__":
    main()
