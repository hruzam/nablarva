#!/usr/bin/env python3
"""Extract bounded pane-look command evidence from saved Codex JSONL."""

import argparse
import json
import shlex
from pathlib import Path, PurePosixPath


ASSETS = ("controller.md", "checklist.md", "scripts/look.sh")
DEPLOYED_SUFFIX = "/.germline/programs/pane-look"


def command_evidence(command):
    """Recognize the direct reads and checksums used by the two proof traces."""
    try:
        args = shlex.split(command)
        if len(args) == 3 and PurePosixPath(args[0]).name in {"bash", "sh", "zsh"} and args[1] == "-lc":
            command = args[2]

        working_directory = None
        lines = command.splitlines()
        if len(lines) == 3 and lines[0] == "set -eu":
            directory = shlex.split(lines[1])
            if len(directory) == 2 and directory[0] == "cd" and directory[1].endswith(DEPLOYED_SUFFIX):
                working_directory = directory[1]
                command = lines[2]
        if len(command.splitlines()) != 1:
            return []
        shell = shlex.shlex(command, posix=True, punctuation_chars=True)
        shell.whitespace_split = True
        shell.commenters = ""
        tokens = list(shell)
    except ValueError:
        return []

    segments = [[]]
    for token in tokens:
        if token == "&&":
            segments.append([])
        elif token in {";", "|", "||", "&", ">", ">>", "<", "(", ")"}:
            return []
        else:
            segments[-1].append(token)

    observations = []
    for segment in segments:
        if len(segment) < 2 or segment[0] not in {"cat", "sha256sum"}:
            return []
        paths = segment[2:] if segment[1] == "--" else segment[1:]
        if not paths or any(path.startswith("-") for path in paths):
            return []
        kind = "content_read" if segment[0] == "cat" else "checksum"
        for path in paths:
            candidate = str(PurePosixPath(working_directory, path)) if working_directory else path
            for asset in ASSETS:
                if candidate.startswith("/") and candidate.endswith(f"{DEPLOYED_SUFFIX}/{asset}"):
                    observations.append((asset, kind))
    return observations


def extract(path):
    report = {
        "source": str(path),
        "assets": {asset: {"content_read_lines": [], "checksum_lines": []} for asset in ASSETS},
        "observe_once_completed": [],
    }
    for line_number, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        event = json.loads(line)
        if event.get("type") != "item.completed":
            continue
        item = event["item"]
        if item.get("type") == "command_execution" and item.get("exit_code") == 0:
            for asset, kind in command_evidence(item.get("command", "")):
                lines = report["assets"][asset][kind + "_lines"]
                if line_number not in lines:
                    lines.append(line_number)
        elif item.get("type") == "mcp_tool_call" and item.get("tool") == "observe_once":
            report["observe_once_completed"].append({
                "line": line_number,
                "id": item.get("id"),
                "server": item.get("server"),
                "status": item.get("status"),
                "reported_error": item.get("error") is not None,
            })
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, nargs="+")
    traces = parser.parse_args().trace
    print(json.dumps([extract(trace) for trace in traces], indent=2))
