#!/usr/bin/env python3
"""seatrec: bind a seat, set its owned part, read its record. Every write goes through seatrec_write.

    seatrec.py bind <seat> --socket <path> --pane <%id> --cli claude|codex
    seatrec.py state-set <seat> key=value ...
    seatrec.py read <seat> [--expect-gen N] [--json]

Python 3 standard library and the tmux binary. See README.md for fields, unknown words and exit codes.
"""
import argparse
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seatrec_write as w  # noqa: E402

TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9._-]{0,63}\Z")
TIMER_REL_RE = re.compile(r"\+([0-9]{1,6})([ms])\Z")

RUNTIME_PRODUCERS = {"claude": ("statusline", "hook")}  # no runtime producer for codex in this version

EXIT_OK, EXIT_UNKNOWN, EXIT_USAGE, EXIT_REBOUND = 0, 1, 2, 3
GEN_BOUND_PREFIXES = ("binding.", "carrier.")  # state-set keys that require --expect-gen


class BadInput(Exception):
    pass


def die(code, text):
    sys.stderr.write("seatrec: %s\n" % text)
    return code


# ---------------------------------------------------------------- bind

def cmd_bind(a):
    if not w.NAME_RE.match(a.seat):
        return die(EXIT_USAGE, "bad seat name %r" % a.seat)
    if not w.PANE_RE.match(a.pane):
        return die(EXIT_USAGE, "--pane must be a pane id like %%12, got %r" % a.pane)
    sock = os.path.abspath(a.socket)
    ok, out, text = w.tmux(sock, ["display-message", "-p", "-t", a.pane,
                                  "#{pane_id}\t#{pane_pid}\t#{pane_current_command}\t#{pane_dead}"],
                           w.CLI_TMUX_TIMEOUT)
    if not ok:
        return die(EXIT_UNKNOWN, "refused: tmux call failed at display-message: %s" % text)
    parts = out.rstrip("\n").split("\t")
    if len(parts) != 4 or parts[0] != a.pane:
        return die(EXIT_UNKNOWN, "refused: no pane %s on %s" % (a.pane, sock))
    if parts[3] != "0":
        return die(EXIT_UNKNOWN, "refused: pane dead: pane %s is kept by remain-on-exit; respawn it first"
                   % a.pane)
    try:
        pane_pid = int(parts[1])
    except ValueError:
        return die(EXIT_UNKNOWN, "refused: tmux gave no pane_pid for %s" % a.pane)
    if parts[2] == a.cli:
        return die(EXIT_UNKNOWN, "refused: pane %s already runs %s; bind before the CLI starts, then exec it"
                   % (a.pane, a.cli))
    binding = {"host": w.clean_text(os.uname().nodename), "socket": sock, "pane": a.pane,
               "pane_pid": pane_pid, "cli": a.cli}
    try:
        w.ensure_dir()
        with w.SeatLock(a.seat, w.CLI_LOCK_WAIT, create=True):
            gen = w.bind_parts(a.seat, binding)
            ok, _, text = w.tmux(sock, ["set-option", "-p", "-t", a.pane, "@seat_name", a.seat, ";",
                                        "set-option", "-p", "-t", a.pane, "@seat_generation", str(gen)],
                                 w.CLI_TMUX_TIMEOUT)
    except w.Unreadable as e:
        return die(EXIT_USAGE, "nothing written: %s (see README, Recovery)" % e)
    except (w.Refused, OSError) as e:
        return die(EXIT_UNKNOWN, "refused: %s" % e)
    if not ok:
        return die(EXIT_UNKNOWN, "bound %s generation %d in the record, but tmux call failed at set-option: %s"
                   % (a.seat, gen, text))
    print("bound %s generation %d to pane %s (pid %d, %s) on %s" % (a.seat, gen, a.pane, pane_pid, a.cli, sock))
    return EXIT_OK


# ---------------------------------------------------------------- state-set

