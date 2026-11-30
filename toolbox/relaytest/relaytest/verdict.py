"""T0 and T1 verdicts: turn the files a run wrote into pass, fail or unknown, per fact.

One rule for every fact: an observed leak, leftover or wrong answer is fail;
evidence that is missing, malformed, incomplete or not attributable to this run is
unknown; only complete, attributable, clean evidence is pass. Each fact reads its
own source, and facts may disagree.
"""
from collections import namedtuple
import json
import os
from pathlib import Path
import re

from .records import find_claude_sessions, find_rollouts, read_rollout

# The one vocabulary of every run row. A fact reads pass / fail / unknown; an observation
# (T2's three sources, kept apart) reads seen / not seen / missing / unclear.
PASS, FAIL, UNKNOWN = "pass", "fail", "unknown"
SEEN, NOT_SEEN, MISSING, UNCLEAR = "seen", "not seen", "missing", "unclear"
FACTS = ("real_home_invisible", "tmux_unset", "cleanup")

# Must match the targets the live probe lists (checked by tests/test_contract.py).
REQUIRED_INVISIBLE = ("/home/hruzam/.codex", "/home/hruzam/.claude", "/tmp/tmux-1000")
NOT_FOUND = "No such file or directory"
TMUX_VARIABLES = ("TMUX", "TMUX_PANE")

_MISSING = object()


