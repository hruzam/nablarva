"""Offline tests for private-copy (POINT 60).

Synthetic data only: two temporary account homes, a temporary Git project in each, and a fake runner.
Never SSH, never tmux, never the real private folders, never another host.

Run from the repository root:
    PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s toolbox/private-copy/tests
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOL))
import private_copy as pc  # noqa: E402

APPROVED = "majkee · test decision block 0 · 2026-12-02"
CANARY = b"canary-7f3a: private bytes that must never be printed\n"
CANARY_HEX = hashlib.sha256(CANARY).hexdigest()
OTHER = b"other private bytes\n"
MTIME = 1_764_000_000
RUN_A = "20261201T000000Z-0a1b2c3d"
RUN_B = "20261201T010000Z-1a2b3c4d"
RUN_OPEN = "20261201T020000Z-2a3b4c5d"
CHILDREN = {"pattern": "^[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$", "requires": "summary.json"}
SANDBOX_LINKS = ["/home/hruzam/relaytest-bin/codex", "/home/hruzam/relaytest-codex-vendor/bin/codex"]
MACHINES = {"machines": {
    "hruzam": {"logical": "home", "tailscale_id": "nTESTHOME"},
    "hruzam-120922": {"logical": "office", "tailscale_id": "nTESTOFFICE"},
}}
GIT_ENV = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=GIT_ENV)


def mkdirs(path):
    """Create every missing folder as 0700 (mkdir(parents=True) would give the umask's 0755 to parents)."""
    missing = []
    while not path.exists():
        missing.append(path)
        path = path.parent
    for folder in reversed(missing):
        folder.mkdir()
        os.chmod(folder, 0o700)


def put(path, data=CANARY, mode=0o600, mtime=MTIME):
    mkdirs(path.parent)
    path.write_bytes(data)
    os.chmod(path, mode)
    os.utime(path, (mtime, mtime))
    return path


def snapshot(root):
    """Everything that a write could change under root: names, kinds, modes, sizes, times, bytes, link targets."""
    found = []
    for path in sorted(root.rglob("*")):
        info = os.lstat(path)
        if path.is_symlink():
            body = ("link", os.readlink(path))
        elif path.is_file():
            body = ("file", path.read_bytes())
        else:
            body = ("dir", None)
        found.append((str(path.relative_to(root)), info.st_mode, info.st_size, info.st_mtime_ns, body))
    return found


def registry(*entries, hosts=None):
    return {
        "version": 1,
        "machines_file": "ia-sync/machines.json",
        "hosts": hosts if hosts is not None else {
            "home": {"ssh": "hruzam@hruzam", "project": "proj"},
            "office": {"ssh": "office", "project": "proj"},
        },
        "entries": list(entries),
    }


def row(entry_id="cargo", base="home", path="cargo", approved_by=APPROVED, **extra):
    entry = {"id": entry_id, "base": base, "path": path, "approved_by": approved_by}
    entry.update(extra)
    return entry


class World:
    """A source host 'home' and a target host 'office', each an account home with ia-sync and a Git project."""

    def __init__(self, root):
        self.src = pc.Endpoint("home", root / "src-home", root / "src-home" / "proj")
        self.dst = pc.Endpoint("office", root / "dst-home", root / "dst-home" / "proj")
        for end in (self.src, self.dst):
            mkdirs(end.home / "ia-sync")
            (end.home / "ia-sync" / "machines.json").write_text(json.dumps(MACHINES))
            mkdirs(end.project)
            git(end.project, "init", "-q")
            (end.project / ".gitignore").write_text("private/\n")
            git(end.project, "add", ".gitignore")


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.world = World(Path(self._tmp.name))
        self.src, self.dst = self.world.src, self.world.dst

    def assertRefused(self, code, fn, *args, **kwargs):
        with self.assertRaises(pc.Refused) as caught:
            fn(*args, **kwargs)
        self.assertEqual(caught.exception.code, code)
        self.assertEqual(str(caught.exception), code, "a refusal carries its code only")
        return caught.exception

    def assertNoContents(self, *outputs):
        text = json.dumps(outputs, default=str)
        self.assertNotIn(CANARY.decode().strip(), text)
        self.assertNotIn(CANARY_HEX, text)

    def plan(self, reg, entry_id="cargo"):
        return pc.build_plan(reg, entry_id, self.src, "office")

    def send(self, reg, entry_id="cargo", apply=False, target_registry=None):
        packet = pc.encode_transfer(self.plan(reg, entry_id), apply=apply)
        return pc.receive_transfer(packet, target_registry or reg, self.dst)


class RegistryAndApproval(Base):
    def setUp(self):
        super().setUp()
        put(self.src.home / "cargo" / "a.txt")

    def test_an_approved_row_plans(self):
        self.assertIsInstance(self.plan(registry(row())), dict)

    def test_unapproved_row_refuses(self):
        self.assertRefused("UNAPPROVED", self.plan, registry(row(approved_by=None)))

    def test_row_without_a_path_refuses_even_when_marked_approved(self):
        self.assertRefused("REGISTRY", self.plan, registry(row(path=None)))

    def test_unknown_entry_refuses(self):
        self.assertRefused("REGISTRY", self.plan, registry(row()), "no-such-row")

    def test_schema_is_strict(self):
        cases = {
            "version 2": dict(registry(row()), version=2),
            "unknown top-level key": dict(registry(row()), extra=True),
            "unknown entry key": registry(row(note="x")),
            "unknown host key": registry(row(), hosts={"home": {"ssh": "h", "project": "proj"},
                                                       "office": {"ssh": "o", "project": "proj", "ip": "1"}}),
            "duplicate entry id": registry(row(), row()),
        }
        for name, reg in cases.items():
            with self.subTest(name):
                self.assertRefused("REGISTRY", self.plan, reg)

    def test_paths_are_plain_relative_names(self):
        for bad in ("/tmp/cargo", "../cargo", "cargo/../cargo", "", ".", "cargo/*", "~/cargo"):
            with self.subTest(path=bad):
                self.assertRefused("REGISTRY", self.plan, registry(row(path=bad)))


class Hosts(Base):
    def setUp(self):
        super().setUp()
        put(self.src.home / "cargo" / "a.txt")

    def test_unknown_target_refuses(self):
        self.assertRefused("HOST", pc.build_plan, registry(row()), "cargo", self.src, "monitor")

    def test_target_equal_to_source_refuses(self):
        self.assertRefused("HOST", pc.build_plan, registry(row()), "cargo", self.src, "home")

    def test_a_third_host_refuses_a_packet_meant_for_office(self):
        hosts = {name: {"ssh": name, "project": "proj"} for name in ("home", "office", "monitor")}
        reg = registry(row(), hosts=hosts)
        packet = pc.encode_transfer(self.plan(reg), apply=True)
        monitor = pc.Endpoint("monitor", self.dst.home, self.dst.project)
        self.assertRefused("HOST", pc.receive_transfer, packet, reg, monitor)
        self.assertFalse((self.dst.home / "cargo").exists())

    def test_receiver_refuses_a_packet_meant_for_another_host(self):
        packet = pc.encode_transfer(self.plan(registry(row())))
        wrong = pc.Endpoint("home", self.dst.home, self.dst.project)
        self.assertRefused("HOST", pc.receive_transfer, packet, registry(row()), wrong)


class HardDeny(Base):
    """The code refuses these whatever the registry says (POINT 60 hard rules)."""

    def test_real_cli_state_and_the_sandbox_login_are_refused(self):
        for path in (".claude", ".claude/projects", ".codex", ".codex/sessions",
                     ".local/share/nablarva/sandbox-home", ".local/share/nablarva/sandbox-home/.codex"):
            with self.subTest(path=path):
                put(self.src.home / path / "f")
                self.assertRefused("DENIED", self.plan, registry(row(path=path)))

    def test_vault_components_are_refused_anywhere(self):
        for path in (".majkee", ".majkee/x", "notes/.hlm", "a/.hlm/b"):
            with self.subTest(path=path):
                put(self.src.home / path / "f")
                self.assertRefused("DENIED", self.plan, registry(row(path=path)))

    def test_a_login_file_inside_cargo_refuses_the_whole_row(self):
        for index, name in enumerate(("auth.json", ".credentials.json")):
            with self.subTest(name=name):
                folder = f"cargo{index}"
                put(self.src.home / folder / "ok.txt")
                put(self.src.home / folder / "deep" / name, b"{}")
                self.assertRefused("DENIED", self.plan, registry(row(path=folder)))

    def test_a_parent_row_cannot_carry_the_sandbox_login_inside_it(self):
        put(self.src.home / ".local/share/nablarva/relaytest/runs" / RUN_A / "summary.json")
        put(self.src.home / ".local/share/nablarva/sandbox-home/.claude.json", b"{}")
        self.assertRefused("DENIED", self.plan, registry(row(path=".local/share/nablarva")))

    def test_evidence_folders_named_like_cli_homes_are_not_the_account_home(self):
        put(self.src.home / "runs" / RUN_A / "summary.json", b"{}")
        put(self.src.home / "runs" / RUN_A / "home" / ".codex" / "sessions" / "rollout-1.jsonl")
        put(self.src.home / "runs" / RUN_A / "home" / ".claude" / "x.json", b"{}")
        self.send(registry(row(path="runs", children=CHILDREN)), apply=True)
        self.assertTrue((self.dst.home / "runs" / RUN_A / "home" / ".codex" / "sessions" / "rollout-1.jsonl").is_file())


class RunEvidenceSelection(Base):
    def setUp(self):
        super().setUp()
        runs = self.src.home / "runs"
        for run in (RUN_A, RUN_B):
            put(runs / run / "summary.json", b"{}")
            put(runs / run / "screen.txt")
        put(runs / RUN_OPEN / "screen.txt")                     # no summary.json: not finished
        put(runs / "live-runs.ledger", b"2026-12-01 1\n")        # the per-host cap ledger
        put(runs / (RUN_A + ".lock"), b"")
        put(runs / "notes" / "summary.json", b"{}")              # summary present, name does not match
        self.reg = registry(row("run-evidence", path="runs", children=CHILDREN))

    def test_only_finished_run_folders_travel(self):
        self.send(self.reg, "run-evidence", apply=True)
        target = self.dst.home / "runs"
        self.assertEqual(sorted(p.name for p in target.iterdir()), [RUN_A, RUN_B])
        self.assertTrue((target / RUN_A / "screen.txt").is_file())

    def test_the_cap_ledger_and_locks_never_travel_even_to_a_fresh_host(self):
        self.send(self.reg, "run-evidence", apply=True)
        target = self.dst.home / "runs"
        self.assertFalse((target / "live-runs.ledger").exists())
        self.assertFalse((target / (RUN_A + ".lock")).exists())
        self.assertFalse((target / RUN_OPEN).exists())


class Links(Base):
    def test_a_symlinked_root_or_ancestor_refuses(self):
        real = self.src.home / "real"
        put(real / "cargo" / "a.txt")
        os.symlink(real / "cargo", self.src.home / "cargo")
        self.assertRefused("LINK", self.plan, registry(row(path="cargo")))
        os.symlink(real, self.src.home / "up")
        self.assertRefused("LINK", self.plan, registry(row(path="up/cargo")))

    def test_listed_link_targets_travel_as_links_and_are_never_followed(self):
        run = self.src.home / "runs" / RUN_A
        put(run / "summary.json", b"{}")
        mkdirs(run / "home" / "bin")
        for index, target in enumerate(SANDBOX_LINKS):
            os.symlink(target, run / "home" / "bin" / f"codex{index}")
        self.send(registry(row(path="runs", children=CHILDREN, link_targets=SANDBOX_LINKS)), apply=True)
        for index, target in enumerate(SANDBOX_LINKS):
            copied = self.dst.home / "runs" / RUN_A / "home" / "bin" / f"codex{index}"
            self.assertTrue(copied.is_symlink())
            self.assertEqual(os.readlink(copied), target)

    def test_an_unlisted_link_refuses(self):
        put(self.src.home / "cargo" / "a.txt")
        os.symlink("/etc/passwd", self.src.home / "cargo" / "b")
        self.assertRefused("LINK", self.plan, registry(row(link_targets=SANDBOX_LINKS)))

    def test_a_link_into_a_login_file_refuses_without_being_followed(self):
        put(self.src.home / "cargo" / "a.txt")
        secret = put(self.src.home / ".codex" / "auth.json", b"{}")
        os.symlink(str(secret), self.src.home / "cargo" / "auth-link")
        self.assertRefused("DENIED", self.plan, registry(row(link_targets=[str(secret)])))

    def test_a_hardlinked_file_refuses(self):
        put(self.src.home / "cargo" / "a.txt")
        os.link(self.src.home / "cargo" / "a.txt", self.src.home / "elsewhere")
        self.assertRefused("MODE", self.plan, registry(row()))


class Modes(Base):
    def test_open_modes_refuse(self):
        cases = {"file 0644": (0o644, None), "file 0640": (0o640, None), "dir 0755": (None, 0o755)}
        for name, (file_mode, dir_mode) in cases.items():
            with self.subTest(name):
                folder = "cargo-" + name.replace(" ", "")
                put(self.src.home / folder / "a.txt", mode=file_mode or 0o600)
                if dir_mode:
                    os.chmod(self.src.home / folder, dir_mode)
                self.assertRefused("MODE", self.plan, registry(row(path=folder)))

    def test_modes_and_times_are_kept_on_the_target(self):
        put(self.src.home / "cargo" / "data.txt", mode=0o600, mtime=MTIME)
        put(self.src.home / "cargo" / "sub" / "run.sh", b"#!/bin/sh\n", mode=0o700, mtime=MTIME - 60)
        self.send(registry(row()), apply=True)
        target = self.dst.home / "cargo"
        self.assertEqual(os.stat(target / "data.txt").st_mode & 0o7777, 0o600)
        self.assertEqual(os.stat(target / "sub" / "run.sh").st_mode & 0o7777, 0o700)
        self.assertEqual(os.stat(target / "sub").st_mode & 0o7777, 0o700)
        self.assertEqual(int(os.stat(target / "data.txt").st_mtime), MTIME)
        self.assertEqual(int(os.stat(target / "sub" / "run.sh").st_mtime), MTIME - 60)
        self.assertEqual((target / "data.txt").read_bytes(), CANARY)


class ProjectCargo(Base):
    def reg(self, path="private/notes"):
        return registry(row(base="project", path=path))

    def test_ignored_untracked_project_cargo_travels(self):
        put(self.src.project / "private" / "notes" / "a.md")
        self.send(self.reg(), apply=True)
        self.assertTrue((self.dst.project / "private" / "notes" / "a.md").is_file())

    def test_tracked_cargo_refuses(self):
        put(self.src.project / "private" / "notes" / "a.md")
        git(self.src.project, "add", "-f", "private/notes/a.md")
        self.assertRefused("TRACKED", self.plan, self.reg())

    def test_untracked_but_not_ignored_cargo_refuses(self):
        put(self.src.project / "open" / "a.md")
        self.assertRefused("NOT_IGNORED", self.plan, self.reg("open"))

    def test_the_target_must_ignore_it_too(self):
        put(self.src.project / "private" / "notes" / "a.md")
        (self.dst.project / ".gitignore").write_text("")
        packet = pc.encode_transfer(self.plan(self.reg()), apply=True)
        before = snapshot(self.dst.home)
        self.assertRefused("NOT_IGNORED", pc.receive_transfer, packet, self.reg(), self.dst)
        self.assertEqual(snapshot(self.dst.home), before)


class DryRunAndApply(Base):
    def setUp(self):
        super().setUp()
        put(self.src.home / "cargo" / "a.txt")
        put(self.src.home / "cargo" / "b" / "c.txt", OTHER)
        self.reg = registry(row())

    def test_dry_run_is_the_default_and_writes_nothing(self):
        before = snapshot(self.dst.home)
        result = self.send(self.reg)
        self.assertEqual(snapshot(self.dst.home), before)
        self.assertNoContents(result)

    def test_only_the_apply_packet_carries_private_bytes(self):
        plan = self.plan(self.reg)
        dry = pc.encode_transfer(plan)
        self.assertNotIn(CANARY, dry)
        self.assertNotIn(OTHER, dry)
        wet = pc.encode_transfer(plan, apply=True)
        self.assertIn(CANARY, wet)
        self.assertIn(OTHER, wet)

    def test_a_file_that_appears_during_publication_is_never_overwritten(self):
        real_publish = pc._publish_file
        racer = self.dst.home / "cargo" / "a.txt"

        def race(parent, name, node, content):
            if name == "a.txt" and not racer.exists():
                put(racer, b"written by someone else meanwhile\n")
            return real_publish(parent, name, node, content)

        with mock.patch.object(pc, "_publish_file", side_effect=race):
            self.assertRefused("CONFLICT", self.send, self.reg, apply=True)
        self.assertEqual(racer.read_bytes(), b"written by someone else meanwhile\n")

    def test_apply_creates_missing_files(self):
        result = self.send(self.reg, apply=True)
        self.assertEqual((self.dst.home / "cargo" / "a.txt").read_bytes(), CANARY)
        self.assertEqual((self.dst.home / "cargo" / "b" / "c.txt").read_bytes(), OTHER)
        self.assertNoContents(result)

    def test_a_second_apply_skips_identical_files(self):
        self.send(self.reg, apply=True)
        before = snapshot(self.dst.home)
        result = self.send(self.reg, apply=True)
        self.assertEqual(snapshot(self.dst.home), before)
        self.assertNoContents(result)

    def test_a_differing_file_stops_everything_whatever_its_age(self):
        for name, mtime in (("older", MTIME - 3600), ("newer", MTIME + 3600), ("same time", MTIME)):
            with self.subTest(name):
                put(self.dst.home / "cargo" / "b" / "c.txt", b"the target's own bytes\n", mtime=mtime)
                for leftover in (self.dst.home / "cargo" / "a.txt",):
                    if leftover.exists():
                        leftover.unlink()
                before = snapshot(self.dst.home)
                self.assertRefused("CONFLICT", self.send, self.reg, apply=True)
                self.assertEqual(snapshot(self.dst.home), before, "validation is complete before any write")

    def test_same_size_and_time_but_other_bytes_is_a_conflict(self):
        twin = bytes(b ^ 1 for b in OTHER)                       # same length, every byte differs
        put(self.dst.home / "cargo" / "b" / "c.txt", twin, mtime=MTIME)
        before = snapshot(self.dst.home)
        self.assertRefused("CONFLICT", self.send, self.reg, apply=True)
        self.assertEqual(snapshot(self.dst.home), before)

    def test_the_plan_is_a_snapshot_taken_when_it_was_built(self):
        plan = self.plan(self.reg)
        put(self.src.home / "cargo" / "a.txt", b"changed after the plan\n", mtime=MTIME + 5)
        pc.receive_transfer(pc.encode_transfer(plan, apply=True), self.reg, self.dst)
        self.assertEqual((self.dst.home / "cargo" / "a.txt").read_bytes(), CANARY)
        self.assertEqual(int(os.stat(self.dst.home / "cargo" / "a.txt").st_mtime), MTIME)


class Protocol(Base):
    def setUp(self):
        super().setUp()
        put(self.src.home / "cargo" / "a.txt")
        self.reg = registry(row())
        self.packet = pc.encode_transfer(self.plan(self.reg), apply=True)

    def test_a_damaged_packet_writes_nothing(self):
        cases = {
            "empty": b"",
            "truncated": self.packet[: len(self.packet) // 2],
            "one byte short": self.packet[:-1],
            "garbage": b"\x00" * 64,
            "trailing bytes": self.packet + b"x",
        }
        for name, packet in cases.items():
            with self.subTest(name):
                before = snapshot(self.dst.home)
                self.assertRefused("PROTOCOL", pc.receive_transfer, packet, self.reg, self.dst)
                self.assertEqual(snapshot(self.dst.home), before)

    def test_a_receiver_with_another_registry_refuses(self):
        other = registry(row(), row("second", path="other"))
        self.assertRefused("PROTOCOL", pc.receive_transfer, self.packet, other, self.dst)
        self.assertFalse((self.dst.home / "cargo").exists())

    def test_refusals_carry_no_bytes_and_no_hash(self):
        damaged = self.packet[:-1]
        try:
            pc.receive_transfer(damaged, self.reg, self.dst)
        except pc.Refused as refused:
            self.assertNoContents(str(refused), repr(refused), refused.args)
        else:
            self.fail("a damaged packet must refuse")


class Output(Base):
    def test_plan_and_result_carry_names_sizes_and_counts_only(self):
        put(self.src.home / "cargo" / "a.txt")
        reg = registry(row())
        result = self.send(reg, apply=True)
        self.assertNoContents(result)
        self.assertIn("a.txt", json.dumps(result, default=str))


class Limits(Base):
    def test_too_many_nodes_refuse(self):
        for index in range(4):
            put(self.src.home / "cargo" / f"f{index}.txt")
        with mock.patch.object(pc, "MAX_NODES", 3):
            self.assertRefused("LIMIT", self.plan, registry(row()))

    def test_the_node_count_is_counted_across_folders(self):
        for index in range(3):
            put(self.src.home / "cargo" / f"d{index}" / "f.txt")   # no folder holds more than 3 entries
        with mock.patch.object(pc, "MAX_NODES", 4):
            self.assertRefused("LIMIT", self.plan, registry(row()))

    def test_too_many_bytes_refuse(self):
        put(self.src.home / "cargo" / "a.txt", b"x" * 64)
        put(self.src.home / "cargo" / "b.txt", b"y" * 64)
        with mock.patch.object(pc, "MAX_BYTES", 100):
            self.assertRefused("LIMIT", self.plan, registry(row()))

    def test_a_manifest_over_its_limit_refuses(self):
        for index in range(20):
            put(self.src.home / "cargo" / f"file-with-a-long-name-{index:02d}.txt")
        plan = self.plan(registry(row()))
        with mock.patch.object(pc, "MAX_MANIFEST", 512):
            self.assertRefused("LIMIT", pc.encode_transfer, plan)


class SshArgv(Base):
    def test_batch_mode_strict_host_keys_and_no_payload_path(self):
        reg = registry(row(path="cargo-name-that-must-not-appear"))
        argv = pc.ssh_argv(reg, "office")
        self.assertEqual(argv[0], "ssh")
        joined = " ".join(argv)
        self.assertIn("BatchMode=yes", argv)
        self.assertIn("StrictHostKeyChecking=yes", argv)
        self.assertEqual(argv[argv.index("--") + 1], "office")
        self.assertEqual(argv[-1], "python3 proj/toolbox/private-copy/private_copy.py --receive")
        self.assertNotIn("cargo-name-that-must-not-appear", joined)

    def test_unknown_host_refuses(self):
        self.assertRefused("HOST", pc.ssh_argv, registry(row()), "monitor")


class Transfer(Base):
    """`transfer` through a fake runner that plays the far end in process, with the output contract of `--probe`
    (host, registry digest, engine digest) and `--receive` (the report, or {"error": code} with exit 1)."""

    def setUp(self):
        super().setUp()
        put(self.src.home / "cargo" / "a.txt")
        self.reg = registry(row())
        self.calls = []

    def identity(self, host="office", reg=None):
        canonical = json.dumps(reg or self.reg, sort_keys=True, separators=(",", ":")).encode()
        return {"host": host, "registry": hashlib.sha256(canonical).hexdigest(),
                "engine": hashlib.sha256((TOOL / "private_copy.py").read_bytes()).hexdigest()}

    def far_end(self, argv, *, input=None, capture_output, timeout, probe=None):
        self.calls.append(argv[-1].split()[-1])
        if argv[-1].endswith("--probe"):
            return subprocess.CompletedProcess(argv, 0, json.dumps(probe or self.identity()).encode(), b"")
        try:
            report = pc.receive_transfer(input, self.reg, self.dst)
        except pc.Refused as refused:
            return subprocess.CompletedProcess(argv, 1, json.dumps({"error": refused.code}).encode(), b"")
        return subprocess.CompletedProcess(argv, 0, json.dumps(report, sort_keys=True).encode(), b"")

    def test_the_default_is_a_dry_run(self):
        before = snapshot(self.dst.home)
        report = pc.transfer(self.plan(self.reg), self.reg, runner=self.far_end)
        self.assertEqual(snapshot(self.dst.home), before)
        self.assertEqual(report["counts"]["created"], 0)
        self.assertEqual(self.calls, ["--probe", "--receive"])
        self.assertNoContents(report)

    def test_apply_creates_through_the_runner(self):
        report = pc.transfer(self.plan(self.reg), self.reg, apply=True, runner=self.far_end)
        self.assertEqual((self.dst.home / "cargo" / "a.txt").read_bytes(), CANARY)
        self.assertGreater(report["counts"]["created"], 0)
        self.assertNoContents(report)

    def test_a_far_end_that_is_not_the_named_host_or_build_gets_nothing(self):
        cases = {
            "another host": self.identity(host="monitor"),
            "another registry": self.identity(reg=registry(row(), row("second", path="other"))),
            "another engine": dict(self.identity(), engine="0" * 64),
        }
        for name, answer in cases.items():
            with self.subTest(name):
                self.calls.clear()
                before = snapshot(self.dst.home)

                def runner(argv, **kwargs):
                    return self.far_end(argv, probe=answer, **kwargs)

                self.assertRefused("HOST", pc.transfer, self.plan(self.reg), self.reg, apply=True, runner=runner)
                self.assertEqual(self.calls, ["--probe"], "nothing is sent after a wrong probe")
                self.assertEqual(snapshot(self.dst.home), before)

    def test_a_refusal_at_the_far_end_comes_back_as_its_code(self):
        put(self.dst.home / "cargo" / "a.txt", b"the target's own bytes\n")
        self.assertRefused("CONFLICT", pc.transfer, self.plan(self.reg), self.reg, apply=True, runner=self.far_end)

    def test_transport_failures_carry_no_raw_output(self):
        leak = CANARY.decode().strip()

        def after_probe(respond):
            def runner(argv, **kwargs):
                if argv[-1].endswith("--probe"):
                    return self.far_end(argv, **kwargs)
                return respond(argv)
            return runner

        def raises(argv):
            raise OSError(leak)

        def noisy(argv):
            return subprocess.CompletedProcess(argv, 255, b"", ("ssh: " + leak).encode())

        def garbage(argv):
            return subprocess.CompletedProcess(argv, 0, leak.encode(), b"")

        def wrong_names(argv):
            report = {"names": [{"name": "other", "size": 1}],
                      "counts": {"nodes": 1, "bytes": 1, "existing": 0, "created": 0}}
            return subprocess.CompletedProcess(argv, 0, json.dumps(report).encode(), b"")

        def probe_fails(argv, **kwargs):
            raise OSError(leak)

        runners = {name: after_probe(fn) for name, fn in
                   (("raises", raises), ("noisy", noisy), ("garbage", garbage), ("wrong names", wrong_names))}
        runners["probe fails"] = probe_fails
        for name, runner in runners.items():
            with self.subTest(name):
                refused = self.assertRefused("TRANSPORT", pc.transfer, self.plan(self.reg), self.reg, runner=runner)
                self.assertNoContents(str(refused), repr(refused))


class Cli(unittest.TestCase):
    """Only paths that touch nothing: the shipped registry, no identity check, no cargo, no SSH."""

    def cli(self, *args):
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        done = subprocess.run([sys.executable, str(TOOL / "private_copy.py"), *args],
                              capture_output=True, text=True, timeout=30, env=env)
        return done.returncode, json.loads(done.stdout)

    def test_list_shows_rows_and_their_approval_only(self):
        code, out = self.cli("--list")
        self.assertEqual(code, 0)
        shipped = json.loads((TOOL / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual([n["name"] for n in out["names"]], [e["id"] for e in shipped["entries"]])
        self.assertEqual({key for n in out["names"] for key in n}, {"name", "approved"})

    def test_an_unapproved_row_refuses_before_identity_or_cargo(self):
        shipped = json.loads((TOOL / "registry.json").read_text(encoding="utf-8"))
        for entry in shipped["entries"]:
            if entry["approved_by"] is None:
                with self.subTest(entry=entry["id"]):
                    self.assertEqual(self.cli("--to", "office", "--entry", entry["id"]), (1, {"error": "UNAPPROVED"}))

    def test_mixed_modes_refuse(self):
        self.assertEqual(self.cli("--list", "--to", "office"), (1, {"error": "REGISTRY"}))
        self.assertEqual(self.cli("--receive", "--to", "office"), (1, {"error": "PROTOCOL"}))
        self.assertEqual(self.cli("--probe", "--to", "office"), (1, {"error": "PROTOCOL"}))
        self.assertEqual(self.cli("--list", "--probe"), (1, {"error": "REGISTRY"}))


class StaticEntries(unittest.TestCase):
    """The two skill entries stay thin and point at the one engine; the shipped registry approves nothing silently."""

    ROOT = TOOL.parents[1]
    SKILLS = [ROOT / ".claude/skills/private-copy-send/SKILL.md", ROOT / ".agents/skills/private-copy-send/SKILL.md"]

    def test_both_skill_entries_are_thin_and_point_at_the_engine(self):
        for path in self.SKILLS:
            with self.subTest(path=str(path.relative_to(self.ROOT))):
                text = path.read_text(encoding="utf-8")
                head = text.split("---")[1]
                self.assertIn("name: private-copy-send", head)
                self.assertIn("description:", head)
                self.assertIn("toolbox/private-copy/private_copy.py", text)
                self.assertIn("toolbox/private-copy/README.md", text)
                self.assertIn("--apply", text)
                self.assertLess(len(text.splitlines()), 60, "one engine; the entries stay thin")
                self.assertNotIn("def ", text)

    def test_shipped_registry_rows_carry_a_decision_or_nothing(self):
        data = json.loads((TOOL / "registry.json").read_text(encoding="utf-8"))
        for entry in data["entries"]:
            with self.subTest(entry=entry["id"]):
                approval = entry["approved_by"]
                if approval is not None:
                    self.assertRegex(approval, r"^majkee · .+ · \d{4}-\d{2}-\d{2}$")

    def test_shipped_registry_holds_paths_only(self):
        text = (TOOL / "registry.json").read_text(encoding="utf-8")
        for word in ("auth.json", "credentials", "token", "password", "BEGIN ", "sandbox-home"):
            self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main()
