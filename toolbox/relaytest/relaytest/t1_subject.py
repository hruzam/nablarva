"""One T1 supervisor inside one bubblewrap and one inherited Landlock domain.

Only this process starts the fresh interactive CLI and its native queue child.
It never types into the terminal. Selectors in verdict.T1_EVENTS are placeholders to be
pinned from the first witnessed capture; an unrecognised startup stays unknown.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time
import uuid

from .models import choose_smallest, fetch_models
from .verdict import T1_EVENTS, write_carrier


def read_events(path: Path) -> list[dict]:
    found = []
    for line in path.read_bytes().splitlines():
        try:
            value = json.loads(line)
            if isinstance(value, dict):
                found.append(value)
        except (ValueError, UnicodeDecodeError):
            continue  # Raw bytes are copied too; the verdict's reader reports malformed lines.
    return found


def thread_from_record(path: Path, workdir: Path) -> str | None:
    for event in read_events(path):
        payload = event.get("payload", {})
        if not isinstance(payload, dict):
            continue
        if ((event.get("type"), payload.get("type")) in T1_EVENTS["metadata"]
                and payload.get("cwd") == str(workdir)):
            identifier = payload.get("id", "")
            try:
                if str(uuid.UUID(identifier)) == identifier:
                    return identifier
            except (ValueError, TypeError, AttributeError):
                pass
    return None


def completed(events) -> bool:
    return any((event.get("type"), payload.get("type")) in T1_EVENTS["complete"]
               for event in events if isinstance(payload := event.get("payload"), dict))


def cli_command(model: str, workdir: Path) -> list[str]:
    trust = "projects." + json.dumps(str(workdir)) + '.trust_level="trusted"'
    return ["codex", "-m", model, "-c", 'model_reasoning_effort="low"',
            "-s", "workspace-write", "-a", "never", "-C", str(workdir), "-c", trust,
            "--no-alt-screen", "Reply READY now. Later, on a pointer, read the named file and follow it."]


def atomic_json(path: Path, value):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def copy_record(record: Path, codex_home: Path, evidence: Path):
    relative = record.relative_to(codex_home / "sessions")
    destination = evidence / ".codex/sessions" / relative
    destination.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temporary = destination.with_suffix(".tmp")
    temporary.write_bytes(record.read_bytes())
    temporary.replace(destination)


def await_witness(evidence: Path, model: str):
    confirmation = evidence / "witness-continue.json"
    while not confirmation.exists():
        time.sleep(0.1)
    if json.loads(confirmation.read_text()).get("model") != model:
        raise ValueError("witness continuation does not match the chosen model")


def perform_queue(record: Path, workdir: Path, request: dict) -> subprocess.CompletedProcess:
    identifier = thread_from_record(record, workdir)
    if identifier is None or request.get("thread_id") != identifier:
        raise ValueError("queue UUID is not in this sandbox's fresh recipient record")
    message = request.get("message")
    if not isinstance(message, str) or not message.startswith("[poke t1] read "):
        raise ValueError("only the T1 pointer may be queued")
    return subprocess.run(["codex", "queue", "--thread", identifier, "--message", message],
                          capture_output=True, text=True, timeout=30)


def supervise(evidence: Path, workdir: Path, requested_model=None):
    codex_home = Path(os.environ["CODEX_HOME"])
    state = {"phase": "discovering_model", "cwd": str(workdir)}
    publish = lambda: atomic_json(evidence / "subject-state.json", state)
    publish()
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
            # Preserve lookup pointers even if a new metadata shape prevents attribution.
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
    state.update(phase="ready", thread_id=thread, record=str(record.relative_to(codex_home / "sessions")))
    publish()
    request_file = evidence / "queue-request.json"
    while not request_file.exists():
        if child.poll() is not None:
            raise RuntimeError("fresh recipient exited before the pointer")
        time.sleep(0.1)
    request = json.loads(request_file.read_text())
    baseline = len(read_events(record))
    answer = perform_queue(record, workdir, request)
    answered = time.monotonic()
    write_carrier(evidence, answer.returncode, answer.stdout, answer.stderr)
    atomic_json(evidence / "queue-timing.json", {"answered_monotonic": answered})
    state.update(phase="queued")
    publish()
    while True:
        copy_record(record, codex_home, evidence)
        if completed(read_events(record)[baseline:]):
            state.update(phase="completed")
            publish()
        time.sleep(0.2)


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
