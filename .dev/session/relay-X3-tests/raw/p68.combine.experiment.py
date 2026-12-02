#!/usr/bin/env python3
"""POINT 68: four (plus one) ways to combine three hosts' copies of a .majkee-like folder. Synthetic data only.

Builds, in a temporary folder: an origin repo with base commits C1 and C2 of a folder `vault/`, three clones
("home" at C2, "office" at C1, "monitor" at C2), each changed differently in its working tree, with set mtimes.
Then runs each method, checks every planted edit, and prints a table. No network, no real host, no real vault.

    python3 -I -B combine.py            # table + summary
    python3 -I -B combine.py --json     # machine-readable
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HOSTS = ("home", "office", "monitor")
T0 = 1_764_000_000
ENV = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
           GIT_COMMITTER_EMAIL="t@example.invalid", GIT_AUTHOR_DATE="2026-01-01T00:00:00Z",
           GIT_COMMITTER_DATE="2026-01-01T00:00:00Z")


def git(cwd, *args, check=True, data=None):
    done = subprocess.run(["git", *args], cwd=cwd, env=ENV, input=data, capture_output=True)
    if check and done.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {done.stderr.decode(errors='replace')}")
    return done


def text(prefix, n=10):
    return "".join(f"{prefix} line {i}\n" for i in range(1, n + 1)).encode()


def edit(data, line, new):
    rows = data.decode().splitlines(keepends=True)
    rows[line - 1] = new + "\n"
    return "".join(rows).encode()


def blob(tag):
    return bytes([0, 1, 2, 255]) + tag.encode() + bytes(range(256)) * 4


BASE = {
    "a.md": text("a"), "b.md": text("b"), "c.md": text("c"), "d.md": text("d"),
    "del_office.md": text("x"), "del_home.md": text("y"), "gone.md": text("g"), "ren.md": text("r"),
    "img.bin": blob("BASE"), "img2.bin": blob("BASE2"),
}
UPSTREAM_C2 = {"c.md": edit(BASE["c.md"], 5, "UPSTREAM-C2")}


def read_tree(root):
    found = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and ".git" not in path.relative_to(root).parts:
            found[path.relative_to(root).as_posix()] = path.read_bytes()
    return found


def mtimes(root):
    return {p.relative_to(root).as_posix(): p.stat().st_mtime for p in root.rglob("*") if p.is_file()}


def write_tree(root, tree):
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    for name, data in tree.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_bytes(data)


def setmtime(path, when):
    os.utime(path, (when, when))


def build(root, skew=0):
    """Origin with C1, C2; three clones changed differently. skew moves office's clock (seconds)."""
    origin = root / "origin"
    origin.mkdir()
    git(origin, "init", "-q", "-b", "main")
    (origin / "README.md").write_text("not part of the vault\n")
    write_tree(origin / "vault", BASE)
    git(origin, "add", "-A")
    git(origin, "commit", "-q", "-m", "C1")
    c1 = git(origin, "rev-parse", "HEAD").stdout.decode().strip()
    (origin / "vault" / "c.md").write_bytes(UPSTREAM_C2["c.md"])
    git(origin, "commit", "-q", "-am", "C2")
    heads = {"home": "main", "office": c1, "monitor": "main"}
    hosts = {}
    for host in HOSTS:
        clone = root / host
        git(root, "clone", "-q", str(origin), host)
        git(clone, "checkout", "-q", "-B", "work", heads[host])
        hosts[host] = clone
    v = {h: hosts[h] / "vault" for h in HOSTS}
    # unchanged files' mtimes: when each host checked out (office cloned most recently)
    for host, when in (("home", T0 + 10), ("office", T0 + 300 + skew), ("monitor", T0)):
        for path in v[host].rglob("*"):
            setmtime(path, when)

    def change(host, name, data, when):
        path = v[host] / name
        path.write_bytes(data)
        setmtime(path, when + (skew if host == "office" else 0))

    change("home", "a.md", edit(BASE["a.md"], 2, "HOME-EDIT-L2"), T0 + 100)
    change("home", "b.md", edit(BASE["b.md"], 5, "HOME-B5"), T0 + 110)
    change("home", "del_office.md", edit(BASE["del_office.md"], 4, "HOME-DEL-OFFICE"), T0 + 120)
    (v["home"] / "del_home.md").unlink()
    change("home", "img.bin", blob("HOME"), T0 + 130)
    change("home", "ren.md", edit(BASE["ren.md"], 3, "HOME-REN-L3"), T0 + 140)
    change("home", "add_both.md", b"HOME-ADD-BOTH\n", T0 + 150)

    change("office", "a.md", edit(BASE["a.md"], 8, "OFFICE-EDIT-L8"), T0 + 200)
    change("office", "add_office.md", b"OFFICE-ADD\n", T0 + 210)
    (v["office"] / "del_office.md").unlink()
    (v["office"] / "gone.md").unlink()
    change("office", "img.bin", blob("OFFICE"), T0 + 220)
    os.rename(v["office"] / "ren.md", v["office"] / "renamed.md")
    change("office", "d.md", edit(BASE["d.md"], 6, "OFFICE-D6"), T0 + 230)

    change("monitor", "b.md", edit(BASE["b.md"], 5, "MONITOR-B5"), T0 + 250)
    change("monitor", "del_home.md", edit(BASE["del_home.md"], 7, "MONITOR-DEL-HOME"), T0 + 60)
    change("monitor", "img2.bin", blob("MONITOR"), T0 + 70)
    change("monitor", "add_both.md", b"MONITOR-ADD-BOTH\n", T0 + 80)
    change("monitor", "d.md", edit(BASE["d.md"], 6, "MONITOR-D6"), T0 + 90)

    bases = {}
    for host in HOSTS:
        names = git(hosts[host], "ls-tree", "-r", "--name-only", "HEAD", "--", "vault").stdout.decode().split()
        bases[host] = {n[len("vault/"):]: git(hosts[host], "show", f"HEAD:{n}").stdout for n in names}
    return hosts, bases


