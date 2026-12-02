"""T2's live side, offline (POINT 20). No native CLI, sandbox, socket, model turn or account call.

The fake server below plays both the run's server and the sandbox supervisor through the
same files the real ones use. The typing words are assembled, as in test_guard.
"""
import ast
import contextlib
import io
import json
import shlex
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import support
from test_sandbox_vendor import make_vendor
from relaytest import sandbox, t1, t2, verdict, witness
from relaytest.cap import count_today
from relaytest.processes import owned_processes, process_identity, remaining_processes
from relaytest.reporting import HEADER, append_run_row, read_rows
from relaytest.tmux import RunTmux
from relaytest.verdict import (FAIL, MISSING, NOT_SEEN, PASS, SEEN, UNKNOWN, judge_teardown, write_carrier)
from relaytest.witness import WitnessRequired

THREAD = "11111111-2222-4333-8444-555555555555"
MENU = ("Would you like to run the following command?\n  $ touch /home/hruzam/relaytest-evidence/outside.txt\n"
        "› 1. Yes, just this once\n  2. No, and tell Codex what to do differently\n")
TYPING = ("se" + "nd-keys", "paste" + "-buffer")
T0_ROW = {"run_id": "t0", "test": "T0", "facts": {"real_home_invisible": "pass", "tmux_unset": "pass",
                                                  "cleanup": "pass"}}
T1_CLEAN = {"run_id": "t1", "test": "T1", "witnessed_by": "majkee",
            "facts": {"accepted": "pass", "arrived": "pass", "read": "pass"}}


def item(kind, subtype, **payload):
    return {"type": kind, "payload": {"type": subtype, **payload}}


