#!/usr/bin/env python3
"""roster-input: list every tmux server, session and pane on this host as a checklist,
then export the panes you tick as a roster substrate you finish by hand.

    roster_input.py list   [--out DIR] [--socket PATH ...]
    roster_input.py export CHECKLIST.md [--out DIR]

Read-only towards tmux: list-sessions, list-panes, display and capture-pane only.
Everything it prints is a lookup hint observed at one time, never a route or a permission.
Python 3 standard library plus the tmux binary (and `ss` when present).
"""
import argparse
import datetime
import glob
import os
import re
import socket
import subprocess
import sys

UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_PREFIX = re.compile(r"[0-9a-f]{8}-[0-9a-f-]{0,27}(?=…)")
VERSION_CMD = re.compile(r"^\d+\.\d+\.\d+$")
SHELLS = {"zsh", "bash", "sh", "fish", "dash"}
PANE_FMT = "\t".join("#{%s}" % k for k in (
    "session_id", "session_name", "session_group", "window_index", "window_name", "window_id",
    "pane_id", "pane_current_command", "pane_current_path", "pane_title", "pane_dead", "pane_pid"))
PANE_KEYS = ["session_id", "session_name", "session_group", "window_index", "window_name", "window_id",
             "pane_id", "cmd", "cwd", "title", "dead", "pid"]
SESSION_FMT = "#{session_id}\t#{session_name}\t#{session_group}\t#{session_windows}\t#{session_attached}"


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc)