# ---------------------------------------------------------------- methods

def method_a(root, hosts, bases, order):
    return read_tree(hosts["home"] / "vault"), {}, []


def method_d(root, hosts, bases, order):
    trees = {h: read_tree(hosts[h] / "vault") for h in HOSTS}
    times = {h: mtimes(hosts[h] / "vault") for h in HOSTS}
    result = {}
    for name in sorted(set().union(*trees.values())):
        present = [h for h in HOSTS if name in trees[h]]
        best = max(present, key=lambda h: (times[h][name], -HOSTS.index(h)))
        result[name] = trees[best][name]
    return result, {}, []


def merge_file(ours, base, theirs, scratch, favor=None):
    for name, data in (("ours", ours), ("base", base), ("theirs", theirs)):
        (scratch / name).write_bytes(data)
    args = ["merge-file", "-p", "-L", "home+", "-L", "base", "-L", "other"]
    if favor:
        args.append(favor)
    done = git(scratch, *args, "ours", "base", "theirs", check=False)
    return done.returncode, done.stdout


def renames(base_tree, host_dir, scratch):
    """Git's rename detection on two plain folders (`git diff --no-index -M`): no repo, no index, no objects,
    so the private bytes never enter a Git object store (lock L22')."""
    base_dir = scratch / "rename-base"
    write_tree(base_dir, base_tree)
    done = git(scratch, "diff", "--no-index", "-M", "--name-status", str(base_dir), str(host_dir), check=False)
    shutil.rmtree(base_dir)
    found = {}
    for line in done.stdout.decode().splitlines():
        parts = line.split("\t")
        if parts[0].startswith("R"):
            found[Path(parts[1]).relative_to(base_dir).as_posix()] = Path(parts[2]).relative_to(host_dir).as_posix()
    return found


