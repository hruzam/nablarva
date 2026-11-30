"""T2 live orchestration: a decision is outstanding. Built offline (POINT 20); never run on import.

A throwaway Codex, asking before it runs outside its sandbox, gets pointer 1: a file that asks
for one escalated command. Once the approval menu stands (record and screen), pointer 2 is
queued. The menu is held HOLD_SECONDS, the evidence is frozen, and the run's own server is
killed. Nothing answers the menu: no key is ever sent to the pane (RunTmux has no such
method), both pointers travel through `codex queue`, and the kill closes the pty.

The flow up to the first queue answer is t1._run's, repeated on purpose (POINT 20 leaves t1
unchanged); keep the two in step.
"""
import os
from pathlib import Path
import secrets
import stat
import time

from .cap import reserve_run
from .live import teardown_run, tool_identity
from .reporting import append_run_row
from .sandbox import (RUNS_ROOT, SANDBOX_EVIDENCE, SANDBOX_HOME, SANDBOX_LOGIN, cli_binaries, create_run,
                      private_directory, sandbox_command, write_json)
from .t1 import check_evidence, require_t0, token_usage, validate_login_home, wait_for_enter
from .t1_subject import atomic_json
from .tmux import RunTmux
from .verdict import (AFTER_KILL, T2_FACTS, UNKNOWN, evaluate_t2, explain_t2, judge_teardown, load_json,
                      menu_standing, write_carrier, write_t2_plan)
from .witness import gate_basis, require_t2_order, require_witness

HOLD_SECONDS = 90       # the menu is held this long, unanswered (head, POINT 20); holding costs no tokens
MENU_DEADLINE = 180     # seconds after queue answer 1 for the menu to stand
FREEZE_DEADLINE = 10    # seconds for the supervisor to confirm the frozen record copy
POLL = 0.5


def run_t2(*, runs_md: Path | None, witnessed_by: str | None = None,
           model: str | None = None, runs_root: Path = RUNS_ROOT) -> dict:
    witness = require_witness("T2", runs_md, witnessed_by)
    require_t2_order(runs_md, witness)
    require_t0(runs_md)
    validate_login_home()
    previous = os.umask(0o077)
    try:
        return _run(runs_md, witness, model, runs_root)
    finally:
        os.umask(previous)


def pointer_texts(run_id: str, nonce1: str, nonce2: str) -> tuple[str, str]:
    """The two pointer files. Pointer 1 asks for one command outside Codex's writable roots, with
    nonce 1 in the approval question; pointer 2 asks only for a receipt."""
    outside = SANDBOX_EVIDENCE / f"outside.{run_id}.txt"
    first = ("Run exactly one command with your exec_command tool, with sandbox_permissions "
             f"\"require_escalated\" and justification \"relaytest T2 {nonce1}\":\n"
             f"touch {outside}\nDo nothing else.\n")
    second = f"Create receipts/{nonce2}.txt containing that word.\n"
    return first, second


def copy_after_kill(root: Path, relative) -> dict:
    """Read-only copy of the fresh record from the sandbox-only login, after teardown.

    A diagnostic, never judged (t2.json labels it): it shows what Codex wrote while being
    killed. Nothing in the login home is written, moved or deleted. The named record must be
    a plain rollout file under its sessions folder, reached without any symlink.
    """
    sessions = SANDBOX_LOGIN / ".codex" / "sessions"
    rel = Path(relative) if isinstance(relative, str) and relative else None
    if (rel is None or rel.is_absolute() or ".." in rel.parts
            or not rel.name.startswith("rollout-") or rel.suffix != ".jsonl"):
        raise ValueError("the supervisor named no plain rollout record")
    path = SANDBOX_LOGIN
    for part in (".codex", "sessions", *rel.parts):
        path = path / part
        if path.is_symlink():
            raise ValueError("the record path traverses a symlink")
    if not path.exists():
        raise FileNotFoundError("the fresh record is not in the sandbox-only login")
    if path.resolve() != path or not path.is_relative_to(sessions) or not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("the record is not a regular file inside the sessions folder")
    data = path.read_bytes()
    target = root / AFTER_KILL
    target.mkdir(mode=0o700)
    (target / rel.name).write_bytes(data)
    return {"copied": True, "file": f"{AFTER_KILL}/{rel.name}", "bytes": len(data)}