def _text(v, limit=300):
    if not v or any(not ch.isprintable() for ch in v):
        raise BadInput("empty or carries control characters")
    if len(v) > limit:
        raise BadInput("longer than %d characters" % limit)
    return v


def _token(v):
    if not TOKEN_RE.match(v):
        raise BadInput("not a token (a-z 0-9 . _ -)")
    return v


def _epoch_or_now(v, now):
    if v == "now":
        return int(now)
    if re.match(r"[0-9]{1,12}\Z", v):
        return int(v)
    raise BadInput("not an epoch or 'now'")


def _choice(*allowed):
    def check(v):
        if v not in allowed:
            raise BadInput("not %s" % "|".join(allowed))
        return v
    return check


def _timer_until(v, now):
    m = TIMER_REL_RE.match(v)
    if m:
        return int(now) + int(m.group(1)) * (60 if m.group(2) == "m" else 1)
    if re.match(r"[0-9]{1,12}\Z", v):
        return int(v)
    raise BadInput("not an epoch, +<N>m or +<N>s")


def _native_id(v):
    if not w.NATIVE_ID_RE.match(v):
        raise BadInput("not a native id (0-9 A-Z a-z . _ : -, at most 128)")
    return v


OWNED_KEYS = {
    "binding.native_id": lambda v, now: _native_id(v),
    "binding.checked_at": _epoch_or_now,
    "carrier.kind": lambda v, now: _token(v),
    "carrier.target": lambda v, now: _text(v),
    "carrier.scope": lambda v, now: _text(v),
    "carrier.provenance": lambda v, now: _choice("declared", "demonstrated")(v),
    "carrier.evidence": lambda v, now: _text(v, 1024),
    "carrier.checked_at": _epoch_or_now,
    "caption.job": lambda v, now: _text(v),
    "caption.ask_me_for": lambda v, now: _text(v),
    "caption.assignment": lambda v, now: _text(v, 1024),
    "task": lambda v, now: _text(v),
    "msg_state": lambda v, now: _choice("queued", "accepted", "awaiting-operator", "completed", "unknown")(v),
    "wake_mode": lambda v, now: _choice("reactive", "manual")(v),
    "timer_kind": lambda v, now: _choice("budget", "wake", "none")(v),
    "timer_until": _timer_until,
    "deferral": lambda v, now: _text(v, 1024),
}


def parse_pairs(pairs, now):
    if not pairs:
        raise BadInput("nothing to set: give key=value pairs")
    values = {}
    for p in pairs:
        if "=" not in p:
            raise BadInput("not key=value: %r" % p)
        k, v = p.split("=", 1)
        if k not in OWNED_KEYS:
            raise BadInput("unknown key %r (settable: %s)" % (k, " ".join(OWNED_KEYS)))
        try:
            values[k] = OWNED_KEYS[k](v, now)
        except BadInput as e:
            raise BadInput("%s: %r %s" % (k, v, e))
    if "carrier.evidence" in values and values["carrier.evidence"].startswith("-"):
        raise BadInput("carrier.evidence: not a path")
    return values


def own_seat_check(seat):
    """Refuse when the caller's own pane carries @seat_name == seat. Fails closed when the look fails."""
    sock, pane = w.tmux_env()
    if sock is None:
        return None
    try:
        name, _ = w.pane_seat(sock, pane, w.CLI_TMUX_TIMEOUT)
    except w.Refused as e:
        return "cannot check the caller's own pane (%s)" % e
    if name == seat:
        return "the caller's own pane is seat %s; a seat never writes its own owned part" % seat
    return None


