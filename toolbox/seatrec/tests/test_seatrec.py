"""seatrec's tests. Every tmux call goes to a private server (-S a socket in a temp dir) or to a fake tmux on PATH.

TMUX is removed and TMUX_TMPDIR points into the temp dir, so even a call that forgot -S could only find an empty
socket folder there, never the team's default server. SEATREC_STATE_DIR always points into the temp dir.
All ids, names and paths are synthetic.
"""
import errno
import fcntl
import json
import os
from pathlib import Path
import shlex
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
TOOL_DIR = HERE.parent
CLI = TOOL_DIR / "seatrec.py"
WRITER = TOOL_DIR / "seatrec_write.py"
CHILD = HERE / "race_child.py"
sys.path.insert(0, str(TOOL_DIR))
import seatrec_write as w  # noqa: E402
import seatrec  # noqa: E402

SID_A = "00000000-aaaa-4000-8000-000000000001"
SID_B = "00000000-bbbb-4000-8000-000000000002"
WORDS = ("pane absent", "tmux call failed", "glue silent", "runtime unavailable", "identity unconfirmed",
         "unnamed", "rebound")


def status_json(sid=SID_A, model="Synthetic Model", effort="low", used=12, cwd="/work/synthetic"):
    d = {"session_id": sid, "workspace": {"current_dir": cwd}, "model": {"display_name": model, "id": "synth-1"},
         "context_window": {"used_percentage": used, "total_input_tokens": 50000, "context_window_size": 200000}}
    if effort is not None:
        d["effort"] = {"level": effort}
    return json.dumps(d)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="seatrec."))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.state = self.tmp / "state"
        self.env = {k: v for k, v in os.environ.items() if k not in ("TMUX", "TMUX_PANE")}
        self.env.update(TMUX_TMPDIR=str(self.tmp), SEATREC_STATE_DIR=str(self.state))
        p = mock.patch.dict(os.environ, {"SEATREC_STATE_DIR": str(self.state), "TMUX_TMPDIR": str(self.tmp)})
        p.start()
        self.addCleanup(p.stop)
        os.environ.pop("TMUX", None)
        os.environ.pop("TMUX_PANE", None)

    def bind_direct(self, seat="alpha", pane_pid=None, cli="claude", socket="/nonexistent/seatrec-test/s",
                    pane="%0"):
        w.ensure_dir()
        with w.SeatLock(seat, 5, create=True):
            return w.bind_parts(seat, {"host": "host-x", "socket": socket, "pane": pane,
                                       "pane_pid": os.getpid() if pane_pid is None else pane_pid, "cli": cli})

    def part(self, seat, kind):
        return w.read_part(w.part_path(seat, kind))

    def child(self, **job):
        job.setdefault("tool", str(TOOL_DIR))
        return subprocess.Popen([sys.executable, str(CHILD), json.dumps(job)], env=self.env,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    def cli(self, *args, env=None):
        return subprocess.run([sys.executable, str(CLI), *args], env=env or self.env, capture_output=True,
                              text=True, timeout=30)

    def fake_tmux(self, script):
        d = self.tmp / "fakebin"
        d.mkdir(exist_ok=True)
        f = d / "tmux"
        f.write_text("#!/bin/sh\n" + script + "\n")
        f.chmod(0o755)
        return dict(self.env, PATH="%s:%s" % (d, self.env.get("PATH", "")))

    def glue(self, args, stdin, env, script=WRITER):
        t0 = time.monotonic()
        p = subprocess.run([sys.executable, str(script), *args], input=stdin, env=env, capture_output=True,
                           text=True, timeout=30)
        return p, time.monotonic() - t0


# ---------------------------------------------------------------- the writer, no tmux

class Writer(Base):

    def test_race_keeps_every_producer_field_and_never_tears(self):
        self.bind_direct()
        stop, torn, reads = threading.Event(), [], [0]

        def sampler():
            path = w.part_path("alpha", "runtime")
            while not stop.is_set():
                try:
                    with open(path, "rb") as f:
                        json.loads(f.read())
                    reads[0] += 1
                except Exception as e:  # noqa: BLE001
                    torn.append(repr(e))

        t = threading.Thread(target=sampler)
        t.start()
        kids = []
        for k in range(8):
            kids.append(self.child(do="publish", seat="alpha", gen=1, n=15, producer="statusline", refresh=5,
                                   source="statusline", sid=SID_A, observed={"sl%d_{i}" % k: "v", "model": "m"}))
            kids.append(self.child(do="publish", seat="alpha", gen=1, n=15, producer="hook", refresh="event",
                                   source="hook:Stop", sid=SID_A, observed={"hk%d_{i}" % k: "v", "state": "idle"}))
        results = [json.loads(k.communicate(timeout=60)[0]) for k in kids]
        stop.set()
        t.join()
        self.assertEqual(torn, [])
        self.assertGreater(reads[0], 0)
        self.assertEqual(sum(r["accepted"] for r in results), 16 * 15, results)
        fields = self.part("alpha", "runtime")["fields"]
        for k in range(8):
            for i in range(15):  # every single publication's own field survived the race: no lost update
                self.assertIn("sl%d_%d" % (k, i), fields)
                self.assertIn("hk%d_%d" % (k, i), fields)
        self.assertEqual(fields["model"]["source"], "statusline")
        self.assertEqual(fields["state"]["source"], "hook:Stop")
        self.assertEqual(set(self.part("alpha", "runtime")["producers"]), {"statusline", "hook"})

    def test_an_absent_field_is_never_written_or_retimed(self):
        self.bind_direct()
        w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m1", "effort": "low"}, SID_A, now=1000.0)
        w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m2"}, SID_A, now=2000.0)
        f = self.part("alpha", "runtime")["fields"]
        self.assertEqual(f["model"], {"value": "m2", "at": 2000.0, "source": "statusline"})
        self.assertEqual(f["effort"], {"value": "low", "at": 1000.0, "source": "statusline"})
        self.assertNotIn("ctx_used", f)

    def test_the_status_line_json_maps_only_what_it_carries(self):
        got = w.statusline_fields(json.loads(status_json(effort=None)), "/s", "%3")
        self.assertNotIn("effort", got)  # never the settings fallback, never fabricated
        self.assertEqual(got["model"], "Synthetic Model")
        self.assertEqual(got["ctx_used"], 12)
        self.assertEqual(got["ctx_full"], 25.0)
        self.assertEqual(got["cwd"], "/work/synthetic")
        bare = w.statusline_fields({"session_id": SID_A}, "/s", "%3")
        self.assertEqual(set(bare), {"host", "socket", "pane"})

    def test_bind_retires_the_old_generation_and_keeps_the_assignment(self):
        self.bind_direct()
        w.owned_set("alpha", {"carrier.kind": "pane-input", "carrier.provenance": "declared",
                              "binding.native_id": SID_A, "caption.job": "synthetic job", "task": "t-1"}, now=500.0)
        w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m"}, SID_A)
        with self.assertRaises(w.Refused):  # latches a conflict
            w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m"}, SID_B)
        self.assertIsNotNone(self.part("alpha", "runtime")["identity_conflict"])
        self.assertEqual(self.bind_direct(), 2)
        rt, ow = self.part("alpha", "runtime"), self.part("alpha", "owned")
        self.assertEqual((rt["generation"], rt["prev_generation"], ow["generation"], ow["prev_generation"]),
                         (2, 1, 2, 1))
        self.assertIsNotNone(rt["retired_at"])
        self.assertEqual(rt["fields"], {})
        self.assertEqual(rt["producers"], {})
        self.assertIsNone(rt["identity_conflict"])
        self.assertFalse([k for k in ow["fields"] if k.startswith("carrier.")])
        self.assertNotIn("binding.native_id", ow["fields"])
        self.assertEqual(ow["fields"]["caption.job"], {"value": "synthetic job", "at": 500.0, "source": "state-set"})
        self.assertEqual(ow["fields"]["task"]["at"], 500.0)
        self.assertEqual(ow["fields"]["binding.cli"]["value"], "claude")

    def test_files_are_private(self):
        old = os.umask(0)
        try:
            self.bind_direct()
            w.publish("alpha", 1, "hook", "event", "hook:Stop", {"state": "idle"}, SID_A)
        finally:
            os.umask(old)
        self.assertEqual(self.state.stat().st_mode & 0o777, 0o700)
        for f in self.state.iterdir():
            self.assertEqual(f.stat().st_mode & 0o777, 0o600, f)

    def test_bind_and_publication_racing_never_mix_generations(self):
        self.bind_direct()
        binder = self.child(do="bind", seat="alpha", n=25,
                            binding={"host": "h", "socket": "/s", "pane": "%0", "pane_pid": os.getpid(),
                                     "cli": "claude"})
        pubs = [self.child(do="publish", seat="alpha", n=60, producer="statusline", refresh=5, source="statusline",
                           sid=SID_A, observed={"tag": "{gen}", "p%d_{i}" % k: "{gen}"}) for k in range(4)]
        samples, bad = 0, []
        while binder.poll() is None:
            rt, ow = seatrec.load("alpha")
            samples += 1
            if rt["generation"] != ow["generation"]:
                bad.append(("parts", rt["generation"], ow["generation"]))
            for key, f in rt["fields"].items():
                if key != "native_id" and f["value"] != rt["generation"]:
                    bad.append((key, f["value"], rt["generation"]))
        out = [json.loads(p.communicate(timeout=60)[0]) for p in pubs + [binder]]
        self.assertEqual(bad, [])
        self.assertGreater(samples, 0)
        self.assertEqual(out[-1]["accepted"], 25)
        self.assertGreater(sum(o["accepted"] for o in out[:-1]), 0)
        rt = self.part("alpha", "runtime")
        self.assertEqual(rt["generation"], 26)
        self.assertTrue(all(f["value"] == 26 for k, f in rt["fields"].items() if k != "native_id"))

    def test_an_old_generation_is_rejected_and_does_not_pin(self):
        self.bind_direct()
        self.bind_direct()
        with self.assertRaisesRegex(w.Refused, "generation 1 is not the current 2"):
            w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "old"}, SID_B)
        rt = self.part("alpha", "runtime")
        self.assertEqual(rt["fields"], {})
        self.assertIsNone(rt["identity_conflict"])
        w.publish("alpha", 2, "statusline", 5, "statusline", {"model": "new"}, SID_A)  # the new one pins freely
        self.assertEqual(self.part("alpha", "runtime")["fields"]["native_id"]["value"], SID_A)

    def test_a_process_outside_the_bound_pane_is_rejected_and_does_not_pin(self):
        stranger = subprocess.Popen(["sleep", "30"])
        self.addCleanup(stranger.wait)
        self.addCleanup(stranger.kill)
        self.bind_direct(pane_pid=stranger.pid)
        with self.assertRaisesRegex(w.Refused, "not a descendant"):
            w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "x"}, SID_B)
        self.assertEqual(self.part("alpha", "runtime")["fields"], {})

    def test_a_different_session_id_is_rejected_whole_and_latches_until_bind(self):
        self.bind_direct()
        w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m1"}, SID_A, now=100.0)
        with self.assertRaisesRegex(w.Refused, "differs"):
            w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m2", "effort": "max"}, SID_B, now=200.0)
        rt = self.part("alpha", "runtime")
        self.assertEqual(rt["fields"]["model"]["value"], "m1")
        self.assertNotIn("effort", rt["fields"])
        self.assertEqual(rt["identity_conflict"], {"value": SID_B, "at": 200.0, "source": "statusline"})
        w.publish("alpha", 1, "hook", "event", "hook:Stop", {"state": "idle"}, SID_A, now=300.0)
        self.assertEqual(self.part("alpha", "runtime")["identity_conflict"]["value"], SID_B)  # still latched
        r = seatrec.evaluate("alpha", now=301.0)
        self.assertIn("identity unconfirmed", [u for u, _ in r["unknowns"]])
        self.bind_direct()
        self.assertIsNone(self.part("alpha", "runtime")["identity_conflict"])

    def test_a_publication_without_a_session_id_is_rejected(self):
        self.bind_direct()
        with self.assertRaises(w.Refused):
            w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m"}, "")
        self.assertEqual(self.part("alpha", "runtime")["fields"], {})


