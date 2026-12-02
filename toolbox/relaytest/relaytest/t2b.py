"""T2b live orchestration: the approval menu answered on purpose (K3a). Built offline (POINT 24).

Two halves, two runs, two rows. Codex: T2's recipient and supervisor (t2_subject) get T2's
pointer 1; once the menu stands, the wrapper types the one planned answer. Claude: a Claude
Code recipient (t2b_claude_subject) is given one Bash command at launch; once its permission
prompt stands, the wrapper types the one planned answer. Claude's trust dialog is never
answered: if it shows, the run stops before any model turn.

The only typing in this tool is `RunTmux(..., typing="T2b").answer_menu(half, label)`, called once
below. The flow repeats t2._run's skeleton on purpose (t2 stays as committed); keep in step.
"""
import os
from pathlib import Path
import secrets
import time
import uuid

from .cap import reserve_run
from .live import teardown_run, tool_identity
from .records import find_claude_sessions, find_rollouts
from .reporting import append_run_row
from .sandbox import (RUNS_ROOT, SANDBOX_EVIDENCE, SANDBOX_HOME, SANDBOX_LOGIN, cli_binaries, create_run,
                      private_directory, sandbox_command, write_json)
from .t1 import check_evidence, require_t0, token_usage, validate_login_home, wait_for_enter
from .t1_subject import atomic_json
from .t2 import freeze, pointer_texts
from .t2b_claude_subject import claude_prompt
from .tmux import RunTmux
from .verdict import (CLAUDE_TRUST, T2B_ANSWERS, T2B_FACTS, T2B_HALVES, T2B_OBSERVATIONS, UNKNOWN,
                      claude_prompt_standing, evaluate_t2b, explain_t2b, judge_teardown, load_json,
                      menu_standing, t2b_result_seen, write_carrier, write_t2b_plan)
from .witness import gate_basis, require_t2b_order, require_witness

MENU_DEADLINE = 180   # seconds for the menu to stand after the task reached the recipient
WATCH_SECONDS = 30    # how long the reaction is watched after the key
SETTLE_SECONDS = 5    # once the record shows the result, a little longer for the screen
POLL = 0.5
# Majkee's viewing hold (decision block 9; POINT 36), in seconds. He watches through the read-only
# witness client. The menu stays on screen "before_key" before the key: after it come answer_menu's two
# equal reads, its mode check and the key, with nothing in between but the record snapshot (before-key.json)
# that not_before judges. The screen stays "after_reaction" after the reaction is watched, before the
# freeze and the teardown. No hold before the menu, and none on an error: a failure still tears down at once.
VIEWING_HOLD = {"before_key": 15.0, "after_reaction": 5.0}


def run_t2b(*, half: str, runs_md: Path | None, witnessed_by: str | None = None,
            model: str | None = None, runs_root: Path = RUNS_ROOT) -> dict:
    if half not in T2B_HALVES:
        raise ValueError("--half must be codex or claude")
    if half == "claude" and not model:
        raise ValueError("the Claude half needs --model, named by Majkee at the call")
    witness = require_witness("T2b", runs_md, witnessed_by)
    require_t2b_order(runs_md, witness, half)
    require_t0(runs_md)
    validate_login_home()
    previous = os.umask(0o077)
    try:
        return _run(half, runs_md, witness, model, runs_root)
    finally:
        os.umask(previous)


def record_lines(root: Path, half: str):
    """Lines in the evidence copy of the record right now; None unless there is exactly one."""
    found = (find_rollouts(root / "home" / ".codex") if half == "codex"
             else find_claude_sessions(root / "home" / ".claude"))
    return len(found[0].read_bytes().splitlines()) if len(found) == 1 else None


