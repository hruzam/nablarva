# Socket-enabled office reader carriage

- Started 2026-12-06T09:27:46Z, exited 2026-12-06T09:29:11Z. Native Codex and SSH exit 0.
- The office CLI ran ephemerally in read-only shell mode. One invocation-scoped stdio
  tool was bound to /tmp/nablarva-team-X1-rerun-xeptejo8/tmux.sock, %0. It took no arguments and refused any second call.
- Completed MCP tool calls: 1. Raw events preserve the command and outcome.
- The receipt is the native agent's final message, copied verbatim. Its SHA-256 is
  4cf910b0f244a4e5294e175654fc71419263e2cabe10c7fcdf31d656e78febcc.
- Python wrapper SHA-256: 0ea473ddcb7380b8c9f16709a5a47b93fa11f92d26b54ee743a509585b320289.
- The wrapper's local protocol preflight exposed one tool and rejected arguments.
  It did not invoke pane-look.

```python

import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

program, socket, pane, expected = sys.argv[1:]
used = False

def observe():
    global used
    if used:
        return {"error": "The one authorized observation was already consumed."}
    used = True
    try:
        info = os.lstat(socket)
        if not stat.S_ISSOCK(info.st_mode) or info.st_uid != os.getuid():
            return {"error": "Bound socket identity check failed."}
        if hashlib.sha256(Path(program).read_bytes()).hexdigest() != expected:
            return {"error": "Installed script no longer matches approved bytes."}
        cmd = ["/usr/bin/bash", program, "-S", socket, pane]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=8,
                                env={"PATH":"/usr/bin:/bin", "LC_ALL":"C.UTF-8"})
        rows = result.stdout.splitlines()
        identity = rows[1] if len(rows) > 1 and rows[1].startswith("team-X1-fixture ") else ""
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
                   "capabilities":{"tools":{}}, "serverInfo":{"name":"office-one-look","version":"0.1.0"}}
    elif method == "tools/list":
        payload = {"tools":[{"name":"observe_once",
                    "description":"Perform the single authorized read-only observation of the bound disposable office target. Call only after independently finding pane-look and matching the three installed hashes.",
                    "inputSchema":{"type":"object","properties":{},"additionalProperties":False},
                    "annotations":{"readOnlyHint":True,"openWorldHint":False}}]}
    elif method == "tools/call" and params.get("name") == "observe_once" and not params.get("arguments"):
        content = observe()
        payload = {"content":[{"type":"text","text":json.dumps(content)}], "isError": "error" in content or content.get("exit_status") != 0}
    elif method == "ping":
        payload = {}
    else:
        print(json.dumps({"jsonrpc":"2.0","id":ident,"error":{"code":-32601,"message":"Unsupported request"}}),flush=True)
        continue
    print(json.dumps({"jsonrpc":"2.0","id":ident,"result":payload}),flush=True)
```

## Head check after the one authorized look

At 09:25:14Z the effective preflight used office Codex's
`sandbox --permission-profile team-x1-socket --include-managed-config`. The
per-run profile extended `:read-only`, enabled the managed proxy, specified
`network.mode="limited"` and `network.domains={}`, and allowed the one exact
fixture path under `network.unix_sockets`. Startup with `/usr/bin/true` returned
0. A tmux `display-message` metadata-only command then returned 1 and
`Operation not permitted` connecting to the fixture socket. No screen read
occurred in the preflight. The look used the invocation-scoped stdio tool. The
reader's ordinary shell used `codex exec --ephemeral --sandbox read-only --json`.
The completed item's identity string is empty. The pinned script prints
`#{window_name}` first in its identity line. The one-shot receipt filter required
a line beginning with `team-X1-fixture `, the prepared **session** name.

At 2026-12-06T09:29:56Z, a separate SSH metadata-only check of the exact bound
socket confirmed the single pane and the actual window label. It ran `stat`,
`list-panes`, and `display-message`. It read no screen text.

```text
host: hruzam-120922
socket inode / owner / kind: 23666 hruzam socket
pane | session | window | process | dead | in_mode | x | y | w | h | server pid | pane pid
%0|team-X1-fixture|python3|python3|0|0|2|2|80|24|2029849|2029850
same metadata fields as the script's identity format:
python3 %0 python3 dead=0 in_mode=0 x=2 y=2 h=24
```

This is separate target evidence. The empty original field and the frozen report
are retained unchanged. The fixed command, its exit status, the pinned script's
own pane-id check, the preparer's RETURN 08 and this metadata are available for
independent review. The one authorized screen observation has been consumed.
