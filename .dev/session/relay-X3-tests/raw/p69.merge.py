#!/usr/bin/env python3
"""POINT 69: merge the collected copies of a vault folder into a NEW folder (method b2 of RETURN 68). Home wins.

Read only: the collection `<collect>/<host>/<vault>/` with its `_manifests/<host>.after.json`, and each host's base
commit in a Git repository (object reads only: ls-tree, cat-file). Writes only under --out, which must not exist.
No private byte enters a Git repository: merges run on temporary files in `<out>/.work/` (0700), renames come from
`git diff --no-index -M` between two plain folders. Symlinks are read and written as links, never followed.

    p69.merge.py --collect DIR --repo REPO --vault .majkee [--dir majkee] [--manifests DIR] --out NEWDIR [--dry-run]
    p69.merge.py --selftest

Order: start from home's copy; merge each other host in --hosts order against that host's own base commit (the
"head" in its manifest). Unchanged there: home's stays. Changed only there, or present only there: taken. Changed on
both: `git merge-file`; clean is taken, a conflict resolves to home and the other side goes aside. Binary, symlink,
kind changes, add/add and delete/edit: home wins, the other side goes aside. A deletion on a host that home did not
contradict is applied, and home's copy goes to `aside/home/`, so every collected path ends in merged or aside.
"""
import argparse
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ENV = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_OPTIONAL_LOCKS="0",
           GIT_TERMINAL_PROMPT="0", LC_ALL="C")


class Node:
    __slots__ = ("kind", "data", "mode", "mtime_ns")

    def __init__(self, kind, data, mode=0o600, mtime_ns=None):
        self.kind, self.data, self.mode, self.mtime_ns = kind, data, mode, mtime_ns

    def key(self):
        return (self.kind, self.data)


def key(node):
    return None if node is None else node.key()


def git(cwd, *args, data=None, check=True):
    done = subprocess.run(["git", *args], cwd=cwd, env=ENV, input=data, capture_output=True)
    if check and done.returncode:
        raise SystemExit(f"git {args[0]} failed (exit {done.returncode})")   # never echo stderr: it may hold paths
    return done


# ------------------------------------------------------------------ reading

def read_tree(root):
    """Files, symlinks and folders under root, by lstat; never follows a link. Refuses special files."""
    nodes, dirs, stack = {}, {}, [""]
    while stack:
        rel = stack.pop()
        with os.scandir(root / rel if rel else root) as entries:
            for entry in entries:
                path = f"{rel}/{entry.name}" if rel else entry.name
                info = os.lstat(entry.path)
                mode = stat.S_IMODE(info.st_mode)
                if stat.S_ISLNK(info.st_mode):
                    nodes[path] = Node("link", os.fsencode(os.readlink(entry.path)), mode, info.st_mtime_ns)
                elif stat.S_ISDIR(info.st_mode):
                    dirs[path] = Node("dir", b"", mode, info.st_mtime_ns)
                    stack.append(path)
                elif stat.S_ISREG(info.st_mode):
                    fd = os.open(entry.path, os.O_RDONLY | os.O_NOFOLLOW)
                    with os.fdopen(fd, "rb") as handle:
                        nodes[path] = Node("file", handle.read(), mode, info.st_mtime_ns)
                else:
                    raise SystemExit("special file in the collection: refused")
    return nodes, dirs


def check_manifest(manifest, vault, nodes, dirs):
    """The collection must still be exactly what the collector verified: same paths, kinds and file hashes."""
    seen = {}
    for entry in manifest["entries"]:
        path = entry["path"]
        if path == vault:
            continue
        assert path.startswith(vault + "/"), "manifest path outside the vault"
        seen[path[len(vault) + 1:]] = entry
    mine = {p: ("file" if n.kind == "file" else "symlink") for p, n in nodes.items()}
    mine.update({p: "dir" for p in dirs})
    if set(seen) != set(mine) or any(seen[p]["kind"] != k for p, k in mine.items()):
        raise SystemExit("collection differs from its manifest (paths or kinds): stopped")
    for path, node in nodes.items():
        want = seen[path].get("sha256")
        if node.kind == "file" and want != hashlib.sha256(node.data).hexdigest():
            raise SystemExit("collection differs from its manifest (content): stopped")


