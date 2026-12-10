# Socket-enabled monitor reader carriage

- Started 2026-12-07T05:13:42Z, exited 2026-12-07T05:14:25Z. Native Codex and SSH exit 0.
- The monitor CLI ran ephemerally in read-only shell mode. One invocation-scoped stdio
  tool was bound to /tmp/nablarva-team-X3-proof-BG2phv9M/tmux.sock (inode 461), synthetic-idle %0. It took no arguments and refused
  a second call within that server process.
- Completed MCP tool calls: 1. Raw events preserve the command and outcome.
- The receipt is the native agent's final message, copied verbatim. Its SHA-256 is
  387f3203db845b3b7499075149ab3c59d55d7a53d69a022c8ed96171fa3086f8.
- Python wrapper SHA-256: 9d2834c8ea72eb6311a0e0d42c303836aa5b6e1968d8f1614ee9f9d050a087d7.
- The wrapper's local protocol preflight exposed one tool and rejected arguments.
  It did not invoke pane-look.

```python

import hashlib
import json
import os
from pathlib import Path
import stat
import re
import subprocess
import sys

program, socket, pane, window, inode, expected = sys.argv[1:]
used = False

def observe():
    global used
    if used:
        return {"error": "The one authorized observation was already consumed."}
    used = True
    try:
        info = os.lstat(socket)
        if (not stat.S_ISSOCK(info.st_mode) or info.st_uid != os.getuid()
                or info.st_ino != int(inode)):
            return {"error": "Bound socket identity check failed."}
        if hashlib.sha256(Path(program).read_bytes()).hexdigest() != expected:
            return {"error": "Installed script no longer matches approved bytes."}
        cmd = ["/usr/bin/bash", program, "-S", socket, pane]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=8,
                                env={"PATH":"/usr/bin:/bin", "LC_ALL":"C.UTF-8"})
        rows = result.stdout.splitlines()
        identity_pattern = (re.escape(window) + " " + re.escape(pane)
                            + r" python3 dead=0 in_mode=0 x=[0-9]+ y=[0-9]+ h=[0-9]+")
        identity = rows[1] if len(rows) > 1 and re.fullmatch(identity_pattern, rows[1]) else ""
        if result.returncode == 0 and not identity:
            return {"error": "The pane identity line differed from the fixed window, pane and program.",
                    "command":cmd, "exit_status":result.returncode}
        settled = next((line for line in rows if line.startswith("settled: ")), "")
        classification = next((line for line in rows if line.startswith("input row: ")), "")
        return {"command":cmd, "exit_status":result.returncode, "identity":identity,
                "settled":settled, "classification":classification}
    except (OSError, subprocess.SubprocessError) as error:
        return {"error": str(error)}

for line in sys.stdin:
    try:
        message = json.loads(line)
    except ValueError:
        continue
    if "id" not in message:
        continue
    ident, method = message["id"], message.get("method")
    params = message.get("params") or {}
    if method == "initialize":
        payload = {"protocolVersion": params.get("protocolVersion","2024-11-05"),
                   "capabilities":{"tools":{}}, "serverInfo":{"name":"monitor-one-look","version":"0.1.0"}}
    elif method == "tools/list":
        payload = {"tools":[{"name":"observe_once",
                    "description":"Perform the single authorized read-only observation of the bound disposable monitor target. Call only after independently finding pane-look and matching the three installed hashes.",
                    "inputSchema":{"type":"object","properties":{},"additionalProperties":False},
                    "annotations":{"readOnlyHint":True,"openWorldHint":False}}]}
    elif method == "tools/call" and params.get("name") == "observe_once" and params.get("arguments", {}) == {}:
        content = observe()
        payload = {"content":[{"type":"text","text":json.dumps(content)}], "isError": "error" in content or content.get("exit_status") != 0}
    elif method == "ping":
        payload = {}
    else:
        print(json.dumps({"jsonrpc":"2.0","id":ident,"error":{"code":-32601,"message":"Unsupported request"}}),flush=True)
        continue
    print(json.dumps({"jsonrpc":"2.0","id":ident,"result":payload}),flush=True)
```
