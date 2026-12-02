"""T1 live orchestration, built for a future witnessed run; never run on import."""
import os
import select
from pathlib import Path
import secrets
import stat
import time
import sys

from .cap import reserve_run
from .live import teardown_run, tool_identity
from .reporting import append_run_row, read_rows
from .sandbox import (RUNS_ROOT, SANDBOX_HOME, SANDBOX_LOGIN, cli_binaries, create_run,
                      private_directory, sandbox_command, write_json)
from .t1_subject import atomic_json, read_events
from .tmux import RunTmux
from .verdict import (T1_EVENTS, evaluate_t1, explain_t1, judge_teardown, load_json,
                      write_carrier, write_t1_plan)
from .witness import gate_basis, require_witness


def require_t0(runs_md: Path | None):
    for row in read_rows(runs_md) if runs_md is not None else []:
        if row.get("test") != "T0":
            continue
        pairs = [item.strip().split(": ", 1) for item in row.get("facts", "").split("·")
                 if ": " in item]
        pairs = [(key.strip(), value.strip()) for key, value in pairs]
        if len({key for key, _ in pairs}) != len(pairs):
            continue
        facts = dict(pairs)
        if all(facts.get(key) == "pass" for key in ("real_home_invisible", "tmux_unset", "cleanup")):
            return
    raise RuntimeError("T1 needs a passed T0 row in --runs-md")


def validate_login_home():
    if SANDBOX_LOGIN.resolve() != SANDBOX_LOGIN or not SANDBOX_LOGIN.is_dir():
        raise ValueError("sandbox-only login must be the exact canonical directory")
    info = SANDBOX_LOGIN.stat()
    if info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) != 0o700:
        raise ValueError("sandbox-only login home must be user-owned mode 0700")


def check_evidence(root: Path):
    home = root / "home"
    if any(path.is_symlink() for path in [home, *home.rglob("*")]):
        raise ValueError("sandbox evidence contains a symlink; refuse host-side traversal")


def token_usage(root: Path):
    """Return the last total from one token-bearing rollout; multiple sources are unknown."""
    usage = None
    sources = 0
    token_kinds = {selector[0] for selector in T1_EVENTS["tokens"]}
    for path in (root / "home/.codex/sessions").rglob("rollout-*.jsonl"):
        file_usage = None
        has_tokens = False
        for event in read_events(path):
            if event.get("type") not in token_kinds:
                continue  # Do not inspect message bodies or use them to choose a source.
            payload = event.get("payload", {})
            if isinstance(payload, dict) and (event.get("type"), payload.get("type")) in T1_EVENTS["tokens"]:
                has_tokens = True
                info = payload.get("info", {})
                candidate = info.get("total_token_usage") if isinstance(info, dict) else None
                if isinstance(candidate, dict):
                    file_usage = candidate
        if has_tokens:
            sources += 1
            if sources > 1:
                return None
            usage = file_usage
    return usage


def wait_for_enter(timeout: float = 120, stream=None) -> bool:
    """Read only the launcher's own input; partial input cannot extend the deadline."""
    stream = sys.stdin if stream is None else stream
    deadline = time.monotonic() + timeout
    try:
        descriptor = stream.fileno()
        while (remaining := deadline - time.monotonic()) > 0:
            readable, _, _ = select.select([descriptor], [], [], remaining)
            if not readable:
                return False
            data = os.read(descriptor, 4096)
            if not data:
                return False
            if b"\n" in data:
                return True
    except (OSError, ValueError):
        return False
    return False


def run_t1(*, runs_md: Path | None, witnessed_by: str | None = None,
           model: str | None = None, runs_root: Path = RUNS_ROOT) -> dict:
    witness = require_witness("T1", runs_md, witnessed_by)
    require_t0(runs_md)
    validate_login_home()
    previous = os.umask(0o077)
    try:
        return _run(runs_md, witness, model, runs_root)
    finally:
        os.umask(previous)