def base_tree(repo, sha, vault):
    """A host's base: the vault as committed at that host's HEAD, from the repository's objects (read only)."""
    listing = git(repo, "ls-tree", "-r", "-z", sha, "--", vault + "/").stdout.split(b"\0")
    entries = []
    for raw in filter(None, listing):
        meta, path = raw.split(b"\t", 1)
        mode, kind, obj = meta.split()
        if kind != b"blob":
            raise SystemExit("a submodule or tree entry inside the vault base: stopped")
        entries.append((mode.decode(), obj.decode(), os.fsdecode(path)[len(vault) + 1:]))
    batch = git(repo, "cat-file", "--batch", data="".join(f"{obj}\n" for _, obj, _ in entries).encode()).stdout
    tree, offset = {}, 0
    for mode, obj, path in entries:
        header_end = batch.index(b"\n", offset)
        got, kind, size = batch[offset:header_end].split()
        if got.decode() != obj or kind != b"blob":
            raise SystemExit("unexpected object in the base: stopped")
        start = header_end + 1
        data = batch[start:start + int(size)]
        offset = start + int(size) + 1
        tree[path] = Node("link" if mode == "120000" else "file", data, 0o700 if mode == "100755" else 0o600)
    return tree


# ------------------------------------------------------------------ writing helpers

def write_node(root, path, node, mtime_ns=None):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if node.kind == "link":
        os.symlink(os.fsdecode(node.data), target)
        when = mtime_ns or node.mtime_ns
        if when:
            os.utime(target, ns=(when, when), follow_symlinks=False)
        return
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "wb") as handle:
        handle.write(node.data)
    os.chmod(target, node.mode if node.mode in (0o600, 0o700) else 0o600)
    when = mtime_ns if mtime_ns is not None else node.mtime_ns
    if when:
        os.utime(target, ns=(when, when))


def write_plain(root, tree):
    for path, node in tree.items():
        write_node(root, path, Node(node.kind, node.data, 0o600, None))


# ------------------------------------------------------------------ the merge

def renames(work, base, host_dir):
    """Git's rename detection between two plain folders; no repository, no index, no objects."""
    base_dir = work / "rename-base"
    write_plain(base_dir, base)
    done = git(work, "diff", "--no-index", "-M", "-z", "--name-status", str(base_dir), str(host_dir), check=False)
    shutil.rmtree(base_dir)
    if done.returncode not in (0, 1):
        raise SystemExit("rename detection failed: stopped")
    tokens, found, index = done.stdout.split(b"\0"), {}, 0
    while index < len(tokens) and tokens[index]:
        status = tokens[index].decode()
        if status[0] in "RC":
            old, new = (Path(os.fsdecode(t)) for t in tokens[index + 1:index + 3])
            if status[0] == "R":
                found[old.relative_to(base_dir).as_posix()] = new.relative_to(host_dir).as_posix()
            index += 3
        else:
            index += 2
    return found


def merge_file(work, ours, base, theirs, label, favor=None):
    folder = work / "mf"
    folder.mkdir(mode=0o700, exist_ok=True)
    for name, data in (("ours", ours), ("base", base), ("theirs", theirs)):
        path = folder / name
        path.write_bytes(data)
        os.chmod(path, 0o600)
    args = ["merge-file", "-p", "-L", "home", "-L", "base", "-L", label] + ([favor] if favor else [])
    done = git(folder, *args, "ours", "base", "theirs", check=False)
    for name in ("ours", "base", "theirs"):
        (folder / name).unlink()
    return done.returncode, done.stdout


