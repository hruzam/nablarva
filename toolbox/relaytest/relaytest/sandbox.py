"""Construct blank-home runs; collect host-side process evidence."""
import json
import os
from pathlib import Path
import platform
import secrets
import shutil
import stat
import subprocess
from datetime import datetime, timezone

RUNS_ROOT = Path("/home/hruzam/.local/share/nablarva/relaytest/runs")
SANDBOX_HOME = Path("/home/hruzam/relaytest-home")


def private_directory(path: Path):
    path = Path(path)
    if path.resolve() != path.absolute():
        raise ValueError("private directory must not traverse symlinks")
    for parent in (path, *path.parents):
        if (parent / ".git").exists():
            # Some execution sandboxes put an empty .git sentinel in /tmp.
            # Ask Git whether this is a worktree, without inheriting Git overrides.
            git_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            checked = subprocess.run(["git", "-C", str(parent), "rev-parse", "--is-inside-work-tree"],
                                     env=git_env, capture_output=True, text=True, timeout=5)
            if checked.returncode == 0 and checked.stdout.strip() == "true":
                raise ValueError("private runs must be outside Git worktrees")
            if (parent / ".git").is_file() or (parent / ".git/HEAD").exists():
                raise ValueError("refusing an unreadable or invalid Git worktree")
    missing = []
    current = path
    while not current.exists():
        missing.append(current)
        current = current.parent
    for directory in reversed(missing):
        directory.mkdir(mode=0o700)
    info = path.stat()
    if info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) != 0o700:
        raise ValueError("private directory must be user-owned mode 0700")


def create_run(runs_root: Path = RUNS_ROOT) -> Path:
    private_directory(runs_root)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    root = runs_root / (stamp + "-" + secrets.token_hex(4))
    root.mkdir(mode=0o700)
    for name in ("home", "home/work", "home/.codex", "home/.claude", "home/tmp",
                 "home/.config", "home/.cache", "home/.local", "home/.local/share",
                 "home/.local/state", "home/.run"):
        (root / name).mkdir(mode=0o700)
    return root


def write_json(path: Path, value):
    with path.open("w", encoding="utf-8") as output:
        json.dump(value, output, indent=2, sort_keys=True)
        output.write("\n")
    path.chmod(0o600)


def cli_binaries() -> dict[str, Path]:
    """Resolve installed executables only; never inspect CLI homes or logins."""
    found = {}
    for name in ("codex", "claude"):
        located = shutil.which(name)
        if not located:
            continue
        binary = Path(located).resolve()
        if name == "codex" and binary.suffix == ".js":
            arch = {"x86_64": "x64", "aarch64": "arm64"}.get(platform.machine())
            triple = {"x64": "x86_64", "arm64": "aarch64"}.get(arch)
            if not triple:
                continue
            package = binary.parent.parent
            binary = (package / "node_modules" / "@openai" / ("codex-linux-" + arch)
                      / "vendor" / (triple + "-unknown-linux-musl") / "bin" / "codex")
            if not binary.is_file():
                binary = package / "vendor" / (triple + "-unknown-linux-musl") / "bin" / "codex"
        if binary.is_file() and os.access(binary, os.X_OK):
            found[name] = binary
    return found


def sandbox_command(run_root: Path, command: list[str], binaries=None) -> list[str]:
    root = run_root.resolve(strict=True)
    args = ["/usr/bin/bwrap", "--die-with-parent", "--unshare-user", "--unshare-pid",
            "--unshare-ipc", "--unshare-uts", "--unshare-cgroup-try", "--new-session",
            "--ro-bind", "/", "/", "--proc", "/proc", "--dev", "/dev",
            "--tmpfs", "/home/hruzam", "--tmpfs", "/run/user/1000", "--tmpfs", "/tmp",
            "--bind", str(root / "home"), str(SANDBOX_HOME), "--clearenv"]
    environment = {"HOME": str(SANDBOX_HOME), "CODEX_HOME": str(SANDBOX_HOME / ".codex"),
                   "CLAUDE_CONFIG_DIR": str(SANDBOX_HOME / ".claude"),
                   "XDG_CONFIG_HOME": str(SANDBOX_HOME / ".config"),
                   "XDG_CACHE_HOME": str(SANDBOX_HOME / ".cache"),
                   "XDG_DATA_HOME": str(SANDBOX_HOME / ".local/share"),
                   "XDG_STATE_HOME": str(SANDBOX_HOME / ".local/state"),
                   "XDG_RUNTIME_DIR": str(SANDBOX_HOME / ".run"),
                   "TMPDIR": str(SANDBOX_HOME / "tmp"), "PATH": "/home/hruzam/relaytest-bin:/usr/bin:/bin",
                   "LANG": "C.UTF-8", "TERM": "xterm-256color", "RELAYTEST_RUN_ID": root.name}
    for name, value in environment.items():
        args.extend(["--setenv", name, value])
    for name, binary in (binaries or {}).items():
        # This destination's parent is the blank writable tmpfs, so bwrap can
        # create mountpoints without trying to write into the read-only /opt.
        args.extend(["--ro-bind", str(binary), "/home/hruzam/relaytest-bin/" + name])
    return [*args, "--chdir", str(SANDBOX_HOME / "work"), "--", *command]


def scan_processes(run_id: str, known=()) -> dict:
    """Find this run's environment marker and retain known pid/start identities."""
    processes = []
    complete = True
    marker = ("RELAYTEST_RUN_ID=" + run_id).encode()
    known_ids = {(p["pid"], p["start"]) for p in known}
    for directory in Path("/proc").iterdir():
        if not directory.name.isdigit():
            continue
        try:
            if directory.stat().st_uid != os.getuid():
                continue
            # The command name may contain spaces and parentheses.
            raw = (directory / "stat").read_text()
            fields = raw[raw.rfind(")") + 2:].split()
            pid, started = int(directory.name), int(fields[19])
            if marker in (directory / "environ").read_bytes().split(b"\0") or (pid, started) in known_ids:
                processes.append({"pid": pid, "start": started, "state": fields[0]})
        except (FileNotFoundError, ProcessLookupError):
            continue
        except (PermissionError, OSError, ValueError, IndexError):
            complete = False
    return {"processes": processes, "scan_complete": complete}
