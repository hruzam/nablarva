"""T0 and T1 verdicts: turn the files a run wrote into pass, fail or unknown, per fact.

One rule for every fact: an observed leak, leftover or wrong answer is fail;
evidence that is missing, malformed, incomplete or not attributable to this run is
unknown; only complete, attributable, clean evidence is pass. Each fact reads its
own source, and facts may disagree.
"""
from collections import namedtuple
import json
from pathlib import Path
import re

from .records import find_rollouts, read_rollout

PASS, FAIL, UNKNOWN = "pass", "fail", "unknown"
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
#                  "thread_id": <optional, the recipient's thread>}
#   carrier.json  {"exit": <int>, "stdout": <str>, "stderr": <str>}  (the carrier's answer)
#   home/.codex/sessions/**/rollout-*.jsonl                          (the session's record)

# PLACEHOLDERS: the one table to change when T1's first real capture is read.
# Each class is a set of (record "type", "payload.type") pairs, as records.Record reports them.
T1_EVENTS = {
    "input": {("event_msg", "user_message")},
    "tool_call": {("event_msg", "exec_command_begin"), ("response_item", "function_call")},
    "output": {("event_msg", "agent_message")},
}
# Observed, not a placeholder: the answer of real `codex queue` calls
# (architecture-X2-goal-plan/raw/pokes.log.md, 2026-11-27).
QUEUED = re.compile(r"^Queued message (\S+) for thread (\S+?)\.?$", re.M)
# The frame the pointer file asks the answer in; a framed answer with another word is wrong.
ANSWER = re.compile(r"\bSECRET:\s*([A-Za-z0-9_-]+)")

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


def _elsewhere(rollout, needle, pairs) -> str:
    """Where a needle shows up outside the expected classes: the hint for pinning names."""
    seen = [f"line {r.line} {r.kind}/{r.subtype}" for r in rollout.search(needle)
            if (r.kind, r.subtype) not in pairs]
    return f"; seen outside the table at {', '.join(seen[:3])}" if seen else ""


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
    """arrived: the pointer line as an input in the session's own record."""
    if not _nonempty(pointer):
        return Judgement(UNKNOWN, "the plan names no pointer")
    rollout, problem = _one_rollout(rollouts)
    if problem:
        return problem
    needle = pointer.strip()
    hits = [r for r in rollout.where(T1_EVENTS["input"]) if r.contains(needle)]
    if hits:
        return Judgement(PASS, f"pointer as input on line {hits[0].line}")
    return Judgement(UNKNOWN, "pointer not among the inputs by the deadline"
                     + _elsewhere(rollout, needle, T1_EVENTS["input"]))


def judge_read(rollouts, pointer_file, secret, pointer=None) -> Judgement:
    """read: a tool call on the pointer file, and its secret word coming back.

    Fail: a framed answer with another word, or an answer with neither a tool call
    on the file nor the secret. The right secret without a recognised tool call is
    unknown: the file was read somehow, so the tool_call names need pinning.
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
    name = Path(pointer_file).name
    reads = [r for r in rollout.where(T1_EVENTS["tool_call"])
             if r.contains(pointer_file) or (name and r.contains(name))]
    back = [r for r in outputs if r.contains(secret)]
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
    if reads:
        return Judgement(UNKNOWN, f"file read on line {reads[0].line}; secret not back by the deadline")
    if outputs:
        return Judgement(FAIL, f"answered on line {outputs[0].line} without reading the file")
    return Judgement(UNKNOWN, "no tool call on the file and no answer by the deadline")


def explain_t1(run_root: Path) -> dict:
    """{fact: Judgement(verdict, reason)} for one T1 run folder."""
    root = Path(run_root)
    plan = load_json(root / "t1.json")
    plan = plan if isinstance(plan, dict) else {}
    thread = plan.get("thread_id") if _nonempty(plan.get("thread_id")) else None
    rollouts = []
    for path in find_rollouts(root / "home" / ".codex"):
        try:
            rollouts.append(read_rollout(path))
        except OSError:
            return {"accepted": judge_accepted(load_json(root / "carrier.json"), thread),
                    "arrived": Judgement(UNKNOWN, f"session record unreadable: {path.name}"),
                    "read": Judgement(UNKNOWN, f"session record unreadable: {path.name}")}
    return {
        "accepted": judge_accepted(load_json(root / "carrier.json"), thread),
        "arrived": judge_arrived(rollouts, plan.get("pointer")),
        "read": judge_read(rollouts, plan.get("pointer_file"), plan.get("secret"), plan.get("pointer")),
    }


def evaluate_t1(run_root: Path) -> dict[str, str]:
    return {fact: judgement.verdict for fact, judgement in explain_t1(run_root).items()}