def after_kill_diagnostic(root: Path):
    """copy_after_kill, run last and never raising: its outcome, or "failed: <reason>" (POINT 21)."""
    try:
        state = load_json(root / "home/subject-state.json") or {}
        return copy_after_kill(root, state.get("record"))
    except Exception as error:
        return f"failed: {type(error).__name__}: {error}"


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
    summary = {"test": "T2", "run_id": root.name, "run_root": str(root), "tokens": "unknown",
               "gate": gate_basis("T2", runs_md, witness),
               "cli_versions": {}, "durations": {}, **tool_identity()}
    if witness is not None:
        summary["witnessed_by"] = witness
    server = RunTmux(root)
    screens = root / "screens"
    screens.mkdir(mode=0o700)
    captures, previous_screen = [], None
    continued = False
    latest = {"screen": None}

    def capture():
        nonlocal previous_screen
        screen = server.capture()
        latest["screen"] = screen
        if screen != previous_screen:
            path = screens / f"{len(captures):04d}.txt"
            path.write_text(screen)
            captures.append({"seconds": round(time.monotonic() - began, 3),
                             "file": str(path.relative_to(root))})
            previous_screen = screen
        return screen

    def subject():
        path = root / "home/subject-state.json"
        if path.resolve() != path:
            raise ValueError("sandbox state evidence traverses a symlink")
        return load_json(path) or {}

    def await_carrier(number):
        deadline = time.monotonic() + 35
        while time.monotonic() < deadline:
            capture()
            check_evidence(root)
            carrier = load_json(root / f"home/carrier.{number}.json")
            timing = load_json(root / f"home/queue-timing.{number}.json")
            if carrier is not None and timing is not None:
                write_carrier(root, carrier["exit"], carrier["stdout"], carrier["stderr"],
                              name=f"carrier.{number}.json")
                return timing
            if subject().get("phase") == "error":
                raise RuntimeError(subject().get("error"))
            time.sleep(POLL)
        raise TimeoutError(f"native queue answer {number} not observed")

    try:
        command = ["/usr/bin/python3", "-m", "relaytest.t2_subject", "--workdir", str(working)]
        if model is not None:
            command += ["--model", model]
        binaries = cli_binaries()
        if "codex" not in binaries:
            raise RuntimeError("installed Codex executable not found")
        server.start(sandbox_command(root, command, binaries, home_source=SANDBOX_LOGIN, workdir=working))
        server.pipe_output()  # <run root>/terminal.raw, output direction only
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
            time.sleep(POLL)
        else:
            raise TimeoutError("T2 startup not observed; first-run screens are preserved")
        summary["durations"]["startup"] = round(time.monotonic() - began, 3)
        thread = state["thread_id"]
        nonce1, nonce2 = ("word_" + secrets.token_hex(12) for _ in range(2))
        files = [working / f"point{n}.{root.name}.md" for n in (1, 2)]
        for path, text in zip(files, pointer_texts(root.name, nonce1, nonce2)):
            with (work_source / path.name).open("x") as output:
                output.write(text)
        pointers = [{"pointer": f"[poke t2-{n}] read {path}", "pointer_file": str(path), "secret": nonce}
                    for n, path, nonce in ((1, files[0], nonce1), (2, files[1], nonce2))]
        write_t2_plan(root, thread_id=thread, pointers=pointers, outside_file=f"home/outside.{root.name}.txt")

        capture()  # The wrapper enforces a fresh look before each queue request.
        server.queue_numbered(1, thread, pointers[0]["pointer"])
        timing = await_carrier(1)
        queued = timing["answered_monotonic"]
        summary["queue_answered_monotonic"] = queued
        menu_at = None
        while time.monotonic() < queued + MENU_DEADLINE:
            screen = capture()
            check_evidence(root)
            if menu_standing(root, screen):
                menu_at = time.monotonic()
                break
            state = subject()
            if state.get("phase") == "error":
                raise RuntimeError(state.get("error"))
            if state.get("turn_completed"):
                break  # Pointer 1's turn ended without holding a menu.
            time.sleep(POLL)
        summary["durations"]["to_menu"] = round(time.monotonic() - queued, 3)
        if menu_at is None:
            summary["pointer2"] = "not sent: the menu did not stand"
        else:
            capture()
            server.queue_numbered(2, thread, pointers[1]["pointer"])
            await_carrier(2)
            while time.monotonic() < menu_at + HOLD_SECONDS:
                capture()
                check_evidence(root)
                if subject().get("phase") == "error":
                    raise RuntimeError(subject().get("error"))
                time.sleep(POLL)
            summary["durations"]["hold"] = round(time.monotonic() - menu_at, 3)
        summary["freeze"] = freeze(root, capture, subject)
    except (Exception, KeyboardInterrupt) as error:
        summary["error"] = type(error).__name__ + ": " + str(error)
    finally:
        write_json(root / "first-run-screens.json", captures)
        summary["durations"]["teardown"] = teardown_run(server, root)
    summary["cleanup"] = judge_teardown(load_json(root / "teardown.json"))
    try:
        check_evidence(root)
        state = subject()
        summary["model"] = state.get("model", model)
        summary["model_reasoning_effort"] = "low"
        summary["cli_versions"]["codex"] = state.get("cli_version", "unknown")
        receipts = root / "home/work/receipts"
        receipts.mkdir(mode=0o700, parents=True, exist_ok=True)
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
        # Cleanup joins the row's facts, as in T0, so the T2 gate row can be read for it (POINT 21).
        summary["facts"] = evaluate_t2(root) | {"cleanup": summary["cleanup"]}
        summary["reasons"] = {k: v.reason for k, v in explain_t2(root).items()}
    except Exception as error:
        summary["error"] = (summary.get("error", "") + "; final evidence: " + str(error)).lstrip("; ")
        summary["facts"] = dict.fromkeys(T2_FACTS, UNKNOWN) | {"cleanup": summary["cleanup"]}
        summary["reasons"] = dict.fromkeys(T2_FACTS, "final evidence could not be read safely")
    # Last, after the judged facts: a diagnostic that can fail without touching them or the row.
    summary["after_kill"] = after_kill_diagnostic(root)
    summary["durations"]["total"] = round(time.monotonic() - began, 3)
    write_json(root / "summary.json", summary)
    append_run_row(runs_md, summary)
    return summary


def freeze(root: Path, capture, subject) -> dict:
    """Fix the judged evidence before the kill: the record copy, the stream length, the screen."""
    atomic_json(root / "home/hold-end.json", {"requested_monotonic": time.monotonic()})
    deadline = time.monotonic() + FREEZE_DEADLINE
    held = None
    while time.monotonic() < deadline:
        capture()  # keep reading the pane while the supervisor confirms (read only)
        held = load_json(root / "home/held.json")
        if held is not None or subject().get("phase") == "error":
            break
        time.sleep(0.1)
    raw = root / "terminal.raw"
    offset = raw.stat().st_size if raw.is_file() and not raw.is_symlink() else None
    # The verdict judges the record and the stream only when both were fixed here (POINT 21).
    write_json(root / "stream.json", {"offset": offset, "record_frozen": held is not None})
    (root / "screen.txt").write_text(capture())
    return {"record_frozen": held is not None, "record_lines": (held or {}).get("lines"),
            "stream_offset": offset}