def run(argv):
    """Return stdout, or None when the command fails (a dead or foreign server)."""
    try:
        r = subprocess.run(argv, capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout if r.returncode == 0 else None


# ── discovery ──────────────────────────────────────────────────────────────────

def discover_sockets():
    """Every listening tmux server socket of this user: `ss` first, the tmux socket dir as fallback."""
    found = []
    out = run(["ss", "-xlpH"])
    if out:
        for line in out.splitlines():
            if '"tmux' not in line:
                continue
            for field in line.split():
                if field.startswith("/") and os.path.exists(field):
                    found.append(field)
                    break
    tmpdir = os.environ.get("TMUX_TMPDIR", "/tmp")
    for path in sorted(glob.glob(os.path.join(tmpdir, "tmux-%d" % os.getuid(), "*"))):
        if path not in found:
            found.append(path)
    return found


def server_name(path):
    return os.path.basename(path)


def list_sessions(sock):
    out = run(["tmux", "-S", sock, "list-sessions", "-F", SESSION_FMT])
    if out is None:
        return None
    rows = []
    for line in out.splitlines():
        sid, name, group, windows, attached = (line.split("\t") + [""] * 5)[:5]
        rows.append({"session_id": sid, "session_name": name, "session_group": group,
                     "windows": windows, "attached": attached})
    return rows


def parse_panes(text):
    rows = []
    for line in text.splitlines():
        parts = line.split("\t")
        if len(parts) < len(PANE_KEYS):
            continue
        rows.append(dict(zip(PANE_KEYS, parts)))
    return rows


def dedupe_panes(rows):
    """Grouped sessions repeat every pane. Keep one row per pane id, preferring the group's
    base session (session name equals group name), else the lowest session id; count the views."""
    def sid_num(r):
        try:
            return int(r["session_id"].lstrip("$"))
        except ValueError:
            return 1 << 30

    best, views = {}, {}
    for r in rows:
        pid = r["pane_id"]
        views[pid] = views.get(pid, 0) + 1
        cur = best.get(pid)
        base = bool(r["session_group"]) and r["session_name"] == r["session_group"]
        if cur is None:
            best[pid] = r
            continue
        cur_base = bool(cur["session_group"]) and cur["session_name"] == cur["session_group"]
        if (base and not cur_base) or (base == cur_base and sid_num(r) < sid_num(cur)):
            best[pid] = r
    out = []
    for pid, r in best.items():
        r = dict(r)
        r["views"] = views[pid]
        out.append(r)
    return sorted(out, key=lambda r: int(r["pane_id"].lstrip("%") or 0))


def classify(row):
    cmd = row["cmd"]
    if cmd in ("claude", "codex"):
        return cmd
    if VERSION_CMD.match(cmd):
        return "claude" if "claude" in proc_tree_args(row["pid"]) else "other"
    if cmd in SHELLS:
        return "shell"
    return "other"


def proc_tree_args(pid):
    """Command lines of a pane's process and its children (Linux /proc)."""
    args = []
    try:
        with open("/proc/%s/cmdline" % pid, "rb") as f:
            args.append(f.read().replace(b"\0", b" ").decode(errors="replace"))
        out = run(["ps", "--ppid", str(pid), "-o", "args="]) or ""
        args.append(out)
    except OSError:
        pass
    return " ".join(args)


BORDER = re.compile(r"^[─━]{10,}")


def is_border(row):
    """A Claude box edge: starts with a run of box-drawing dashes and is mostly dashes
    (the top edge may carry a short label such as the session name)."""
    s = row.strip()
    return bool(BORDER.match(s)) and sum(ch in "─━" for ch in s) >= 0.8 * len(s)
CTX = re.compile(r"(?:ctx|Context) (\d+)% left")


CODEX_HINT = re.compile(r"for shortcuts|to interrupt|for agents")


def footer_region(rows, cursor_y, cli):
    """The status rows below the live input, or None when input and footer cannot be told apart.

    Claude: the caret must sit inside the box made by the last two border rows on screen; the
    footer is everything after the last border.
    Codex: the caret must sit on the `›` prompt row, the input must be that one row, then one blank
    row, then one unbroken block of rows ending in Codex's hint row (`? for shortcuts` …). A draft
    that wraps or spans rows makes the identity unknown rather than risking a pasted footer."""
    if cursor_y is None or cursor_y < 0 or cursor_y >= len(rows):
        return None
    if cli == "claude":
        borders = [i for i, r in enumerate(rows) if is_border(r)]
        if len(borders) < 2 or not borders[-2] < cursor_y < borders[-1]:
            return None
        below = rows[borders[-1] + 1:]
    else:
        if not rows[cursor_y].lstrip().startswith("›"):
            return None
        rest = rows[cursor_y + 1:]
        if not rest or rest[0].strip():
            return None                      # a second input row: wrapped or multi-row draft
        block = rest[1:]
        while block and not block[-1].strip():
            block = block[:-1]
        if not block or any(not r.strip() for r in block) or not CODEX_HINT.search(block[-1]):
            return None
        below = block
    region = [r.strip() for r in below if r.strip()]
    return region if any(CTX.search(r) for r in region) else None


def pick_identity(joined):
    """The one id in the footer: full UUIDs and truncated prefixes are weighed together.
    Any two that cannot be the same id make it unknown."""
    full = set(UUID.findall(joined))
    prefixes = set(m.group(0) for m in UUID_PREFIX.finditer(joined))
    if len(full) > 1:
        return ""
    if full:
        f = next(iter(full))
        return f if all(f.startswith(p) for p in prefixes) else ""
    if not prefixes:
        return ""
    longest = max(prefixes, key=len)
    return longest + "…" if all(longest.startswith(p) for p in prefixes) else ""


def parse_footer(rows, cursor_y=None, cli="codex"):
    """Model, session/thread name, native id and context from the footer region only.
    A wrapped UUID is rejoined; a truncated Claude id is kept as a prefix ending in '…'.
    No located footer, or conflicting ids in it: everything stays unknown."""
    if isinstance(rows, str):
        rows = rows.split("\n")
    info = {"native": "", "name": "", "model": "", "ctx": ""}
    region = footer_region(rows, cursor_y, cli)
    if not region:
        return info
    joined = re.sub(r"-\s+(?=[0-9a-f])", "-", " ".join(region))
    c = CTX.search(joined)
    if c:
        info["ctx"] = c.group(1) + "% left"
    info["native"] = pick_identity(joined)
    if info["native"]:
        key = info["native"].rstrip("…")[:13]
        tokens = [x.strip() for x in re.split(r"\s[·.]\s", joined)]
        for i, x in enumerate(tokens):
            if key in x and i > 0:
                info["name"] = tokens[i - 1]
                info["model"] = tokens[0]
                break
    return info


def footer(sock, pane):
    """Visible screen rows (unjoined, so row numbers match) and the caret row."""
    def caret():
        cur = run(["tmux", "-S", sock, "display", "-p", "-t", pane, "#{cursor_y}"])
        try:
            return int(cur.strip()) if cur else None
        except ValueError:
            return None
    before = caret()
    text = run(["tmux", "-S", sock, "capture-pane", "-p", "-t", pane]) or ""
    after = caret()
    # capture and caret are separate tmux calls: if the caret moved in between, the pair is not one observation
    return text.split("\n"), (before if before == after else None)


# ── list ───────────────────────────────────────────────────────────────────────

def clean(v):
    return str(v).replace("|", "/").replace("\n", " ").strip()


def home_short(path):
    home = os.path.expanduser("~")
    return "~" + path[len(home):] if path.startswith(home) else path


def pane_line(server, r):
    fields = [
        ("server", server["name"]), ("socket", server["path"]), ("observed", r.get("observed", "")),
        ("session", r["session_name"]),
        ("window", "%s %s %s" % (r["window_index"], r["window_name"], r["window_id"])),
        ("cli", r["cli"]), ("name", r.get("name", "")), ("native", r.get("native", "")),
        ("model", r.get("model", "")), ("ctx", r.get("ctx", "")),
        ("cwd", home_short(r["cwd"])), ("title", r["title"]), ("views", r["views"]),
    ]
    body = " | ".join("%s=%s" % (k, clean(v)) for k, v in fields if v not in ("", None))
    return "- [ ] %s | %s" % (r["pane_id"], body)


def collect(sockets):
    servers = []
    for sock in sockets:
        sessions = list_sessions(sock)
        if sessions is None:
            servers.append({"path": sock, "name": server_name(sock), "alive": False})
            continue
        raw = run(["tmux", "-S", sock, "list-panes", "-a", "-F", PANE_FMT])
        if raw is None:
            servers.append({"path": sock, "name": server_name(sock), "alive": "partial: list-panes failed",
                            "sessions": sessions, "panes": []})
            continue
        panes = dedupe_panes(parse_panes(raw))
        for r in panes:
            r["cli"] = classify(r)
            r["observed"] = now_utc().strftime("%Y-%m-%dT%H:%M:%SZ")
            if r["cli"] in ("claude", "codex") and r["dead"] != "1":
                rows, cursor_y = footer(sock, r["pane_id"])
                r.update(parse_footer(rows, cursor_y, r["cli"]))
        servers.append({"path": sock, "name": server_name(sock), "alive": True,
                        "sessions": sessions, "panes": panes})
    return servers


def render_checklist(servers, host, stamp):
    out = [
        "# Roster input — %s — %s" % (host, stamp),
        "",
        "`made by toolbox/roster-input/roster_input.py list · read-only · every value is a hint observed at %s`" % stamp,
        "",
        "Tick `[x]` on the panes that belong in the roster, save, then run:",
        "`python3 ~/unikuklatrix/nablarva/toolbox/roster-input/roster_input.py export <this file>`.",
        "Keep each pane line on one line; edit nothing but the box.",
        "",
        "## Servers",
        "",
        "Found by `ss -xlp` (tmux servers of this user, any socket path) and the `/tmp/tmux-<uid>/` folder.",
        "A server neither of them shows is not listed; `no` or `partial` below means that inventory is incomplete.",
        "",
        "| server | socket | alive | sessions | panes (deduplicated) |",
        "|---|---|---|---|---|",
    ]
    for s in servers:
        out.append("| %s | `%s` | %s | %s | %s |" % (
            s["name"], s["path"], "yes" if s["alive"] is True else ("no" if not s["alive"] else s["alive"]),
            len(s.get("sessions", [])), len(s.get("panes", []))))
    for s in servers:
        if s["alive"] is not True:
            continue
        out += ["", "## Server `%s`" % s["name"], "", "### Sessions", "",
                "| id | name | group | windows | attached |", "|---|---|---|---|---|"]
        for x in s["sessions"]:
            out.append("| %s | %s | %s | %s | %s |" % (
                x["session_id"], clean(x["session_name"]), clean(x["session_group"]) or "—",
                x["windows"], x["attached"]))
        agents = [r for r in s["panes"] if r["cli"] in ("claude", "codex")]
        others = [r for r in s["panes"] if r["cli"] not in ("claude", "codex")]
        out += ["", "### Agent panes (Claude, Codex)", ""]
        out += [pane_line(s, r) for r in agents] or ["(none)"]
        out += ["", "### Other panes (shells and programs)", ""]
        out += [pane_line(s, r) for r in others] or ["(none)"]
    out.append("")
    return "\n".join(out)


def render_terminal(servers):
    """A compact live table for the terminal: servers, then one row per pane, agents first."""
    out = []
    for s in servers:
        state = "ok" if s["alive"] is True else ("no answer" if not s["alive"] else s["alive"])
        out.append("== server %s (%s) · %s · %d sessions · %d panes" % (
            s["name"], s["path"], state, len(s.get("sessions", [])), len(s.get("panes", []))))
        rows = sorted(s.get("panes", []), key=lambda r: (r["cli"] not in AGENT_CLIS, int(r["pane_id"].lstrip("%") or 0)))
        for r in rows:
            out.append("  %-5s %-7s %-22s %-24s %-18s %s" % (
                r["pane_id"], r["cli"], clip(r["session_name"], 22),
                clip("%s %s" % (r["window_index"], r["window_name"]), 24),
                clip(r.get("name", ""), 18), r.get("native", "")))
    return "\n".join(out)


AGENT_CLIS = ("claude", "codex")


def clip(v, n):
    v = str(v)
    return v if len(v) <= n else v[: n - 1] + "…"


# ── export ─────────────────────────────────────────────────────────────────────

LINE = re.compile(r"^- \[([ xX])\] (%\d+) \| (.*)$")


def parse_checklist(text):
    picked, meta = [], {}
    for line in text.splitlines():
        if line.startswith("# Roster input — "):
            meta["title"] = line[2:]
        m = LINE.match(line)
        if not m or m.group(1) == " ":
            continue
        row = {"pane": m.group(2)}
        for part in m.group(3).split(" | "):
            if "=" in part:
                k, v = part.split("=", 1)
                row[k.strip()] = v.strip()
        picked.append(row)
    return picked, meta


HAND_FIELDS = [
    ("role / label", "free word (head, buddy, executor …); a label grants nothing"),
    ("owns · STATUS pen", "artifacts or task owned; exact bed whose STATUS it may replace, or none"),
    ("coordination contact", "who coordinates this seat and resolves dependencies"),
    ("accepts output / integration", "who verifies and accepts; may differ from coordinator and pen"),
    ("assignment pointer", "RUNBOOK part, POINT or card: scope, limits, return destination"),
    ("delegation allowance", "subagents / living recruits, by reference to the grant"),
    ("permitted carrier", "Codex: codex queue --thread <id> · Claude: typed after pane-look · say declared or demonstrated + evidence path"),
    ("availability (dated)", "agreed with whom, when — unchecked means unknown, not unavailable"),
    ("reach demonstrated (dated)", "a real delivery and its evidence path, or none yet"),
    ("ask me for", "current job and domain; born and cleared with the assignment"),
]


def render_substrate(picked, source, stamp, host=""):
    out = [
        "# Roster substrate — exported %s" % stamp,
        "",
        "`exported %s by toolbox/roster-input/roster_input.py from %s · each binding keeps its own observed time; export observes nothing; recheck before any send`" % (stamp, source),
        "",
        "Finish it by hand with `HELPER.md` beside the tool and the roster chapter",
        "`~/reposoma/raw.guides/runbook/res/roster.md`. Point to assignments; do not copy them.",
        "",
        "## Seats at a glance",
        "",
        "| pane | server (socket) | session · window | cli | name | native id | observed | cwd |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in picked:
        out.append("| %s | %s (`%s`) | %s · %s | %s | %s | %s | %s | %s |" % (
            r["pane"], r.get("server", ""), r.get("socket", "?"), r.get("session", ""), r.get("window", ""),
            r.get("cli", ""), r.get("name", ""), r.get("native", ""), r.get("observed", "unknown"), r.get("cwd", "")))
    for r in picked:
        label = r.get("name") or r.get("window", r["pane"])
        out += ["", "## %s — %s" % (label, r["pane"]), "",
                "**Observed binding (hint, observed %s by roster_input list):** host `%s` · server `%s` · socket `%s` · session `%s` · window `%s` · pane `%s` · cli `%s` · native `%s` · model `%s` · %s · cwd `%s`" % (
                    r.get("observed", "at an unknown time"), host or "unknown", r.get("server", ""), r.get("socket", "?"), r.get("session", ""), r.get("window", ""), r["pane"], r.get("cli", ""),
                    r.get("native", "") or "unknown", r.get("model", "") or "unknown", r.get("ctx", "") or "ctx unknown",
                    r.get("cwd", "")),
                ""]
        out += ["- **%s:** <!-- %s -->" % (k, hint) for k, hint in HAND_FIELDS]
    out.append("")
    return "\n".join(out)


# ── output folder ──────────────────────────────────────────────────────────────

FALLBACK = os.path.expanduser("~/.cache/nablarva/roster-input")


def resolve_out(explicit, start=None, bed=False):
    """--out wins. --bed: inside a session bed (.dev/session/<bed>/…) write to <bed>/raw/ (beds go to a
    PUBLIC repo — thread ids, titles and folders become public). Default and fallback: the private
    ~/.cache/nablarva/roster-input/."""
    if explicit:
        return os.path.abspath(os.path.expanduser(explicit))
    if not bed:
        return FALLBACK
    path = os.path.abspath(start or os.getcwd())
    parts = path.split(os.sep)
    for i in range(len(parts) - 2):
        if parts[i] == ".dev" and parts[i + 1] == "session" and i + 2 < len(parts):
            bed = os.sep.join(parts[: i + 3])
            if os.path.isdir(bed) and not parts[i + 2].endswith(".md"):
                return os.path.join(bed, "raw")
    return FALLBACK


def write(dirpath, name, text):
    path = os.path.join(dirpath, name)
    try:
        os.makedirs(dirpath, mode=0o700, exist_ok=True)
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
    except FileExistsError:
        raise SystemExit("refusing to overwrite or follow an existing entry: %s" % path)
    except OSError as e:
        raise SystemExit("cannot write %s: %s" % (path, e.strerror))
    with os.fdopen(fd, "w") as f:
        f.write(text)
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    lp = sub.add_parser("list", help="write a checklist of every tmux server, session and pane")
    lp.add_argument("--out", help="output folder (default: private ~/.cache/nablarva/roster-input)")
    lp.add_argument("--bed", action="store_true", help="write into the current bed's raw/ (public repo!), else the private default")
    lp.add_argument("--socket", action="append", help="list only this tmux socket (repeatable)")
    lp.add_argument("--print", action="store_true", help="print the whole checklist to the terminal, write no file")
    lp.add_argument("--quiet", action="store_true", help="no live table, only the file path")
    ep = sub.add_parser("export", help="export the ticked panes as a roster substrate")
    ep.add_argument("checklist")
    ep.add_argument("--out", help="output folder (default: the checklist's folder)")
    a = ap.parse_args(argv)

    host = socket.gethostname()
    stamp = now_utc().strftime("%Y%m%dT%H%M%SZ")
    if a.cmd == "list":
        sockets = a.socket or discover_sockets()
        if not sockets:
            print("no tmux server found", file=sys.stderr)
            return 3
        servers = collect(sockets)
        text = render_checklist(servers, host, now_utc().strftime("%Y-%m-%dT%H:%M:%SZ"))
        if a.print:
            print(text)
            return 5 if any(s["alive"] is not True for s in servers) else 0
        if not a.quiet:
            print(render_terminal(servers), file=sys.stderr)   # live view to the terminal; stdout keeps the path
        path = write(resolve_out(a.out, bed=a.bed), "ROSTER-INPUT.%s.%s.md" % (host, stamp), text)
        if any(s["alive"] is not True for s in servers):
            print(path)
            print("incomplete: at least one server did not answer fully (see the Servers table)", file=sys.stderr)
            return 5
    else:
        with open(a.checklist) as f:
            picked, meta = parse_checklist(f.read())
        if not picked:
            print("nothing ticked in %s" % a.checklist, file=sys.stderr)
            return 4
        out = a.out or os.path.dirname(os.path.abspath(a.checklist))
        src_host = meta.get("title", "").split(" — ")[1] if meta.get("title", "").count(" — ") >= 2 else ""
        text = render_substrate(picked, os.path.basename(a.checklist), now_utc().strftime("%Y-%m-%dT%H:%M:%SZ"), src_host)
        path = write(os.path.abspath(os.path.expanduser(out)), "ROSTER-SUBSTRATE.%s.%s.md" % (host, stamp), text)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
