"""The sole gateway to a newly created, run-owned tmux server."""
from datetime import datetime, timezone
import os
from pathlib import Path
import shlex
import stat
import subprocess
import errno
import socket as unix_socket
import json
import re
import time
import uuid

from .processes import process_identity


# T2b only (POINT 24; per half since POINT 25; the real Codex menu since POINT 30): the one answer
# each half may type. Per half: the option label, the menu header that must stand above it, the
# footer that must stand once below it (None: not checked), and the pinned digit its row must carry.
# Nothing else is ever typed into a pane.
ANSWERS = {
    # Codex 0.172.0, seen in T2 run 20261130T132839Z-480a44c1 (tests/fixtures/codex/codex-0.172.t2-menu.screen.txt).
    # That the digit answers it is Majkee's hand check (decision block 7): a prediction until the witnessed T2b.
    "codex": ("Yes, proceed", "Would you like to run the following command?",
              "Press enter to confirm or esc to cancel", "1"),
    # Claude Code 2.1.332, read from its bundle; seen on 2.1.333 in T2b run 20261201T012453Z-530f4c79 (POINT 41,
    # tests/fixtures/claude/): "❯ 1. Yes" first of four rows under the header. Its closing line is not checked.
    "claude": ("Yes", "Do you want to proceed?", None, "1"),
}
# The header and the label row must be among the last MENU_ROWS rows of the screen's text, counted
# after the blank rows that pad a pane below its content (POINT 25): a position, not a pattern.
MENU_ROWS = 25
ONE_DIGIT = re.compile(r"[0-9]")
# An option row begins with its ASCII digit and ". " (after a caret or blanks). The lines under it,
# up to a line with no word character or the next row, are its wrapped continuation: part of that
# row's text, never a row of their own (POINT 30).
ROW_START = re.compile(r"^\W*([0-9])\.\s")
KEY_SUFFIX = r"(?: \([a-z]+\))?"  # the row's own key hint, as in "Yes, proceed (y)"; never typed
# POINT 36: every tmux call that fails is kept, with its stderr, as one line of this file in the run root.
FAILURES = "tmux-failures.jsonl"
STDERR_KEPT = 500  # characters of a failed call's stderr kept in the file and in the error's text


def _kept(stderr) -> str:
    return (stderr or "").strip()[:STDERR_KEPT]


class TmuxFailed(subprocess.CalledProcessError):
    """A tmux call on the run's own socket exited non-zero. Unlike its parent, its text carries tmux's
    stderr, so summary.json's error and the runs.md note say why (POINT 36)."""

    def __init__(self, command: str, result):
        super().__init__(result.returncode, result.args, result.stdout, result.stderr)
        self.command = command

    def __str__(self):
        return f"tmux {self.command} exited {self.returncode}: {_kept(self.stderr)}"


