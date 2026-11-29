"""The sole gateway to a newly created, run-owned tmux server."""
import os
from pathlib import Path
import shlex
import stat
import subprocess
import errno
import socket as unix_socket

from .processes import process_identity


class RunTmux:
    def __init__(self, run_root: Path, socket: Path | None = None):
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
        self.env = {"PATH": "/usr/bin:/bin", "HOME": str(self.run_root / "home"),
                    "LANG": "C.UTF-8", "TERM": "xterm-256color",
                    "RELAYTEST_RUN_ID": self.run_root.name}

    def _call(self, *args, check=True):
        if self._socket_identity is not None and self.socket.exists():
            info = self.socket.lstat()
            if (info.st_dev, info.st_ino) != self._socket_identity or not stat.S_ISSOCK(info.st_mode):
                raise RuntimeError("run socket was replaced")
        return subprocess.run(["/usr/bin/tmux", "-S", str(self.socket), "-f", "/dev/null", *args],
                              env=self.env, cwd=self.run_root, text=True,
                              capture_output=True, timeout=10, check=check)

    def start(self, command: list[str]) -> str:
        if self._started or os.path.lexists(self.socket):
            raise RuntimeError("this server is single-use")
        if not command or Path(command[0]).name != "bwrap":
            raise ValueError("pane process must run under bubblewrap")
        self._started = True
        result = self._call("new-session", "-d", "-s", "relaytest", "-c",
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
        return self._call("capture-pane", "-p", "-t", self.pane).stdout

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