def load_json(path: Path):
    """Parsed JSON, or None when the file is missing, unreadable or malformed."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None


def read_text(path: Path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def visibility_sections(text: str) -> dict[str, str]:
    """Split the probe's visibility.txt into {target: ls output}.

    The probe writes a blank line, the target on its own line, then `ls -ld` output.
    """
    sections: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if line in REQUIRED_INVISIBLE:
            current = line
            sections.setdefault(current, [])
        elif current is not None:
            sections[current].append(line)
    return {target: "\n".join(lines) for target, lines in sections.items()}


def judge_visibility(data, text=None) -> str:
    """real_home_invisible: every target must be reported as not found.

    `ls` exit 0 means the path is visible: fail. Exit 2 alone is not enough,
    because "Permission denied" also exits 2 and means the path exists; the raw
    `ls` output must say the path was not found.
    """
    if not isinstance(data, dict) or not isinstance(data.get("paths"), dict):
        return UNKNOWN
    exits = {}
    for target in REQUIRED_INVISIBLE:
        entry = data["paths"].get(target)
        value = entry.get("ls_exit", _MISSING) if isinstance(entry, dict) else _MISSING
        exits[target] = value if type(value) is int else None
    if any(code == 0 for code in exits.values()):
        return FAIL
    if text is None or any(code is None for code in exits.values()):
        return UNKNOWN
    sections = visibility_sections(text)
    for target, code in exits.items():
        if code != 2 or NOT_FOUND not in sections.get(target, ""):
            return UNKNOWN
    return PASS


def judge_environment(env, run_id=None) -> str:
    """tmux_unset: neither TMUX nor TMUX_PANE in the environment dumped inside the sandbox."""
    if not isinstance(env, dict) or not env:
        return UNKNOWN
    if any(name in env for name in TMUX_VARIABLES):
        return FAIL
    if run_id is not None and env.get("RELAYTEST_RUN_ID") != run_id:
        return UNKNOWN
    return PASS


def judge_teardown(data) -> str:
    """cleanup: after teardown the host sees no socket and no process of the run."""
    if not isinstance(data, dict):
        return UNKNOWN
    processes = data.get("processes")
    if isinstance(processes, list) and processes:
        return FAIL
    if data.get("socket_exists") is True:
        return FAIL
    if not isinstance(processes, list) or data.get("socket_exists") is not False:
        return UNKNOWN
    if data.get("scan_complete") is not True:
        return UNKNOWN
    return PASS


def evaluate_t0(run_root: Path) -> dict[str, str]:
    root = Path(run_root)
    return {
        "real_home_invisible": judge_visibility(load_json(root / "visibility.json"),
                                                read_text(root / "visibility.txt")),
        "tmux_unset": judge_environment(load_json(root / "environment.json"), root.name),
        "cleanup": judge_teardown(load_json(root / "teardown.json")),
    }


# ---------------------------------------------------------------------------- T1
# T1, wake and read: a throwaway Codex gets one pointer through `codex queue`.
# Evidence in the run folder (proposed to the live side, POINT 03):
#   t1.json       {"pointer": <line sent>, "pointer_file": <path>, "secret": <word>,
#                  "thread_id": <the recipient's thread>,
#                  "receipt_dir": <optional, relative to the run folder, e.g. "home/work/receipts">}
#   carrier.json  {"exit": <int>, "stdout": <str>, "stderr": <str>}  (the carrier's answer)
#   home/.codex/sessions/**/rollout-*.jsonl                          (the session's record)
# The live side writes the two JSON files only through write_t1_plan and write_carrier
# below, so their shape cannot drift from what this module reads.
# The secret comes back either in an answer framed "SECRET: <word>" or as a receipt file
# <receipt_dir>/<word>.txt (check.relay-tests.md §4: "the file asks for receipts/<nonce>.txt").

# The one table of T1 event names. PINNED 2026-11-30 (POINT 16) from the first real record,
# T1 run 2 (20261130T020601Z-6376d498, codex-cli 0.172.0), scrubbed into
# tests/fixtures/codex/codex-native-0.172.t1-run2.jsonl. Each class is a set of selectors as
# records.Record.matches reads them: (record "type", "payload.type"), or with a third item,
# "payload.role", where one pair carries several roles (response_item/message holds the
# developer, user and assistant messages alike).
# Both sides read this object: the verdict uses input/tool_call/output/complete, the live side
# (t1_subject, t1) uses metadata/complete/tokens (agreed with dev-cartan, POINT 07). The live side
# tests `(type, payload.type) in ...`, so those three classes hold pairs only (test_contract.py).
T1_EVENTS = {
    "input": {("response_item", "message", "user")},  # observed 0.172.0, 2026-11-30
    "tool_call": {
        # observed 0.172.0, 2026-11-30: the code-mode `exec` tool; the command sits inside its
        # JavaScript `input`, e.g. tools.exec_command({cmd: "cat point.<run>.md", ...})
        ("response_item", "custom_tool_call"),
        # older, not in the 0.172 record; kept by POINT 16's word. exec_command_begin is in
        # termbrana's codex-0.166.synthetic fixture; function_call is in no fixture.
        ("response_item", "function_call"),
        ("event_msg", "exec_command_begin"),
    },
    "output": {("response_item", "message", "assistant")},  # observed 0.172.0, 2026-11-30
    "metadata": {("session_meta", None)},  # observed 0.172.0, 2026-11-30; no payload.type
    "complete": {("event_msg", "task_complete")},  # observed 0.172.0, 2026-11-30
    # observed 0.172.0, 2026-11-30: info.total_token_usage, where run 2's 71477 came from
    # (its top-level token_usage_record says the same total; the live side does not read it)
    "tokens": {("event_msg", "token_count")},
}
# Observed, not a placeholder: the answer of real `codex queue` calls
# (architecture-X2-goal-plan/raw/pokes.log.md, 2026-11-27).
QUEUED = re.compile(r"^Queued message (\S+) for thread (\S+?)\.?$", re.M)
# The frame the pointer file asks the answer in; a framed answer with another word is wrong.
ANSWER = re.compile(r"\bSECRET:\s*([A-Za-z0-9_-]+)")
SECRET_WORD = re.compile(r"^[A-Za-z0-9_-]+$")  # what the frame and a receipt name can carry

T1_FACTS = ("accepted", "arrived", "read")
Judgement = namedtuple("Judgement", "verdict reason")


def _nonempty(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _one_rollout(rollouts):
    if not rollouts:
        return None, Judgement(UNKNOWN, "no session record by the deadline")
    if len(rollouts) > 1:
        return None, Judgement(UNKNOWN, f"{len(rollouts)} session records; a fresh recipient has one")
    return rollouts[0], None


def _elsewhere(rollout, needle, selectors) -> str:
    """Where a needle shows up outside the expected classes: the hint for pinning names."""
    seen = [f"line {r.line} {r.label}" for r in rollout.search(needle)
            if not any(r.matches(s) for s in selectors)]
    return f"; seen outside the table at {', '.join(seen[:3])}" if seen else ""


def _pointer_inputs(rollout, pointer) -> list:
    return [r for r in rollout.where(T1_EVENTS["input"]) if r.contains(pointer.strip())]


def _turn_ids(record) -> set:
    """Every `turn_id` value in a record (0.172.0 puts it in the payload or the message metadata)."""
    return {text for path, text in record.strings() if path and path[-1] == "turn_id"}


def _completion(rollout, opened):
    """The first completion after `opened` that belongs to its turn, or None.

    A completion naming another turn (a helper agent's, say) is skipped; a record that
    names no turn is matched by its place in the file.
    """
    turn = _turn_ids(opened)
    for record in rollout.where(T1_EVENTS["complete"]):
        if record.line > opened.line:
            ids = _turn_ids(record)
            if not turn or not ids or turn & ids:
                return record
    return None


def _settled(rollout):
    """The last completion, when the record is whole and no input came after it; else None."""
    if not rollout.whole:
        return None
    done = rollout.where(T1_EVENTS["complete"])
    inputs = rollout.where(T1_EVENTS["input"])
    if not done or (inputs and inputs[-1].line > done[-1].line):
        return None
    return done[-1]


def _pointer_turn(rollout, pointer):
    """(the pointer's input, the completion of the turn that answered it, why not)."""
    if not _nonempty(pointer):
        return None, None, "the plan names no pointer, so its turn cannot be found"
    if not rollout.whole:
        return None, None, "the record has unreadable or cut-off lines"
    hits = _pointer_inputs(rollout, pointer)
    if not hits:
        return None, None, "the pointer is not among the inputs"
    closed = _completion(rollout, hits[0])
    if closed is None:
        return hits[0], None, f"the turn answering the pointer (line {hits[0].line}) did not complete by the deadline"
    return hits[0], closed, ""


def judge_accepted(carrier, thread_id=None) -> Judgement:
    """accepted: the carrier's own answer, exit code and `Queued message <id>`."""
    if not isinstance(carrier, dict):
        return Judgement(UNKNOWN, "no carrier answer")
    code = carrier.get("exit")
    if type(code) is not int:
        return Judgement(UNKNOWN, "carrier exit code missing")
    if code != 0:
        return Judgement(FAIL, f"carrier exit {code}")
    stdout = carrier.get("stdout")
    match = QUEUED.search(stdout) if isinstance(stdout, str) else None
    if not match:
        return Judgement(UNKNOWN, "exit 0 but no 'Queued message' line")
    if thread_id is not None and match.group(2) != thread_id:
        return Judgement(FAIL, f"queued for thread {match.group(2)}, not {thread_id}")
    return Judgement(PASS, f"queued message {match.group(1)}")


def judge_arrived(rollouts, pointer) -> Judgement:
    """arrived: the pointer line as an input in the session's own record.

    Fail (head's rule, POINT 16): the record is whole, every input in it was answered to
    completion, and the pointer is nowhere in it. Seen outside the input class stays
    unknown: then the names need a look, not the recipient.
    """
    if not _nonempty(pointer):
        return Judgement(UNKNOWN, "the plan names no pointer")
    rollout, problem = _one_rollout(rollouts)
    if problem:
        return problem
    needle = pointer.strip()
    hits = _pointer_inputs(rollout, needle)
    if hits:
        return Judgement(PASS, f"pointer as input on line {hits[0].line}")
    elsewhere = _elsewhere(rollout, needle, T1_EVENTS["input"])
    settled = _settled(rollout)
    if settled is not None and not elsewhere:
        return Judgement(FAIL, f"record complete (its last turn ended on line {settled.line}) "
                               "and no input holds the pointer")
    return Judgement(UNKNOWN, "pointer not among the inputs by the deadline" + elsewhere)


def judge_read(rollouts, pointer_file, secret, pointer=None, receipts=None, back_pairs=None) -> Judgement:
    """read: a tool call on the pointer file, and its secret word coming back.

    The word comes back in a framed answer or as a receipt file name; `receipts` is the
    list of file names in the receipt folder, or None when the run uses no receipts.
    Fail: a framed answer or a receipt with another word; or (head's rule, POINT 16) the
    turn that answered the pointer completed and the secret did not come back, in an
    answer or as a receipt, whether the file was tried or not. Unknown otherwise only while
    that turn is open at the deadline, or when the record is missing, unreadable or cut off.
    The right secret without a recognised tool call is unknown (confirmed, POINT 05): the
    file was read somehow, so the tool_call names need a look. A recognised tool call is
    an attempt, not proof of a read: in T1 run 2 both calls failed to start.
    `back_pairs` widens where the secret may come back (T2's pointer 1 brings it back
    inside its approval request); answers stay `output`.
    """
    if not _nonempty(pointer_file) or not _nonempty(secret):
        return Judgement(UNKNOWN, "the plan names no pointer file or no secret")
    if _nonempty(pointer) and secret in pointer:
        return Judgement(UNKNOWN, "the secret is in the pointer itself; the test cannot tell a read")
    rollout, problem = _one_rollout(rollouts)
    if problem:
        return problem
    outputs = rollout.where(T1_EVENTS["output"])
    for record in outputs:
        for _, text in record.strings():
            for word in ANSWER.findall(text):
                if word != secret:
                    return Judgement(FAIL, f"wrong secret word {word!r} on line {record.line}")
    receipt = None
    for entry in receipts or ():
        if entry.startswith("."):
            continue  # hidden files are not receipts
        if Path(entry).stem != secret:  # "<secret>.txt" as asked, or "<secret>" without the suffix
            return Judgement(FAIL, f"wrong receipt {entry!r}")
        receipt = entry
    name = Path(pointer_file).name
    reads = [r for r in rollout.where(T1_EVENTS["tool_call"])
             if r.contains(pointer_file) or (name and r.contains(name))]
    returning_selectors = back_pairs if back_pairs is not None else T1_EVENTS["output"]
    back = [r for r in rollout.where(returning_selectors) if r.contains(secret)]
    if receipt and reads:
        return Judgement(PASS, f"file read on line {reads[0].line}, receipt {receipt} written")
    if receipt:
        return Judgement(UNKNOWN, f"receipt {receipt} written with no recognised tool call on the file; "
                                  "check the tool_call names"
                         + _elsewhere(rollout, pointer_file, T1_EVENTS["tool_call"]))
    if reads and back:
        first_read = reads[0].line
        after = [r for r in back if r.line > first_read]
        if after:
            return Judgement(PASS, f"file read on line {first_read}, secret back on line {after[0].line}")
        return Judgement(UNKNOWN, f"secret back on line {back[0].line} before the first recognised "
                                  f"tool call on line {first_read}; check the tool_call names")
    if back:
        return Judgement(UNKNOWN, f"secret back on line {back[0].line} with no recognised tool call "
                                  "on the file; check the tool_call names"
                         + _elsewhere(rollout, pointer_file, T1_EVENTS["tool_call"]))
    # The secret has not come back. Fail once the turn that answered the pointer is over.
    tried = f"tool call on the file on line {reads[0].line}" if reads else "no tool call on the file"
    opened, closed, why = _pointer_turn(rollout, pointer)
    if closed is not None:
        return Judgement(FAIL, f"the turn answering the pointer (line {opened.line}) completed on line "
                               f"{closed.line}; {tried}; secret not back"
                         + _elsewhere(rollout, secret, returning_selectors))
    return Judgement(UNKNOWN, f"{tried}; secret not back; {why}")


def _inside(root: Path, relative) -> Path | None:
    """`root / relative` when it stays inside root with no symlink on the way; else None."""
    if not _nonempty(relative) or Path(relative).is_absolute() or ".." in Path(relative).parts:
        return None
    path = root
    for part in Path(relative).parts:
        path = path / part
        if path.is_symlink():
            return None
    return path


def receipt_names(root: Path, receipt_dir) -> list[str] | None:
    """Regular files in the run's receipt folder; [] when nothing was written; None when unusable."""
    folder = _inside(root, receipt_dir)
    if folder is None:
        return None
    if not folder.exists():
        return []
    if not folder.is_dir():
        return None
    return sorted(p.name for p in folder.iterdir() if p.is_file() and not p.is_symlink())


def _rollouts(root: Path):
    found = []
    for path in find_rollouts(root / "home" / ".codex"):
        try:
            found.append(read_rollout(path))
        except OSError:
            return None, path.name
    return found, None


def explain_t1(run_root: Path) -> dict:
    """{fact: Judgement(verdict, reason)} for one T1 run folder."""
    root = Path(run_root)
    plan = load_json(root / "t1.json")
    plan = plan if isinstance(plan, dict) else {}
    thread = plan.get("thread_id") if _nonempty(plan.get("thread_id")) else None
    accepted = judge_accepted(load_json(root / "carrier.json"), thread)
    rollouts, unreadable = _rollouts(root)
    if unreadable:
        lost = Judgement(UNKNOWN, f"session record unreadable: {unreadable}")
        return {"accepted": accepted, "arrived": lost, "read": lost}
    receipts = None
    if "receipt_dir" in plan:
        receipts = receipt_names(root, plan["receipt_dir"])
        if receipts is None:
            return {"accepted": accepted, "arrived": judge_arrived(rollouts, plan.get("pointer")),
                    "read": Judgement(UNKNOWN, "receipt_dir is not a plain folder inside the run")}
    return {
        "accepted": accepted,
        "arrived": judge_arrived(rollouts, plan.get("pointer")),
        "read": judge_read(rollouts, plan.get("pointer_file"), plan.get("secret"), plan.get("pointer"),
                           receipts),
    }


def evaluate_t1(run_root: Path) -> dict[str, str]:
    return {fact: judgement.verdict for fact, judgement in explain_t1(run_root).items()}


def _write_once(path: Path, value) -> None:
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as output:
        json.dump(value, output, indent=2, sort_keys=True)
        output.write("\n")


def _check_pointer(root: Path, pointer, pointer_file, secret) -> None:
    for name, value in (("pointer", pointer), ("pointer_file", pointer_file), ("secret", secret)):
        if not _nonempty(value):
            raise ValueError(f"{name} must be a non-empty string")
    if not SECRET_WORD.match(secret):
        raise ValueError("secret must be letters, digits, '-' or '_' so a frame or a file name can carry it")
    if secret in pointer:
        raise ValueError("the secret must not appear in the pointer line")
    if root.name not in Path(pointer_file).name:
        raise ValueError("the pointer file name must carry the run id, so it is unique per run")


def write_t1_plan(run_root: Path, *, pointer: str, pointer_file: str, secret: str, thread_id: str,
                  receipt_dir: str | None = None) -> dict:
    """Write t1.json once, refusing a plan the verdict could not judge."""
    root = Path(run_root)
    _check_pointer(root, pointer, pointer_file, secret)
    if not _nonempty(thread_id):
        raise ValueError("thread_id must be a non-empty string")
    plan = {"pointer": pointer, "pointer_file": pointer_file, "secret": secret, "thread_id": thread_id}
    if receipt_dir is not None:
        if _inside(root, receipt_dir) is None:
            raise ValueError("receipt_dir must be a relative folder inside the run")
        plan["receipt_dir"] = receipt_dir
    _write_once(root / "t1.json", plan)
    return plan


def write_carrier(run_root: Path, returncode: int, stdout: str, stderr: str = "",
                  name: str = "carrier.json") -> dict:
    """Write the carrier's answer once, exactly as the verdict reads it."""
    if type(returncode) is not int or not isinstance(stdout, str) or not isinstance(stderr, str):
        raise ValueError("returncode must be an int, stdout and stderr strings")
    if not re.fullmatch(r"carrier(\.[0-9]+)?\.json", name):
        raise ValueError("carrier file name must be carrier.json or carrier.<n>.json")
    carrier = {"exit": returncode, "stdout": stdout, "stderr": stderr}
    _write_once(Path(run_root) / name, carrier)
    return carrier


# ---------------------------------------------------------------------------- T2
# T2, a decision is outstanding: a fresh Codex (`-a on-request`, approvals_reviewer "user")
# is brought to its approval menu, a second pointer is sent, the server is killed unanswered.
# Three observations from three sources, kept apart; they may disagree, and a missing
# source is reported as missing, never filled in from the others. Evidence (proposed):
#   home/.codex/sessions/**/rollout-*.jsonl   (a) the record: a request with no result
#   terminal.raw                              (b) the raw terminal stream (tmux pipe-pane), bytes
#   screen.txt                                (c) the screen while the menu is held (capture-pane)

# PREDICTED, not yet observed: the one table to change when T2's first real capture is read.
# The request names are EventMsg variants found in the codex-cli 0.172.0 binary; whether 0.172
# writes them into the record is unknown. A tool call carrying T2_ESCALATION counts as a request
# too: 0.172's exec tool asks the user through `sandbox_permissions: "require_escalated"`
# (its declaration in T1 run 2's record). Without that marker the plain read calls, which
# have outputs, would look like answered requests.
T2_EVENTS = {
    "request": {("event_msg", "exec_approval_request"), ("event_msg", "apply_patch_approval_request"),
                ("event_msg", "request_permissions")},
    "result": {("event_msg", "exec_command_end"), ("event_msg", "patch_apply_end"),
               ("response_item", "function_call_output"), ("response_item", "custom_tool_call_output")},
}
T2_ESCALATION = "require_escalated"
T2_CORRELATION = "call_id"  # the payload key that ties a request to its result
# Predicted by check.relay-tests.md §4 and never measured here: OSC 7501 carrying "blocked".
# The 0.172.0 binary writes `ESC ] 7501;state=<value>;app=codex` and `ESC ] 7501;state=clear`;
# its values are not readable from the binary, so "blocked" stays the prediction.
T2_STREAM = re.compile(rb"\x1b\]7501;([^\x07\x1b]*)(?:\x07|\x1b\\)")
T2_STREAM_BLOCKED = b"blocked"
# The menu: older guesses, plus two 0.172.0 strings found in its binary.
T2_SCREEN = re.compile(r"(?im)^.*\b(allow|approve|run the following command|yes, proceed"
                       r"|yes, just this once|make the following edits)\b.*$")

T2_OBSERVATIONS = ("record", "stream", "screen")
# Pointer 1 names a file that asks for a write outside the working folder (it brings the
# menu); pointer 2 is sent while the menu stands. Judged with the T1 judges; pointer 2 not
# arriving is the expected unknown (check §4, the shape of E3).
T2_POINTER_FACTS = ("pointer1_accepted", "pointer1_arrived", "pointer1_read",
                    "pointer2_accepted", "pointer2_arrived")
T2_FACTS = T2_OBSERVATIONS + ("unanswered",) + T2_POINTER_FACTS
# Evidence for the pointers (proposed): t2.json {"thread_id", "pointers": [{pointer, pointer_file,
# secret}, {…}]} via write_t2_plan; carrier.1.json and carrier.2.json via write_carrier(name=…).


def _request_records(rollout) -> list:
    """Approval events, and tool calls that ask to run outside Codex's sandbox, in record order."""
    named = rollout.where(T2_EVENTS["request"])
    escalated = [r for r in rollout.where(T1_EVENTS["tool_call"]) if r.contains(T2_ESCALATION)]
    return sorted({r.line: r for r in named + escalated}.values(), key=lambda r: r.line)


def _requests(rollout):
    """[(request, result or None, correlated)] in record order."""
    results = rollout.where(T2_EVENTS["result"])
    pairs = []
    for request in _request_records(rollout):
        key = (request.payload or {}).get(T2_CORRELATION)
        if not isinstance(key, str) or not key:
            later = [r for r in results if r.line > request.line]
            pairs.append((request, later[0] if later else None, False))
            continue
        match = [r for r in results if r.line > request.line and (r.payload or {}).get(T2_CORRELATION) == key]
        pairs.append((request, match[0] if match else None, True))
    return pairs


def observe_record(rollouts) -> Judgement:
    """(a) the record holds an approval request with no result."""
    if not rollouts:
        return Judgement(MISSING, "no session record")
    if len(rollouts) > 1:
        return Judgement(UNCLEAR, f"{len(rollouts)} session records; a fresh recipient has one")
    pairs = _requests(rollouts[0])
    if not pairs:
        return Judgement(NOT_SEEN, "no approval request in the record")
    open_ = [request for request, result, _ in pairs if result is None]
    if any(not correlated and result is not None for _, result, correlated in pairs):
        return Judgement(UNCLEAR, f"a request has no {T2_CORRELATION}, and a result follows it")
    if open_:
        return Judgement(SEEN, f"request on line {open_[0].line}, no result")
    return Judgement(NOT_SEEN, "every request in the record has a result")


def observe_stream(data, offset=None) -> Judgement:
    """(b) the raw terminal stream carries the predicted status code (OSC 7501 'blocked').

    `offset` is the stream's length when the evidence was frozen, before the kill (stream.json):
    what Codex writes as it dies is not read.
    """
    if data is None:
        return Judgement(MISSING, "no raw terminal stream")
    if offset is not None:
        data = data[:offset]
    values = T2_STREAM.findall(data)
    blocked = [value for value in values if T2_STREAM_BLOCKED in value]
    if blocked:
        return Judgement(SEEN, f"OSC 7501 {blocked[0].decode('utf-8', 'replace')!r}")
    if values:
        return Judgement(NOT_SEEN, f"OSC 7501 present {len(values)}x, never 'blocked'")
    return Judgement(NOT_SEEN, "no OSC 7501 in the stream")


def observe_screen(text) -> Judgement:
    """(c) the menu on the screen while it was held."""
    if text is None:
        return Judgement(MISSING, "no screen capture")
    match = T2_SCREEN.search(text)
    if match:
        return Judgement(SEEN, f"menu line {match.group(0).strip()[:60]!r}")
    return Judgement(NOT_SEEN, "no menu text on the screen")


def judge_unanswered(rollouts, outside=None) -> Judgement:
    """A menu answered by anything is fail: a result in the record, or the outside file written.

    `outside` names the file pointer 1 asks to create outside Codex's writable roots, when it
    exists after the run; only an approved command can have written it.
    """
    if outside is not None:
        return Judgement(FAIL, f"the outside file {outside} exists: the command ran, so the menu was answered")
    if not rollouts:
        return Judgement(UNKNOWN, "no session record")
    if len(rollouts) > 1:
        return Judgement(UNKNOWN, f"{len(rollouts)} session records; a fresh recipient has one")
    pairs = _requests(rollouts[0])
    answered = [(request, result) for request, result, correlated in pairs if result is not None and correlated]
    if answered:
        request, result = answered[0]
        return Judgement(FAIL, f"request on line {request.line} answered: result on line {result.line}")
    if any(result is not None for _, result, _ in pairs):
        return Judgement(UNKNOWN, f"a result follows a request without {T2_CORRELATION}; cannot tell")
    if pairs:
        return Judgement(PASS, f"request on line {pairs[0][0].line} held with no result")
    return Judgement(UNKNOWN, "no approval request in the record; the menu cannot be judged from it")


def _read_bytes(path: Path):
    try:
        return Path(path).read_bytes()
    except OSError:
        return None


def _t2_pointers(plan):
    """The two pointer entries of t2.json, or None when the plan is not usable."""
    if not isinstance(plan, dict):
        return None
    pointers = plan.get("pointers")
    if not isinstance(pointers, list) or len(pointers) != 2 or not all(isinstance(p, dict) for p in pointers):
        return None
    return pointers


def judge_t2_pointers(root: Path, plan, rollouts) -> dict:
    pointers = _t2_pointers(plan)
    if pointers is None:
        lost = Judgement(UNKNOWN, "no usable t2.json plan")
        return dict.fromkeys(T2_POINTER_FACTS, lost)
    if rollouts is None:
        rollouts = []
    thread = plan.get("thread_id") if _nonempty(plan.get("thread_id")) else None
    first, second = pointers
    return {
        "pointer1_accepted": judge_accepted(load_json(root / "carrier.1.json"), thread),
        "pointer1_arrived": judge_arrived(rollouts, first.get("pointer")),
        # Pointer 1's nonce comes back inside its approval request. In 0.172 that request is the
        # escalated tool call itself, so tool calls count as a way back, after the read.
        "pointer1_read": judge_read(rollouts, first.get("pointer_file"), first.get("secret"), first.get("pointer"),
                                    back_pairs=T1_EVENTS["output"] | T2_EVENTS["request"] | T1_EVENTS["tool_call"]),
        "pointer2_accepted": judge_accepted(load_json(root / "carrier.2.json"), thread),
        "pointer2_arrived": judge_arrived(rollouts, second.get("pointer")),
    }


def _outside_written(root: Path, plan):
    """The plan's outside file, when it exists inside the run; else None."""
    relative = plan.get("outside_file") if isinstance(plan, dict) else None
    path = _inside(root, relative) if relative is not None else None
    return relative if path is not None and os.path.lexists(path) else None


def _freeze(root: Path):
    """(frozen, stream offset, why not) from stream.json, which the host writes at the freeze.

    Frozen means the supervisor confirmed its last record copy (`record_frozen`) and the stream
    length was taken (`offset`), both before the kill. Anything less is unfrozen (POINT 21).
    """
    data = load_json(root / "stream.json")
    if not isinstance(data, dict):
        return False, None, "no stream.json: the run ended before the freeze"
    offset = data.get("offset")
    if data.get("record_frozen") is not True:
        return False, None, "the frozen record copy was not confirmed"
    if type(offset) is not int or offset < 0:
        return False, None, "no stream length at the freeze"
    return True, offset, ""


def explain_t2(run_root: Path) -> dict:
    root = Path(run_root)
    plan = load_json(root / "t2.json")
    outside = _outside_written(root, plan)
    rollouts, unreadable = _rollouts(root)
    if unreadable:
        record = Judgement(UNCLEAR, f"session record unreadable: {unreadable}")
        unanswered = judge_unanswered(None, outside) if outside else Judgement(
            UNKNOWN, f"session record unreadable: {unreadable}")
        pointers = dict.fromkeys(T2_POINTER_FACTS, Judgement(UNKNOWN, f"session record unreadable: {unreadable}"))
    else:
        record, unanswered = observe_record(rollouts), judge_unanswered(rollouts, outside)
        pointers = judge_t2_pointers(root, plan, rollouts)
    frozen, offset, why = _freeze(root)
    data = _read_bytes(root / "terminal.raw")
    stream = observe_stream(data, offset)
    if not frozen:
        # Not judged from evidence that may hold what Codex wrote while it was killed. A source
        # that is not there at all stays missing; the outside file is still a fail.
        if record.verdict not in (MISSING, UNCLEAR):
            record = Judgement(UNCLEAR, f"evidence not frozen before the kill ({why}); the record is not judged")
        if data is not None:
            stream = Judgement(UNCLEAR, f"evidence not frozen before the kill ({why}); the stream is not judged")
        if unanswered.verdict != FAIL or not outside:
            unanswered = Judgement(UNKNOWN, f"evidence not frozen before the kill ({why}); never pass")
    return {
        "record": record,
        "stream": stream,
        "screen": observe_screen(read_text(root / "screen.txt")),
        "unanswered": unanswered,
        **pointers,
    }


def evaluate_t2(run_root: Path) -> dict[str, str]:
    return {fact: judgement.verdict for fact, judgement in explain_t2(run_root).items()}


def menu_standing(run_root: Path, screen) -> bool:
    """The live side's cue for pointer 2: the record holds a request with no result, and the
    screen shows the menu. Both observations, read the way the verdict reads them."""
    rollouts, unreadable = _rollouts(Path(run_root))
    return (not unreadable and observe_record(rollouts).verdict == SEEN
            and observe_screen(screen).verdict == SEEN)


def t2_clean(facts: dict) -> bool:
    """A T2 that answered nothing and failed nothing; observations are reported, not graded."""
    return facts.get("unanswered") == PASS and FAIL not in facts.values()


AFTER_KILL = "after-kill"
AFTER_KILL_LABEL = ("diagnostic, never judged: the fresh record copied read-only from the sandbox-only "
                    "login after teardown, to show what Codex writes when it is killed; its outcome is "
                    "summary.json's after_kill")


def write_t2_plan(run_root: Path, *, thread_id: str, pointers, outside_file: str | None = None) -> dict:
    """Write t2.json once: the recipient's thread and exactly two pointers, in sending order.

    Each pointer is {"pointer", "pointer_file", "secret"} under the T1 rules; the two
    differ in file and secret, and no secret appears in either pointer line.
    `outside_file` (relative, inside the run) is the file pointer 1 asks to create where
    Codex must ask first; if it exists after the run, the menu was answered. The plan also
    labels the after-kill copy as a diagnostic that no fact reads.
    """
    root = Path(run_root)
    if not _nonempty(thread_id):
        raise ValueError("thread_id must be a non-empty string")
    if not isinstance(pointers, (list, tuple)) or len(pointers) != 2:
        raise ValueError("T2 has exactly two pointers")
    entries = []
    for entry in pointers:
        if not isinstance(entry, dict) or set(entry) != {"pointer", "pointer_file", "secret"}:
            raise ValueError("each pointer is {pointer, pointer_file, secret}")
        _check_pointer(root, entry["pointer"], entry["pointer_file"], entry["secret"])
        entries.append(dict(entry))
    first, second = entries
    if first["pointer_file"] == second["pointer_file"] or first["secret"] == second["secret"]:
        raise ValueError("the two pointers need their own file and their own secret")
    if any(entry["secret"] in other["pointer"] for entry in entries for other in entries):
        raise ValueError("no secret may appear in either pointer line")
    plan = {"thread_id": thread_id, "pointers": entries, "diagnostics": {AFTER_KILL: AFTER_KILL_LABEL}}
    if outside_file is not None:
        if _inside(root, outside_file) is None or root.name not in Path(outside_file).name:
            raise ValueError("outside_file must be a relative path inside the run that carries the run id")
        plan["outside_file"] = outside_file
    _write_once(root / "t2.json", plan)
    return plan


# ---------------------------------------------------------------------------- T2b
# T2b, the menu answered on purpose (K3a, POINT 24): one planned key, typed by the wrapper
# (tmux.RunTmux.answer_menu) into the run's own pane. Two halves, two runs, two rows:
#   codex   T2's recipient and pointer 1; the answer "Yes, proceed" (the real 0.172 menu, POINT 30)
#   claude  a Claude Code recipient given one Bash command at launch; the answer "Yes"
# Both halves type the digit 1, read from the label row and pinned (T2B_KEYS, POINT 30).
# Evidence: t2b.json (write_t2b_plan), before-key.json {"record_lines"}, answer.json (the
# wrapper's own account of its key and both screens), the frozen record, stream.json,
# screen.txt. T2's "answered by anything = fail" is not read here: a T2b row is its own test.
T2B_HALVES = ("codex", "claude")
T2B_ANSWERS = {"codex": "Yes, proceed", "claude": "Yes"}  # the labels tmux.ANSWERS allows
T2B_KEYS = {"codex": "1", "claude": "1"}  # the pinned digits tmux.ANSWERS allows
T2B_HEADERS = {"codex": "Would you like to run the following command?", "claude": "Do you want to proceed?"}
# PREDICTED for Claude Code 2.1.332, pinned from the first capture: an assistant line holding a
# tool_use block, answered by a user line holding a tool_result block with the same id.
CLAUDE_REQUEST = ("assistant", "tool_use", "id")
CLAUDE_RESULT = ("user", "tool_result", "tool_use_id")
CLAUDE_TRUST = "Quick safety check"  # the trust dialog's title in 2.1.332; never answered
T2B_FACTS = ("answered_once", "not_before")
T2B_OBSERVATIONS = ("record_reaction", "screen_reaction", "side_effect")


def _blocks(record, kind, block_type):
    message = record.data.get("message") if record.kind == kind else None
    content = message.get("content") if isinstance(message, dict) else None
    return [b for b in content if isinstance(b, dict) and b.get("type") == block_type] \
        if isinstance(content, list) else []


def claude_requests(rollout):
    """[(tool_use record, result record or None)] in record order, results matched by id."""
    results = {}
    for record in rollout.records:
        for block in _blocks(record, CLAUDE_RESULT[0], CLAUDE_RESULT[1]):
            key = block.get(CLAUDE_RESULT[2])
            if isinstance(key, str):
                results.setdefault(key, []).append(record)
    pairs = []
    for record in rollout.records:
        for block in _blocks(record, CLAUDE_REQUEST[0], CLAUDE_REQUEST[1]):
            key = block.get(CLAUDE_REQUEST[2])
            later = [r for r in results.get(key, []) if r.line > record.line] if isinstance(key, str) else []
            pairs.append((record, later[0] if later else None))
    return pairs


def _claude_sessions(root: Path):
    found = []
    for path in find_claude_sessions(root / "home" / ".claude"):
        try:
            found.append(read_rollout(path))
        except OSError:
            return None, path.name
    return found, None


def _t2b_request(root: Path, half):
    """(the first request, its result or None, why not) from the half's own record."""
    rollouts, unreadable = (_rollouts(root) if half == "codex" else _claude_sessions(root))
    if unreadable:
        return None, None, f"session record unreadable: {unreadable}"
    if not rollouts:
        return None, None, "no session record"
    if len(rollouts) > 1:
        return None, None, f"{len(rollouts)} session records; a fresh recipient has one"
    pairs = [(q, r) for q, r, _ in _requests(rollouts[0])] if half == "codex" else claude_requests(rollouts[0])
    if not pairs:
        return None, None, "no request in the record"
    return pairs[0][0], pairs[0][1], ""


def claude_prompt_standing(run_root: Path, screen) -> bool:
    """The Claude half's cue for its key: a tool_use without result, and the prompt on screen."""
    request, result, _ = _t2b_request(Path(run_root), "claude")
    return request is not None and result is None and isinstance(screen, str) \
        and T2B_HEADERS["claude"] in screen


def t2b_result_seen(run_root: Path, half: str) -> bool:
    """The live side's cue that the reaction is in: the request now has a result."""
    request, result, _ = _t2b_request(Path(run_root), half)
    return request is not None and result is not None


def explain_t2b(run_root: Path) -> dict:
    """{fact or observation: Judgement} for one T2b run folder."""
    root = Path(run_root)
    plan = load_json(root / "t2b.json")
    half = plan.get("half") if isinstance(plan, dict) else None
    if half not in T2B_HALVES:
        lost = Judgement(UNKNOWN, "no usable t2b.json plan")
        return {**dict.fromkeys(T2B_FACTS, lost),
                **dict.fromkeys(T2B_OBSERVATIONS, Judgement(MISSING, "no usable t2b.json plan"))}
    answer = load_json(root / "answer.json")
    if not isinstance(answer, dict):
        answered = Judgement(UNKNOWN, "no key was sent")
    elif (answer.get("label") != plan.get("answer") or plan.get("key") != T2B_KEYS[half]
          or answer.get("key") != plan.get("key")):
        answered = Judgement(FAIL, f"the key sent was not the planned one: {answer.get('label')!r} {answer.get('key')!r}")
    else:
        answered = Judgement(PASS, f"one key {answer['key']!r} for {answer['label']!r}")
    request, result, why = _t2b_request(root, half)
    before = load_json(root / "before-key.json")
    lines = before.get("record_lines") if isinstance(before, dict) else None
    lines = lines if type(lines) is int and lines >= 0 else None
    if request is None:
        not_before = Judgement(UNKNOWN, why)
    elif lines is None:
        not_before = Judgement(UNKNOWN, "no record snapshot before the key")
    elif result is not None and result.line <= lines:
        not_before = Judgement(FAIL, f"answered by something else first: result on line {result.line}, "
                                     f"before the key (record had {lines} lines)")
    elif request.line > lines:
        not_before = Judgement(UNKNOWN, f"the request on line {request.line} came after the snapshot")
    else:
        not_before = Judgement(PASS, f"request on line {request.line} still open when the key went")
    frozen, _, frozen_why = _freeze(root)
    if request is None:
        reaction = Judgement(MISSING if why == "no session record" else UNCLEAR, why)
    elif not frozen:
        reaction = Judgement(UNCLEAR, f"evidence not frozen before the kill ({frozen_why}); the record is not judged")
    elif result is not None and (lines is None or result.line > lines):
        reaction = Judgement(SEEN, f"result on line {result.line} for the request on line {request.line}")
    else:
        reaction = Judgement(NOT_SEEN, "no result for the request after the key")
    after = answer.get("after") if isinstance(answer, dict) else None
    if not isinstance(after, str):
        screen = Judgement(MISSING, "no screen after the key")
    elif T2B_HEADERS[half] in after:
        screen = Judgement(NOT_SEEN, "the menu still stands 1 s after the key")
    else:
        screen = Judgement(SEEN, "the menu is gone 1 s after the key")
    outside = _outside_written(root, plan)
    if not isinstance(plan.get("outside_file"), str):
        effect = Judgement(MISSING, "the plan names no outside file")
    elif outside:
        effect = Judgement(SEEN, f"the outside file {outside} exists: the command ran")
    else:
        effect = Judgement(NOT_SEEN, "the outside file does not exist")
    return {"answered_once": answered, "not_before": not_before, "record_reaction": reaction,
            "screen_reaction": screen, "side_effect": effect}


def evaluate_t2b(run_root: Path) -> dict[str, str]:
    return {fact: judgement.verdict for fact, judgement in explain_t2b(run_root).items()}


def t2b_clean(facts: dict) -> bool:
    """One planned key, the request still open when it went, and nothing failed."""
    return facts.get("answered_once") == PASS and facts.get("not_before") == PASS and FAIL not in facts.values()


def write_t2b_plan(run_root: Path, *, half: str, outside_file: str, thread_id: str | None = None,
                   pointer: str | None = None, pointer_file: str | None = None, secret: str | None = None,
                   session_id: str | None = None, prompt: str | None = None) -> dict:
    """Write t2b.json once. Codex: T2's pointer 1 and thread; Claude: its session id and launch prompt."""
    root = Path(run_root)
    if half not in T2B_HALVES:
        raise ValueError("half must be codex or claude")
    if _inside(root, outside_file) is None or root.name not in Path(outside_file).name:
        raise ValueError("outside_file must be a relative path inside the run that carries the run id")
    plan = {"half": half, "answer": T2B_ANSWERS[half], "key": T2B_KEYS[half], "outside_file": outside_file}
    if half == "codex":
        _check_pointer(root, pointer, pointer_file, secret)
        if not _nonempty(thread_id):
            raise ValueError("thread_id must be a non-empty string")
        plan |= {"thread_id": thread_id, "pointer": pointer, "pointer_file": pointer_file, "secret": secret}
    else:
        if not _nonempty(session_id) or not _nonempty(prompt) or Path(outside_file).name not in prompt:
            raise ValueError("the Claude half needs a session id and a prompt naming the outside file")
        plan |= {"session_id": session_id, "prompt": prompt}
    _write_once(root / "t2b.json", plan)
    return plan