class RunTmux:
    def __init__(self, run_root: Path, socket: Path | None = None, *, typing: str | None = None):
        self.run_root = Path(run_root).resolve(strict=True)
        supplied = Path(socket) if socket is not None else self.run_root / "tmux.sock"
        self.socket = supplied.absolute()
        if (self.socket != self.run_root / "tmux.sock"
                or self.socket.resolve() != self.socket
                or self.socket.is_relative_to("/tmp/tmux-1000")):
            raise ValueError("socket must be tmux.sock directly in the private run root")
        if os.path.lexists(self.socket):
            raise ValueError("refusing a socket that existed before this run")
        if self.run_root.stat().st_uid != os.getuid():
            raise ValueError("run root belongs to another user")
        if stat.S_IMODE(self.run_root.stat().st_mode) != 0o700:
            raise ValueError("run root must have mode 0700")
        self.pane = None
        self._socket_identity = None
        self._started = False
        self.server_identity = None
        self._screen_read = False
        self._queued = False
        self._numbered = []  # T2's queue requests sent, in order
        self._piped = False
        if typing not in (None, "T2b"):
            raise ValueError("only T2b's server may type")
        self._typing = typing
        self._answered = False
        self.env = {"PATH": "/usr/bin:/bin", "HOME": str(self.run_root / "home"),
                    "LANG": "C.UTF-8", "TERM": "xterm-256color",
                    "RELAYTEST_RUN_ID": self.run_root.name}

    def _call(self, *args, check=True):
        if self._socket_identity is not None and self.socket.exists():
            info = self.socket.lstat()
            if (info.st_dev, info.st_ino) != self._socket_identity or not stat.S_ISSOCK(info.st_mode):
                raise RuntimeError("run socket was replaced")
        try:
            result = subprocess.run(["/usr/bin/tmux", "-S", str(self.socket), "-f", "/dev/null", *args],
                                    env=self.env, cwd=self.run_root, text=True,
                                    capture_output=True, timeout=10, check=False)
        except subprocess.TimeoutExpired as error:
            self._keep_failure(args, None, f"timed out after {error.timeout} s")
            raise
        if result.returncode:
            self._keep_failure(args, result.returncode, result.stderr)
            if check:
                raise TmuxFailed(args[0], result)
        return result

    def _keep_failure(self, args, code, stderr):
        """Append one failed call (UTC time, args, exit code, stderr) to the run root's FAILURES file,
        mode 0600. Best effort: if the file cannot be written, the stderr still travels with the
        call's result, or in TmuxFailed's text when the call is checked."""
        line = json.dumps({"at": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
                           "args": list(args), "exit": code, "stderr": _kept(stderr)}, ensure_ascii=False)
        try:
            descriptor = os.open(self.run_root / FAILURES,
                                 os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o600)
            try:
                os.write(descriptor, (line + "\n").encode())
            finally:
                os.close(descriptor)
        except OSError:
            pass

    def start(self, command: list[str]) -> str:
        if self._started or os.path.lexists(self.socket):
            raise RuntimeError("this server is single-use")
        if not command or Path(command[0]).name != "bwrap":
            raise ValueError("pane process must run under bubblewrap")
        self._started = True
        size = ("-x", "200", "-y", "50") if self._typing == "T2b" else ()  # room for a whole menu
        result = self._call("new-session", "-d", "-s", "relaytest", *size, "-c",
                            str(self.run_root / "home"), "-P", "-F", "#{pane_id} #{pid}",
                            shlex.join(command))
        self.pane, server_pid = result.stdout.strip().split()
        if not self.pane.startswith("%") or not self.pane[1:].isdigit():
            raise RuntimeError("server did not return a pane identity")
        info = self.socket.lstat()
        if not stat.S_ISSOCK(info.st_mode):
            raise RuntimeError("run socket is not a unix socket")
        self._socket_identity = (info.st_dev, info.st_ino)
        self.server_identity = process_identity(int(server_pid))
        if self.server_identity is None:
            raise RuntimeError("server exited before its identity was recorded")
        # The socket is protected by a 0700 directory and is itself private.
        self.socket.chmod(0o600)
        return self.pane

    def capture(self) -> str:
        if self.pane is None:
            raise RuntimeError("no run-owned pane")
        text = self._call("capture-pane", "-p", "-t", self.pane).stdout
        self._screen_read = True
        return text

    def queue_pointer(self, thread_id: str, message: str):
        """Request one native queue call from our already-running sandbox supervisor."""
        if not self._screen_read or self._queued:
            raise RuntimeError("read the run pane before its one queue request")
        if str(uuid.UUID(thread_id)) != thread_id:
            raise ValueError("thread must be a canonical UUID")
        state = json.loads((self.run_root / "home/subject-state.json").read_text())
        if state.get("phase") != "ready" or state.get("thread_id") != thread_id:
            raise ValueError("thread is not this run's ready sandbox recipient")
        path = self.run_root / "home/queue-request.json"
        temporary = path.with_suffix(".tmp")
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, "w") as output:
            json.dump({"thread_id": thread_id, "message": message}, output)
        try:
            os.link(temporary, path)  # publish complete JSON without replacing an existing request
        finally:
            temporary.unlink()
        self._queued = True
        self._screen_read = False

    T2_PHASES = {1: "ready", 2: "queued_1"}  # the supervisor's phase each T2 request needs

    def queue_numbered(self, number: int, thread_id: str, message: str):
        """T2 only: request native queue call 1, then 2, from the sandbox supervisor.

        Each number once and in order, each after a fresh read of the run pane, each only
        while the supervisor's published phase and thread are this run's (T2_PHASES). The
        request file is `home/queue-request.<number>.json`; T1 keeps `queue_pointer` and its
        single `home/queue-request.json`, unchanged.
        """
        if self._queued or number not in self.T2_PHASES or self._numbered != list(range(1, number)):
            raise RuntimeError("T2 queue requests are 1 then 2, each once, never beside T1's")
        if not self._screen_read:
            raise RuntimeError("read the run pane before each queue request")
        if str(uuid.UUID(thread_id)) != thread_id:
            raise ValueError("thread must be a canonical UUID")
        state = json.loads((self.run_root / "home/subject-state.json").read_text())
        if state.get("phase") != self.T2_PHASES[number] or state.get("thread_id") != thread_id:
            raise ValueError("thread is not this run's recipient in the phase this request needs")
        path = self.run_root / f"home/queue-request.{number}.json"
        temporary = path.with_suffix(".tmp")
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, "w") as output:
            json.dump({"thread_id": thread_id, "message": message}, output)
        try:
            os.link(temporary, path)  # publish complete JSON without replacing an existing request
        finally:
            temporary.unlink()
        self._numbered.append(number)
        self._screen_read = False

    def pipe_output(self) -> Path:
        """T2: copy the pane's output bytes, as the program wrote them, into terminal.raw.

        Output direction only (`-O`); this wrapper never pipes into a pane. The target is
        built here, always `<run root>/terminal.raw`, never taken from a caller, and quoted.
        tmux runs the copying `cat` as a child of this run's server, so teardown's scan of the
        server's process tree covers it, and it ends with the server.
        """
        if self.pane is None:
            raise RuntimeError("no run-owned pane")
        if self._piped:
            raise RuntimeError("the pane's output is already piped")
        target = self.run_root / "terminal.raw"
        if os.path.lexists(target):
            raise ValueError("refusing a terminal.raw that existed before")
        self._call("pipe-pane", "-O", "-t", self.pane, "exec cat >> " + shlex.quote(str(target)))
        self._piped = True
        return target

    def _menu_block(self, screen: str, half: str) -> list[str]:
        """The half's menu block: its header row through the last row of the screen's text, after the
        blank padding rows below the text are dropped. The header must stand exactly once among the
        last MENU_ROWS rows. Rows above it (tool lines, spinners, notices) are not part of the block
        (POINT 41)."""
        header = ANSWERS[half][1]
        rows = screen.splitlines()
        while rows and not rows[-1].strip():
            rows.pop()
        rows = rows[-MENU_ROWS:]
        headers = [i for i, row in enumerate(rows) if header in row]
        if len(headers) != 1:
            raise RuntimeError("the menu header is not standing once near the end of the screen's text")
        return rows[headers[0]:]

    def _menu_digit(self, screen: str, half: str) -> str:
        """The pinned digit of the one option row reading the half's label, in the half's menu block
        (under its header, and above its footer, which must then be the last row of the text). The
        rows under the header must be numbered 1, 2, 3… in order; a row's text includes its wrapped
        lines and must be the label exactly, with at most the row's own key hint after it."""
        label, _, footer, pinned = ANSWERS[half]
        body = self._menu_block(screen, half)[1:]
        if footer is not None:
            footers = [i for i, row in enumerate(body) if row.strip() == footer]
            if footers != [len(body) - 1]:
                raise RuntimeError("the menu footer is not standing once, as the last row of the screen's text")
            body = body[:footers[0]]
        options, current = [], None
        for row in body:
            start = ROW_START.match(row)
            if start:
                current = [start.group(1), row[start.end():].strip()]
                options.append(current)
            elif not re.search(r"\w", row):
                current = None
            elif current is not None:
                current[1] += " " + row.strip()
        if [digit for digit, _ in options] != [str(n) for n in range(1, len(options) + 1)]:
            raise RuntimeError("the option rows are not numbered 1, 2, 3… in order")
        reading = re.compile(re.escape(label) + KEY_SUFFIX)
        digits = [digit for digit, text in options if reading.fullmatch(text)]
        if len(digits) != 1:
            raise RuntimeError("not exactly one option row reads the planned answer")
        if digits[0] != pinned:
            raise RuntimeError("the planned answer's row does not carry the pinned digit")
        return digits[0]

    def answer_menu(self, half: str, label: str) -> dict:
        """T2b only: answer the standing menu once, on purpose, with the half's one planned label (K3a).

        Two reads of this run's pane at least 1 s apart must show the same menu block (_menu_block:
        the half's header row through the last row of text), and each must show that header once
        near the end of the screen's text with exactly one option row reading the label (and the
        half's footer once below it, where it has one). Rows above the header do not count (POINT 41):
        Claude's tool line above its prompt blinks its bullet on every read, so two whole screens
        never matched (T2b run 20261201T012453Z-530f4c79). Then the pane must not
        be in a tmux mode: that read comes right before the key, because a paste reaches the
        program even in copy mode (POINT 35, probe C16). Then that row's one ASCII digit, which
        must equal the half's pinned digit, goes once on this run's own socket: no Enter, never a
        second key, never a retry (the method is spent before it reads).

        The key is pasted: `set-buffer -b relaytest-key -- <digit>`, then `paste-buffer -d -b
        relaytest-key -t <pane>`, without -p, so the pane gets the bare byte, as from a key press.
        `send-keys` was dropped (POINT 35): with the witness attached read-only (`attach -r`), tmux
        3.7c refuses it, exit 1, "client is read-only" (T2b run 20261130T225245Z-2d890a19).

        Right after the key, the server's clients are listed (name, client_readonly): the evidence
        that the witness watched read-only. A failed listing is recorded in the answer, not raised,
        since the key has gone. One read follows 1 s later.
        """
        if self._typing != "T2b":
            raise RuntimeError("this server may not type")
        if self._answered:
            raise RuntimeError("one answer per run")
        if half not in ANSWERS or label != ANSWERS[half][0]:
            raise ValueError("not this half's planned answer")
        if self.pane is None:
            raise RuntimeError("no run-owned pane")
        self._answered = True
        first = self.capture()
        time.sleep(1.0)
        second = self.capture()
        if self._menu_block(first, half) != self._menu_block(second, half):
            raise RuntimeError("the menu block changed between the two reads; nothing typed")
        digit = self._menu_digit(second, half)
        if self._menu_digit(first, half) != digit or not (type(digit) is str and ONE_DIGIT.fullmatch(digit)):
            raise RuntimeError("the two reads disagree on the answer; nothing typed")
        if digit != ANSWERS[half][3]:
            raise RuntimeError("the digit is not the half's pinned digit; nothing typed")
        if self._call("display-message", "-p", "-t", self.pane, "#{pane_in_mode}").stdout.strip() != "0":
            raise RuntimeError("the pane is in a tmux mode; nothing typed")
        self._call("set-buffer", "-b", "relaytest-key", "--", digit)
        self._call("paste-buffer", "-d", "-b", "relaytest-key", "-t", self.pane)
        listed = self._call("list-clients", "-F", "#{client_name}\t#{client_readonly}", check=False)
        clients = [{"name": name, "client_readonly": readonly}
                   for name, _, readonly in (row.rpartition("\t") for row in listed.stdout.splitlines())]
        time.sleep(1.0)
        answer = {"label": label, "key": digit, "before": second}
        answer["clients"] = clients if listed.returncode == 0 else None
        if listed.returncode:
            answer["clients_error"] = _kept(listed.stderr)
        answer["after"] = self.capture()
        return answer

    def readonly_attach_line(self) -> str:
        """A human command for this already-created server; never execute it here."""
        if self.pane is None or self.server_identity is None:
            raise RuntimeError("no recorded run server to attach")
        current = process_identity(self.server_identity["pid"])
        if current is None or current["start"] != self.server_identity["start"]:
            raise RuntimeError("the recorded run server is no longer present")
        info = self.socket.lstat()
        if ((info.st_dev, info.st_ino) != self._socket_identity or not stat.S_ISSOCK(info.st_mode)):
            raise RuntimeError("the run socket was replaced")
        return shlex.join(["tmux", "-S", str(self.socket), "attach", "-r"])

    def kill(self):
        if self._started and self.socket.exists():
            result = self._call("kill-server", check=False)
            if result.returncode and "no server running" not in result.stderr:
                raise RuntimeError(result.stderr.strip())

    def remove_stale_socket(self) -> dict:
        """Unlink only our original refused socket after the recorded server exited."""
        if self.server_identity is None:
            if os.path.lexists(self.socket):
                raise RuntimeError("cannot prove the socket's server exited")
            return {"removed": False, "already_absent": True}
        current = process_identity(self.server_identity["pid"])
        if current is not None and current["start"] == self.server_identity["start"]:
            return {"removed": False, "server_exited": False}
        if not os.path.lexists(self.socket):
            return {"removed": False, "server_exited": True, "already_absent": True}

        def check_inode():
            info = self.socket.lstat()
            if ((info.st_dev, info.st_ino) != self._socket_identity
                    or not stat.S_ISSOCK(info.st_mode)):
                raise RuntimeError("refusing to remove a replaced socket")

        check_inode()
        probe = unix_socket.socket(unix_socket.AF_UNIX, unix_socket.SOCK_STREAM)
        probe.settimeout(0.2)
        try:
            probe.connect(str(self.socket))
            return {"removed": False, "server_exited": True, "connection": "accepted"}
        except OSError as error:
            if error.errno != errno.ECONNREFUSED:
                raise
        finally:
            probe.close()
        check_inode()
        self.socket.unlink()
        return {"removed": True, "server_exited": True, "connection": "ECONNREFUSED",
                "inode_matches": True}