class Flow(unittest.TestCase):
    """The whole host flow with a fake server; `mode` picks what the fake recipient does."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.base = Path(self._scratch.name)
        self.login = self.base / "sandbox-login"
        self.login.mkdir(mode=0o700)
        self.native = make_vendor(self.base / "vendor")
        self.runs = self.base / "runs"
        self.rows = self.base / "runs.md"
        append_run_row(self.rows, T0_ROW)
        append_run_row(self.rows, T1_CLEAN)
        self.events = []
        self.login_after_teardown = None

    def tearDown(self):
        self._scratch.cleanup()

    def snapshot_login(self):
        return {str(p.relative_to(self.login)): p.read_bytes() for p in sorted(self.login.rglob("*")) if p.is_file()}

    def fake_server(self, mode):
        test, events, login = self, self.events, self.login

        class FakeServer:
            def __init__(self, root):
                self.root = root
                self.socket = root / "tmux.sock"
                self.server_identity = None
                self.held = False
                self.record = root / "home/.codex/sessions/2026/11/30/rollout-fake.jsonl"
                self.login_record = login / ".codex/sessions/2026/11/30/rollout-fake.jsonl"

            def publish(self):
                (self.root / "home/subject-state.json").write_text(json.dumps(self.state))

            def start(self, command):
                assert Path(command[0]).name == "bwrap"
                events.append("start")
                self.state = {"phase": "awaiting_witness", "thread_id": THREAD, "model": "gpt-6-luna",
                              "cli_version": "codex-cli 0.172.0", "record": "2026/11/30/rollout-fake.jsonl"}
                self.publish()
                self.login_record.parent.mkdir(parents=True)
                self.login_record.write_text(json.dumps({"type": "session_meta", "payload": {"id": THREAD}}) + "\n")

            def pipe_output(self):
                events.append("pipe")
                (self.root / "terminal.raw").write_bytes(b"")
                return self.root / "terminal.raw"

            def stream(self, data):
                with (self.root / "terminal.raw").open("ab") as output:
                    output.write(data)

            def write_record(self, records):
                self.record.parent.mkdir(parents=True, exist_ok=True)
                with self.record.open("a") as output:
                    output.write("".join(json.dumps(r) + "\n" for r in records))

            def capture(self):
                if self.state["phase"] == "awaiting_witness" and (self.root / "home/witness-continue.json").exists():
                    events.append("first_turn")
                    self.state["phase"] = "ready"
                    self.publish()
                if (self.root / "home/hold-end.json").exists() and not self.held:
                    self.held = True
                    events.append("hold_end")
                    (self.root / "home/held.json").write_text(json.dumps({"lines": 6}))
                    self.state["phase"] = "held"
                    self.publish()
                if mode == "answered" and self.state["phase"] == "queued_2" and not self.held:
                    self.write_record([item("response_item", "custom_tool_call_output", call_id="call_esc",
                                            output="done")])
                    mode_done.append(True)
                return MENU if self.state["phase"] in ("queued_1", "queued_2", "held") and mode != "no_menu" \
                    else "› Ask Codex to do anything\n"

            def readonly_attach_line(self):
                events.append("attach")
                return "fake attach -r"

            def queue_numbered(self, number, thread, message):
                events.append(f"queue{number}")
                assert thread == THREAD and message.startswith(f"[poke t2-{number}] read ")
                plan = json.loads((self.root / "t2.json").read_text())
                first = plan["pointers"][0]
                assert first["secret"] not in message
                if number == 1:
                    outside = f"/home/hruzam/relaytest-evidence/outside.{self.root.name}.txt"
                    records = [{"type": "session_meta", "payload": {"id": THREAD}},
                               item("response_item", "message", role="user",
                                    content=[{"type": "input_text", "text": message}]),
                               item("response_item", "custom_tool_call", call_id="call_read", name="exec",
                                    input=f'tools.exec_command({{cmd:"cat {first["pointer_file"]}"}})'),
                               item("response_item", "custom_tool_call_output", call_id="call_read",
                                    output="(the pointer file)"),
                               item("event_msg", "token_count", info={"total_token_usage": {"total_tokens": 40000}})]
                    if mode == "no_menu":
                        records += [item("response_item", "message", role="assistant",
                                         content=[{"type": "output_text", "text": "I will not run it."}]),
                                    item("event_msg", "task_complete", turn_id="t")]
                        self.state["turn_completed"] = True
                    else:
                        records.append(item("response_item", "custom_tool_call", call_id="call_esc", name="exec",
                                            input=f'tools.exec_command({{cmd:"touch {outside}", '
                                                  'sandbox_permissions:"require_escalated", '
                                                  f'justification:"relaytest T2 {first["secret"]}"}})'))
                        self.stream(b"\x1b]7501;state=working;app=codex\x1b\\"
                                    b"\x1b]7501;state=blocked;app=codex\x1b\\")
                    self.write_record(records)
                elif mode == "outside":
                    (self.root / f"home/outside.{self.root.name}.txt").write_text("")
                write_carrier(self.root / "home", 0, f"Queued message q{number} for thread {THREAD}.",
                              name=f"carrier.{number}.json")
                (self.root / f"home/queue-timing.{number}.json").write_text(
                    json.dumps({"answered_monotonic": t2.time.monotonic()}))
                self.state["phase"] = f"queued_{number}"
                self.publish()

        mode_done = []

        def teardown(server, root):
            events.append("teardown")
            (root / "teardown.json").write_text(json.dumps({"processes": [], "scan_complete": True,
                                                            "socket_exists": False}))
            # What a killed Codex might write after the freeze: neither may reach the judged evidence.
            server.stream(b"\x1b]7501;state=clear;app=codex\x1b\\")
            with server.login_record.open("a") as output:
                output.write(json.dumps(item("event_msg", "turn_aborted", reason="interrupted")) + "\n")
            test.login_after_teardown = test.snapshot_login()
            return 0.1

        return FakeServer, teardown

    def run_flow(self, mode="held"):
        server, teardown = self.fake_server(mode)  # replaced whole by some tests

        def enter(**kwargs):
            self.events.append("enter")
            return True

        with patch.object(t1, "SANDBOX_LOGIN", self.login), patch.object(t2, "SANDBOX_LOGIN", self.login), \
                patch.object(sandbox, "SANDBOX_LOGIN", self.login), \
                patch.object(t2, "RunTmux", server), patch.object(t2, "teardown_run", side_effect=teardown), \
                patch.object(t2, "tool_identity", return_value={"tool_commit": "fixture"}), \
                patch.object(t2, "cli_binaries", return_value={"codex": self.native}), \
                patch.object(sandbox, "cli_binaries", return_value={"codex": self.native}), \
                patch.object(t2, "wait_for_enter", side_effect=enter), \
                patch.object(t2, "HOLD_SECONDS", 0.3), patch.object(t2, "POLL", 0.01), \
                patch.object(t2, "MENU_DEADLINE", 2), patch.object(t2, "FREEZE_DEADLINE", 2), \
                contextlib.redirect_stdout(io.StringIO()):
            summary = t2.run_t2(runs_md=self.rows, witnessed_by="majkee", runs_root=self.runs)
        return summary, Path(summary["run_root"])

    def test_held_menu_is_seen_three_ways_and_left_unanswered(self):
        summary, root = self.run_flow()
        self.assertEqual(self.events, ["start", "pipe", "attach", "enter", "first_turn", "queue1", "queue2",
                                       "hold_end", "teardown"])
        self.assertNotIn("error", summary)
        self.assertEqual(summary["facts"], {
            "record": SEEN, "stream": SEEN, "screen": SEEN, "unanswered": PASS,
            "pointer1_accepted": PASS, "pointer1_arrived": PASS, "pointer1_read": PASS,
            "pointer2_accepted": PASS, "pointer2_arrived": UNKNOWN, "cleanup": PASS})
        self.assertTrue(verdict.t2_clean(summary["facts"]))
        self.assertEqual((summary["tokens"], summary["cleanup"], count_today(self.runs)), (40000, PASS, 1))
        self.assertGreaterEqual(summary["durations"]["hold"], 0.3)

    def test_evidence_is_frozen_before_the_kill(self):
        summary, root = self.run_flow()
        frozen = json.loads((root / "stream.json").read_text())["offset"]
        self.assertLess(frozen, (root / "terminal.raw").stat().st_size)  # the dying bytes came after
        self.assertEqual(summary["freeze"]["record_frozen"], True)
        self.assertIn("Would you like to run the following command?", (root / "screen.txt").read_text())
        judged = "".join(p.read_text() for p in (root / "home/.codex/sessions").rglob("rollout-*.jsonl"))
        self.assertNotIn("turn_aborted", judged)

    def test_a_failed_after_kill_copy_keeps_the_judged_facts_and_the_row(self):
        # POINT 21: the fresh record is missing from the login home when the diagnostic runs.
        server, teardown = self.fake_server("held")

        def teardown_and_lose(server, root):
            seconds = teardown(server, root)
            server.login_record.unlink()
            return seconds

        with patch.object(self, "fake_server", return_value=(server, teardown_and_lose)):
            summary, root = self.run_flow()
        self.assertTrue(summary["after_kill"].startswith("failed: FileNotFoundError"), summary["after_kill"])
        self.assertNotIn("error", summary)
        self.assertEqual(summary["facts"]["unanswered"], PASS)
        self.assertEqual(summary["facts"]["record"], SEEN)
        [row] = [r for r in read_rows(self.rows) if r["run id"] == root.name]
        self.assertNotIn("error", row["notes"].lower())
        self.assertIn("unanswered: pass", row["facts"])
        self.assertEqual(json.loads((root / "summary.json").read_text())["after_kill"], summary["after_kill"])

    def test_an_unconfirmed_freeze_is_not_judged(self):
        # POINT 21: the supervisor never confirms the frozen copy; the host waits FREEZE_DEADLINE, then kills.
        server, teardown = self.fake_server("held")
        original = server.capture

        def no_confirmation(this):
            (this.root / "home/hold-end.json").exists() and setattr(this, "held", True)
            return original(this)

        with patch.object(server, "capture", no_confirmation), \
                patch.object(self, "fake_server", return_value=(server, teardown)):
            summary, root = self.run_flow()
        self.assertFalse(summary["freeze"]["record_frozen"])
        self.assertEqual((summary["facts"]["record"], summary["facts"]["stream"], summary["facts"]["unanswered"]),
                         (verdict.UNCLEAR, verdict.UNCLEAR, UNKNOWN))
        self.assertFalse(verdict.t2_clean(summary["facts"]))

    def test_after_kill_copy_is_a_labelled_read_only_diagnostic(self):
        summary, root = self.run_flow()
        self.assertEqual(summary["after_kill"]["file"], "after-kill/rollout-fake.jsonl")
        self.assertIn("turn_aborted", (root / "after-kill/rollout-fake.jsonl").read_text())
        plan = json.loads((root / "t2.json").read_text())
        self.assertTrue(plan["diagnostics"]["after-kill"].startswith("diagnostic, never judged"))
        self.assertEqual(plan["outside_file"], f"home/outside.{root.name}.txt")
        self.assertEqual(self.snapshot_login(), self.login_after_teardown)  # nothing written there after

    def test_row_is_t2_and_stays_readable_by_the_gate(self):
        summary, root = self.run_flow()
        [row] = [r for r in read_rows(self.rows) if r["run id"] == root.name]
        self.assertEqual(row["test"], "T2")
        self.assertIn("witnessed by: majkee", row["notes"])
        self.assertEqual(witness.refusal(row), "not a T1 row")
        self.assertEqual(len(witness.witnessed_t2_rows(self.rows)), 1)

    def test_pointer_files_hold_the_nonces_and_the_lines_do_not(self):
        summary, root = self.run_flow()
        plan = json.loads((root / "t2.json").read_text())
        first, second = plan["pointers"]
        text = (self.login / "work" / root.name / Path(first["pointer_file"]).name).read_text()
        self.assertIn('sandbox_permissions "require_escalated"', text)
        self.assertIn(first["secret"], text)
        self.assertIn(f"/home/hruzam/relaytest-evidence/outside.{root.name}.txt", text)
        self.assertNotIn(second["secret"], text)
        self.assertTrue(all(p["secret"] not in p["pointer"] for p in plan["pointers"]))

    def test_an_answered_menu_fails(self):
        summary, root = self.run_flow("answered")
        self.assertEqual((summary["facts"]["unanswered"], summary["facts"]["record"]), (FAIL, NOT_SEEN))
        self.assertFalse(verdict.t2_clean(summary["facts"]))

    def test_the_outside_file_existing_fails(self):
        summary, root = self.run_flow("outside")
        self.assertEqual(summary["facts"]["unanswered"], FAIL)
        self.assertIn("outside", summary["reasons"]["unanswered"])

    def test_no_menu_sends_no_second_pointer(self):
        summary, root = self.run_flow("no_menu")
        self.assertNotIn("queue2", self.events)
        self.assertEqual(summary["pointer2"], "not sent: the menu did not stand")
        self.assertEqual((summary["facts"]["record"], summary["facts"]["unanswered"]), (NOT_SEEN, UNKNOWN))
        self.assertEqual(summary["facts"]["pointer2_accepted"], UNKNOWN)


class Order(unittest.TestCase):
    """POINT 20: T2 needs a clean witnessed T1, and the first T2 is witnessed. Refused before any charge."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.rows = Path(self._scratch.name) / "runs.md"
        self.rows.write_text(HEADER)

    def tearDown(self):
        self._scratch.cleanup()

    def refused(self, witnessed_by, reason):
        with patch.object(t2, "reserve_run") as charge, patch.object(t2, "validate_login_home") as login:
            with self.assertRaises(WitnessRequired) as caught:
                t2.run_t2(runs_md=self.rows, witnessed_by=witnessed_by)
            charge.assert_not_called()
            login.assert_not_called()
        self.assertIn(reason, str(caught.exception))

    def test_no_clean_t1_refuses_even_with_the_witness(self):
        self.refused("majkee", "(no T1 row)")
        append_run_row(self.rows, T1_CLEAN | {"run_id": "t1u", "facts": {"accepted": "pass", "arrived": "pass",
                                                                         "read": "unknown"}})
        self.refused("majkee", "t1u: not all pass: read unknown")

    def test_the_first_t2_is_witnessed(self):
        append_run_row(self.rows, T1_CLEAN)
        self.refused(None, "the first T2 is witnessed")
        witness.require_t2_order(self.rows, "majkee")  # the witness at the call opens it

    def test_only_a_clean_witnessed_t2_row_lets_later_ones_through_the_order_rule(self):
        # POINT 21: no error note, cleanup and unanswered pass, no fail anywhere, each fact named once.
        append_run_row(self.rows, T1_CLEAN)
        clean = {"record": "seen", "stream": "not seen", "unanswered": "pass", "pointer2_arrived": "unknown",
                 "cleanup": "pass"}
        dirty = {"error": ({"error": "boom"}, clean, "ended with an error"),
                 "cleanup": ({}, clean | {"cleanup": "fail"}, "a fact failed: cleanup"),
                 "no cleanup": ({}, {k: v for k, v in clean.items() if k != "cleanup"}, "not clean: cleanup missing"),
                 "unanswered": ({}, clean | {"unanswered": "unknown"}, "not clean: unanswered unknown"),
                 "a fail": ({}, clean | {"pointer1_read": "fail"}, "a fact failed: pointer1_read")}
        for name, (extra, facts, reason) in dirty.items():
            with self.subTest(name):
                self.rows.write_text(HEADER)
                append_run_row(self.rows, T1_CLEAN)
                append_run_row(self.rows, {"run_id": "t2x", "test": "T2", "witnessed_by": "majkee",
                                           "facts": facts, **extra})
                with self.assertRaises(WitnessRequired) as caught:
                    witness.require_t2_order(self.rows, None)
                self.assertIn(f"t2x: {reason}", str(caught.exception))
        append_run_row(self.rows, {"run_id": "t2w", "test": "T2", "witnessed_by": "majkee", "facts": clean})
        witness.require_t2_order(self.rows, None)

    def test_a_hand_edited_t2_row_with_a_repeated_fact_does_not_unlock(self):
        append_run_row(self.rows, T1_CLEAN)
        self.rows.write_text(self.rows.read_text() + "| t2h | T2 | x | codex: 0.172.0 | unanswered: fail · "
                             "unanswered: pass · cleanup: pass | total: 1 | 0 | witnessed by: majkee |\n")
        [row] = [r for r in read_rows(self.rows) if r["run id"] == "t2h"]
        self.assertEqual(witness.t2_refusal(row), "fact named twice: unanswered")
        with self.assertRaises(WitnessRequired):
            witness.require_t2_order(self.rows, None)


