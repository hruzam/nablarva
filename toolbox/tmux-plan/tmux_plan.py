#!/usr/bin/env python3
"""tmux-plan: write the tmux layout you want as short lines, check it, then apply it.

    tmux_plan.py check PLAN.md            # dry run: strict syntax + live targets, prints the exact tmux commands
    tmux_plan.py apply PLAN.md [--force]  # runs them in order, live [i/N] output, stops at the first failure
    tmux_plan.py tree [SERVER ...]        # the live server → session → window tree

PLAN.md is any Markdown file; only its ```tmux-plan fenced blocks are read (a plain file of plan
lines works too). It creates and removes sessions and windows; it never types into a pane and
never starts an agent. Python 3 standard library plus the tmux binary.
"""
import argparse
import datetime
import hashlib
import os
import re
import shlex
import socket
import subprocess
import sys

NAME = re.compile(r"^[A-Za-z0-9_-]+$")          # no dot, no colon, no space (tmux target separators)
WIN_ID = re.compile(r"^@\d+$")
AGENTS = {"claude", "codex"}
VERSION_CMD = re.compile(r"^\d+\.\d+\.\d+$")
SHELL = "exec zsh -l"
RECEIPTS = os.path.expanduser("~/.cache/nablarva/tmux-plan")


class PlanError(Exception):
    pass


def now():
    return datetime.datetime.now(datetime.timezone.utc)


# ── parse: a small strict grammar ──────────────────────────────────────────────

def plan_lines(text):
    """(line number, text) inside ```tmux-plan blocks, or of the whole text when it has none."""
    blocks, inside, found = [], False, False
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s.startswith("```"):
            if not inside and s[3:].strip() == "tmux-plan":
                inside, found = True, True
                continue
            if inside:
                inside = False
                continue
        if inside:
            blocks.append((n, line))
    if inside:
        raise PlanError("a ```tmux-plan block is not closed")
    source = blocks if found else list(enumerate(text.splitlines(), 1))
    return [(n, line.split("#", 1)[0].strip()) for n, line in source if line.split("#", 1)[0].strip()]


def take_dir(words, n):
    """Strip a trailing `dir PATH`; anything else left over is an error."""
    if "dir" in words:
        i = words.index("dir")
        if i != len(words) - 2:
            raise PlanError("line %d: `dir` takes exactly one path, at the end of the line" % n)
        return words[:i], os.path.expanduser(words[i + 1])
    return words, None


def expect(words, count, n, usage):
    if len(words) != count:
        raise PlanError("line %d: expected `%s`" % (n, usage))


def parse(text):
    """Turn plan lines into steps. Every word must be consumed; unknown words are errors."""
    steps, server, session = [], "default", None
    for n, s in plan_lines(text):
        w = s.split()
        kw = w[0]
        if kw == "server":
            if len(w) == 3 and w[1] == "new":
                server, session = need_name(w[2], n), None
                steps.append({"line": n, "op": "server-new", "server": server})
            else:
                expect(w, 2, n, "server NAME | server new NAME")
                server, session = need_name(w[1], n), None
        elif kw == "session":
            if len(w) >= 2 and w[1] == "new":
                rest, d = take_dir(w[2:], n)
                if len(rest) > 1:
                    raise PlanError("line %d: expected `session new [NAME] [dir PATH]`" % n)
                session = need_name(rest[0], n) if rest else "-"
                steps.append({"line": n, "op": "session-new", "server": server, "session": session, "dir": d})
            else:
                expect(w, 2, n, "session NAME | session new [NAME] [dir PATH]")
                session = need_name(w[1], n)
        elif kw == "window":
            need_session(session, n)
            if len(w) < 2:
                raise PlanError("line %d: window takes new | rename | kill" % n)
            if w[1] == "new":
                rest, d = take_dir(w[2:], n)
                if len(rest) > 1:
                    raise PlanError("line %d: expected `window new [NAME|N|-] [dir PATH]`" % n)
                arg = rest[0] if rest else "-"
                if arg.isdigit():
                    if not 1 <= int(arg) <= 20:
                        raise PlanError("line %d: window new N takes 1..20" % n)
                    names = ["-"] * int(arg)
                else:
                    names = [arg if arg == "-" else need_name(arg, n)]
                for name in names:
                    steps.append({"line": n, "op": "window-new", "server": server, "session": session,
                                  "window": name, "dir": d})
            elif w[1] == "rename":
                expect(w, 4, n, "window rename NAME|@id NEW")
                steps.append({"line": n, "op": "window-rename", "server": server, "session": session,
                              "window": need_target(w[2], n), "new": need_name(w[3], n)})
            elif w[1] == "kill":
                expect(w, 3, n, "window kill NAME|@id")
                steps.append({"line": n, "op": "window-kill", "server": server, "session": session,
                              "window": need_target(w[2], n)})
            else:
                raise PlanError("line %d: window takes new | rename | kill" % n)
        elif kw == "view":
            need_session(session, n)
            if len(w) == 2:
                as_name = None
            elif len(w) == 4 and w[2] == "as":
                as_name = need_name(w[3], n)
            else:
                raise PlanError("line %d: expected `view WINDOW [as NAME]`" % n)
            steps.append({"line": n, "op": "view", "server": server, "session": session,
                          "window": need_target(w[1], n), "as": as_name})
        else:
            raise PlanError("line %d: unknown word %r (server, session, window, view)" % (n, kw))
    views = [i for i, st in enumerate(steps) if st["op"] == "view"]
    if len(views) > 1 or (views and views[0] != len(steps) - 1):
        raise PlanError("at most one view, and it must be the last step (it attaches this terminal)")
    return steps