# ---------------------------------------------------------------- the glue against a fake tmux

class Glue(Base):

    def env_in(self, fake_out):
        (self.tmp / "tmux.out").write_text(fake_out)
        env = self.fake_tmux('cat "%s"' % (self.tmp / "tmux.out"))
        env.update(TMUX="/nonexistent/seatrec-test/s,1,0", TMUX_PANE="%0")
        return env

    def test_a_held_lock_returns_zero_within_the_bound(self):
        self.bind_direct()
        before = w.part_path("alpha", "runtime")
        before_bytes = Path(before).read_bytes()
        env = self.env_in("%0\t0\talpha\t1\n")
        fd = os.open(w.part_path("alpha", "lock"), os.O_RDWR)
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            p, took = self.glue(["statusline", "--refresh", "5"], status_json(), env)
        finally:
            os.close(fd)
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
        self.assertLess(took, 1.0)
        self.assertEqual(Path(before).read_bytes(), before_bytes)

    def test_a_hung_tmux_returns_zero_within_the_bound(self):
        self.bind_direct()
        env = self.fake_tmux("sleep 20; echo late")
        env.update(TMUX="/nonexistent/seatrec-test/s,1,0", TMUX_PANE="%0")
        for args in (["statusline", "--refresh", "5"], ["hook", "working"]):
            p, took = self.glue(args, status_json(), env)
            self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
            self.assertLess(took, 1.5)
        self.assertEqual(self.part("alpha", "runtime")["fields"], {})

    def test_a_hung_stdin_returns_zero_within_the_bound(self):
        self.bind_direct()
        env = self.env_in("%0\t0\talpha\t1\n")
        t0 = time.monotonic()
        p = subprocess.Popen([sys.executable, str(WRITER), "hook", "idle"], stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        p.wait(timeout=10)  # stdin left open, never written
        took = time.monotonic() - t0
        p.stdin.close()
        got = (p.returncode, p.stdout.read(), p.stderr.read())
        p.stdout.close()
        p.stderr.close()
        self.assertEqual(got, (0, b"", b""))
        self.assertLess(took, 1.5)

    def test_no_seat_name_writes_no_file(self):
        env = self.env_in("%0\t0\t\t\n")
        for args in (["statusline", "--refresh", "5"], ["hook", "waiting"]):
            p, _ = self.glue(args, status_json(), env)
            self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
        self.assertFalse(self.state.exists())

    def test_outside_tmux_writes_no_file(self):
        env = self.fake_tmux('echo "%0\t0\talpha\t1"')
        p, _ = self.glue(["hook", "idle"], status_json(), env)
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
        self.assertFalse(self.state.exists())

    def test_a_name_without_a_record_writes_no_file(self):
        env = self.env_in("%0\t0\talpha\t1\n")
        p, _ = self.glue(["statusline", "--refresh", "5", "--verbose"], status_json(), env)
        self.assertEqual((p.returncode, p.stdout), (0, ""))
        self.assertIn("not bound", p.stderr)  # the reason, only with --verbose
        self.assertFalse(self.state.exists())

    def test_a_subagent_hook_writes_nothing_and_latches_nothing(self):
        self.bind_direct()
        w.owned_set("alpha", {"task": "t"})
        w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m"}, SID_A)  # pins SID_A
        env = self.env_in("%0\t0\talpha\t1\n")
        parts = lambda: {k: Path(w.part_path("alpha", k)).read_bytes() for k in ("runtime", "owned")}  # noqa: E731
        before = parts()
        for sid in (SID_B, SID_A):  # another session id, and the seat's own: nothing either way
            data = json.dumps({"session_id": sid, "hook_event_name": "PostToolUse", "agent_id": "agent-synthetic-1",
                               "agent_type": "general-purpose"})
            for state in ("working", "idle", "waiting"):
                p, _ = self.glue(["hook", state, "--verbose"], data, env)
                self.assertEqual((p.returncode, p.stdout), (0, ""))
                self.assertIn("subagent event, not the seat's", p.stderr)
                p, _ = self.glue(["hook", state], data, env)
                self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
        self.assertEqual(parts(), before)
        self.assertIsNone(self.part("alpha", "runtime")["identity_conflict"])
        # without agent_id, as before: the seat's own hook publishes ...
        p, _ = self.glue(["hook", "idle"], json.dumps({"session_id": SID_A, "hook_event_name": "Stop"}), env)
        self.assertEqual(p.returncode, 0)
        self.assertEqual(self.part("alpha", "runtime")["fields"]["state"]["value"], "idle")
        # ... and an empty agent_id counts as none
        p, _ = self.glue(["hook", "working"], json.dumps({"session_id": SID_A, "agent_id": ""}), env)
        self.assertEqual(self.part("alpha", "runtime")["fields"]["state"]["value"], "working")
        # ... and a new session id in the pane's own CLI (a /clear) still latches
        p, _ = self.glue(["hook", "idle"], json.dumps({"session_id": SID_B, "hook_event_name": "Stop"}), env)
        self.assertEqual(self.part("alpha", "runtime")["identity_conflict"]["value"], SID_B)

    def test_a_dead_own_pane_writes_nothing(self):
        self.bind_direct()
        before = Path(w.part_path("alpha", "runtime")).read_bytes()
        env = self.env_in("%0\t1\talpha\t1\n")  # pane_dead = 1: kept by remain-on-exit
        for args in (["statusline", "--refresh", "5"], ["hook", "idle"]):
            p, _ = self.glue(args + ["--verbose"], status_json(), env)
            self.assertEqual((p.returncode, p.stdout), (0, ""))
            self.assertIn("pane dead", p.stderr)
        self.assertEqual(Path(w.part_path("alpha", "runtime")).read_bytes(), before)

    def test_tmux_answering_for_another_pane_is_no_name(self):
        self.bind_direct()
        env = self.env_in("%7\t0\talpha\t1\n")  # tmux falls back to another pane when the target is gone
        p, _ = self.glue(["hook", "idle"], status_json(), env)
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
        self.assertEqual(self.part("alpha", "runtime")["fields"], {})

    def test_bad_input_is_silent(self):
        self.bind_direct()
        env = self.env_in("%0\t0\talpha\t1\n")
        for args, data in ((["statusline", "--refresh", "x"], status_json()), (["statusline"], status_json()),
                           (["hook", "sleeping"], status_json()), (["hook", "idle"], "{not json"),
                           (["nonsense"], "")):
            p, _ = self.glue(args, data, env)
            self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""), args)
        self.assertEqual(self.part("alpha", "runtime")["fields"], {})

    def test_the_writer_copied_alone_runs_both_entry_points(self):
        alone = self.tmp / "alone"
        alone.mkdir()
        shutil.copy2(WRITER, alone / "seatrec_write.py")
        self.bind_direct()
        env = self.env_in("%0\t0\talpha\t1\n")
        p, _ = subprocess.run([sys.executable, "-I", str(alone / "seatrec_write.py"), "statusline", "--refresh",
                               "5"], input=status_json(), env=env, capture_output=True, text=True,
                              cwd=str(alone)), None
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
        p = subprocess.run([sys.executable, "-I", str(alone / "seatrec_write.py"), "hook", "working"],
                           input=json.dumps({"session_id": SID_A, "hook_event_name": "UserPromptSubmit"}),
                           env=env, capture_output=True, text=True, cwd=str(alone))
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""))
        rt = self.part("alpha", "runtime")
        self.assertEqual(rt["fields"]["model"]["value"], "Synthetic Model")
        self.assertEqual(rt["fields"]["socket"]["value"], "/nonexistent/seatrec-test/s")
        self.assertEqual(rt["fields"]["state"], dict(rt["fields"]["state"], value="working",
                                                     source="hook:UserPromptSubmit"))
        self.assertEqual(rt["producers"]["statusline"]["refresh"], 5)
        self.assertEqual(rt["producers"]["hook"]["refresh"], "event")