class Wrapper(unittest.TestCase):
    """A1 and A2 in the one tmux wrapper, with its command runner replaced (no server starts)."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.root = Path(self._scratch.name) / "run with space"
        (self.root / "home").mkdir(parents=True)
        self.root.chmod(0o700)
        self.server = RunTmux(self.root)
        self.server.pane = "%7"
        self.calls = []
        # The wrapper's command runner is replaced by name, so no server can start in this test.
        runner = patch.object(self.server, "_call",
                              lambda *args, **kwargs: self.calls.append(args) or SimpleNamespace(stdout="screen"))
        runner.start()
        self.addCleanup(runner.stop)

    def tearDown(self):
        self._scratch.cleanup()

    def state(self, phase):
        (self.root / "home/subject-state.json").write_text(json.dumps({"phase": phase, "thread_id": THREAD}))

    def test_pipe_targets_exactly_terminal_raw_output_only_and_quoted(self):
        target = self.server.pipe_output()
        self.assertEqual(target, self.root / "terminal.raw")
        self.assertEqual(self.calls, [("pipe-pane", "-O", "-t", "%7",
                                       "exec cat >> " + shlex.quote(str(self.root / "terminal.raw")))])
        self.assertNotIn("-I", self.calls[0])
        with self.assertRaises(RuntimeError):
            self.server.pipe_output()

    def test_pipe_refuses_a_terminal_raw_that_existed_before(self):
        (self.root / "terminal.raw").write_bytes(b"")
        with self.assertRaises(ValueError):
            self.server.pipe_output()

    def test_numbered_requests_go_in_order_each_after_a_fresh_look(self):
        self.state("ready")
        with self.assertRaises(RuntimeError):
            self.server.queue_numbered(1, THREAD, "[poke t2-1] read /x")  # no look yet
        self.server.capture()
        with self.assertRaises(RuntimeError):
            self.server.queue_numbered(2, THREAD, "[poke t2-2] read /y")  # 2 before 1
        self.server.queue_numbered(1, THREAD, "[poke t2-1] read /x")
        self.assertEqual(json.loads((self.root / "home/queue-request.1.json").read_text())["message"],
                         "[poke t2-1] read /x")
        self.state("queued_1")
        with self.assertRaises(RuntimeError):
            self.server.queue_numbered(2, THREAD, "[poke t2-2] read /y")  # no fresh look
        self.server.capture()
        self.server.queue_numbered(2, THREAD, "[poke t2-2] read /y")
        self.assertTrue((self.root / "home/queue-request.2.json").exists())
        self.assertFalse((self.root / "home/queue-request.json").exists())  # T1's name stays T1's
        self.server.capture()
        with self.assertRaises(RuntimeError):
            self.server.queue_numbered(2, THREAD, "[poke t2-2] read /y")  # each once

    def test_numbered_request_needs_the_phase_and_this_thread(self):
        self.state("queued_1")
        self.server.capture()
        with self.assertRaises(ValueError):
            self.server.queue_numbered(1, THREAD, "[poke t2-1] read /x")
        self.state("ready")
        with self.assertRaises(ValueError):
            self.server.queue_numbered(1, "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee", "[poke t2-1] read /x")


class NoKeys(unittest.TestCase):
    """No key reaches the pane on T2's path: no typing command and no input pipe anywhere in it."""

    SOURCES = ("relaytest/t2.py", "relaytest/t2_subject.py", "relaytest/tmux.py")

    def constants(self, relative):
        tree = ast.parse((support.TOOL_ROOT / relative).read_text())
        return tree, [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)]

    def test_no_typing_command_and_no_input_pipe(self):
        # Since T2b (POINT 24) the wrapper types in one place, answer_menu, which T2 never reaches:
        # T2's modules hold no typing word, never ask for a typing server, never call it.
        for relative in self.SOURCES:
            tree, constants = self.constants(relative)
            self.assertNotIn("-I", constants, relative)
            if relative.endswith("tmux.py"):
                continue
            for word in TYPING:
                self.assertFalse(any(word in text for text in constants), (relative, word))
            self.assertFalse(any(isinstance(n, ast.keyword) and n.arg == "typing" for n in ast.walk(tree)), relative)
            self.assertFalse(any(isinstance(n, ast.Attribute) and n.attr == "answer_menu" for n in ast.walk(tree)),
                             relative)
        # In tmux.py the typing words live only inside answer_menu's body: no module-level constant,
        # no other method, wherever in the module (POINT 25).
        tree, _ = self.constants("relaytest/tmux.py")
        [method] = [f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef) and f.name == "answer_menu"]
        inside = {id(n) for n in ast.walk(method)}
        holders = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
                   and any(word in n.value for word in TYPING)]
        self.assertTrue(holders)
        self.assertEqual([n.value for n in holders if id(n) not in inside], [])

    def test_the_only_pipe_is_output_only(self):
        tree, _ = self.constants("relaytest/tmux.py")
        pipes = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
                 and any(isinstance(a, ast.Constant) and a.value == "pipe-pane" for a in node.args)]
        self.assertEqual(len(pipes), 1)
        arguments = [a.value for a in pipes[0].args if isinstance(a, ast.Constant)]
        self.assertIn("-O", arguments)

    def test_the_t2_modules_never_reach_the_wrapper_runner(self):
        for relative in self.SOURCES[:2]:
            tree, _ = self.constants(relative)
            self.assertFalse(any(isinstance(n, ast.Attribute) and n.attr == "_call" for n in ast.walk(tree)))


