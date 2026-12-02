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
SANDBOX_CODE = Path("/home/hruzam/relaytest-lib/relaytest")
SANDBOX_EVIDENCE = Path("/home/hruzam/relaytest-evidence")
SANDBOX_LOGIN = Path("/home/hruzam/.local/share/nablarva/sandbox-home")
SANDBOX_CODEX_VENDOR = Path("/home/hruzam/relaytest-codex-vendor")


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


def codex_vendor_root(binary: Path) -> Path:
    """Validate the complete vendor layout belonging to a canonical bin/codex."""
    binary = Path(binary)
    try:
        if not binary.is_absolute() or binary.resolve(strict=True) != binary:
            raise ValueError("Codex executable must be a resolved real path")
        vendor = binary.parent.parent
        if binary != vendor / "bin/codex":
            raise ValueError("Codex executable must be vendor/bin/codex")
        for name in ("bin/codex", "bin/codex-code-mode-host", "codex-path/rg",
                     "codex-resources/bwrap", "codex-package.json"):
            path = (vendor / name).resolve(strict=True)
            if not path.is_relative_to(vendor):
                raise ValueError("Codex vendor program symlink escapes its folder")
            if not stat.S_ISREG(path.stat().st_mode):
                raise ValueError("Codex vendor programs/resources must be regular files")
            if name != "codex-package.json" and not os.access(path, os.X_OK):
                raise ValueError("Codex vendor program is not executable: " + name)
        for path in vendor.rglob("*"):
            if path.is_symlink():
                if path.readlink().is_absolute() or not path.resolve(strict=True).is_relative_to(vendor):
                    raise ValueError("Codex vendor symlink cannot escape or name an absolute host path")
            elif not (path.is_file() or path.is_dir()):
                raise ValueError("Codex vendor contains a nonregular resource")
        return vendor
    except (OSError, RuntimeError) as error:
        raise ValueError("invalid Codex vendor layout: " + str(error)) from error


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
            if name == "codex":
                vendor = binary.parent.parent.resolve(strict=True)
                binary = binary.resolve(strict=True)
                if binary != vendor / "bin/codex":
                    raise ValueError("Codex executable symlink escapes its resolved vendor")
                codex_vendor_root(binary)
            found[name] = binary
    return found


def sandbox_command(run_root: Path, command: list[str], binaries=None, *, home_source: Path | None = None,
                    workdir: Path | None = None) -> list[str]:
    root = run_root.resolve(strict=True)
    home = root / "home" if home_source is None else Path(home_source)
    if home != root / "home" and (home != SANDBOX_LOGIN or home.resolve() != SANDBOX_LOGIN):
        raise ValueError("only the exact sandbox-only login home may be bound")
    working = SANDBOX_HOME / "work" if workdir is None else Path(workdir)
    if not working.is_relative_to(SANDBOX_HOME / "work") or ".." in working.parts:
        raise ValueError("working folder must be under the sandbox home/work")
    args = ["/usr/bin/bwrap", "--die-with-parent", "--unshare-user", "--unshare-pid",
            "--unshare-ipc", "--unshare-uts", "--unshare-cgroup-try", "--new-session",
            "--ro-bind", "/", "/", "--proc", "/proc", "--dev", "/dev",
            "--tmpfs", "/home/hruzam", "--tmpfs", "/run/user/1000", "--tmpfs", "/tmp",
            "--bind", str(home), str(SANDBOX_HOME),
            "--bind", str(root / "home"), str(SANDBOX_EVIDENCE),
            "--ro-bind", str(Path(__file__).resolve().parent), str(SANDBOX_CODE), "--clearenv"]
    # No CLAUDE_CONFIG_DIR (POINT 24): with it set, Claude keeps its global state in
    # $CLAUDE_CONFIG_DIR/.claude.json and misses the login's $HOME/.claude.json. Unset, Claude
    # reads $HOME/.claude.json and $HOME/.claude/, the way the sandbox login was made.
    environment = {"HOME": str(SANDBOX_HOME), "CODEX_HOME": str(SANDBOX_HOME / ".codex"),
                   "XDG_CONFIG_HOME": str(SANDBOX_HOME / ".config"),
                   "XDG_CACHE_HOME": str(SANDBOX_HOME / ".cache"),
                   "XDG_DATA_HOME": str(SANDBOX_HOME / ".local/share"),
                   "XDG_STATE_HOME": str(SANDBOX_HOME / ".local/state"),
                   "XDG_RUNTIME_DIR": str(SANDBOX_HOME / ".run"),
                   "TMPDIR": str(SANDBOX_HOME / "tmp"),
                   "PATH": str(SANDBOX_CODEX_VENDOR / "bin") + ":/home/hruzam/relaytest-bin:/usr/bin:/bin",
                   "LANG": "C.UTF-8", "TERM": "xterm-256color", "RELAYTEST_RUN_ID": root.name,
                   "RELAYTEST_CODE": str(SANDBOX_CODE), "RELAYTEST_EVIDENCE": str(SANDBOX_EVIDENCE),
                   "PYTHONPATH": str(SANDBOX_CODE.parent)}
    for name, value in environment.items():
        args.extend(["--setenv", name, value])
    for name, binary in (binaries or {}).items():
        if name == "codex":
            if Path(binary) != cli_binaries().get("codex"):
                raise ValueError("bind source is not the resolved Codex installation")
            vendor = codex_vendor_root(Path(binary))
            args.extend(["--ro-bind", str(vendor), str(SANDBOX_CODEX_VENDOR)])
            continue
        # This destination's parent is the blank writable tmpfs, so bwrap can
        # create mountpoints without trying to write into the read-only /opt.
        args.extend(["--ro-bind", str(binary), "/home/hruzam/relaytest-bin/" + name])
    scoped = ["/usr/bin/python3", str(SANDBOX_CODE / "landlock.py"), "exec",
              str(SANDBOX_EVIDENCE / "landlock.json"), "--", *command]
    return [*args, "--chdir", str(working), "--", *scoped]