# ---------------------------------------------------------------- the reader, records written directly

class Reader(Base):

    def setup_record(self, sl_age, hook_age, now=10000.0, refresh=10):
        shutil.rmtree(self.state, ignore_errors=True)  # a fresh seat each time
        self.bind_direct()
        w.publish("alpha", 1, "statusline", refresh, "statusline", {"model": "m", "effort": "low"}, SID_A,
                  now=now - sl_age)
        w.publish("alpha", 1, "hook", "event", "hook:Stop", {"state": "idle"}, SID_A, now=now - hook_age)
        return seatrec.evaluate("alpha", now=now)

    def test_freshness_at_the_declared_refresh_boundary(self):
        r = self.setup_record(sl_age=9.999, hook_age=5000)
        self.assertEqual(r["fields"]["model"]["status"], "fresh")
        self.assertNotIn("glue silent", [u for u, _ in r["unknowns"]])
        r = self.setup_record(sl_age=10.0, hook_age=5000)  # exactly at the refresh: not past it
        self.assertEqual(r["fields"]["model"]["status"], "fresh")
        r = self.setup_record(sl_age=10.001, hook_age=5000)
        self.assertEqual(r["fields"]["model"]["status"], "glue silent")
        self.assertIn(("glue silent", "statusline past its declared refresh 10s: effort, model"), r["unknowns"])

    def test_a_fresh_hook_does_not_refresh_status_line_fields(self):
        r = self.setup_record(sl_age=60, hook_age=0)
        self.assertEqual(r["fields"]["state"]["status"], "event")
        self.assertEqual(r["fields"]["model"]["status"], "glue silent")
        self.assertEqual(r["fields"]["effort"]["status"], "glue silent")

    def test_a_hook_field_never_goes_silent_by_age(self):
        r = self.setup_record(sl_age=1, hook_age=10 ** 6)
        self.assertEqual(r["fields"]["state"]["status"], "event")

    def test_unnamed_when_no_record(self):
        p = self.cli("read", "nobody")
        self.assertEqual(p.returncode, 1)
        self.assertIn("unknown   unnamed: no record named nobody", p.stdout)
        self.assertIn("unknown   identity unconfirmed: no owned part (no record at all)", p.stdout)
        p = self.cli("read", "nobody", "--json")
        self.assertEqual([u["word"] for u in json.loads(p.stdout)["unknowns"]], ["unnamed", "identity unconfirmed"])

    def test_identity_unconfirmed_without_an_owned_part(self):
        self.bind_direct()
        w.publish("alpha", 1, "statusline", 5, "statusline", {"model": "m"}, SID_A)
        os.unlink(w.part_path("alpha", "owned"))
        p = self.cli("read", "alpha")
        self.assertIn("unknown   identity unconfirmed: no owned part", p.stdout)
        self.assertEqual(p.returncode, 1)

    def test_tmux_call_failed_carries_the_stage_and_tmux_text(self):
        self.bind_direct(socket=str(self.tmp / "dead.sock"))
        p = self.cli("read", "alpha")
        self.assertIn("unknown   tmux call failed: stage list-panes on %s: " % (self.tmp / "dead.sock"), p.stdout)

    def test_rebound_by_expect_gen(self):
        self.bind_direct()
        self.bind_direct()
        p = self.cli("read", "alpha", "--expect-gen", "1", "--json")
        self.assertEqual(p.returncode, 3)
        words = [u["word"] for u in json.loads(p.stdout)["unknowns"]]
        self.assertIn("rebound", words)
        p = self.cli("read", "alpha", "--expect-gen", "2", "--json")
        self.assertNotIn("rebound", [u["word"] for u in json.loads(p.stdout)["unknowns"]])

    def test_last_seen_prints_age_and_producer(self):
        self.bind_direct()
        w.publish("alpha", 1, "hook", "event", "hook:Stop", {"state": "idle"}, SID_A, now=time.time() - 300)
        p = self.cli("read", "alpha")
        self.assertIn("last seen hook 5m ago (declared refresh event)", p.stdout)
        self.assertNotIn("live", p.stdout.split("last seen", 1)[1].splitlines()[0])