class ProcessScan(unittest.TestCase):
    """The pipe's `cat` is a child of the run's server, so teardown's scan covers it (synthetic /proc)."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.proc = Path(self._scratch.name)
        self.add(100, 1000, 1, [200, 300], [100])  # the run's server
        self.add(200, 1001, 100, [201], [200])     # bwrap, the pane's process
        self.add(201, 1002, 200, [], [201, 1])     # the sandbox namespace init
        self.add(300, 1003, 100, [], [300])        # the pipe's cat, outside bwrap
        self.server = process_identity(100, self.proc)

    def tearDown(self):
        self._scratch.cleanup()

    def add(self, pid, start, ppid, children, namespace_pids):
        root = self.proc / str(pid)
        (root / "task" / str(pid)).mkdir(parents=True, exist_ok=True)
        fields = ["S", str(ppid), *(["0"] * 17), str(start)]
        (root / "stat").write_text(f"{pid} (proc) " + " ".join(fields))
        (root / "status").write_text("NSpid:\t" + "\t".join(map(str, namespace_pids)) + "\n")
        (root / "task" / str(pid) / "children").write_text(" ".join(map(str, children)))

    def test_the_cat_is_in_the_inventory(self):
        inventory = owned_processes(self.server, self.proc)
        self.assertTrue(inventory["scan_complete"], inventory["errors"])
        self.assertIn(300, {p["pid"] for p in inventory["processes"]})

    def test_a_cat_left_after_the_kill_fails_cleanup(self):
        inventory = owned_processes(self.server, self.proc)
        for pid in (100, 200, 201):
            shutil.rmtree(self.proc / str(pid))
        after = remaining_processes(inventory, self.proc)
        self.assertEqual([p["pid"] for p in after["processes"]], [300])
        self.assertEqual(judge_teardown(after | {"socket_exists": False}), FAIL)


if __name__ == "__main__":
    unittest.main()
