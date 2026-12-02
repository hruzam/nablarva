"""T0 only: shell evidence, independent host teardown, no login."""
import os
from pathlib import Path
import subprocess
import socket
import time
import json

from .sandbox import (RUNS_ROOT, SANDBOX_HOME, cli_binaries, create_run,
                      private_directory, sandbox_command, write_json)
from .processes import owned_processes, remaining_processes
from .tmux import RunTmux

# The shell owns the visibility measurements. The JSON retains each ls exit
# status, and visibility.txt retains stdout/stderr so the verdict is inspectable.
PROBE = r'''#!/bin/sh
umask 077
cd "$HOME" || exit 1
: > visibility.txt
printf '{"paths":{' > visibility.json
separator=''
for target in /home/hruzam/.codex /home/hruzam/.claude /tmp/tmux-1000; do
    printf '\n%s\n' "$target" >> visibility.txt
    ls -ld -- "$target" >> visibility.txt 2>&1
    result=$?
    printf '%s"%s":{"ls_exit":%s}' "$separator" "$target" "$result" >> visibility.json
    separator=,
done
printf '}}\n' >> visibility.json
python3 -c 'import json,os; print(json.dumps(dict(os.environ),sort_keys=True))' > environment.json
for cli in codex claude; do
    timeout 10 "$cli" --version > "$cli-version.txt" 2>&1
    printf '%s\n' "$?" > "$cli-version.exit"
done
cat /proc/net/unix > unix-sockets.txt 2>unix-sockets.error
printf '%s\n' "$?" > unix-sockets.exit
python3 "$RELAYTEST_CODE/landlock.py" canary "relaytest-$RELAYTEST_RUN_ID" > abstract-connect.json
printf 'done\n' > probe.done
# Stay alive until the host kills this run's server. No input is sent.
while :; do sleep 1; done
'''


def run_t0(*, runs_md: Path | None = None, runs_root: Path = RUNS_ROOT) -> dict:
    from .cap import reserve_run
    from .reporting import append_run_row
    from .verdict import evaluate_t0

    previous_umask = os.umask(0o077)
    try:
        return _run_t0(runs_md, runs_root, reserve_run, append_run_row, evaluate_t0)
    finally:
        os.umask(previous_umask)