def cmd_state_set(a):
    if not w.NAME_RE.match(a.seat):
        return die(EXIT_USAGE, "bad seat name %r" % a.seat)
    now = time.time()
    try:
        values = parse_pairs(a.pairs, now)
    except BadInput as e:
        return die(EXIT_USAGE, "nothing written: %s" % e)
    if a.expect_gen is None and any(k.startswith(GEN_BOUND_PREFIXES) for k in values):
        return die(EXIT_USAGE, "nothing written: binding.* and carrier.* keys need --expect-gen N "
                               "(they belong to one incarnation)")
    if any(k.startswith("carrier.") for k in values) and "carrier.checked_at" not in values:
        return die(EXIT_USAGE, "nothing written: carrier.* keys need carrier.checked_at in the same call")
    why = own_seat_check(a.seat)
    if why:
        return die(EXIT_UNKNOWN, "refused: %s" % why)
    try:
        ow = w.owned_set(a.seat, values, now=now, expect_gen=a.expect_gen)
    except w.Rebound as e:
        return die(EXIT_REBOUND, "refused, nothing written: rebound: %s" % e)
    except w.Unreadable as e:
        return die(EXIT_USAGE, "nothing written: %s (see README, Recovery)" % e)
    except (w.Refused, OSError) as e:
        return die(EXIT_UNKNOWN, "refused: %s" % e)
    print("state-set %s generation %s: %s" % (a.seat, ow.get("generation"),
                                              " ".join("%s=%s" % kv for kv in values.items())))
    return EXIT_OK


# ---------------------------------------------------------------- read

def load(seat, wait=2.0):
    """Both parts under a shared lock, so a bind in progress is never seen half-done."""
    rt_path, ow_path = w.part_path(seat, "runtime"), w.part_path(seat, "owned")
    try:
        with w.SeatLock(seat, wait, shared=True):
            return w.read_part(rt_path), w.read_part(ow_path)
    except w.Refused as e:
        if "no lock file" not in str(e):
            raise
        return w.read_part(rt_path), w.read_part(ow_path)


def fval(part, key):
    f = (part or {}).get("fields", {}).get(key)
    return f.get("value") if isinstance(f, dict) else None


def check_process(seat, gen, sock, pane, pane_pid, cli, unknowns):
    """Liveness from the process: the pane exists on the recorded server and runs the recorded CLI."""
    proc = {"socket": sock, "pane": pane, "live": False}
    if not sock or not pane:
        unknowns.append(("pane absent", "the record names no socket and pane"))
        return proc
    ok, out, text = w.tmux(sock, ["list-panes", "-a", "-F",
                                  "#{pane_id}\t#{pane_pid}\t#{pane_current_command}\t#{@seat_name}\t"
                                  "#{@seat_generation}\t#{pane_dead}"], w.CLI_TMUX_TIMEOUT)
    if not ok:
        unknowns.append(("tmux call failed", "stage list-panes on %s: %s" % (sock, text)))
        proc["failed"] = {"stage": "list-panes", "text": text}
        return proc
    row = None
    for line in out.splitlines():
        cols = line.split("\t")
        # Real tmux gives 6 columns (the last is pane_dead); any other row is not this pane.
        if len(cols) == 6 and cols[0] == pane:
            row = cols
    if row is None:
        unknowns.append(("pane absent", "no pane %s on %s" % (pane, sock)))
        return proc
    proc.update(pid=row[1], command=row[2], seat_name=row[3], seat_generation=row[4])
    if len(row) == 6 and row[5] != "0":
        proc["dead"] = True
        unknowns.append(("pane absent", "pane dead: pane %s on %s is kept by remain-on-exit" % (pane, sock)))
        return proc
    if pane_pid is not None and row[1] != str(pane_pid):
        unknowns.append(("pane absent", "pane %s now has pid %s, bound pid %s" % (pane, row[1], pane_pid)))
        return proc
    live = True
    if row[2] != cli:
        unknowns.append(("pane absent", "pane %s runs %r, not %r" % (pane, row[2], cli)))
        live = False
    if not row[3]:
        unknowns.append(("unnamed", "pane %s carries no @seat_name" % pane))
    elif row[3] != seat:
        unknowns.append(("pane absent", "pane %s carries @seat_name %r" % (pane, row[3])))
        live = False
    elif row[4] != str(gen):
        unknowns.append(("rebound", "pane %s carries generation %s, the record %s" % (pane, row[4], gen)))
    proc["live"] = live
    return proc