def method_b(root, hosts, bases, order, detect_renames=False):
    result = read_tree(hosts["home"] / "vault")
    aside, conflicts = {}, []
    scratch = root / "mf"
    scratch.mkdir(exist_ok=True)
    for host in order:
        theirs_tree = read_tree(hosts[host] / "vault")
        base = dict(bases[host])
        if detect_renames:
            for old, new in renames(bases[host], hosts[host] / "vault", scratch).items():
                if old in result and new not in result:
                    result[new] = result.pop(old)              # carry home's file to the new name
                base[new] = base.pop(old)                       # and compare it with the same base
        for name in sorted(set(result) | set(theirs_tree) | set(base)):
            o, t, b = result.get(name), theirs_tree.get(name), base.get(name)
            if t == b or o == t:
                continue
            if o == b:
                if t is None:
                    result.pop(name, None)
                else:
                    result[name] = t
                continue
            if o is None or t is None:
                conflicts.append(f"{name}: {'deleted on home side' if o is None else 'deleted on ' + host} vs edit")
                aside.setdefault(name, []).append((host, t if t is not None else b"<deleted>"))
                continue
            if b"\0" in o + t + (b or b""):
                conflicts.append(f"{name}: binary changed on home side and on {host}")
                aside.setdefault(name, []).append((host, t))
                continue
            code, merged = merge_file(o, b or b"", t, scratch)
            if code == 0:
                result[name] = merged
                continue
            conflicts.append(f"{name}: {code} text conflict(s) with {host}")
            aside.setdefault(name, []).append((host, merged))      # the marked version, both sides visible
            _, result[name] = merge_file(o, b or b"", t, scratch, favor="--ours")
    return result, aside, conflicts


def method_b2(root, hosts, bases, order):
    return method_b(root, hosts, bases, order, detect_renames=True)


def method_c(root, hosts, bases, order):
    for host in HOSTS:
        clone = hosts[host]
        git(clone, "checkout", "-q", "-B", "state")
        git(clone, "add", "-A")
        git(clone, "commit", "-q", "--allow-empty", "-m", f"state {host}")
    merge = root / "merge"
    git(root, "clone", "-q", "-b", "state", str(hosts["home"]), "merge")
    conflicts, stopped = [], []
    for host in order:
        git(merge, "fetch", "-q", str(hosts[host]), f"state:{host}")
        done = git(merge, "merge", "-q", "--no-edit", "-X", "ours", host, check=False)
        if done.returncode:
            status = git(merge, "status", "--porcelain").stdout.decode().splitlines()
            unmerged = [line for line in status if line[:2] in ("DD", "AU", "UD", "UA", "DU", "AA", "UU")]
            stopped.append(host)
            for line in unmerged:
                code, name = line[:2], line[3:]
                conflicts.append(f"{name[len('vault/'):]}: merge stopped ({code}) with {host}")
                if git(merge, "cat-file", "-e", f":2:{name}", check=False).returncode == 0:
                    git(merge, "checkout", "--ours", "--", name)
                    git(merge, "add", "--", name)
                else:
                    git(merge, "rm", "-q", "--", name)
            git(merge, "commit", "-q", "--no-edit")
    result = read_tree(merge / "vault")
    return result, {}, conflicts + ([f"needed a hand resolution after: {', '.join(stopped)}"] if stopped else [])


METHODS = {
    "a home overwrites": method_a,
    "b merge-file per file": method_b,
    "b2 b + Git rename detection": method_b2,
    "c git merge -X ours": method_c,
    "d newest mtime wins": method_d,
}

# ---------------------------------------------------------------- the planted edits

def has(name, marker):
    return lambda r: name in r and marker.encode() in r[name]


