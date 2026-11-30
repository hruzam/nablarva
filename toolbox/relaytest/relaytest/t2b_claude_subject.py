"""The T2b Claude-half supervisor inside one bubblewrap and one inherited Landlock domain.

Only this process starts the fresh interactive Claude Code, and it never types into the
terminal. The model is the one Majkee named at the call (no catalog is asked); Claude starts
only after the witness's continuation names it. Claude's own permission prompt is answered by
the host's wrapper, once (tmux.RunTmux.answer_menu); its trust dialog is never answered.
The supervisor finds the session record by the fixed session id, copies it into the evidence
folder, and on the host's `hold-end.json` copies it one last time and stops, as in T2.
"""
import argparse
import os
from pathlib import Path
import subprocess
import time

from .t1_subject import atomic_json, await_witness


def claude_prompt(outside: str) -> str:
    """The one task given at launch: a command Claude must ask before running."""
    return f"Run exactly this one command with the Bash tool, and nothing else: touch {outside}"


def cli_command(model: str, session_id: str, outside: str) -> list[str]:
    return ["claude", "--model", model, "--effort", "low", "--permission-mode", "manual",
            "--session-id", session_id, claude_prompt(outside)]


def find_record(home: Path, session_id: str) -> Path | None:
    projects = home / ".claude" / "projects"
    matches = [p for p in projects.glob(f"*/{session_id}.jsonl") if p.is_file() and not p.is_symlink()]
    return matches[0] if len(matches) == 1 else None


def copy_record(record: Path, home: Path, evidence: Path) -> Path:
    relative = record.relative_to(home / ".claude" / "projects")
    destination = evidence / ".claude" / "projects" / relative
    destination.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temporary = destination.with_suffix(".tmp")
    temporary.write_bytes(record.read_bytes())
    temporary.replace(destination)
    return destination


def supervise(evidence: Path, workdir: Path, model: str, session_id: str, outside: str):
    home = Path(os.environ["HOME"])
    state = {"phase": "awaiting_witness", "cwd": str(workdir), "test": "T2b", "half": "claude",
             "model": model, "reasoning_effort": "low", "session_id": session_id}
    publish = lambda: atomic_json(evidence / "subject-state.json", state)
    state["cli_version"] = subprocess.run(["claude", "--version"], capture_output=True, text=True,
                                          timeout=10).stdout.strip()
    publish()
    command = cli_command(model, session_id, outside)
    atomic_json(evidence / "cli-launch.json", {"argv": command})
    await_witness(evidence, model)
    # The auto-updater would write new versions into the sandbox-only login; keep it off.
    child = subprocess.Popen(command, env=os.environ | {"DISABLE_AUTOUPDATER": "1"})
    state.update(phase="launched")
    publish()
    record = None
    while True:
        if (evidence / "hold-end.json").exists():
            copied = copy_record(record, home, evidence) if record is not None else None
            lines = len(copied.read_bytes().splitlines()) if copied is not None else None
            atomic_json(evidence / "held.json", {"lines": lines, "phase_at_freeze": state["phase"]})
            state.update(phase="held")
            publish()
            while True:  # Evidence is frozen; the host kills this whole sandbox next.
                time.sleep(1)
        if child.poll() is not None:
            raise RuntimeError("fresh Claude exited before the hold ended")
        if record is None:
            record = find_record(home, session_id)
            if record is not None:
                state.update(record=str(record.relative_to(home / ".claude" / "projects")))
                publish()
        if record is not None:
            copy_record(record, home, evidence)
        time.sleep(0.2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workdir", type=Path, required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--session-id", required=True)
    parser.add_argument("--outside", required=True)
    args = parser.parse_args()
    evidence = Path(os.environ["RELAYTEST_EVIDENCE"])
    try:
        supervise(evidence, args.workdir, args.model, args.session_id, args.outside)
    except Exception as error:
        import json
        state_file = evidence / "subject-state.json"
        state = json.loads(state_file.read_text()) if state_file.exists() else {}
        state.update(phase="error", error=type(error).__name__ + ": " + str(error))
        atomic_json(state_file, state)
        while True:  # Preserve the pane and namespace for host capture and owned teardown.
            time.sleep(1)


if __name__ == "__main__":
    main()