# ---------------------------------------------------------------- state-set

class StateSet(Base):

    def test_writes_known_keys_through_the_writer(self):
        self.bind_direct()
        p = self.cli("state-set", "alpha", "--expect-gen", "1", "msg_state=queued", "timer_kind=budget", "timer_until=+30m",
                     "carrier.provenance=demonstrated", "carrier.evidence=.dev/x/evidence.md",
                     "carrier.checked_at=now", "binding.native_id=" + SID_A, "binding.checked_at=now",
                     "deferral=awaiting until T")
        self.assertEqual(p.returncode, 0, p.stderr)
        f = self.part("alpha", "owned")["fields"]
        self.assertEqual(f["msg_state"]["value"], "queued")
        self.assertAlmostEqual(f["timer_until"]["value"], time.time() + 1800, delta=5)
        self.assertEqual(f["binding.native_id"]["source"], "state-set")

    def test_bad_input_writes_nothing(self):
        self.bind_direct()
        before = Path(w.part_path("alpha", "owned")).read_bytes()
        for pairs in (["msg_state=lost"], ["colour=red"], ["task=ok", "wake_mode=sometimes"], ["noequals"],
                      ["timer_until=tomorrow"], ["carrier.provenance=rumour"], ["task=a\x07b"], [],
                      ["binding.host=elsewhere"], ["binding.native_id=has space"]):
            p = self.cli("state-set", "alpha", *pairs)
            self.assertEqual(p.returncode, 2, pairs)
        self.assertEqual(Path(w.part_path("alpha", "owned")).read_bytes(), before)

    def test_a_carrier_without_its_checked_time_is_refused_whole(self):
        self.bind_direct()
        before = Path(w.part_path("alpha", "owned")).read_bytes()
        before_rt = Path(w.part_path("alpha", "runtime")).read_bytes()
        p = self.cli("state-set", "alpha", "--expect-gen", "1", "carrier.kind=pane-input", "carrier.provenance=declared")
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertIn("carrier.checked_at", p.stderr)
        self.assertEqual(len(p.stderr.strip().splitlines()), 1)
        self.assertEqual(Path(w.part_path("alpha", "owned")).read_bytes(), before)
        self.assertEqual(Path(w.part_path("alpha", "runtime")).read_bytes(), before_rt)
        p = self.cli("state-set", "alpha", "--expect-gen", "1", "carrier.kind=pane-input", "carrier.checked_at=now")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.part("alpha", "owned")["fields"]["carrier.kind"]["value"], "pane-input")

    def test_a_native_id_checked_for_the_old_incarnation_is_refused_after_a_rebind(self):
        self.bind_direct()
        # the maintainer looks at generation 1 and checks its native id ...
        gen = self.part("alpha", "owned")["generation"]
        self.assertEqual(gen, 1)
        # ... the launcher rebinds the seat in between (a new incarnation) ...
        self.bind_direct()
        before = Path(w.part_path("alpha", "owned")).read_bytes()
        # ... and the late write for the old incarnation is refused whole
        p = self.cli("state-set", "alpha", "--expect-gen", str(gen), "binding.native_id=" + SID_A,
                     "binding.checked_at=now")
        self.assertEqual(p.returncode, 3)
        self.assertIn("rebound", p.stderr)
        self.assertEqual(Path(w.part_path("alpha", "owned")).read_bytes(), before)
        self.assertNotIn("binding.native_id", self.part("alpha", "owned")["fields"])
        r = seatrec.evaluate("alpha")
        self.assertIn(("identity unconfirmed", "no native id pinned or checked"), r["unknowns"])
        # the same race in the writer, under the lock
        with self.assertRaises(w.Rebound):
            w.owned_set("alpha", {"binding.native_id": SID_A}, expect_gen=1)
        self.assertEqual(self.cli("state-set", "alpha", "--expect-gen", "2", "binding.native_id=" + SID_A)
                         .returncode, 0)

    def test_incarnation_keys_need_expect_gen_and_assignment_keys_do_not(self):
        self.bind_direct()
        before = Path(w.part_path("alpha", "owned")).read_bytes()
        for pairs in (["binding.native_id=" + SID_A], ["carrier.kind=pane-input"], ["task=x", "carrier.scope=y"]):
            p = self.cli("state-set", "alpha", *pairs)
            self.assertEqual(p.returncode, 2, pairs)
            self.assertIn("--expect-gen", p.stderr)
        self.assertEqual(Path(w.part_path("alpha", "owned")).read_bytes(), before)
        self.assertEqual(self.cli("state-set", "alpha", "task=x", "caption.job=y").returncode, 0)
        p = self.cli("state-set", "alpha", "--expect-gen", "7", "task=z")
        self.assertEqual(p.returncode, 3)
        self.assertEqual(self.part("alpha", "owned")["fields"]["task"]["value"], "x")

    def test_refuses_without_an_owned_part(self):
        p = self.cli("state-set", "ghost", "task=x")
        self.assertEqual(p.returncode, 1)
        self.assertIn("refused", p.stderr)
        self.assertFalse((self.state / "ghost.owned").exists())