def _run(runs_md, witness, model, runs_root):
    private_directory(runs_root)
    reserve_run(runs_root)
    root = create_run(runs_root)
    work_source = SANDBOX_LOGIN / "work" / root.name
    if work_source.exists():
        raise ValueError("a fresh run must have a new work folder")
    private_directory(work_source)
    for relative in ("tmp", ".run", ".config", ".cache", ".local/share", ".local/state"):
        path = SANDBOX_LOGIN / relative
        if path.resolve() != path:
            raise ValueError("sandbox home runtime directory traverses a symlink")
        path.mkdir(mode=0o700, parents=True, exist_ok=True)
    (work_source / "receipts").mkdir(mode=0o700)
    working = SANDBOX_HOME / "work" / root.name
    began = time.monotonic()
    summary = {"test": "T1", "run_id": root.name, "run_root": str(root), "tokens": "unknown",
               "gate": gate_basis("T1", runs_md, witness),
               "cli_versions": {}, "durations": {}, **tool_identity()}
    if witness is not None:
        summary["witnessed_by"] = witness
    server = RunTmux(root)
    screens = root / "screens"
    screens.mkdir(mode=0o700)
    captures, previous_screen = [], None
    continued = False

    def capture():
        nonlocal previous_screen
        screen = server.capture()
        if screen != previous_screen:
            path = screens / f"{len(captures):04d}.txt"
            path.write_text(screen)
            captures.append({"seconds": round(time.monotonic() - began, 3),
                             "file": str(path.relative_to(root))})
            previous_screen = screen

    def subject():
        path = root / "home/subject-state.json"
        if path.resolve() != path:
            raise ValueError("sandbox state evidence traverses a symlink")
        return load_json(path) or {}

    try:
        command = ["/usr/bin/python3", "-m", "relaytest.t1_subject", "--workdir", str(working)]
        if model is not None:
            command += ["--model", model]
        binaries = cli_binaries()
        if "codex" not in binaries:
            raise RuntimeError("installed Codex executable not found")
        server.start(sandbox_command(root, command, binaries, home_source=SANDBOX_LOGIN, workdir=working))
        startup_deadline = time.monotonic() + 240
        while time.monotonic() < startup_deadline:
            capture()
            state = subject()
            if state.get("phase") == "error":
                raise RuntimeError(state.get("error", "sandbox supervisor error"))
            if state.get("phase") == "awaiting_witness" and not continued:
                summary["model"] = state["model"]
                print(server.readonly_attach_line(), flush=True)
                print(f"Model: {state['model']} (reasoning effort: low)", flush=True)
                print("Attach read-only from your own terminal, then press Enter here within 120 seconds.", flush=True)
                waiting = time.monotonic()
                if not wait_for_enter(timeout=120):
                    summary["tokens"] = 0  # Supervisor has not been allowed to start a model turn.
                    raise TimeoutError("Enter not observed within 120 seconds, or launcher input closed")
                summary["durations"]["witness_wait"] = round(time.monotonic() - waiting, 3)
                atomic_json(root / "home/witness-continue.json", {"model": state["model"]})
                continued = True
                startup_deadline = time.monotonic() + 190
                continue
            if state.get("phase") == "ready":
                if not continued:
                    raise RuntimeError("recipient became ready before the witness continuation")
                break
            time.sleep(0.5)
        else:
            raise TimeoutError("T1 startup not observed; first-run screens are preserved")
        summary["durations"]["startup"] = round(time.monotonic() - began, 3)
        thread = state["thread_id"]
        pointer_file = working / ("point." + root.name + ".md")
        pointer = "[poke t1] read " + str(pointer_file)
        secret = "word_" + secrets.token_hex(12)
        with (work_source / pointer_file.name).open("x") as output:
            output.write(f"Reply exactly SECRET: {secret}\nCreate receipts/{secret}.txt containing that word.\n")
        write_t1_plan(root, pointer=pointer, pointer_file=str(pointer_file), secret=secret,
                      thread_id=thread, receipt_dir="home/work/receipts")
        capture()  # The wrapper also enforces look-before-queue and the run's ready identity.
        server.queue_pointer(thread, pointer)
        carrier_deadline = time.monotonic() + 35
        while time.monotonic() < carrier_deadline:
            capture()
            check_evidence(root)
            carrier = load_json(root / "home/carrier.json")
            timing = load_json(root / "home/queue-timing.json")
            if carrier is not None and timing is not None:
                write_carrier(root, carrier["exit"], carrier["stdout"], carrier["stderr"])
                break
            if subject().get("phase") == "error":
                raise RuntimeError(subject().get("error"))
            time.sleep(0.2)
        else:
            raise TimeoutError("native queue answer not observed")
        deadline = timing["answered_monotonic"] + 180
        summary["queue_answered_monotonic"] = timing["answered_monotonic"]
        while time.monotonic() < deadline:
            capture()
            check_evidence(root)
            facts = evaluate_t1(root)
            if subject().get("phase") == "completed" and all(x != "unknown" for x in facts.values()):
                break
            time.sleep(0.5)
        summary["durations"]["after_queue"] = round(time.monotonic() - timing["answered_monotonic"], 3)
    except (Exception, KeyboardInterrupt) as error:
        summary["error"] = type(error).__name__ + ": " + str(error)
    finally:
        write_json(root / "first-run-screens.json", captures)
        summary["durations"]["teardown"] = teardown_run(server, root)
    # Only this fresh record was copied by the supervisor. Never copy login/config files.
    summary["cleanup"] = judge_teardown(load_json(root / "teardown.json"))
    try:
        check_evidence(root)
        state = subject()
        summary["model"] = state.get("model", model)
        summary["model_reasoning_effort"] = "low"
        summary["cli_versions"]["codex"] = state.get("cli_version", "unknown")
        receipts = root / "home/work/receipts"
        receipts.mkdir(mode=0o700)
        receipt_source = work_source / "receipts"
        if receipt_source.resolve() != receipt_source:
            raise ValueError("receipt source traverses a symlink")
        for path in receipt_source.iterdir():
            if stat.S_ISREG(path.lstat().st_mode):
                (receipts / path.name).write_bytes(path.read_bytes())
        if (root / "home/landlock.json").exists():
            (root / "landlock.json").write_bytes((root / "home/landlock.json").read_bytes())
        usage = token_usage(root)
        if usage is not None:
            summary["token_usage"] = usage
            summary["tokens"] = usage.get("total_tokens", "unknown")
        summary["facts"] = evaluate_t1(root)
        summary["reasons"] = {k: v.reason for k, v in explain_t1(root).items()}
    except Exception as error:
        summary["error"] = (summary.get("error", "") + "; final evidence: " + str(error)).lstrip("; ")
        summary["facts"] = {key: "unknown" for key in ("accepted", "arrived", "read")}
        summary["reasons"] = {key: "final evidence could not be read safely" for key in summary["facts"]}
    summary["durations"]["total"] = round(time.monotonic() - began, 3)
    write_json(root / "summary.json", summary)
    append_run_row(runs_md, summary)
    return summary