def tool_identity() -> dict:
    identity = {}
    identity["tool_commit"] = subprocess.run(
        ["git", "-C", str(Path(__file__).resolve().parents[3]), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=True).stdout.strip()
    # Record a dirty working-tree digest separately: HEAD alone is not a code pin.
    import hashlib
    source = Path(__file__).resolve().parents[1]
    digest = hashlib.sha256()
    for path in sorted(source.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            digest.update(str(path.relative_to(source)).encode() + b"\0" + path.read_bytes())
    identity["tool_source_sha256"] = digest.hexdigest()
    return identity


def teardown_run(server, root) -> float:
    before = owned_processes(server.server_identity)
    write_json(root / "processes-before-teardown.json", before)
    began = time.monotonic()
    errors = []
    try:
        server.kill()
    except Exception as error:
        errors.append(str(error))
    deadline = time.monotonic() + 5
    while True:
        after = remaining_processes(before)
        if not after["processes"] or time.monotonic() >= deadline:
            break
        time.sleep(0.1)
    try:
        after["socket_cleanup"] = server.remove_stale_socket()
    except Exception as error:
        errors.append(str(error))
        after["scan_complete"] = False
    after["errors"].extend(errors)
    after["socket_exists"] = os.path.lexists(server.socket)
    write_json(root / "teardown.json", after)
    return round(time.monotonic() - began, 3)


def _run_t0(runs_md, runs_root, reserve_run, append_run_row, evaluate_t0):
    private_directory(runs_root)
    reserve_run(runs_root)
    root = create_run(runs_root)
    began = time.monotonic()
    summary = {"test": "T0", "run_id": root.name, "run_root": str(root), "tokens": 0,
               "cli_versions": {}, "durations": {}, **tool_identity()}
    probe = root / "home/probe.sh"
    probe.write_text(PROBE)
    probe.chmod(0o600)
    server = RunTmux(root)
    canary = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    canary_name = "relaytest-" + root.name
    try:
        canary.bind("\0" + canary_name)
        canary.listen(2)
        # Prove it really is a reachable host listener before the scoped attempt.
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as control:
            control.settimeout(1)
            control.connect("\0" + canary_name)
            accepted, _ = canary.accept()
            accepted.close()
        write_json(root / "abstract-socket-canary.json", {"host_name": "@" + canary_name,
                                                        "host_control_connected": True})
        binaries = cli_binaries()
        write_json(root / "launch.json", {"binaries": {k: str(v) for k, v in binaries.items()}})
        server.start(sandbox_command(root, ["/bin/sh", str(SANDBOX_HOME / "probe.sh")], binaries))
        deadline = time.monotonic() + 35
        while not (root / "home/probe.done").exists() and time.monotonic() < deadline:
            time.sleep(0.1)
        (root / "screen.txt").write_text(server.capture())
        if not (root / "home/probe.done").exists():
            raise TimeoutError("sandbox probe did not finish within 35 seconds")
    except Exception as error:
        summary["error"] = type(error).__name__ + ": " + str(error)
    finally:
        canary.close()
        summary["durations"]["probe"] = round(time.monotonic() - began, 3)
        summary["durations"]["teardown"] = teardown_run(server, root)
    # Preserve partial evidence even when startup or the terminal capture failed.
    for name in ("visibility.json", "visibility.txt", "environment.json", "unix-sockets.txt",
                 "unix-sockets.exit", "unix-sockets.error", "codex-version.txt", "codex-version.exit",
                 "claude-version.txt", "claude-version.exit", "landlock.json", "abstract-connect.json"):
        source_path = root / "home" / name
        if source_path.exists():
            (root / name).write_bytes(source_path.read_bytes())
    for cli in ("codex", "claude"):
        exit_path = root / (cli + "-version.exit")
        version = root / (cli + "-version.txt")
        summary["cli_versions"][cli] = (version.read_text().strip()
            if version.exists() and exit_path.exists() and exit_path.read_text().strip() == "0" else "unknown")
    raw = root / "unix-sockets.txt"
    unix_exit = root / "unix-sockets.exit"
    summary["abstract_unix_sockets_visible"] = (
        any(line.split()[-1] == "@" + canary_name for line in raw.read_text().splitlines()[1:]
            if line.split())
        if raw.exists() and unix_exit.exists() and unix_exit.read_text().strip() == "0" else None)
    summary["host_abstract_canary_listed"] = summary["abstract_unix_sockets_visible"]
    for filename, key, field in (("abstract-connect.json", "host_abstract_canary_reachable", "reachable"),
                                 ("landlock.json", "landlock_abi", "abi")):
        try:
            summary[key] = json.loads((root / filename).read_text()).get(field)
        except (OSError, ValueError):
            summary[key] = None
    summary["durations"]["total"] = round(time.monotonic() - began, 3)
    summary["facts"] = evaluate_t0(root)
    write_json(root / "summary.json", summary)
    if runs_md is not None:
        append_run_row(runs_md, summary)
    return summary


def run_t1(*, runs_md: Path | None = None, witnessed_by: str | None = None,
           model: str | None = None, runs_root: Path = RUNS_ROOT) -> dict:
    from .t1 import run_t1 as run
    return run(runs_md=runs_md, witnessed_by=witnessed_by, model=model, runs_root=runs_root)


def run_t2(*, runs_md: Path | None = None, witnessed_by: str | None = None,
           model: str | None = None, runs_root: Path = RUNS_ROOT) -> dict:
    from .t2 import run_t2 as run
    return run(runs_md=runs_md, witnessed_by=witnessed_by, model=model, runs_root=runs_root)


def run_t2b(*, half: str, runs_md: Path | None = None, witnessed_by: str | None = None,
            model: str | None = None, runs_root: Path = RUNS_ROOT) -> dict:
    from .t2b import run_t2b as run
    return run(half=half, runs_md=runs_md, witnessed_by=witnessed_by, model=model, runs_root=runs_root)