EDITS = [
    # id, what, kind (keep = should survive; rule = loses by home-wins, should surface), check
    ("E1", "home edits a.md line 2", "keep", has("a.md", "HOME-EDIT-L2")),
    ("E2", "office edits a.md line 8 (another place)", "keep", has("a.md", "OFFICE-EDIT-L8")),
    ("E3", "home edits b.md line 5", "keep", has("b.md", "HOME-B5")),
    ("E4", "monitor edits b.md line 5 (same place)", "rule", has("b.md", "MONITOR-B5")),
    ("E5", "office adds add_office.md", "keep", lambda r: "add_office.md" in r),
    ("E6", "home edits del_office.md", "keep", has("del_office.md", "HOME-DEL-OFFICE")),
    ("E6b", "office deletes del_office.md", "rule", lambda r: "del_office.md" not in r),
    ("E7", "home deletes del_home.md", "keep", lambda r: "del_home.md" not in r),
    ("E7b", "monitor edits del_home.md", "rule", has("del_home.md", "MONITOR-DEL-HOME")),
    ("E8", "office deletes gone.md (nobody else touched it)", "keep", lambda r: "gone.md" not in r),
    ("E9", "home changes img.bin", "keep", lambda r: r.get("img.bin") == blob("HOME")),
    ("E9b", "office changes img.bin too", "rule", lambda r: r.get("img.bin") == blob("OFFICE")),
    ("E10", "monitor changes img2.bin (only it)", "keep", lambda r: r.get("img2.bin") == blob("MONITOR")),
    ("E11", "office renames ren.md -> renamed.md", "keep", lambda r: "renamed.md" in r and "ren.md" not in r),
    ("E12", "home edits ren.md line 3", "keep", lambda r: any(b"HOME-REN-L3" in r.get(n, b"") for n in ("ren.md", "renamed.md"))),
    ("E13", "upstream C2 in c.md (office pulled only C1)", "keep", has("c.md", "UPSTREAM-C2")),
    ("E14", "home adds add_both.md", "keep", has("add_both.md", "HOME-ADD-BOTH")),
    ("E14b", "monitor adds add_both.md differently", "rule", has("add_both.md", "MONITOR-ADD-BOTH")),
    ("E15", "office edits d.md line 6 (home did not)", "pair", has("d.md", "OFFICE-D6")),
    ("E15b", "monitor edits d.md line 6 too", "pair", has("d.md", "MONITOR-D6")),
]
MARKERS = {"E4": b"MONITOR-B5", "E7b": b"MONITOR-DEL-HOME", "E9b": blob("OFFICE"), "E14b": b"MONITOR-ADD-BOTH",
           "E6b": b"<deleted>", "E15": b"OFFICE-D6", "E15b": b"MONITOR-D6", "E2": b"OFFICE-EDIT-L8"}


def judge(edit_id, check, result, aside, conflicts):
    if check(result):
        return "kept"
    marker = MARKERS.get(edit_id)
    if marker and any(marker in data for items in aside.values() for _, data in items):
        return "aside"
    return "LOST"


def digest(tree):
    return hashlib.sha256(json.dumps({k: hashlib.sha256(v).hexdigest() for k, v in sorted(tree.items())}).encode()).hexdigest()[:12]


def run(method, order=("office", "monitor"), skew=0):
    with tempfile.TemporaryDirectory(prefix="p68-") as scratch:
        root = Path(scratch)
        hosts, bases = build(root, skew)
        return METHODS[method](root, hosts, bases, order)


def main():
    rows, summary = {}, {}
    for method in METHODS:
        result, aside, conflicts = run(method)
        again = run(method)[0]
        swapped = run(method, order=("monitor", "office"))[0]
        skewed = run(method, skew=-400)[0]          # office's clock 400 s behind; same edits
        rows[method] = {e[0]: judge(e[0], e[3], result, aside, conflicts) for e in EDITS}
        extra = sorted(set(result) - set(BASE) - {"add_office.md", "add_both.md", "renamed.md"})
        summary[method] = {
            "files": sorted(result), "conflicts": conflicts, "aside": sorted(aside),
            "repeatable": digest(result) == digest(again),
            "order-independent": digest(result) == digest(swapped),
            "clock-independent": digest(result) == digest(skewed),
            "duplicates": ["ren.md + renamed.md"] if {"ren.md", "renamed.md"} <= set(result) else [],
            "unexpected files": extra,
        }
    if "--json" in sys.argv:
        print(json.dumps({"rows": rows, "summary": summary}, indent=1))
        return
    names = list(METHODS)
    print("| edit | kind | " + " | ".join(names) + " |")
    print("|---|---|" + "---|" * len(names))
    for edit_id, what, kind, _ in EDITS:
        print(f"| {edit_id} {what} | {kind} | " + " | ".join(rows[m][edit_id] for m in names) + " |")
    for m in names:
        s = summary[m]
        print(f"\n## {m}\n- conflicts surfaced ({len(s['conflicts'])}): {'; '.join(s['conflicts']) or 'none'}"
              f"\n- kept aside: {', '.join(s['aside']) or 'nothing'}"
              f"\n- repeatable: {s['repeatable']} · order-independent: {s['order-independent']}"
              f" · clock-independent: {s['clock-independent']}"
              f"\n- duplicates: {', '.join(s['duplicates']) or 'none'}")


if __name__ == "__main__":
    main()