def merge(trees, dirs, bases, hosts, work, host_dirs):
    result = dict(trees[hosts[0]])
    origin = {p: (hosts[0], "kept") for p in result}
    aside = {h: {} for h in hosts}
    marked = {h: {} for h in hosts}
    conflicts, decisions, moved = [], [], {}
    renamed_by = {h: {} for h in hosts}
    for host in hosts[1:]:
        theirs, base = trees[host], dict(bases[host])
        for old, new in sorted(renames(work, bases[host], host_dirs[host]).items()):
            if old in result and new not in result:
                result[new] = result.pop(old)
                origin[new] = origin.pop(old)
                moved[old] = (host, new)
                decisions.append((new, f"renamed on {host} from another path; home's file carried", host))
            base[new] = base.pop(old)
            renamed_by[host][new] = old
        for path in sorted(set(result) | set(theirs) | set(base)):
            o, t, b = result.get(path), theirs.get(path), base.get(path)
            if key(t) == key(b) or key(o) == key(t):
                continue
            if key(o) == key(b):
                if t is None:
                    aside["home"][path] = o
                    result.pop(path)
                    origin.pop(path, None)
                    decisions.append((path, f"deleted on {host}, home unchanged: deletion applied, home's copy aside", host))
                else:
                    result[path] = t
                    origin[path] = (host, "added" if o is None else "taken")
                continue
            # a contradiction: home (or an earlier host) and this host changed the same path differently
            if t is None:
                conflicts.append((path, f"edited on home, deleted on {host}", "home"))
                continue
            if o is None:
                aside[host][path] = t
                conflicts.append((path, f"deleted on home, edited on {host}", "home"))
                continue
            if o.kind != "file" or t.kind != "file" or b"\0" in o.data + t.data + (b.data if b else b""):
                aside[host][path] = t
                kind = "binary" if o.kind == t.kind == "file" else "symlink or kind"
                conflicts.append((path, f"{kind} changed on home and on {host}" if b else f"added on home and on {host} ({kind})", "home"))
                continue
            code, merged = merge_file(work, o.data, b.data if b else b"", t.data, host)
            if code == 0:
                result[path] = Node("file", merged, o.mode)
                origin[path] = (host, "merged")
                decisions.append((path, f"three-way merge with {host}: clean", host))
                continue
            if code < 0 or code > 127:
                aside[host][path] = t
                conflicts.append((path, f"merge-file refused with {host}", "home"))
                continue
            marked[host][path] = Node("file", merged, 0o600)
            _, kept = merge_file(work, o.data, b.data if b else b"", t.data, host, favor="--ours")
            result[path] = Node("file", kept, o.mode)
            origin[path] = (origin.get(path, ("home",))[0], "merged, conflicts to home")
            aside[host][path] = t
            what = f"{code} text conflict(s) with {host}" if b else f"added on home and on {host}, text differs"
            conflicts.append((path, what, "home"))
    for host in hosts[1:]:
        original = bases[host]
        for path, node in trees[host].items():
            if path in result or path in aside[host]:
                continue
            if key(original.get(renamed_by[host].get(path, path))) == key(node):
                aside[host][path] = node
                decisions.append((path, f"unchanged on {host} since its base; removed or moved in merged: copy aside", host))
    merged_dirs = {}
    for host in hosts:
        for path, node in dirs[host].items():
            if path not in merged_dirs and path not in result:
                merged_dirs[path] = node
    return result, origin, aside, marked, conflicts, decisions, moved, merged_dirs, renamed_by


def account(trees, dirs, bases, hosts, result, origin, aside, moved, merged_dirs, renamed_by):
    """Every collected path must be in merged (same, merged, or superseded with no edit lost) or aside."""
    report = {h: {} for h in hosts}
    unaccounted = []
    for host in hosts:
        counts = report[host]
        for path, node in trees[host].items():
            here = result.get(path)
            if key(here) == key(node):
                why = "same in merged"
            elif key(aside[host].get(path)) == key(node):
                why = "aside"
            elif host == hosts[0] and path in moved:
                why = "moved by a rename"
            elif here is not None and origin.get(path, ("", ""))[1].startswith("merged"):
                why = "merged in"
            elif host != hosts[0] and here is not None and key(bases[host].get(renamed_by[host].get(path, path))) == key(node):
                why = "unchanged since its base; superseded"
            elif host == hosts[0] and here is not None and origin.get(path, ("", ""))[1] == "taken":
                why = "home unchanged since that host's base; its change taken"
            else:
                why = "UNACCOUNTED"
                unaccounted.append((host, path))
            counts[why] = counts.get(why, 0) + 1
        missing_dirs = sum(1 for p in dirs[host] if p not in merged_dirs)
        counts["folders in merged"] = len(dirs[host]) - missing_dirs
        if missing_dirs:
            counts["folders not in merged"] = missing_dirs
    return report, unaccounted