def need_name(v, n):
    if not NAME.match(v):
        raise PlanError("line %d: name %r: use letters, digits, - and _ only (no dot, colon or space)" % (n, v))
    return v


def need_target(v, n):
    if WIN_ID.match(v) or NAME.match(v):
        return v
    raise PlanError("line %d: window %r: give its name or its @id" % (n, v))


def need_session(session, n):
    if session is None:
        raise PlanError("line %d: name a session first (session NAME or session new NAME)" % n)


# ── live tmux (read-only) ──────────────────────────────────────────────────────

class Tmux:
    def __init__(self, socket_dir=None):
        self.socket_dir = socket_dir or os.path.join(os.environ.get("TMUX_TMPDIR", "/tmp"), "tmux-%d" % os.getuid())

    def sock(self, server):
        return os.path.join(self.socket_dir, server)

    def base(self, server):
        return ["tmux", "-S", self.sock(server)]

    def query(self, server, *args):
        try:
            r = subprocess.run(self.base(server) + list(args), capture_output=True, text=True, timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            return None
        return r.stdout if r.returncode == 0 else None

    def alive(self, server):
        return self.query(server, "list-sessions", "-F", "#{session_name}") is not None

    def sessions(self, server):
        """{session name: group name or ''}; None when the server does not answer."""
        out = self.query(server, "list-sessions", "-F", "#{session_name}\t#{session_group}")
        if out is None:
            return None
        return dict((l.split("\t") + [""])[:2] for l in out.splitlines() if l)

    def memberships(self, server):
        """[(session, @id, window name)] for every session, linked windows included; None when unreadable."""
        out = self.query(server, "list-windows", "-a", "-F", "#{session_name}\t#{window_id}\t#{window_name}")
        if out is None:
            return None
        return [tuple(l.split("\t", 2)) for l in out.splitlines() if l.count("\t") == 2]

    def windows(self, server, session):
        """[(@id, name)] or None when unreadable."""
        out = self.query(server, "list-windows", "-t", "=" + session, "-F", "#{window_id}\t#{window_name}")
        if out is None:
            return None
        return [tuple(l.split("\t", 1)) for l in out.splitlines() if "\t" in l]

    def window_cli(self, server, target):
        """Agent CLIs running in a window (@id or =session:=name): a set (maybe empty), or None when unreadable."""
        out = self.query(server, "list-panes", "-t", target, "-F", "#{pane_current_command}\t#{pane_pid}")
        if out is None:
            return None
        clis = set()
        for line in out.splitlines():
            cmd, _, pid = line.partition("\t")
            if cmd in AGENTS:
                clis.add(cmd)
            elif VERSION_CMD.match(cmd):
                args = proc_args(pid)
                if args is None:
                    return None
                if "claude" in args:
                    clis.add("claude")
        return clis


def proc_args(pid):
    try:
        with open("/proc/%s/cmdline" % pid, "rb") as f:
            own = f.read().replace(b"\0", b" ").decode(errors="replace")
        kids = subprocess.run(["ps", "--ppid", pid, "-o", "args="], capture_output=True, text=True).stdout
        return own + " " + kids
    except (OSError, ValueError):
        return None


# ── model: windows by @id, shared across a session group ───────────────────────

class Model:
    """What the servers will look like as the plan proceeds. Windows are keyed by @id per server and
    shared by every session of a group, so grouped views see one window, not copies."""

    def __init__(self, tm):
        self.tm, self.servers, self.new_servers, self.counter, self.touched = tm, {}, set(), 0, set()

    def server(self, srv, n):
        if srv not in self.servers:
            if srv in self.new_servers:
                self.servers[srv] = {"sessions": {}, "windows": {}, "members": {}}
            else:
                sess = self.tm.sessions(srv)
                rows = self.tm.memberships(srv) if sess is not None else None
                if sess is None or rows is None:
                    raise PlanError("line %d: server %r does not answer (start it with: server new %s)" % (n, srv, srv))
                members, windows = {s: set() for s in sess}, {}
                for s, wid, name in rows:
                    members.setdefault(s, set()).add(wid)
                    windows.setdefault(wid, {"name": name, "new": False})
                self.servers[srv] = {"sessions": sess, "windows": windows, "members": members}
        return self.servers[srv]

    def group_of(self, srv, session):
        s = self.servers[srv]["sessions"]
        g = s.get(session, "")
        return [x for x, gx in s.items() if g and gx == g] or [session]

    def members(self, srv, session, n):
        return self.servers[srv]["members"].setdefault(session, set())

    def holders(self, srv, wid):
        """Every session that shows window @id (group members and plain links alike)."""
        return [s for s, ids in self.servers[srv]["members"].items() if wid in ids]

    def resolve(self, srv, session, target, n):
        """One @id for a name or @id in this session; ambiguous or missing is an error."""
        ids = self.members(srv, session, n)
        wins = self.servers[srv]["windows"]
        if WIN_ID.match(target):
            if target not in ids:
                raise PlanError("line %d: window %s is not in session %s" % (n, target, session))
            return target
        hits = [w for w in ids if wins[w]["name"] == target]
        if not hits:
            raise PlanError("line %d: window %r not found in %s" % (n, target, session))
        if len(hits) > 1:
            raise PlanError("line %d: %d windows are named %r in %s; use the @id" % (n, len(hits), target, session))
        return hits[0]

    def names(self, srv, session, n):
        wins = self.servers[srv]["windows"]
        return {wins[w]["name"] for w in self.members(srv, session, n)}

    def add(self, srv, session, name):
        self.counter += 1
        wid = "@plan%d" % self.counter
        self.servers[srv]["windows"][wid] = {"name": name, "new": True}
        for peer in self.group_of(srv, session):
            self.servers[srv]["members"].setdefault(peer, set()).add(wid)
        return wid

    def remove(self, srv, wid):
        for ids in self.servers[srv]["members"].values():
            ids.discard(wid)
        self.servers[srv]["windows"].pop(wid, None)


# ── check: build the exact commands ────────────────────────────────────────────

def build(steps, tm, force=False):
    """Return (commands, warnings, model). Each command: dict(line, argv, note, guard?). PlanError on any blocker."""
    cmds, warns = [], []
    stamp = now().strftime("%Y%m%dT%H%M%SZ")
    m = Model(tm)
    renamed = {}
    for st in steps:
        n, srv = st["line"], st["server"]
        if st["op"] == "server-new":
            if tm.alive(srv) or os.path.exists(tm.sock(srv)):
                raise PlanError("line %d: server %r already exists" % (n, srv))
            m.new_servers.add(srv)
            warns.append("line %d: new server %r is for test or lab use; seats do not live on a separate test server" % (n, srv))
            continue
        model = m.server(srv, n)
        sname = renamed.get((srv, st["session"]), st["session"])
        m.touched.add((srv, sname if sname != "-" else "s-%s" % stamp))

        if st["op"] == "session-new":
            if sname == "-":
                sname = "s-%s" % stamp
                renamed[(srv, "-")] = sname
            if sname in model["sessions"]:
                raise PlanError("line %d: session %r already exists on %s" % (n, sname, srv))
            if st["dir"] and not os.path.isdir(st["dir"]):
                raise PlanError("line %d: dir %s does not exist" % (n, st["dir"]))
            first = not model["sessions"] and srv in m.new_servers
            argv = tm.base(srv) + ["new-session", "-d", "-s", sname, "-n", "shell"]
            if st["dir"]:
                argv += ["-c", st["dir"]]
            argv.append(SHELL)                       # explicit: never the server's default-command
            note = ("create server %s with session %s" % (srv, sname)) if first else ("new session %s" % sname)
            cmds.append({"line": n, "argv": argv, "note": note})
            model["sessions"][sname] = ""
            model["members"][sname] = set()
            m.add(srv, sname, "shell")
            continue

        if sname not in model["sessions"]:
            raise PlanError("line %d: session %r not found on %s" % (n, sname, srv))

        if st["op"] == "window-new":
            taken = m.names(srv, sname, n)
            name = st["window"]
            if name == "-":
                i = 1
                while "%s-w%d" % (sname, i) in taken:
                    i += 1
                name = "%s-w%d" % (sname, i)
            if name in taken:
                raise PlanError("line %d: window %r already exists in %s" % (n, name, sname))
            if st["dir"] and not os.path.isdir(st["dir"]):
                raise PlanError("line %d: dir %s does not exist" % (n, st["dir"]))
            argv = tm.base(srv) + ["new-window", "-d", "-t", "=%s:" % sname, "-n", name]
            if st["dir"]:
                argv += ["-c", st["dir"]]
            argv.append(SHELL)
            cmds.append({"line": n, "argv": argv, "note": "new window %s in %s" % (name, sname)})
            m.add(srv, sname, name)
            continue

        wid = m.resolve(srv, sname, st["window"], n)
        win = model["windows"][wid]
        live_target = wid if not win["new"] else "=%s:=%s" % (sname, win["name"])
        guard = None
        if st["op"] in ("window-rename", "window-kill"):
            holders = m.holders(srv, wid)
            group = set(m.group_of(srv, sname))
            outside = [h for h in holders if h not in group]
            if outside:
                raise PlanError("line %d: window %s (%s) is also linked into %s; changing linked windows is not "
                                "supported — unlink it by hand first" % (n, wid, win["name"], ", ".join(sorted(outside))))
            guard = {"server": srv, "target": live_target, "force": force}
        if st["op"] in ("window-rename", "window-kill") and not win["new"]:
            clis = tm.window_cli(srv, wid)
            if clis is None:
                raise PlanError("line %d: cannot read the panes of window %s (%s); refusing to change it"
                                % (n, wid, win["name"]))
            if clis and not force:
                what = "keeps its name" if st["op"] == "window-rename" else "is not killed"
                raise PlanError("line %d: window %s (%s) runs %s; a started seat %s "
                                "(use --force if you mean it)" % (n, wid, win["name"], "/".join(sorted(clis)), what))
            if clis:
                warns.append("line %d: --force on window %s (%s), which runs %s" % (n, wid, win["name"], "/".join(sorted(clis))))

        if st["op"] == "window-rename":
            if st["new"] in m.names(srv, sname, n):
                raise PlanError("line %d: window %r already exists in %s" % (n, st["new"], sname))
            cmds.append({"line": n, "argv": tm.base(srv) + ["rename-window", "-t", live_target, st["new"]],
                         "note": "rename %s (%s) → %s" % (win["name"], wid, st["new"]), "guard": guard})
            win["name"] = st["new"]
        elif st["op"] == "window-kill":
            ending = [s for s in m.holders(srv, wid) if len(m.members(srv, s, n)) == 1]
            if ending:
                raise PlanError("line %d: %s is the last window of %s; killing it would end that session"
                                % (n, win["name"], ", ".join(sorted(ending))))
            cmds.append({"line": n, "argv": tm.base(srv) + ["kill-window", "-t", live_target],
                         "note": "kill window %s (%s) in %s" % (win["name"], wid, sname), "guard": guard})
            m.remove(srv, wid)
        elif st["op"] == "view":
            view = st["as"] or "view-%s-%s" % (sname, stamp)
            if view in model["sessions"]:
                raise PlanError("line %d: session %r already exists on %s" % (n, view, srv))
            # A grouped view (HELP: new-session -t … ; select-window). Created detached, so destroy-unattached
            # is set together with the attach; set earlier, tmux removes the view at once.
            sel = wid if not win["new"] else "=" + win["name"]
            cmds.append({"line": n, "argv": tm.base(srv) + ["new-session", "-d", "-t", "=" + sname, "-s", view],
                         "note": "grouped view %s of %s" % (view, sname)})
            cmds.append({"line": n, "argv": tm.base(srv) + ["select-window", "-t", "=%s:%s" % (view, sel)],
                         "note": "select %s in the view" % win["name"]})
            cmds.append({"line": n, "argv": tm.base(srv) + ["attach-session", "-t", "=" + view, ";",
                                                         "set-option", "-t", view, "destroy-unattached", "on"],
                         "note": "attach this terminal; the view disappears when it detaches", "attach": True})
    return cmds, warns, m


# ── output: commands, planned tree, live tree ──────────────────────────────────

def show(cmds, warns):
    lines = ["%2d. (line %d) %s\n    %s" % (i, c["line"], c["note"], " ".join(shlex.quote(a) for a in c["argv"]))
             for i, c in enumerate(cmds, 1)]
    lines += ["warning: " + w for w in warns]
    return "\n".join(lines) if lines else "(nothing to do)"


def planned_tree(m):
    """The servers the plan touches, as they will be: + marks what the plan creates."""
    out = []
    for srv, st in m.servers.items():
        out.append("%s%s" % ("+ " if srv in m.new_servers else "", srv))
        shown = set()
        for sess, group in st["sessions"].items():
            key = group or sess
            if (srv, sess) not in m.touched or key in shown:
                continue
            shown.add(key)
            peers = [x for x in m.group_of(srv, sess) if x != sess]
            out.append("└─ %s%s" % (sess, "  (+%d grouped views)" % len(peers) if peers else ""))
            for wid in sorted(st["members"][sess], key=lambda w: (st["windows"][w]["new"], w)):
                w = st["windows"][wid]
                out.append("   └─ %s%s %s" % ("+ " if w["new"] else "", w["name"], "" if w["new"] else wid))
    return "\n".join(out)


def live_tree(tm, servers=None):
    """server → session → window as tmux shows it now; grouped views folded into their base."""
    if not servers:
        servers = sorted(os.listdir(tm.socket_dir)) if os.path.isdir(tm.socket_dir) else []
    out = []
    for srv in servers:
        sess = tm.sessions(srv)
        if sess is None:
            out.append("%s  (no answer)" % srv)
            continue
        out.append(srv)
        seen = {}
        for name, group in sorted(sess.items()):
            seen.setdefault(group or name, []).append(name)
        for key, names in seen.items():
            base = key if key in names else sorted(names)[0]
            extra = len(names) - 1
            out.append("└─ %s%s" % (base, "  (+%d grouped views)" % extra if extra else ""))
            for wid, wname in tm.windows(srv, base) or []:
                out.append("   └─ %s %s" % (wname, wid))
    return "\n".join(out)


# ── apply with a receipt that survives failures ────────────────────────────────

def open_receipt(plan_text, plan_path):
    os.makedirs(RECEIPTS, mode=0o700, exist_ok=True)
    stamp = now().strftime("%Y%m%dT%H%M%SZ")
    base = os.path.join(RECEIPTS, "RECEIPT.%s.%s" % (socket.gethostname(), stamp))
    path, k = base + ".md", 1
    while True:
        try:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
            break
        except FileExistsError:                      # never overwrite: add a counter
            k += 1
            path = "%s-%d.md" % (base, k)
    head = ["# tmux-plan receipt — %s" % stamp, "",
            "plan: `%s` · sha256 `%s`" % (os.path.abspath(plan_path), hashlib.sha256(plan_text.encode()).hexdigest()), ""]
    return path, fd, head


def guard_ok(tm, c):
    """Recheck a destructive step right before it runs: the window is readable and runs no agent."""
    g = c.get("guard")
    if not g:
        return True, ""
    clis = tm.window_cli(g["server"], g["target"])
    if clis is None:
        return False, "cannot read window %s now; not changing it" % g["target"]
    if clis and not g["force"]:
        return False, "window %s now runs %s" % (g["target"], "/".join(sorted(clis)))
    return True, ""


def apply(cmds, plan_text, plan_path, tm):
    """Run in order; stop at the first failure. The receipt is opened before any change and written on
    every exit path, with each step done / failed / refused / not attempted and its exact argv."""
    path, fd, head = open_receipt(plan_text, plan_path)
    status = ["not attempted"] * len(cmds)
    errors = [""] * len(cmds)
    attach = None
    try:
        for i, c in enumerate(cmds):
            if c.get("attach"):
                attach, status[i] = c, "deferred (attach)"
                continue
            ok, why = guard_ok(tm, c)
            if not ok:
                status[i], errors[i] = "refused at apply", why
                print("[%d/%d] STOP  %s  — %s" % (i + 1, len(cmds), c["note"], why), flush=True)
                break
            try:
                r = subprocess.run(c["argv"], capture_output=True, text=True)
                rc, err = r.returncode, (r.stderr or "").strip()
            except OSError as e:
                rc, err = 127, str(e)
            status[i], errors[i] = ("done" if rc == 0 else "failed (exit %d)" % rc), err
            print("[%d/%d] %s  %s%s" % (i + 1, len(cmds), "ok  " if rc == 0 else "FAIL", c["note"],
                                        "  — " + err if err else ""), flush=True)
            if rc != 0:
                break
    except BaseException as e:                       # KeyboardInterrupt included: still write the receipt
        for i, s in enumerate(status):
            if s == "not attempted":
                status[i] = "interrupted (%s)" % type(e).__name__
                break
        raise
    finally:
        out = head + ["| # | plan line | status | argv | stderr |", "|---|---|---|---|---|"]
        for i, c in enumerate(cmds):
            out.append("| %d | %d | %s | `%s` | %s |" % (i + 1, c["line"], status[i],
                       " ".join(shlex.quote(a) for a in c["argv"]).replace("|", "\\|"), errors[i].replace("|", "/")[:200]))
        with os.fdopen(fd, "w") as f:
            f.write("\n".join(out) + "\n")
    failed = [i for i, s in enumerate(status) if s.startswith(("failed", "refused"))]
    return status, attach, failed, path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", choices=["check", "apply", "tree"])
    ap.add_argument("plan", nargs="*", help="PLAN.md for check/apply; server names for tree")
    ap.add_argument("--force", action="store_true", help="allow rename/kill of a window that runs claude or codex")
    ap.add_argument("--socket-dir", help=argparse.SUPPRESS)        # tests: private servers
    a = ap.parse_args(argv)
    tm = Tmux(a.socket_dir)
    if a.mode == "tree":
        print(live_tree(tm, a.plan or None))
        return 0
    if len(a.plan) != 1:
        ap.error("check and apply take exactly one PLAN.md")
    plan = a.plan[0]
    try:
        with open(plan) as f:
            text = f.read()
        cmds, warns, model = build(parse(text), tm, a.force)
    except PlanError as e:
        print("plan error: %s" % e, file=sys.stderr)
        return 2
    if a.mode == "check":
        print(show(cmds, warns))
        print("\nwill look like (+ = created by this plan):\n" + planned_tree(model))
        print("\ncheck only — nothing was run. Apply with: tmux_plan.py apply %s" % shlex.quote(plan))
        return 0
    for w in warns:
        print("warning: " + w)
    status, attach, failed, path = apply(cmds, text, plan, tm)
    print("\nnow (live):\n" + live_tree(tm, list(model.servers)))
    print("\nreceipt: %s" % path)
    if failed:
        i = failed[0]
        print("stopped at step %d (plan line %d): %s" % (i + 1, cmds[i]["line"], status[i]), file=sys.stderr)
        return 6
    if attach:
        cmd = " ".join(map(shlex.quote, attach["argv"]))
        if os.environ.get("TMUX") or not sys.stdout.isatty():
            print("layout done; the view waits unattached. Attach it from a plain terminal:\n  %s" % cmd)
        else:
            os.execvp(attach["argv"][0], attach["argv"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
