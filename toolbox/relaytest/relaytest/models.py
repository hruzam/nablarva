"""Model discovery inside the future T1 sandbox, without starting a model turn.

Protocol fields were checked against 0.172.0's generated JSON schemas. Catalogs
have no parameter counts and do not always use nano/mini labels. Use those labels
when present; otherwise require a human-named, advertised eligible model id.
Ambiguous smallest-tier choices also require an explicit advertised model id.
"""
import json
import os
from pathlib import Path
import re
import selectors
import subprocess
import time


def choose_smallest(models: list[dict], requested: str | None = None) -> str:
    candidates = []
    eligible = set()
    for item in models:
        name = item.get("model", "")
        efforts = {x.get("reasoningEffort") for x in item.get("supportedReasoningEfforts", [])}
        if not isinstance(name, str) or item.get("hidden") or item.get("availabilityNux") or "low" not in efforts:
            continue
        eligible.add(name)
        rank = next((rank for rank, tier in enumerate(("nano", "mini"))
                     if re.search(r"(?:^|[-_])" + tier + r"(?:$|[-_])", name)), None)
        if rank is not None:
            candidates.append((rank, name))
    if not candidates:
        choices = ", ".join(sorted(eligible))
        if requested is not None:
            if requested in eligible:
                return requested
            raise ValueError(f"requested model {requested!r} is not eligible; choose --model among: {choices}")
        raise RuntimeError("the account catalog has no nano/mini label; choose --model among: " + choices)
    smallest = sorted({name for rank, name in candidates if rank == min(x[0] for x in candidates)})
    if requested is not None:
        if requested not in smallest:
            raise ValueError("requested model is not an available smallest-tier low-effort model")
        return requested
    if len(smallest) != 1:
        raise RuntimeError("choose --model among the equally small advertised models: " + ", ".join(smallest))
    return smallest[0]


def fetch_models(evidence: Path) -> list[dict]:
    """Query only initialize/models-list on a child app-server in this domain."""
    with (evidence / "model-discovery.stderr").open("wb") as stderr:
        child = subprocess.Popen(["codex", "app-server", "--listen", "stdio://"],
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr)
        selector = selectors.DefaultSelector()
        selector.register(child.stdout, selectors.EVENT_READ)
        buffer = b""
        deadline = time.monotonic() + 30

        def send(value):
            child.stdin.write(json.dumps(value).encode() + b"\n")
            child.stdin.flush()

        def response(identifier):
            nonlocal buffer
            while time.monotonic() < deadline:
                while b"\n" in buffer:
                    line, buffer = buffer.split(b"\n", 1)
                    message = json.loads(line)
                    if message.get("id") == identifier:
                        if "error" in message:
                            raise RuntimeError("model-discovery RPC error " + str(message["error"].get("code")))
                        return message["result"]
                if selector.select(timeout=max(0, deadline - time.monotonic())):
                    chunk = os.read(child.stdout.fileno(), 65536)
                    if not chunk:
                        raise RuntimeError("model-discovery app-server exited")
                    buffer += chunk
            raise TimeoutError("model-discovery deadline (30 seconds)")

        try:
            send({"id": 1, "method": "initialize", "params": {
                "clientInfo": {"name": "relaytest", "version": "1"}, "capabilities": {}}})
            response(1)
            send({"method": "initialized"})
            found, cursor = [], None
            for identifier in range(2, 22):
                send({"id": identifier, "method": "model/list", "params": {
                    "includeHidden": False, "cursor": cursor}})
                page = response(identifier)
                found.extend(page["data"])
                cursor = page.get("nextCursor")
                if cursor is None:
                    return found
            raise RuntimeError("model-discovery pagination did not finish")
        finally:
            selector.close()
            child.stdin.close()
            child.stdout.close()
            child.terminate()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait(timeout=5)