def evaluate(seat, expect_gen=None, now=None):
    now = time.time() if now is None else now
    rt, ow = load(seat)
    unknowns = []
    report = {"seat": seat, "checked_at": round(now, 3), "unknowns": unknowns, "fields": {}, "producers": {}}
    if rt is None and ow is None:
        unknowns.append(("unnamed", "no record named %s in %s" % (seat, w.state_dir())))
        unknowns.append(("identity unconfirmed", "no owned part (no record at all)"))
        return report
    if rt is not None and fval(ow, "binding.cli") not in (None,) + tuple(RUNTIME_PRODUCERS):
        rt = None  # a CLI with no runtime producer: the record is the owned part only (§8); a leftover is not current
    head = rt or ow
    gen = head.get("generation")
    report.update(generation=gen, bound_at=head.get("bound_at"), prev_generation=head.get("prev_generation"),
                  retired_at=head.get("retired_at"), record="runtime" if rt else "owned")
    if rt and ow and rt.get("generation") != ow.get("generation"):
        unknowns.append(("rebound", "runtime part generation %s, owned part %s"
                         % (rt.get("generation"), ow.get("generation"))))

    cli = (rt or {}).get("cli") or fval(ow, "binding.cli")
    sock = fval(rt, "socket") or fval(ow, "binding.socket")
    pane = fval(rt, "pane") or fval(ow, "binding.pane")
    pane_pid = (rt or {}).get("pane_pid", fval(ow, "binding.pane_pid"))
    report["cli"] = cli
    report["process"] = check_process(seat, gen, sock, pane, pane_pid, cli, unknowns)

    if expect_gen is not None and expect_gen != gen:
        unknowns.append(("rebound", "expected generation %s, the record is at %s" % (expect_gen, gen)))

    # runtime fields, fresh only within their own producer's declared refresh
    producers = (rt or {}).get("producers") or {}
    for name, p in producers.items():
        report["producers"][name] = dict(p, age=round(now - p.get("at", now), 3))
    stale = {}
    for key, f in sorted((rt or {}).get("fields", {}).items()):
        producer = str(f.get("source", "")).split(":", 1)[0]
        refresh = producers.get(producer, {}).get("refresh")
        age = now - f.get("at", 0)
        status = "fresh"
        if isinstance(refresh, (int, float)) and not isinstance(refresh, bool) and age > refresh:
            status = "glue silent"
            stale.setdefault(producer, []).append(key)
        elif refresh == "event":
            status = "event"
        report["fields"][key] = dict(f, part="runtime", age=round(age, 3), producer=producer, status=status)
    for key, f in sorted((ow or {}).get("fields", {}).items()):
        report["fields"]["owned:" + key] = dict(f, part="owned", age=round(now - f.get("at", 0), 3),
                                                producer="owned", status="owned")

    if cli not in RUNTIME_PRODUCERS:
        unknowns.append(("runtime unavailable", "no runtime producer for %s in this version" % (cli or "an unknown CLI")))
    elif rt is None:
        unknowns.append(("glue silent", "no runtime part"))
    elif not producers:
        unknowns.append(("glue silent", "no publication in generation %s" % gen))
    for producer, keys in sorted(stale.items()):
        unknowns.append(("glue silent", "%s past its declared refresh %ss: %s"
                         % (producer, producers[producer].get("refresh"), ", ".join(keys))))

    # identity
    why = None
    pinned, checked = fval(rt, "native_id"), fval(ow, "binding.native_id")
    if ow is None:
        why = "no owned part (a seat with no group)"
    elif not all(fval(ow, "binding." + k) for k in ("socket", "pane", "cli")):
        why = "no checked binding"
    elif (rt or {}).get("identity_conflict"):
        c = rt["identity_conflict"]
        why = "identity_conflict latched: id %s seen %s ago from %s" % (c.get("value"), fmt_age(now - c.get("at", 0)),
                                                                     c.get("source"))
    elif not pinned and not checked:
        why = "no native id pinned or checked"
    elif pinned and checked and pinned != checked:
        why = "pinned native id differs from the checked binding.native_id"
    if why:
        unknowns.append(("identity unconfirmed", why))
    return report


