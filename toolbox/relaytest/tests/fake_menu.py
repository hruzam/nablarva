"""A fake approval menu for test_t2b_witness, run as the pane program of a real private run server.

It draws the menu text it is given once, keeps the screen still, and appends every byte it receives
to the record file. After each read it writes one line, "got <bytes>", below the menu: the reaction a
witness would see.
"""
import os
import sys
import termios
import tty


def main():
    menu, record = sys.argv[1], sys.argv[2]
    fd = sys.stdin.fileno()
    saved = termios.tcgetattr(fd)
    tty.setraw(fd)
    try:
        with open(menu) as source:
            os.write(1, source.read().rstrip("\n").replace("\n", "\r\n").encode())
        while True:
            data = os.read(fd, 1024)
            if not data:
                return
            with open(record, "ab") as out:
                out.write(data)
            os.write(1, b"\r\ngot " + repr(data).encode())
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, saved)


if __name__ == "__main__":
    main()