# ---------------------------------------------------------------- unreadable part files

BAD_PARTS = {"truncated": b'{"format": 1, "part": "owned", "generation": 2, "fie',
             "non-object": b'[1, 2, 3]\n',
             "binary": b"\x00\xff\xfe\x80 not utf-8 \xc3\x28",
             "wrong-shape": b'{"generation": "two", "fields": {}}\n'}


@unittest.skipUnless(shutil.which("tmux"), "tmux is not installed")
class UnreadablePart(Base):
    """bind, state-set and read fail closed: one line naming the file, exit 2, nothing written; the glue is silent."""

    def setUp(self):
        super().setUp()
        self.socket = str(self.tmp / "s")
        self.addCleanup(lambda: subprocess.run(["tmux", "-S", self.socket, "kill-server"], env=self.env,
                                               capture_output=True))
        subprocess.run(["tmux", "-S", self.socket, "-f", "/dev/null", "new-session", "-d", "-s", "t", "sleep",
                        "600"], env=self.env, check=True, capture_output=True)
        self.pane = subprocess.run(["tmux", "-S", self.socket, "display-message", "-p", "-t", "t", "#{pane_id}"],
                                   env=self.env, capture_output=True, text=True).stdout.strip()

    def damaged(self, kind, which):
        shutil.rmtree(self.state, ignore_errors=True)
        self.bind_direct()
        path = Path(w.part_path("alpha", which))
        path.write_bytes(BAD_PARTS[kind])
        return path, {f.name: f.read_bytes() for f in self.state.iterdir()}

    def assert_fail_closed(self, p, path, snapshot, label):
        self.assertEqual(p.returncode, 2, (label, p.stderr))
        self.assertNotIn("Traceback", p.stderr, label)
        self.assertEqual(len(p.stderr.strip().splitlines()), 1, (label, p.stderr))
        self.assertIn(str(path), p.stderr, label)
        self.assertEqual({f.name: f.read_bytes() for f in self.state.iterdir()}, snapshot, label)

    def test_bind_state_set_and_read_fail_closed(self):
        for kind in BAD_PARTS:
            for which in ("owned", "runtime"):
                label = "%s %s" % (kind, which)
                path, snap = self.damaged(kind, which)
                p = self.cli("bind", "alpha", "--socket", self.socket, "--pane", self.pane, "--cli", "claude")
                self.assert_fail_closed(p, path, snap, "bind " + label)
                self.assertEqual(subprocess.run(["tmux", "-S", self.socket, "display-message", "-p", "-t", self.pane,
                                                 "#{@seat_name}"], env=self.env, capture_output=True,
                                                text=True).stdout.strip(), "", label)
                p = self.cli("read", "alpha")
                self.assert_fail_closed(p, path, snap, "read " + label)
                if which == "owned":
                    p = self.cli("state-set", "alpha", "task=x")
                    self.assert_fail_closed(p, path, snap, "state-set " + label)

    def test_the_glue_stays_silent_on_a_damaged_runtime_part(self):
        for kind in BAD_PARTS:
            path, snap = self.damaged(kind, "runtime")
            (self.tmp / "tmux.out").write_text("%0\t0\talpha\t1\n")
            env = self.fake_tmux('cat "%s"' % (self.tmp / "tmux.out"))
            env.update(TMUX="/nonexistent/seatrec-test/s,1,0", TMUX_PANE="%0")
            p, _ = self.glue(["statusline", "--refresh", "5"], status_json(), env)
            self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "", ""), kind)
            self.assertEqual({f.name: f.read_bytes() for f in self.state.iterdir()}, snap, kind)

    def test_recovery_by_moving_the_file_aside_and_rebinding(self):
        path, _ = self.damaged("truncated", "runtime")
        w.owned_set("alpha", {"task": "kept"})
        path.rename(str(path) + ".bad")
        p = self.cli("bind", "alpha", "--socket", self.socket, "--pane", self.pane, "--cli", "claude")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.part("alpha", "runtime")["generation"], 2)
        self.assertEqual(self.part("alpha", "owned")["fields"]["task"]["value"], "kept")


# ---------------------------------------------------------------- a private tmux server

LAUNCHER = """#!/bin/bash
# The group's launcher, in miniature: wait for the bind, then exec the CLI in this very process.
while [ ! -e "$1" ]; do sleep 0.02; done
exec -a "${4:-claude}" bash "$3" "$2"
"""
FAKE_CLAUDE = """# A stand-in CLI: argv[0] is 'claude'; it runs each line it is told, as Claude runs its glue.
while :; do
  IFS= read -r line < "$1" || continue
  eval "$line"
done
"""