def run(collect, repo, vault, out, hosts, dry_run=False, manifests=True, dirname=None, manifest_dir=None):
    if out.exists():
        raise SystemExit("the output folder exists: refused (no overwrite)")
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    trees, dirs, bases, heads, host_dirs = {}, {}, {}, {}, {}
    for host in hosts:
        host_dirs[host] = collect / host / (dirname or vault)
        if host_dirs[host].is_symlink() or not host_dirs[host].is_dir():
            raise SystemExit("a host's collected vault is missing or a link: stopped")
        trees[host], dirs[host] = read_tree(host_dirs[host])
        if manifests:
            manifest = json.loads(((manifest_dir or collect / "_manifests") / f"{host}.after.json").read_text())
            check_manifest(manifest, vault, trees[host], dirs[host])
            heads[host] = manifest["head"]
        else:
            heads[host] = (collect / f"{host}.head").read_text().strip()
        bases[host] = base_tree(repo, heads[host], vault)
    out.mkdir(mode=0o700, parents=False)
    os.chmod(out, 0o700)
    work = out / ".work"
    work.mkdir(mode=0o700)
    try:
        merged = merge(trees, dirs, bases, hosts, work, host_dirs)
    finally:
        shutil.rmtree(work)
    result, origin, aside, marked, conflicts, decisions, moved, merged_dirs, renamed_by = merged
    report, unaccounted = account(trees, dirs, bases, hosts, result, origin, aside, moved, merged_dirs, renamed_by)
    summary = {
        "started": started, "vault": vault, "hosts": hosts, "heads": heads,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "merged": {"files": sum(n.kind == "file" for n in result.values()),
                   "symlinks": sum(n.kind == "link" for n in result.values()), "folders": len(merged_dirs),
                   "bytes": sum(len(n.data) for n in result.values() if n.kind == "file")},
        "origin": {f"{h} {how}": sum(1 for v in origin.values() if v == (h, how))
                   for h, how in sorted(set(origin.values()))},
        "conflicts": len(conflicts), "decisions": len(decisions),
        "aside": {h: len(v) for h, v in aside.items()}, "marked": {h: len(v) for h, v in marked.items()},
        "accounting": report, "unaccounted": len(unaccounted),
    }
    if dry_run:
        shutil.rmtree(out)
        return summary
    merged_root = out / "merged" / vault
    for path in sorted(merged_dirs):
        (merged_root / path).mkdir(parents=True, exist_ok=True, mode=0o700)
    merged_root.mkdir(parents=True, exist_ok=True, mode=0o700)
    now = time.time_ns()
    for path, node in sorted(result.items()):
        how = origin.get(path, ("", ""))[1]
        write_node(merged_root, path, node, now if how.startswith("merged") else None)
    for host, items in aside.items():
        for path, node in sorted(items.items()):
            write_node(out / "aside" / host, path, node)
    for host, items in marked.items():
        for path, node in sorted(items.items()):
            write_node(out / "aside" / "_marked" / host, path, node, now)
    for path in sorted(merged_dirs, key=lambda p: -p.count("/")):
        node = merged_dirs[path]
        if node.mtime_ns:
            os.utime(merged_root / path, ns=(node.mtime_ns, node.mtime_ns))
    for folder in [out, *[p for p in out.rglob("*") if p.is_dir() and not p.is_symlink()]]:
        os.chmod(folder, 0o700)
    lines = [f"# CONFLICTS — {vault} merge, {started}", "",
             f"Hosts in order: {', '.join(hosts)} (home wins). Bases: " + ", ".join(f"{h} {heads[h][:12]}" for h in hosts),
             "", "## Contradictions (home won; the other side is in aside/<host>/, marked merges in aside/_marked/)", "",
             "| path | class | won |", "|---|---|---|"]
    lines += [f"| `{p}` | {c} | {w} |" for p, c, w in conflicts] or ["| — | none | — |"]
    lines += ["", "## Decisions that were not contradictions", "", "| path | what | host |", "|---|---|---|"]
    lines += [f"| `{p}` | {d} | {h} |" for p, d, h in decisions] or ["| — | none | — |"]
    lines += ["", "## Accounting", "", "```json", json.dumps(report, indent=1, sort_keys=True), "```",
              "", f"Unaccounted collected paths: {len(unaccounted)}"]
    lines += [f"- `{h}` `{p}`" for h, p in unaccounted]
    for name, text in (("CONFLICTS.md", "\n".join(lines) + "\n"), ("RUN.json", json.dumps(summary, indent=1) + "\n")):
        fd = os.open(out / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as handle:
            handle.write(text)
    # verify what is on disk against what was merged
    on_disk, disk_dirs = read_tree(merged_root)
    assert {p: key(n) for p, n in on_disk.items()} == {p: key(n) for p, n in result.items()}, "merged tree mismatch"
    assert set(disk_dirs) == set(merged_dirs), "merged folders mismatch"
    for host, items in aside.items():
        if items:
            got, _ = read_tree(out / "aside" / host)
            assert {p: key(n) for p, n in got.items()} == {p: key(n) for p, n in items.items()}, "aside mismatch"
    for path in out.rglob("*"):
        info = os.lstat(path)
        if stat.S_ISDIR(info.st_mode):
            assert stat.S_IMODE(info.st_mode) == 0o700, "a folder is not 0700"
        elif stat.S_ISREG(info.st_mode):
            assert stat.S_IMODE(info.st_mode) in (0o600, 0o700), "a file is not 0600/0700"
    summary["verified_on_disk"] = True
    return summary


# ------------------------------------------------------------------ self-test on synthetic data

def selftest():
    def text(prefix, edits=()):
        rows = [f"{prefix} line {i}\n" for i in range(1, 11)]
        for line, new in edits:
            rows[line - 1] = new + "\n"
        return "".join(rows).encode()

    with tempfile.TemporaryDirectory(prefix="p69-selftest-") as scratch:
        root = Path(scratch)
        repo = root / "repo"
        repo.mkdir()
        git(repo, "init", "-q", "-b", "main")
        vault = ".vault"
        base = {"a.md": text("a"), "b.md": text("b"), "c.md": text("c"), "d.md": text("d"), "gone.md": text("g"),
                "x.md": text("x"), "y.md": text("y"), "ren.md": text("r"), "img.bin": b"\0BASE" * 50}
        write_plain(repo / vault, {p: Node("file", d) for p, d in base.items()})
        env_commit = ("-c", "user.name=t", "-c", "user.email=t@example.invalid")
        git(repo, "add", "-A")
        git(repo, *env_commit, "commit", "-q", "-m", "C1")
        c1 = git(repo, "rev-parse", "HEAD").stdout.decode().strip()
        (repo / vault / "c.md").write_bytes(text("c", [(5, "UPSTREAM-C2")]))
        git(repo, *env_commit, "commit", "-q", "-am", "C2")
        c2 = git(repo, "rev-parse", "HEAD").stdout.decode().strip()
        heads = {"home": c2, "office": c1, "monitor": c2}
        trees = {h: dict(base, **({"c.md": text("c", [(5, "UPSTREAM-C2")])} if heads[h] == c2 else {})) for h in heads}
        trees["home"].update({"a.md": text("a", [(2, "HOME-A2")]), "b.md": text("b", [(5, "HOME-B5")]),
                              "x.md": text("x", [(4, "HOME-X4")]), "img.bin": b"\0HOME" * 50,
                              "ren.md": text("r", [(3, "HOME-R3")])})
        del trees["home"]["y.md"]
        trees["office"].update({"a.md": text("a", [(8, "OFFICE-A8")]), "add.md": b"OFFICE-ADD\n",
                                "img.bin": b"\0OFFICE" * 50, "d.md": text("d", [(6, "OFFICE-D6")])})
        del trees["office"]["x.md"], trees["office"]["gone.md"]
        trees["office"]["renamed.md"] = trees["office"].pop("ren.md")
        trees["monitor"].update({"b.md": text("b", [(5, "MONITOR-B5")]), "y.md": text("y", [(7, "MONITOR-Y7")]),
                                 "d.md": text("d", [(6, "MONITOR-D6")])})
        collect = root / "collect"
        for host, tree in trees.items():
            write_plain(collect / host / vault, {p: Node("file", d) for p, d in tree.items()})
            (collect / f"{host}.head").write_text(heads[host])
        os.symlink("../outside/target", collect / "office" / vault / "link")
        summary = run(collect, repo, vault, root / "out", ["home", "office", "monitor"], manifests=False)
        merged, _ = read_tree(root / "out" / "merged" / vault)
        got = {p: n.data for p, n in merged.items()}
        checks = {
            "home edit kept": b"HOME-A2" in got["a.md"], "office edit elsewhere merged": b"OFFICE-A8" in got["a.md"],
            "same line: home wins": b"HOME-B5" in got["b.md"] and b"MONITOR-B5" not in got["b.md"],
            "monitor's losing side aside": (root / "out/aside/monitor/b.md").read_bytes().count(b"MONITOR-B5") == 1,
            "office addition taken": "add.md" in got, "office deletion of untouched file applied": "gone.md" not in got,
            "untouched deletion: home copy aside": (root / "out/aside/home/gone.md").exists(),
            "home edit beats office delete": b"HOME-X4" in got.get("x.md", b""),
            "home delete beats monitor edit": "y.md" not in got and (root / "out/aside/monitor/y.md").exists(),
            "binary: home wins, office aside": got["img.bin"] == b"\0HOME" * 50 and (root / "out/aside/office/img.bin").exists(),
            "rename carried with home's edit": "ren.md" not in got and b"HOME-R3" in got.get("renamed.md", b""),
            "stale office base keeps upstream": b"UPSTREAM-C2" in got["c.md"],
            "office/monitor same line: first host wins, other aside": b"OFFICE-D6" in got["d.md"] and (root / "out/aside/monitor/d.md").exists(),
            "symlink copied as a link": (root / "out/merged" / vault / "link").is_symlink()
                                        and os.readlink(root / "out/merged" / vault / "link") == "../outside/target",
            "nothing unaccounted": summary["unaccounted"] == 0, "verified on disk": summary.get("verified_on_disk"),
            "refuses an existing output": _refuses(lambda: run(collect, repo, vault, root / "out", ["home"], manifests=False)),
        }
        failed = [name for name, ok in checks.items() if not ok]
        if failed:
            notes = (root / "out" / "CONFLICTS.md").read_text().split("## Accounting")[1]
            print(notes, file=sys.stderr)                    # synthetic data only
        print(json.dumps({"selftest": "PASS" if not failed else "FAIL", "checks": len(checks), "failed": failed}))
        return 0 if not failed else 1


def _refuses(fn):
    try:
        fn()
    except SystemExit:
        return True
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--collect", type=Path)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--vault", default=".majkee", help="the vault's path in the repo and in the manifests")
    parser.add_argument("--dir", help="the collected folder name under <collect>/<host>/ (default: --vault)")
    parser.add_argument("--manifests", type=Path, help="folder of <host>.after.json (default: <collect>/_manifests)")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--hosts", default="home,office,monitor")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    if not (args.collect and args.repo and args.out):
        parser.error("--collect, --repo and --out are required")
    os.umask(0o077)
    summary = run(args.collect.resolve(), args.repo.resolve(), args.vault, args.out.expanduser().absolute(),
                  args.hosts.split(","), dry_run=args.dry_run, dirname=args.dir, manifest_dir=args.manifests)
    print(json.dumps(summary, indent=1))
    return 0 if summary["unaccounted"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