def fmt_age(s):
    s = max(0, int(s))
    if s < 120:
        return "%ds" % s
    if s < 7200:
        return "%dm" % (s // 60)
    return "%dh" % (s // 3600)


def show(v):
    s = json.dumps(v) if not isinstance(v, str) else v
    return "".join(ch if ch.isprintable() else "?" for ch in s)


def render(r):
    now = r["checked_at"]
    lines = []
    if "generation" in r:
        head = "seat %s  generation %s  bound %s ago" % (r["seat"], r["generation"],
                                                        fmt_age(now - (r.get("bound_at") or now)))
        if r.get("prev_generation"):
            head += "  (prev %s retired %s ago)" % (r["prev_generation"], fmt_age(now - (r.get("retired_at") or now)))
        lines.append(head)
        p = r.get("process", {})
        if p.get("command") is not None:
            lines.append("process   pane %s on %s runs %s, pid %s%s" % (
                show(p["pane"]), show(p["socket"]), show(p["command"]), p["pid"],
                "" if p.get("live") else "  (not the recorded %s)" % r.get("cli")))
        else:
            lines.append("process   not found (see unknown)")
    else:
        lines.append("seat %s  no record" % r["seat"])
    for key, f in r["fields"].items():
        mark = "  glue silent" if f["status"] == "glue silent" else ""
        lines.append("%-7s   %-22s %-40s %6s  %s%s" % (f["part"], key.split(":", 1)[-1], show(f["value"])[:40],
                                                    fmt_age(f["age"]), show(f.get("source")), mark))
    if r["producers"]:
        seen = " · ".join("%s %s ago (declared refresh %s)" % (n, fmt_age(p["age"]),
                                                              "%ss" % p["refresh"] if p["refresh"] != "event"
                                                              else "event")
                          for n, p in sorted(r["producers"].items()))
        lines.append("last seen %s" % seen)
    for word, detail in r["unknowns"]:
        lines.append("unknown   %s: %s" % (word, show(detail)))
    return "\n".join(lines)


def exit_code(r):
    words = [u[0] for u in r["unknowns"]]
    if "rebound" in words:
        return EXIT_REBOUND
    return EXIT_UNKNOWN if words else EXIT_OK


def cmd_read(a):
    if not w.NAME_RE.match(a.seat):
        return die(EXIT_USAGE, "bad seat name %r" % a.seat)
    try:
        r = evaluate(a.seat, a.expect_gen)
    except (w.Refused, OSError, ValueError, TypeError, AttributeError) as e:
        return die(EXIT_USAGE, "cannot read %s: %s" % (a.seat, e))
    if a.json:
        out = dict(r, unknowns=[{"word": u, "detail": d} for u, d in r["unknowns"]])
        print(json.dumps(out, indent=2, sort_keys=True))
    else:
        print(render(r))
    return exit_code(r)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="seatrec.py", description="The seat record: bind, state-set, read.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bind", help="start a new generation for a seat on a pane (before its CLI starts)")
    b.add_argument("seat")
    b.add_argument("--socket", required=True)
    b.add_argument("--pane", required=True)
    b.add_argument("--cli", required=True, choices=w.CLIS)
    s = sub.add_parser("state-set", help="set fields of the owned part (the roster maintainer's write)")
    s.add_argument("seat")
    s.add_argument("--expect-gen", type=int,
                   help="refuse (exit 3) unless the owned part is at this generation; required for binding.* "
                        "and carrier.* keys")
    s.add_argument("pairs", nargs="*")
    r = sub.add_parser("read", help="read a seat's record and say which unknown it met")
    r.add_argument("seat")
    r.add_argument("--expect-gen", type=int)
    r.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    return {"bind": cmd_bind, "state-set": cmd_state_set, "read": cmd_read}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