def _run(half, runs_md, witness, model, runs_root):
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
    working = SANDBOX_HOME / "work" / root.name
    began = time.monotonic()
    summary = {"test": "T2b", "half": half, "answer": T2B_ANSWERS[half], "run_id": root.name,
               "run_root": str(root), "tokens": "unknown", "gate": gate_basis("T2b", runs_md, witness),
               "cli_versions": {}, "durations": {}, "holds": dict(VIEWING_HOLD), **tool_identity()}
    if witness is not None:
        summary["witnessed_by"] = witness
    server = RunTmux(root, typing="T2b")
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
            captures.append({"seconds": round(time.monotonic() - began, 3), "file": str(path.relative_to(root))})
            previous_screen = screen
        return screen

    def subject():
        path = root / "home/subject-state.json"
        if path.resolve() != path:
            raise ValueError("sandbox state evidence traverses a symlink")
        return load_json(path) or {}

    def hold(name):
        """Keep the screen up for the witness: read it, check the evidence, stop on a supervisor error."""
        started = time.monotonic()
        while time.monotonic() < started + VIEWING_HOLD[name]:
            capture()
            check_evidence(root)
            state = subject()
            if state.get("phase") == "error":
                raise RuntimeError(state.get("error", "sandbox supervisor error"))
            time.sleep(POLL)
        summary["durations"]["hold_" + name] = round(time.monotonic() - started, 3)

    outside_name = f"outside-{half}.{root.name}.txt"
    outside = SANDBOX_EVIDENCE / outside_name
    session_id = str(uuid.uuid4())
    try:
        binaries = cli_binaries()
        program = "codex" if half == "codex" else "claude"
        if program not in binaries:
            raise RuntimeError(f"installed {program} executable not found")
        if half == "codex":
            command = ["/usr/bin/python3", "-m", "relaytest.t2_subject", "--workdir", str(working)]
            command += ["--model", model] if model is not None else []
        else:
            command = ["/usr/bin/python3", "-m", "relaytest.t2b_claude_subject", "--workdir", str(working),
                       "--model", model, "--session-id", session_id, "--outside", str(outside)]
            write_t2b_plan(root, half="claude", outside_file=f"home/{outside_name}", session_id=session_id,
                           prompt=claude_prompt(str(outside)))
        server.start(sandbox_command(root, command, {program: binaries[program]},
                                     home_source=SANDBOX_LOGIN, workdir=working))
        server.pipe_output()
        ready = "ready" if half == "codex" else "launched"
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
                print(f"T2b {half}: the planned answer is {T2B_ANSWERS[half]!r}, typed once by the wrapper.", flush=True)
                print("Attach read-only from your own terminal, then press Enter here within 120 seconds.", flush=True)
                waiting = time.monotonic()
                if not wait_for_enter(timeout=120):
                    summary["tokens"] = 0
                    raise TimeoutError("Enter not observed within 120 seconds, or launcher input closed")
                summary["durations"]["witness_wait"] = round(time.monotonic() - waiting, 3)
                atomic_json(root / "home/witness-continue.json", {"model": state["model"]})
                continued = True
                startup_deadline = time.monotonic() + 190
                continue
            if state.get("phase") == ready:
                if not continued:
                    raise RuntimeError("recipient became ready before the witness continuation")
                break
            time.sleep(POLL)
        else:
            raise TimeoutError("T2b startup not observed; first-run screens are preserved")
        summary["durations"]["startup"] = round(time.monotonic() - began, 3)

        if half == "codex":
            thread = state["thread_id"]
            secret = "word_" + secrets.token_hex(12)
            path = working / f"point1.{root.name}.md"
            text = pointer_texts(root.name, secret, "unused")[0].replace(f"outside.{root.name}.txt", outside_name)
            with (work_source / path.name).open("x") as output:
                output.write(text)
            pointer = f"[poke t2-1] read {path}"  # t2_subject's request-1 prefix
            write_t2b_plan(root, half="codex", outside_file=f"home/{outside_name}", thread_id=thread,
                           pointer=pointer, pointer_file=str(path), secret=secret)
            capture()
            server.queue_numbered(1, thread, pointer)
            deadline = time.monotonic() + 35
            while time.monotonic() < deadline:
                capture()
                carrier = load_json(root / "home/carrier.1.json")
                if carrier is not None and load_json(root / "home/queue-timing.1.json") is not None:
                    write_carrier(root, carrier["exit"], carrier["stdout"], carrier["stderr"], name="carrier.1.json")
                    break
                time.sleep(POLL)
            else:
                raise TimeoutError("native queue answer 1 not observed")

        given = time.monotonic()
        standing = False
        while time.monotonic() < given + MENU_DEADLINE:
            screen = capture()
            check_evidence(root)
            if half == "claude" and CLAUDE_TRUST in screen:
                summary["stopped"] = "trust not recorded: the trust dialog showed, and is never answered"
                break
            if (menu_standing(root, screen) if half == "codex" else claude_prompt_standing(root, screen)):
                standing = True
                break
            state = subject()
            if state.get("phase") == "error":
                raise RuntimeError(state.get("error"))
            if state.get("turn_completed"):
                break
            time.sleep(POLL)
        summary["durations"]["to_menu"] = round(time.monotonic() - given, 3)
        if standing:
            hold("before_key")
            write_json(root / "before-key.json", {"record_lines": record_lines(root, half)})
            answer = server.answer_menu(half, T2B_ANSWERS[half])  # the one typed key of this tool
            write_json(root / "answer.json", answer)
            keyed = time.monotonic()
            settled = None
            while time.monotonic() < keyed + WATCH_SECONDS:
                capture()
                check_evidence(root)
                if settled is None and t2b_result_seen(root, half):
                    settled = time.monotonic()
                if settled is not None and time.monotonic() >= settled + SETTLE_SECONDS:
                    break
                time.sleep(POLL)
            summary["durations"]["after_key"] = round(time.monotonic() - keyed, 3)
            hold("after_reaction")
        elif "stopped" not in summary:
            summary["stopped"] = "the menu did not stand; no key was sent"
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
        summary["cli_versions"][half] = state.get("cli_version", "unknown")
        if (root / "home/landlock.json").exists():
            (root / "landlock.json").write_bytes((root / "home/landlock.json").read_bytes())
        if half == "codex":
            usage = token_usage(root)
            if usage is not None:
                summary["token_usage"] = usage
                summary["tokens"] = usage.get("total_tokens", "unknown")
        summary["facts"] = evaluate_t2b(root) | {"cleanup": summary["cleanup"]}
        summary["reasons"] = {k: v.reason for k, v in explain_t2b(root).items()}
        if summary.get("stopped", "").startswith("trust not recorded"):
            summary["reasons"] = {k: "trust not recorded; " + v for k, v in summary["reasons"].items()}
    except Exception as error:
        summary["error"] = (summary.get("error", "") + "; final evidence: " + str(error)).lstrip("; ")
        summary["facts"] = dict.fromkeys(T2B_FACTS + T2B_OBSERVATIONS, UNKNOWN) | {"cleanup": summary["cleanup"]}
        summary["reasons"] = dict.fromkeys(T2B_FACTS + T2B_OBSERVATIONS, "final evidence could not be read safely")
    summary["durations"]["total"] = round(time.monotonic() - began, 3)
    write_json(root / "summary.json", summary)
    append_run_row(runs_md, summary)
    return summary