@unittest.skipUnless(shutil.which("tmux"), "tmux is not installed")
class PrivateServer(Base):

    def setUp(self):
        super().setUp()
        self.socket = str(self.tmp / "s")
        self.addCleanup(self.kill_server)
        (self.tmp / "launch.sh").write_text(LAUNCHER)
        (self.tmp / "claude.sh").write_text(FAKE_CLAUDE)
        self.n = 0

    def kill_server(self):
        subprocess.run(["tmux", "-S", self.socket, "kill-server"], env=self.env, capture_output=True)

    def tmux(self, *args, check=True):
        p = subprocess.run(["tmux", "-S", self.socket, *args], env=self.env, capture_output=True, text=True,
                           timeout=10)
        if check and p.returncode:
            raise AssertionError("tmux %s: %s" % (args, p.stderr))
        return p.stdout.strip()

    def launch(self, name, cli="claude"):
        """A pane running the launcher (its command is bash), not yet the CLI. Returns (pane, go, fifo).
        The stand-in it later execs is named cli (argv[0]), so tmux reports that name as the pane's command."""
        go, fifo = self.tmp / ("go." + name), self.tmp / ("fifo." + name)
        os.mkfifo(fifo)
        cmd = ["bash", str(self.tmp / "launch.sh"), str(go), str(fifo), str(self.tmp / "claude.sh"), cli]
        if not Path(self.socket).exists():
            self.tmux("-f", "/dev/null", "new-session", "-d", "-x", "80", "-y", "12", "-s", "t", "-n", name, *cmd)
            pane = self.tmux("display-message", "-p", "-t", "t:" + name, "#{pane_id}")
        else:
            pane = self.tmux("new-window", "-d", "-P", "-F", "#{pane_id}", "-t", "t", "-n", name, *cmd)
        self.wait(lambda: self.command(pane) == "bash", "the launcher")
        return pane, go, fifo

    def start_cli(self, pane, go, cli="claude"):
        go.touch()
        self.wait(lambda: self.command(pane) == cli, "the stand-in CLI")

    def command(self, pane):
        return self.tmux("display-message", "-p", "-t", pane, "#{pane_current_command}", check=False)

    def wait(self, cond, what, timeout=15):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if cond():
                return
            time.sleep(0.02)
        self.fail("timed out waiting for " + what)

    def in_cli(self, fifo, line, timeout=20):
        """Run one shell line inside the stand-in CLI (so its children descend from the bound pane_pid)."""
        self.n += 1
        done = self.tmp / ("done.%d" % self.n)
        full = "%s; echo $? > %s" % (line, shlex.quote(str(done)))
        end = time.monotonic() + timeout
        while True:
            try:
                fd = os.open(fifo, os.O_WRONLY | os.O_NONBLOCK)
                break
            except OSError as e:
                if e.errno != errno.ENXIO or time.monotonic() > end:
                    raise
                time.sleep(0.01)
        os.write(fd, (full + "\n").encode())
        os.close(fd)
        self.wait(lambda: done.exists() and done.read_text().strip() != "", "a line in the CLI", timeout)
        return int(done.read_text())

    def glue_line(self, kind, arg, data):
        f = self.tmp / ("in.%d.json" % (self.n + 1))
        f.write_text(data)
        return "SEATREC_STATE_DIR=%s %s %s %s %s < %s > %s 2>&1" % (
            shlex.quote(str(self.state)), shlex.quote(sys.executable), shlex.quote(str(WRITER)), kind, arg,
            shlex.quote(str(f)), shlex.quote(str(self.tmp / ("out.%d" % (self.n + 1)))))

    def bind(self, seat, pane, cli="claude"):
        return self.cli("bind", seat, "--socket", self.socket, "--pane", pane, "--cli", cli)

    def read(self, seat, *extra):
        p = self.cli("read", seat, "--json", *extra)
        r = json.loads(p.stdout)
        return p.returncode, r, [u["word"] for u in r["unknowns"]]

    # -- bind

    def test_bind_refuses_a_pane_already_running_the_cli(self):
        pane, go, _ = self.launch("one")
        self.start_cli(pane, go)
        p = self.bind("alpha", pane)
        self.assertEqual(p.returncode, 1)
        self.assertIn("already runs claude", p.stderr)
        self.assertFalse(self.state.exists())
        self.assertEqual(self.tmux("display-message", "-p", "-t", pane, "#{@seat_name}"), "")

    def test_bind_increments_retires_and_sets_both_pane_options(self):
        pane, _, _ = self.launch("one")
        self.assertEqual(self.bind("alpha", pane).returncode, 0)
        self.assertEqual(self.tmux("display-message", "-p", "-t", pane, "#{@seat_name} #{@seat_generation}"),
                         "alpha 1")
        p = self.bind("alpha", pane)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.tmux("display-message", "-p", "-t", pane, "#{@seat_name} #{@seat_generation}"),
                         "alpha 2")
        rt, ow = self.part("alpha", "runtime"), self.part("alpha", "owned")
        self.assertEqual((rt["generation"], rt["prev_generation"], ow["generation"]), (2, 1, 2))
        self.assertEqual(rt["pane_pid"], int(self.tmux("display-message", "-p", "-t", pane, "#{pane_pid}")))
        for k in ("host", "socket", "pane", "pane_pid", "cli"):
            self.assertIn("binding." + k, ow["fields"])
        self.assertEqual(ow["fields"]["binding.socket"]["value"], self.socket)

    def test_bind_refuses_a_pane_that_is_not_there(self):
        self.launch("one")
        p = self.bind("alpha", "%99")
        self.assertEqual(p.returncode, 1)
        self.assertFalse(self.state.exists())

    # -- the whole path: launcher, bind, CLI, glue, reader

    def test_the_glue_in_a_bound_pane_publishes_and_the_reader_sees_a_live_seat(self):
        pane, go, fifo = self.launch("one")
        self.assertEqual(self.bind("alpha", pane).returncode, 0)
        p = self.cli("read", "alpha")
        self.assertIn("unknown   pane absent: pane %s runs 'bash', not 'claude'" % pane, p.stdout)
        self.assertIn("unknown   glue silent: no publication in generation 1", p.stdout)
        self.start_cli(pane, go)
        self.assertEqual(self.in_cli(fifo, self.glue_line("statusline", "--refresh 30", status_json())), 0)
        self.assertEqual(self.in_cli(fifo, self.glue_line(
            "hook", "working", json.dumps({"session_id": SID_A, "hook_event_name": "UserPromptSubmit"}))), 0)
        rc, r, words = self.read("alpha", "--expect-gen", "1")
        self.assertEqual((rc, words), (0, []), r["unknowns"])
        self.assertTrue(r["process"]["live"])
        self.assertEqual(r["fields"]["pane"]["value"], pane)
        self.assertEqual(r["fields"]["native_id"]["value"], SID_A)
        self.assertEqual(r["fields"]["state"]["source"], "hook:UserPromptSubmit")
        p = self.cli("read", "alpha")
        self.assertEqual(p.returncode, 0)
        self.assertNotIn("unknown", p.stdout)
        # a later publication from another session in the same incarnation is rejected whole and latches
        self.assertEqual(self.in_cli(fifo, self.glue_line("statusline", "--refresh 30",
                                                          status_json(sid=SID_B, model="Other"))), 0)
        rc, r, words = self.read("alpha")
        self.assertEqual(r["fields"]["model"]["value"], "Synthetic Model")
        self.assertIn("identity unconfirmed", words)
        # the seat's own pane cannot write its owned part
        env = dict(self.env, TMUX="%s,1,0" % self.socket, TMUX_PANE=pane)
        p = self.cli("state-set", "alpha", "task=self-granted", env=env)
        self.assertEqual(p.returncode, 1)
        self.assertIn("never writes its own owned part", p.stderr)
        self.assertNotIn("task", self.part("alpha", "owned")["fields"])

    def nested(self, line):
        """The line run by a nested stand-in CLI (argv[0] 'claude') started from the pane's CLI, as a `claude -p`
        run from the seat's Bash tool. The glue line comes first, so the nested CLI stays its parent."""
        return "(exec -a claude bash -c %s)" % shlex.quote(line + "; rc=$?; exit $rc")

    def test_a_nested_cli_in_the_seat_publishes_nothing_and_latches_nothing(self):
        pane, go, fifo = self.launch("one")
        self.bind("alpha", pane)
        self.start_cli(pane, go)
        self.assertEqual(self.in_cli(fifo, self.glue_line("statusline", "--refresh 30", status_json())), 0)
        before = Path(w.part_path("alpha", "runtime")).read_bytes()
        for kind, arg, data in (
                ("statusline", "--refresh 30 --verbose", status_json(sid=SID_B, model="Nested")),
                ("hook", "working --verbose", json.dumps({"session_id": SID_B, "hook_event_name": "UserPromptSubmit"})),
                ("hook", "idle --verbose", json.dumps({"session_id": SID_A, "hook_event_name": "Stop"}))):
            self.assertEqual(self.in_cli(fifo, self.nested(self.glue_line(kind, arg, data))), 0)
            out = (self.tmp / ("out.%d" % self.n)).read_text()
            self.assertRegex(out, r"nested CLI [0-9]+, not the pane's")
            self.assertNotIn(" %s," % self.tmux("display-message", "-p", "-t", pane, "#{pane_pid}"), out)
        self.assertEqual(Path(w.part_path("alpha", "runtime")).read_bytes(), before)  # no change, no latch
        rc, r, words = self.read("alpha", "--expect-gen", "1")
        self.assertEqual(words, [], r["unknowns"])
        # the pane's own CLI with a new session id (a /clear or resume in place) still latches
        self.assertEqual(self.in_cli(fifo, self.glue_line("hook", "idle", json.dumps({"session_id": SID_B}))), 0)
        rt = self.part("alpha", "runtime")
        self.assertEqual(rt["identity_conflict"]["value"], SID_B)
        self.assertIn("identity unconfirmed", self.read("alpha")[2])

    def test_an_old_producer_after_a_rebind_is_rejected_and_does_not_pin(self):
        old, go1, fifo1 = self.launch("old")
        self.bind("alpha", old)
        self.start_cli(old, go1)
        self.assertEqual(self.in_cli(fifo1, self.glue_line("statusline", "--refresh 30", status_json())), 0)
        new, _, _ = self.launch("new")
        self.assertEqual(self.bind("alpha", new).returncode, 0)  # generation 2, before its first publication
        # by generation: the old pane still says 1
        self.assertEqual(self.in_cli(fifo1, self.glue_line("statusline", "--refresh 30", status_json(sid=SID_B))), 0)
        rt = self.part("alpha", "runtime")
        self.assertEqual((rt["generation"], rt["fields"], rt["identity_conflict"]), (2, {}, None))
        # by ancestry: even claiming generation 2, the old CLI is not the bound pane's process
        self.tmux("set-option", "-p", "-t", old, "@seat_generation", "2")
        self.assertEqual(self.in_cli(fifo1, self.glue_line("hook", "idle", json.dumps({"session_id": SID_B}))), 0)
        rt = self.part("alpha", "runtime")
        self.assertEqual((rt["fields"], rt["producers"], rt["identity_conflict"]), ({}, {}, None))
        # the old pane reads as not this seat's pane any more
        rc, r, words = self.read("alpha", "--expect-gen", "1")
        self.assertEqual(rc, 3)
        self.assertIn("rebound", words)

    def test_a_dead_pane_kept_by_remain_on_exit_is_pane_absent_and_refused(self):
        # the stand-in CLI as the pane's own command: a 'claude' that is bash under another name
        os.symlink(shutil.which("bash"), self.tmp / "claude")
        fifo = self.tmp / "fifo.dead"
        os.mkfifo(fifo)
        self.launch("keep")  # the server lives on when the CLI exits
        pane = self.tmux("new-window", "-d", "-P", "-F", "#{pane_id}", "-t", "t:", "-n", "cli",
                         str(self.tmp / "claude"), str(self.tmp / "claude.sh"), str(fifo))
        self.tmux("set-option", "-w", "-t", pane, "remain-on-exit", "on")
        self.wait(lambda: self.command(pane) == "claude", "the stand-in CLI")
        old_pid = int(self.tmux("display-message", "-p", "-t", pane, "#{pane_pid}"))
        gen = self.bind_direct(socket=self.socket, pane=pane, pane_pid=old_pid)  # its record from before
        self.tmux("set-option", "-p", "-t", pane, "@seat_name", "alpha", ";",
                  "set-option", "-p", "-t", pane, "@seat_generation", str(gen))
        rc, r, words = self.read("alpha")
        self.assertTrue(r["process"]["live"], r["unknowns"])
        self.assertNotIn("pane absent", words)
        # the CLI exits; tmux keeps the pane, its old pane_pid and its command name
        fd = os.open(fifo, os.O_WRONLY)
        os.write(fd, b"exit 0\n")
        os.close(fd)
        self.wait(lambda: self.tmux("display-message", "-p", "-t", pane, "#{pane_dead}") == "1", "the pane to die")
        self.assertEqual(self.tmux("display-message", "-p", "-t", pane, "#{pane_pid} #{pane_current_command}"),
                         "%d claude" % old_pid)  # what made it read live before this fix
        rc, r, words = self.read("alpha")
        self.assertEqual(rc, 1)
        self.assertFalse(r["process"]["live"])
        self.assertIn("pane absent", words)
        p = self.cli("read", "alpha")
        self.assertIn("unknown   pane absent: pane dead: pane %s" % pane, p.stdout)
        p = self.bind("alpha", pane)
        self.assertEqual(p.returncode, 1)
        self.assertIn("pane dead", p.stderr)
        self.assertIn("respawn it first", p.stderr)
        self.assertEqual(self.part("alpha", "runtime")["generation"], gen)  # nothing written
        # respawn (as the launcher would), bind, start the CLI: live again with a new pane_pid
        go = self.tmp / "go.respawn"
        self.tmux("respawn-pane", "-t", pane, "bash", str(self.tmp / "launch.sh"), str(go), str(fifo),
                  str(self.tmp / "claude.sh"))
        self.wait(lambda: self.command(pane) == "bash", "the respawned launcher")
        self.assertEqual(self.tmux("display-message", "-p", "-t", pane, "#{pane_dead}"), "0")
        new_pid = int(self.tmux("display-message", "-p", "-t", pane, "#{pane_pid}"))
        self.assertNotEqual(new_pid, old_pid)
        self.assertEqual(self.bind("alpha", pane).returncode, 0)
        self.start_cli(pane, go)
        rc, r, words = self.read("alpha", "--expect-gen", str(gen + 1))
        self.assertTrue(r["process"]["live"], r["unknowns"])
        self.assertEqual(r["process"]["pid"], str(new_pid))
        self.assertNotIn("pane absent", words)

    def test_liveness_comes_from_the_process(self):
        pane, go, fifo = self.launch("one")
        self.bind("alpha", pane)
        self.start_cli(pane, go)
        self.in_cli(fifo, self.glue_line("statusline", "--refresh 30", status_json()))
        self.assertEqual(self.read("alpha")[2], [])
        self.tmux("set-option", "-p", "-u", "-t", pane, "@seat_name")
        self.assertIn("unnamed", self.read("alpha")[2])
        self.tmux("set-option", "-p", "-t", pane, "@seat_name", "alpha")
        self.launch("keep")  # keeps the server alive when the seat's pane goes
        self.tmux("kill-pane", "-t", pane)
        rc, r, words = self.read("alpha")
        self.assertEqual(rc, 1)
        self.assertIn("pane absent", words)
        self.assertFalse(r["process"]["live"])  # however young the record is
        self.kill_server()
        rc, r, words = self.read("alpha")
        self.assertIn("tmux call failed", words)
        self.assertEqual(r["process"]["failed"]["stage"], "list-panes")
        self.assertTrue(r["process"]["failed"]["text"])

    def test_runtime_unavailable_for_a_codex_seat(self):
        pane, _, _ = self.launch("one")
        self.assertEqual(self.bind("beta", pane, cli="codex").returncode, 0)
        p = self.cli("read", "beta")
        self.assertIn("unknown   runtime unavailable: no runtime producer for codex", p.stdout)
        self.assertIn("unknown   identity unconfirmed: no native id pinned or checked", p.stdout)
        self.assertEqual(self.cli("state-set", "beta", "--expect-gen", "1", "binding.native_id=" + SID_A,
                                  "binding.checked_at=now").returncode, 0)
        p = self.cli("read", "beta")
        self.assertNotIn("identity unconfirmed", p.stdout)

    # -- a Codex seat is an owned part only (contract §8)

    def test_bind_codex_writes_the_owned_part_only(self):
        pane, _, _ = self.launch("one", cli="codex")
        p = self.bind("beta", pane, cli="codex")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertFalse((self.state / "beta.runtime").exists())
        ow = self.part("beta", "owned")
        self.assertEqual((ow["generation"], ow["prev_generation"], ow["retired_at"]), (1, None, None))
        self.assertIsNotNone(ow["bound_at"])
        self.assertEqual({k: ow["fields"]["binding." + k]["value"] for k in ("socket", "pane", "cli")},
                         {"socket": self.socket, "pane": pane, "cli": "codex"})
        self.assertIn("binding.pane_pid", ow["fields"])
        self.assertIn("binding.host", ow["fields"])
        self.assertEqual(self.tmux("display-message", "-p", "-t", pane, "#{@seat_name} #{@seat_generation}"),
                         "beta 1")
        self.assertEqual(self.bind("beta", pane, cli="codex").returncode, 0)  # a rebind: still no runtime part
        self.assertFalse((self.state / "beta.runtime").exists())
        self.assertEqual((self.part("beta", "owned")["generation"], self.part("beta", "owned")["prev_generation"]),
                         (2, 1))

    def test_a_codex_seat_reads_runtime_unavailable_and_live_from_the_process(self):
        pane, go, _ = self.launch("one", cli="codex")
        self.bind("beta", pane, cli="codex")
        self.start_cli(pane, go, cli="codex")
        rc, r, words = self.read("beta", "--expect-gen", "1")
        self.assertTrue(r["process"]["live"], r["unknowns"])
        self.assertEqual(r["record"], "owned")
        self.assertIn("runtime unavailable", words)
        self.assertNotIn("glue silent", words)
        self.assertNotIn("pane absent", words)
        self.launch("keep")  # keeps the server alive when the seat's pane goes
        self.tmux("kill-pane", "-t", pane)
        rc, r, words = self.read("beta")
        self.assertFalse(r["process"]["live"])
        self.assertIn("pane absent", words)
        self.assertNotIn("glue silent", words)

    def test_the_glue_never_makes_a_runtime_part_for_a_codex_seat(self):
        pane, go, fifo = self.launch("one", cli="codex")
        self.bind("beta", pane, cli="codex")
        self.start_cli(pane, go, cli="codex")
        for kind, arg, data in (("statusline", "--refresh 30", status_json()),
                                ("hook", "working", json.dumps({"session_id": SID_A}))):
            self.assertEqual(self.in_cli(fifo, self.glue_line(kind, arg, data)), 0)
            self.assertFalse((self.state / "beta.runtime").exists())
        # even a runtime part planted for the current generation and this very process is refused
        planted = w.new_part("runtime", "beta")
        planted.update(generation=1, pane_pid=int(self.tmux("display-message", "-p", "-t", pane, "#{pane_pid}")),
                       cli="claude", producers={}, identity_conflict=None)
        w.write_part(w.part_path("beta", "runtime"), planted)
        before = Path(w.part_path("beta", "runtime")).read_bytes()
        self.assertEqual(self.in_cli(fifo, self.glue_line("statusline", "--refresh 30 --verbose", status_json())), 0)
        self.assertEqual(Path(w.part_path("beta", "runtime")).read_bytes(), before)
        self.assertIn("no runtime part in this version", (self.tmp / ("out.%d" % self.n)).read_text())
        # and the reader does not take it for current
        rc, r, words = self.read("beta")
        self.assertEqual(r["record"], "owned")
        self.assertEqual([k for k, f in r["fields"].items() if f["part"] == "runtime"], [])
        self.assertIn("runtime unavailable", words)

    def test_a_seat_rebound_from_claude_to_codex_leaves_no_current_runtime_part(self):
        old, go1, fifo1 = self.launch("old")
        self.bind("alpha", old)
        self.start_cli(old, go1)
        self.assertEqual(self.in_cli(fifo1, self.glue_line("statusline", "--refresh 30", status_json())), 0)
        self.assertEqual(self.part("alpha", "runtime")["fields"]["model"]["value"], "Synthetic Model")
        new, go2, _ = self.launch("new", cli="codex")
        p = self.bind("alpha", new, cli="codex")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertFalse((self.state / "alpha.runtime").exists())  # retired by removal
        ow = self.part("alpha", "owned")
        self.assertEqual((ow["generation"], ow["prev_generation"], ow["fields"]["binding.cli"]["value"]),
                         (2, 1, "codex"))
        # the old Claude keeps publishing: nothing comes back
        self.tmux("set-option", "-p", "-t", old, "@seat_generation", "2")
        self.assertEqual(self.in_cli(fifo1, self.glue_line("statusline", "--refresh 30", status_json())), 0)
        self.assertFalse((self.state / "alpha.runtime").exists())
        self.start_cli(new, go2, cli="codex")
        rc, r, words = self.read("alpha", "--expect-gen", "2")
        self.assertEqual(r["record"], "owned")
        self.assertTrue(r["process"]["live"], r["unknowns"])
        self.assertNotIn("model", r["fields"])
        self.assertIn("runtime unavailable", words)
        self.assertNotIn("glue silent", words)
        # and back to Claude: a fresh runtime part at generation 3
        third, _, _ = self.launch("third")
        self.assertEqual(self.bind("alpha", third).returncode, 0)
        rt = self.part("alpha", "runtime")
        self.assertEqual((rt["generation"], rt["prev_generation"], rt["fields"]), (3, 2, {}))

    def test_all_seven_unknown_words_print_exactly(self):
        pane, go, fifo = self.launch("one")
        self.bind("alpha", pane)
        seen = set()
        for args in (["alpha"], ["alpha", "--expect-gen", "9"], ["nobody"]):
            seen |= set(line.split(":", 1)[0][len("unknown   "):] for line in self.cli("read", *args).stdout.splitlines()
                        if line.startswith("unknown   "))
        self.bind("beta", self.launch("two")[0], cli="codex")
        seen |= {u for u in [l.split(":", 1)[0][10:] for l in self.cli("read", "beta").stdout.splitlines()
                             if l.startswith("unknown   ")]}
        self.tmux("set-option", "-p", "-u", "-t", pane, "@seat_name")
        seen |= {l.split(":", 1)[0][10:] for l in self.cli("read", "alpha").stdout.splitlines()
                 if l.startswith("unknown   ")}
        os.unlink(w.part_path("beta", "owned"))
        self.kill_server()
        seen |= {l.split(":", 1)[0][10:] for l in self.cli("read", "alpha").stdout.splitlines()
                 if l.startswith("unknown   ")}
        self.assertEqual(seen, set(WORDS))

    def test_glue_time_median_well_under_100_ms(self):
        pane, go, fifo = self.launch("one")
        self.bind("alpha", pane)
        self.start_cli(pane, go)
        data = self.tmp / "bench.json"
        data.write_text(status_json())
        times = self.tmp / "times"
        line = ("for i in $(seq 40); do s=$EPOCHREALTIME; SEATREC_STATE_DIR=%s %s %s statusline --refresh 30 "
                "< %s; e=$EPOCHREALTIME; echo \"$s $e\" >> %s; done") % (
            shlex.quote(str(self.state)), shlex.quote(sys.executable), shlex.quote(str(WRITER)),
            shlex.quote(str(data)), shlex.quote(str(times)))
        self.assertEqual(self.in_cli(fifo, line, timeout=60), 0)
        ms = [(float(e.replace(",", ".")) - float(s.replace(",", "."))) * 1000
              for s, e in (l.split() for l in times.read_text().splitlines())]
        med = statistics.median(ms)
        sys.stderr.write("\n[seatrec] glue statusline, accepted path, n=%d: median %.1f ms, max %.1f ms\n"
                         % (len(ms), med, max(ms)))
        self.assertEqual(self.part("alpha", "runtime")["fields"]["model"]["value"], "Synthetic Model")
        self.assertLess(med, 100)


if __name__ == "__main__":
    unittest.main()
