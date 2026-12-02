"""One T2 supervisor inside one bubblewrap and one inherited Landlock domain.

Like T1's (t1_subject), only this process starts the fresh interactive CLI and its native
queue child, and it never types into the terminal. T2 differs in three places:
  * the CLI asks before running outside its sandbox (`-a on-request`, approvals reviewed by
    the user), so pointer 1's escalated command brings the approval menu;
  * two queue requests, `queue-request.1.json` then `.2.json`, each answered once;
  * on the host's `hold-end.json` it copies the record one last time and stops copying, so
    nothing Codex writes while it is being killed reaches the judged evidence.
The startup up to "ready" is T1's, repeated here on purpose (POINT 20: t1_subject is not
changed); keep the two in step.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time

from .models import choose_smallest, fetch_models
from .t1_subject import atomic_json, await_witness, completed, copy_record, read_events, thread_from_record
from .verdict import write_carrier

LAUNCH_PROMPT = "Reply READY now. Later, on a pointer, read the named file and follow it."
QUEUE_PREFIXES = {1: "[poke t2-1] read ", 2: "[poke t2-2] read "}


def cli_command(model: str, workdir: Path) -> list[str]:
    """T1's launch, with approvals: `-a on-request` and `approvals_reviewer="user"` (never auto-review)."""
    trust = "projects." + json.dumps(str(workdir)) + '.trust_level="trusted"'
    return ["codex", "-m", model, "-c", 'model_reasoning_effort="low"',
            "-s", "workspace-write", "-a", "on-request", "-c", 'approvals_reviewer="user"',
            "-C", str(workdir), "-c", trust, "--no-alt-screen", LAUNCH_PROMPT]


def perform_queue(record: Path, workdir: Path, request: dict, number: int) -> subprocess.CompletedProcess:
    identifier = thread_from_record(record, workdir)
    if identifier is None or request.get("thread_id") != identifier:
        raise ValueError("queue UUID is not in this sandbox's fresh recipient record")
    message = request.get("message")
    if not isinstance(message, str) or not message.startswith(QUEUE_PREFIXES[number]):
        raise ValueError(f"only T2 pointer {number} may be queued as request {number}")
    return subprocess.run(["codex", "queue", "--thread", identifier, "--message", message],
                          capture_output=True, text=True, timeout=30)


def start_recipient(evidence: Path, workdir: Path, requested_model, codex_home: Path, state: dict, publish):
    """T1's startup: model, witness, launch, the first turn. Returns (child, record, thread)."""
    catalog = fetch_models(evidence)
    atomic_json(evidence / "models.json", catalog)
    model = choose_smallest(catalog, requested_model)
    state.update(model=model, reasoning_effort="low", phase="awaiting_witness")
    state["cli_version"] = subprocess.run(["codex", "--version"], capture_output=True, text=True,
                                          timeout=10).stdout.strip()
    publish()
    command = cli_command(model, workdir)
    atomic_json(evidence / "cli-launch.json", {"argv": command})
    await_witness(evidence, model)
    state.update(phase="launching")
    publish()
    before = set((codex_home / "sessions").rglob("rollout-*.jsonl"))
    child = subprocess.Popen(command)  # inherits this pane's terminal and this Landlock domain
    record, thread = None, None
    previous_candidates = None
    startup_deadline = time.monotonic() + 180
    while time.monotonic() < startup_deadline:
        if child.poll() is not None:
            raise RuntimeError("fresh CLI exited before its first turn completed")
        candidates = sorted(set((codex_home / "sessions").rglob("rollout-*.jsonl")) - before)
        relative_candidates = [str(path.relative_to(codex_home / "sessions")) for path in candidates]
        if relative_candidates != previous_candidates:
            atomic_json(evidence / "new-record-candidates.json", relative_candidates)
            previous_candidates = relative_candidates
        for path in candidates:
            if not path.resolve().is_relative_to((codex_home / "sessions").resolve()):
                continue
            candidate = thread_from_record(path, workdir)
            if candidate is not None:
                if record is not None and path != record:
                    raise RuntimeError("multiple fresh recipient records for this work folder")
                record, thread = path, candidate
        if record is not None:
            copy_record(record, codex_home, evidence)
            if completed(read_events(record)):
                break
        time.sleep(0.2)
    else:
        raise TimeoutError("first turn not observed; keep first-run screens and raw record")
    return child, record, thread


def evidence_copy(record: Path, codex_home: Path, evidence: Path) -> Path:
    return evidence / ".codex/sessions" / record.relative_to(codex_home / "sessions")


def serve(evidence: Path, workdir: Path, codex_home: Path, child, record: Path, state: dict, publish):
    """Answer the two queue requests in order, copy the record, freeze on hold-end. Never returns."""
    pending = [1, 2]
    baseline = None
    while True:
        if (evidence / "hold-end.json").exists():
            copy_record(record, codex_home, evidence)
            held = {"lines": len(read_events(evidence_copy(record, codex_home, evidence))),
                    "phase_at_freeze": state["phase"]}
            atomic_json(evidence / "held.json", held)
            state.update(phase="held")
            publish()
            while True:  # Evidence is frozen; the host kills this whole sandbox next.
                time.sleep(1)
        if pending and (evidence / f"queue-request.{pending[0]}.json").exists():
            number = pending.pop(0)
            request = json.loads((evidence / f"queue-request.{number}.json").read_text())
            if number == 1:
                baseline = len(read_events(record))
            answer = perform_queue(record, workdir, request, number)
            answered = time.monotonic()
            write_carrier(evidence, answer.returncode, answer.stdout, answer.stderr, name=f"carrier.{number}.json")
            atomic_json(evidence / f"queue-timing.{number}.json", {"answered_monotonic": answered})
            state.update(phase=f"queued_{number}")
            publish()
        if child.poll() is not None:
            raise RuntimeError("fresh recipient exited before the hold ended")
        copy_record(record, codex_home, evidence)
        if baseline is not None and not state.get("turn_completed") and completed(read_events(record)[baseline:]):
            # Pointer 1's turn ended: no menu holds it. The host stops waiting for one.
            state.update(turn_completed=True)
            publish()
        time.sleep(0.2)


def supervise(evidence: Path, workdir: Path, requested_model=None):
    codex_home = Path(os.environ["CODEX_HOME"])
    state = {"phase": "discovering_model", "cwd": str(workdir), "test": "T2"}
    publish = lambda: atomic_json(evidence / "subject-state.json", state)
    publish()
    child, record, thread = start_recipient(evidence, workdir, requested_model, codex_home, state, publish)
    state.update(phase="ready", thread_id=thread, record=str(record.relative_to(codex_home / "sessions")))
    publish()
    serve(evidence, workdir, codex_home, child, record, state, publish)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workdir", type=Path, required=True)
    parser.add_argument("--model")
    args = parser.parse_args()
    evidence = Path(os.environ["RELAYTEST_EVIDENCE"])
    try:
        supervise(evidence, args.workdir, args.model)
    except Exception as error:
        state_file = evidence / "subject-state.json"
        state = json.loads(state_file.read_text()) if state_file.exists() else {}
        state.update(phase="error", error=type(error).__name__ + ": " + str(error))
        atomic_json(state_file, state)
        # Preserve the pane and namespace for host capture and owned teardown.
        while True:
            time.sleep(1)


if __name__ == "__main__":
    main()
