"""Read only the run-owned process tree; never inspect other seats' environments.

The sandbox uses --unshare-pid. Its namespace init is recorded before teardown;
when that init exits, Linux kills the namespace's remaining members, including
children born after the snapshot. See pid_namespaces(7). An incomplete owned
tree or a missing namespace anchor remains unknown.
"""
from pathlib import Path


def process_identity(pid: int, proc_root: Path = Path("/proc")) -> dict | None:
    try:
        raw = (proc_root / str(pid) / "stat").read_text()
    except (FileNotFoundError, ProcessLookupError):
        return None
    # comm may contain spaces and parentheses; starttime is field 22.
    fields = raw[raw.rfind(")") + 2:].split()
    return {"pid": pid, "start": int(fields[19]), "state": fields[0], "ppid": int(fields[1])}


def owned_processes(server: dict | None, proc_root: Path = Path("/proc")) -> dict:
    result = {"processes": [], "namespace_inits": [], "scan_complete": True, "errors": []}

    def incomplete(reason):
        result["scan_complete"] = False
        result["errors"].append(reason)

    if server is None:
        incomplete("no recorded server identity")
        return result
    pending = [(server["pid"], server["start"], None)]
    seen = set()
    server_depth = None
    while pending:
        pid, expected_start, parent = pending.pop()
        if pid in seen:
            continue
        seen.add(pid)
        try:
            identity = process_identity(pid, proc_root)
            if identity is None or expected_start is not None and identity["start"] != expected_start:
                incomplete(f"owned pid {pid} exited or changed during inventory")
                continue
            if parent is not None:
                current_parent = process_identity(parent["pid"], proc_root)
                if (identity["ppid"] != parent["pid"] or current_parent is None
                        or current_parent["start"] != parent["start"]):
                    incomplete(f"owned pid {pid} changed parent during inventory")
                    continue
            result["processes"].append(identity)
            directory = proc_root / str(pid)
            status = (directory / "status").read_text()
            namespace_pids = next([int(x) for x in line.split()[1:]]
                                  for line in status.splitlines() if line.startswith("NSpid:"))
            if server_depth is None:
                server_depth = len(namespace_pids)
            if len(namespace_pids) > server_depth and namespace_pids[-1] == 1:
                result["namespace_inits"].append(identity)
            # A process can fork from any of its threads.
            for task in (directory / "task").iterdir():
                for child in (task / "children").read_text().split():
                    pending.append((int(child), None, identity))
            after = process_identity(pid, proc_root)
            if after is None or after["start"] != identity["start"]:
                incomplete(f"owned pid {pid} changed during inventory")
        except (OSError, ValueError, IndexError, StopIteration) as error:
            incomplete(f"owned pid {pid}: {type(error).__name__}")
    if not result["namespace_inits"]:
        incomplete("no sandbox PID namespace init observed")
    return result


def remaining_processes(inventory: dict, proc_root: Path = Path("/proc")) -> dict:
    result = {"processes": [], "scan_complete": inventory["scan_complete"],
              "errors": list(inventory["errors"])}
    for known in inventory["processes"]:
        try:
            current = process_identity(known["pid"], proc_root)
            if current is not None and current["start"] == known["start"]:
                result["processes"].append(current)
        except (OSError, ValueError, IndexError) as error:
            result["scan_complete"] = False
            result["errors"].append(f"owned pid {known['pid']}: {type(error).__name__}")
    return result
