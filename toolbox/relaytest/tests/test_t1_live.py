"""Cartan-owned T1 flow tests. No native CLI, sandbox, socket or account call."""
import json
import io
import os
import contextlib
import shlex
import stat
from types import SimpleNamespace
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import MagicMock, patch

import support
from test_sandbox_vendor import make_vendor
from relaytest import models, sandbox, t1, t1_subject, verdict
from relaytest.cap import count_today
from relaytest.reporting import HEADER, append_run_row
from relaytest.tmux import RunTmux
from relaytest.verdict import write_carrier
from relaytest.witness import WitnessRequired

THREAD = "11111111-2222-4333-8444-555555555555"
FOREIGN = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"


def model(name, **extra):
    return {"model": name, "hidden": False, "supportedReasoningEfforts": [{"reasoningEffort": "low"}], **extra}


class UnlabelledCatalog(unittest.TestCase):
    IDS = ("gpt-6.2-sol", "gpt-6.2-astra", "gpt-6.1-terra", "gpt-6.1-sol",
           "gpt-6-astra", "gpt-6-sol", "gpt-6-luna", "gpt-5.6-sol",
           "gpt-5.6-terra", "gpt-5.6-luna")
    ELIGIBLE = ("gpt-5.6-luna", "gpt-5.6-sol", "gpt-5.6-terra", "gpt-6-astra",
                "gpt-6-luna", "gpt-6-sol", "gpt-6.1-terra", "gpt-6.2-astra", "gpt-6.2-sol")

    def catalog(self):
        # Synthetic eligibility fields only; no other private catalog fields copied.
        return [model(name, availabilityNux={"message": "not offered"}
                      if name == "gpt-6.1-sol" else None) for name in self.IDS]

    def test_explicit_unlabelled_ids_are_accepted_without_name_guessing(self):
        for name in self.ELIGIBLE:
            with self.subTest(name=name):
                self.assertEqual(models.choose_smallest(self.catalog(), name), name)

    def test_unlabelled_error_lists_sorted_eligible_ids(self):
        expected = "the account catalog has no nano/mini label; choose --model among: " + ", ".join(self.ELIGIBLE)
        for entries in (self.catalog(), list(reversed(self.catalog()))):
            with self.assertRaises(RuntimeError) as caught:
                models.choose_smallest(entries)
            self.assertEqual(str(caught.exception), expected)

    def test_invalid_explicit_id_names_eligible_choices(self):
        for requested in ("gpt-6.1-sol", "not-advertised", "GPT-6-LUNA", "gpt-6-luna-extra"):
            with self.subTest(requested=requested), self.assertRaises(ValueError) as caught:
                models.choose_smallest(self.catalog(), requested)
            self.assertIn(", ".join(self.ELIGIBLE), str(caught.exception))

    def test_unlabelled_fallback_keeps_hidden_availability_and_effort_filters(self):
        entries = [model("gpt-6.2-sol"), model("gpt-6-luna", hidden=True),
                   model("gpt-6.1-sol", availabilityNux={"message": "not offered"}),
                   model("gpt-5.6-luna", supportedReasoningEfforts=[{"reasoningEffort": "high"}])]
        for requested in ("gpt-6-luna", "gpt-6.1-sol", "gpt-5.6-luna"):
            with self.subTest(requested=requested), self.assertRaises(ValueError) as caught:
                models.choose_smallest(entries, requested)
            self.assertTrue(str(caught.exception).endswith("choose --model among: gpt-6.2-sol"))
        self.assertEqual(models.choose_smallest(entries, "gpt-6.2-sol"), "gpt-6.2-sol")

    def test_labelled_candidates_still_require_the_smallest_labelled_tier(self):
        entries = self.catalog() + [model("codex-mini"), model("codex-nano")]
        self.assertEqual(models.choose_smallest(entries), "codex-nano")
        self.assertEqual(models.choose_smallest(entries, "codex-nano"), "codex-nano")
        for requested in ("codex-mini", "gpt-6-luna"):
            with self.subTest(requested=requested), self.assertRaises(ValueError) as caught:
                models.choose_smallest(entries, requested)
            self.assertEqual(str(caught.exception), "requested model is not an available smallest-tier low-effort model")

    def test_ineligible_labels_do_not_block_the_explicit_fallback(self):
        entries = [model("codex-nano", hidden=True), model("codex-mini", supportedReasoningEfforts=[]),
                   model("gpt-6-luna")]
        self.assertEqual(models.choose_smallest(entries, "gpt-6-luna"), "gpt-6-luna")


class T0Qualification(unittest.TestCase):
    CLEAN = "real_home_invisible: pass · tmux_unset: pass · cleanup: pass"

    def runs(self, folder, facts):
        path = Path(folder) / "runs.md"
        rows = [f"| r{index} | T0 | fixture | — | {value} | — | 0 | — |\n"
                for index, value in enumerate(facts)]
        path.write_text(HEADER + "".join(rows))
        return path

    def test_repeated_cleanup_fail_then_pass_does_not_qualify(self):
        with tempfile.TemporaryDirectory() as folder:
            path = self.runs(folder, ["cleanup: fail · real_home_invisible: pass · tmux_unset: pass · cleanup: pass"])
            with self.assertRaises(RuntimeError):
                t1.require_t0(path)

    def test_key_and_value_whitespace_is_trimmed_before_duplicate_check(self):
        with tempfile.TemporaryDirectory() as folder:
            path = self.runs(folder, ["cleanup : fail · cleanup: pass · real_home_invisible: pass · tmux_unset: pass"])
            with self.assertRaises(RuntimeError):
                t1.require_t0(path)
            path = self.runs(folder, ["real_home_invisible :  pass · tmux_unset:   pass · cleanup:  pass"])
            t1.require_t0(path)

    def test_empty_facts_cell_does_not_qualify(self):
        with tempfile.TemporaryDirectory() as folder:
            path = self.runs(folder, [""])
            with self.assertRaises(RuntimeError):
                t1.require_t0(path)

    def test_any_repeated_fact_key_rejects_that_row(self):
        for extra in ("cleanup: pass", "extra: pass · extra: pass"):
            with self.subTest(extra=extra), tempfile.TemporaryDirectory() as folder:
                path = self.runs(folder, [self.CLEAN + " · " + extra])
                with self.assertRaises(RuntimeError):
                    t1.require_t0(path)

    def test_bad_row_does_not_hide_a_separate_clean_t0(self):
        with tempfile.TemporaryDirectory() as folder:
            path = self.runs(folder, [self.CLEAN + " · cleanup: pass", self.CLEAN])
            t1.require_t0(path)


class TokenUsageSources(unittest.TestCase):
    def write_rollout(self, root, name, usages):
        path = root / "home/.codex/sessions" / ("rollout-" + name + ".jsonl")
        path.parent.mkdir(parents=True, exist_ok=True)
        events = [{"type": "session_meta", "payload": {"id": "fixture-thread"}}]
        events += [{"type": "event_msg", "payload": {"type": "token_count",
                    "info": {"total_token_usage": usage}}} for usage in usages]
        path.write_text("".join(json.dumps(event) + "\n" for event in events))
        return path

    def test_one_rollout_returns_its_last_total(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            last = {"input_tokens": 17, "total_tokens": 21}
            self.write_rollout(root, "only", [{"total_tokens": 10}, last])
            self.assertEqual(t1.token_usage(root), last)

    def test_two_token_rollouts_are_unknown_in_both_walk_orders(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            first = self.write_rollout(root, "a", [{"total_tokens": 11}])
            second = self.write_rollout(root, "b", [{"total_tokens": 22}])
            for order in ((first, second), (second, first)):
                with self.subTest(order=[p.name for p in order]), \
                        patch.object(Path, "rglob", return_value=iter(order)):
                    self.assertIsNone(t1.token_usage(root))

    def test_metadata_only_rollout_does_not_make_tokens_ambiguous(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            metadata = self.write_rollout(root, "meta", [])
            tokens = self.write_rollout(root, "tokens", [{"total_tokens": 33}])
            for order in ((metadata, tokens), (tokens, metadata)):
                with self.subTest(order=[p.name for p in order]), \
                        patch.object(Path, "rglob", return_value=iter(order)):
                    self.assertEqual(t1.token_usage(root), {"total_tokens": 33})

    def test_another_token_source_without_totals_is_still_ambiguous(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.write_rollout(root, "known", [{"total_tokens": 10}])
            self.write_rollout(root, "incomplete", [None])
            self.assertIsNone(t1.token_usage(root))

    def test_no_rollout_is_unknown(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertIsNone(t1.token_usage(Path(folder)))

    def test_message_body_is_not_inspected_to_choose_token_totals(self):
        class Message(dict):
            def get(self, key, default=None):
                if key != "type":
                    raise AssertionError("message content must not be inspected")
                return "response_item"

        token = {"type": "event_msg", "payload": {"type": "token_count",
                 "info": {"total_token_usage": {"total_tokens": 8}}}}
        with tempfile.TemporaryDirectory() as folder, \
                patch.object(Path, "rglob", return_value=iter([Path(folder) / "rollout-only.jsonl"])), \
                patch.object(t1, "read_events", return_value=[Message(), token]):
            self.assertEqual(t1.token_usage(Path(folder)), {"total_tokens": 8})


class ModelChoice(unittest.TestCase):
    def test_smallest_advertised_tier_is_pinned(self):
        self.assertEqual(models.choose_smallest([model("codex-large"), model("codex-mini")]), "codex-mini")
        self.assertEqual(models.choose_smallest([model("codex-mini"), model("codex-nano")]), "codex-nano")

    def test_ambiguous_smallest_tier_requires_an_explicit_advertised_id(self):
        choices = [model("old-mini"), model("new-mini")]
        with self.assertRaisesRegex(RuntimeError, "--model"):
            models.choose_smallest(choices)
        self.assertEqual(models.choose_smallest(choices, "new-mini"), "new-mini")

    def test_larger_unavailable_or_hidden_model_cannot_be_selected(self):
        choices = [model("codex-mini"), model("codex-nano", hidden=True)]
        with self.assertRaises(ValueError):
            models.choose_smallest(choices, "codex-nano")
        with self.assertRaises(RuntimeError):
            models.choose_smallest([model("codex-mini", availabilityNux={"message": "not offered"})])
        with self.assertRaises(RuntimeError):
            models.choose_smallest([model("codex-mini", supportedReasoningEfforts=[])])

    def test_unlabelled_catalog_does_not_silently_pick_a_large_model(self):
        with self.assertRaises(RuntimeError):
            models.choose_smallest([model("unclassified-model")])

    def test_model_metadata_rpc_has_no_turn_request_and_closes_its_child(self):
        class Input(io.BytesIO):
            def close(self):
                self.sent = self.getvalue()
                super().close()

        receive, send = os.pipe()
        stream = os.fdopen(receive, "rb")
        os.write(send, b'{"id":1,"result":{}}\n' + json.dumps({"id": 2, "result": {
            "data": [model("codex-mini")], "nextCursor": None}}).encode() + b"\n")
        os.close(send)
        child = MagicMock(stdin=Input(), stdout=stream)
        with tempfile.TemporaryDirectory() as scratch, patch.object(models.subprocess, "Popen", return_value=child):
            self.assertEqual(models.fetch_models(Path(scratch))[0]["model"], "codex-mini")
        sent = [json.loads(line) for line in child.stdin.sent.splitlines()]
        self.assertEqual([item["method"] for item in sent], ["initialize", "initialized", "model/list"])
        self.assertTrue(child.stdin.closed)
        self.assertTrue(stream.closed)
        child.terminate.assert_called_once_with()
        child.wait.assert_called_once()


class SandboxAndIdentity(unittest.TestCase):
    def test_login_mount_is_whole_and_only_the_exact_source_is_allowed(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            command = sandbox.sandbox_command(root, ["/bin/true"], home_source=sandbox.SANDBOX_LOGIN)
            source = command.index(str(sandbox.SANDBOX_LOGIN))
            self.assertEqual(command[source - 1:source + 2], ["--bind", str(sandbox.SANDBOX_LOGIN), str(sandbox.SANDBOX_HOME)])
            for source in (Path("/home/hruzam/.codex"), Path("/home/hruzam/.claude"), sandbox.SANDBOX_LOGIN / ".codex"):
                with self.assertRaises(ValueError):
                    sandbox.sandbox_command(root, ["/bin/true"], home_source=source)

    def test_launch_pins_model_low_effort_and_native_permissions_without_config_writes(self):
        command = t1_subject.cli_command("codex-mini", Path("/isolated/work/run"))
        self.assertIn('model_reasoning_effort="low"', command)
        self.assertEqual(command[command.index("-m") + 1], "codex-mini")
        self.assertEqual(command[command.index("-s") + 1], "workspace-write")
        self.assertEqual(command[command.index("-a") + 1], "never")
        self.assertNotIn("resume", command)

    def test_uuid_is_derived_from_owned_record_and_work_folder(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "record.jsonl"
            path.write_text(json.dumps({"type": "session_meta", "payload": {"id": THREAD, "cwd": "/work/this"}}) + "\n")
            self.assertEqual(t1_subject.thread_from_record(path, Path("/work/this")), THREAD)
            self.assertIsNone(t1_subject.thread_from_record(path, Path("/work/other")))
            with patch.object(t1_subject.subprocess, "run") as execute:
                with self.assertRaises(ValueError):
                    t1_subject.perform_queue(path, Path("/work/this"), {"thread_id": FOREIGN, "message": "[poke t1] read /point"})
                execute.assert_not_called()

    def test_native_queue_is_a_child_of_the_same_supervisor(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "record.jsonl"
            path.write_text(json.dumps({"type": "session_meta", "payload": {"id": THREAD, "cwd": "/work/this"}}))
            with patch.object(t1_subject.subprocess, "run") as execute:
                t1_subject.perform_queue(path, Path("/work/this"), {"thread_id": THREAD, "message": "[poke t1] read /point"})
                self.assertEqual(execute.call_args.args[0], ["codex", "queue", "--thread", THREAD, "--message", "[poke t1] read /point"])

    def test_wrapper_requires_a_screen_read_and_its_own_ready_thread(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            (root / "home").mkdir()
            (root / "home/subject-state.json").write_text(json.dumps({"phase": "ready", "thread_id": THREAD}))
            server = RunTmux(root)
            with self.assertRaises(RuntimeError):
                server.queue_pointer(THREAD, "[poke t1] read /point")
            server._screen_read = True
            with self.assertRaises(ValueError):
                server.queue_pointer(FOREIGN, "[poke t1] read /point")
            server.queue_pointer(THREAD, "[poke t1] read /point")
            with self.assertRaises(RuntimeError):
                server.queue_pointer(THREAD, "[poke t1] read /point")
            self.assertEqual(json.loads((root / "home/queue-request.json").read_text())["thread_id"], THREAD)

    def test_placeholder_startup_events_do_not_promote_unrecognised_shapes(self):
        self.assertFalse(t1_subject.completed([{"payload": None}, {"type": "future_event", "payload": {"type": "done"}}]))
        self.assertTrue(t1_subject.completed([{"type": "event_msg", "payload": {"type": "task_complete"}}]))

    def test_host_evidence_refuses_symlinks_before_reading_them(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            (root / "home").mkdir()
            (root / "home/state.json").symlink_to("/unread/target")
            with self.assertRaisesRegex(ValueError, "symlink"):
                t1.check_evidence(root)


class T1HostFlow(unittest.TestCase):
    def test_direct_api_refuses_without_witness_before_charging_or_binding_login(self):
        with patch.object(t1, "reserve_run") as charge, patch.object(t1, "validate_login_home") as login:
            with self.assertRaises(WitnessRequired):
                t1.run_t1(runs_md=None)
            charge.assert_not_called()
            login.assert_not_called()

    def test_witness_still_needs_a_passed_t0(self):
        with patch.object(t1, "reserve_run") as charge:
            with self.assertRaisesRegex(RuntimeError, "passed T0"):
                t1.run_t1(runs_md=None, witnessed_by="majkee")
            charge.assert_not_called()

    def test_future_witnessed_flow_writes_contract_and_stops_on_independent_evidence(self):
        with tempfile.TemporaryDirectory() as scratch:
            base = Path(scratch)
            login = base / "sandbox-login"
            login.mkdir(mode=0o700)
            native = make_vendor(base / "vendor")
            runs = base / "runs"
            rows = base / "runs.md"
            append_run_row(rows, {"run_id": "prior", "test": "T0", "facts": {
                "real_home_invisible": "pass", "tmux_unset": "pass", "cleanup": "pass"}})
            events = []

            class FakeServer:
                def __init__(self, root):
                    self.root = root
                    self.socket = root / "tmux.sock"

                def start(self, command):
                    events.append("start")
                    self.state = {"phase": "awaiting_witness", "thread_id": THREAD, "model": "codex-mini", "cli_version": "fixture"}
                    self.publish()

                def publish(self):
                    (self.root / "home/subject-state.json").write_text(json.dumps(self.state))

                def capture(self):
                    if self.state["phase"] == "awaiting_witness" and (self.root / "home/witness-continue.json").exists():
                        events.append("first_turn")
                        self.state["phase"] = "ready"
                        self.publish()
                    return "fixture first-run screen"

                def readonly_attach_line(self):
                    events.append("attach")
                    return "fixture attach -r"

                def queue_pointer(self, thread, message):
                    events.append("queue")
                    plan = json.loads((self.root / "t1.json").read_text())
                    assert plan["secret"] not in message
                    assert thread == THREAD
                    record = self.root / "home/.codex/sessions/rollout-fixture.jsonl"
                    record.parent.mkdir(mode=0o700, exist_ok=True)
                    records = [
                        {"type": "response_item", "payload": {"type": "message", "role": "user",
                                                               "content": [{"type": "input_text", "text": message}]}},
                        {"type": "response_item", "payload": {"type": "function_call", "arguments": "cat " + plan["pointer_file"]}},
                        {"type": "response_item", "payload": {"type": "message", "role": "assistant",
                                                               "content": [{"type": "output_text", "text": "SECRET: " + plan["secret"]}]}},
                        {"type": "event_msg", "payload": {"type": "token_count", "info": {"total_token_usage": {"total_tokens": 12}}}},
                        {"type": "event_msg", "payload": {"type": "task_complete"}},
                    ]
                    record.write_text("\n".join(map(json.dumps, records)) + "\n")
                    write_carrier(self.root / "home", 0, "Queued message q for thread " + THREAD)
                    (self.root / "home/queue-timing.json").write_text(json.dumps({"answered_monotonic": time.monotonic()}))
                    self.state["phase"] = "completed"
                    self.publish()

            def teardown(server, root):
                events.append("teardown")
                (root / "teardown.json").write_text(json.dumps({"processes": [], "scan_complete": True, "socket_exists": False}))
                return 0.1

            output = io.StringIO()

            def enter(**kwargs):
                self.assertEqual(kwargs, {"timeout": 120})
                self.assertIn("fixture attach -r", output.getvalue())
                self.assertIn("Model: codex-mini", output.getvalue())
                self.assertNotIn("first_turn", events)
                events.append("enter")
                return True

            with patch.object(t1, "SANDBOX_LOGIN", login), patch.object(sandbox, "SANDBOX_LOGIN", login), \
                    patch.object(t1, "RunTmux", FakeServer), patch.object(t1, "teardown_run", side_effect=teardown), \
                    patch.object(t1, "tool_identity", return_value={"tool_commit": "fixture"}), \
                    patch.object(t1, "cli_binaries", return_value={"codex": native}), \
                    patch.object(sandbox, "cli_binaries", return_value={"codex": native}), \
                    patch.object(t1, "wait_for_enter", side_effect=enter), contextlib.redirect_stdout(output):
                summary = t1.run_t1(runs_md=rows, witnessed_by="majkee", runs_root=runs)
            self.assertEqual(events, ["start", "attach", "enter", "first_turn", "queue", "teardown"])
            self.assertEqual(summary["facts"], {"accepted": "pass", "arrived": "pass", "read": "pass"})
            self.assertEqual(summary["cleanup"], "pass")
            self.assertEqual(summary["tokens"], 12)
            self.assertEqual(summary["test"], "T1")
            self.assertNotIn("error", summary)
            self.assertEqual(count_today(runs), 1)
            self.assertIn("witnessed by: majkee", rows.read_text())
            self.assertIn("model: codex-mini", rows.read_text())
            self.assertEqual(summary["gate"], "witnessed by majkee at the call")
            self.assertIn("gate: witnessed by majkee at the call", rows.read_text())
            self.assertFalse((login / ".codex/config.toml").exists())


class EnterInput(unittest.TestCase):
    def test_newline_on_own_input_continues(self):
        read, write = os.pipe()
        with os.fdopen(read, "rb") as stream:
            os.write(write, b"\n")
            os.close(write)
            self.assertTrue(t1.wait_for_enter(stream=stream))

    def test_eof_without_enter_does_not_continue(self):
        read, write = os.pipe()
        os.close(write)
        with os.fdopen(read, "rb") as stream:
            self.assertFalse(t1.wait_for_enter(stream=stream))

    def test_timeout_is_bounded_to_120_without_a_real_wait(self):
        read, write = os.pipe()
        try:
            with os.fdopen(read, "rb") as stream, patch.object(t1.select, "select", return_value=([], [], [])) as select:
                self.assertFalse(t1.wait_for_enter(timeout=120, stream=stream))
                self.assertGreater(select.call_args.args[3], 0)
                self.assertLessEqual(select.call_args.args[3], 120)
        finally:
            os.close(write)

    def test_partial_input_does_not_reset_the_deadline(self):
        stream = MagicMock()
        stream.fileno.return_value = 0
        with patch.object(t1.time, "monotonic", side_effect=[10, 11, 12]), \
                patch.object(t1.select, "select", side_effect=[([0], [], []), ([], [], [])]) as select, \
                patch.object(t1.os, "read", return_value=b"x"):
            self.assertFalse(t1.wait_for_enter(timeout=120, stream=stream))
        self.assertEqual([call.args[3] for call in select.call_args_list], [119, 118])


class AttachLine(unittest.TestCase):
    def test_line_names_only_the_owned_live_server_and_is_read_only(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            server = RunTmux(root)
            server.pane = "%0"
            server.server_identity = {"pid": 12, "start": 34}
            server._socket_identity = (56, 78)
            server.socket = MagicMock(spec=Path)
            server.socket.__str__.return_value = str(root / "tmux.sock")
            server.socket.lstat.return_value = SimpleNamespace(st_dev=56, st_ino=78, st_mode=stat.S_IFSOCK)
            with patch("relaytest.tmux.process_identity", return_value={"pid": 12, "start": 34}):
                line = server.readonly_attach_line()
            self.assertEqual(shlex.split(line), ["tm" + "ux", "-S", str(root / "tmux.sock"), "attach", "-r"])
            with patch("relaytest.tmux.process_identity", return_value={"pid": 12, "start": 99}):
                with self.assertRaises(RuntimeError):
                    server.readonly_attach_line()


class SupervisorGate(unittest.TestCase):
    def test_no_agent_is_spawned_while_waiting_for_host_continuation(self):
        class StopWaiting(Exception):
            pass

        with tempfile.TemporaryDirectory() as scratch:
            evidence = Path(scratch)
            catalog = [{"model": "codex-mini", "supportedReasoningEfforts": [{"reasoningEffort": "low"}]}]
            with patch.dict(os.environ, {"CODEX_HOME": str(evidence / "account")}), \
                    patch.object(t1_subject, "fetch_models", return_value=catalog), \
                    patch.object(t1_subject.subprocess, "run", return_value=SimpleNamespace(stdout="fixture")), \
                    patch.object(t1_subject.subprocess, "Popen") as start, \
                    patch.object(t1_subject.time, "sleep", side_effect=StopWaiting):
                with self.assertRaises(StopWaiting):
                    t1_subject.supervise(evidence, evidence / "work")
                start.assert_not_called()
            state = json.loads((evidence / "subject-state.json").read_text())
            self.assertEqual(state["phase"], "awaiting_witness")
            self.assertEqual(state["model"], "codex-mini")

    def test_confirmation_is_bound_to_the_chosen_model(self):
        with tempfile.TemporaryDirectory() as scratch:
            evidence = Path(scratch)
            (evidence / "witness-continue.json").write_text('{"model":"other"}')
            with self.assertRaises(ValueError):
                t1_subject.await_witness(evidence, "codex-mini")


class SharedEvents(unittest.TestCase):
    def test_all_readers_share_the_one_table_and_follow_its_changes(self):
        self.assertIs(t1_subject.T1_EVENTS, verdict.T1_EVENTS)
        self.assertIs(t1.T1_EVENTS, verdict.T1_EVENTS)
        with patch.dict(verdict.T1_EVENTS, {"complete": {("new_outer", "new_complete")}}):
            self.assertTrue(t1_subject.completed([{"type": "new_outer", "payload": {"type": "new_complete"}}]))
            self.assertFalse(t1_subject.completed([{"type": "event_msg", "payload": {"type": "task_complete"}}]))


class CleanStop(unittest.TestCase):
    def test_no_enter_tears_down_without_a_first_turn_or_queue(self):
        with tempfile.TemporaryDirectory() as scratch:
            base = Path(scratch)
            login = base / "sandbox-login"
            login.mkdir(mode=0o700)
            native = make_vendor(base / "vendor")
            rows = base / "runs.md"
            append_run_row(rows, {"run_id": "prior", "test": "T0", "facts": {
                "real_home_invisible": "pass", "tmux_unset": "pass", "cleanup": "pass"}})
            events = []

            class FakeServer:
                def __init__(self, root):
                    self.root = root

                def start(self, command):
                    events.append("start")
                    (self.root / "home/subject-state.json").write_text(json.dumps({
                        "phase": "awaiting_witness", "model": "codex-mini", "cli_version": "fixture"}))

                def capture(self):
                    return "waiting"

                def readonly_attach_line(self):
                    return "fixture attach -r"

                def queue_pointer(self, *args):
                    raise AssertionError("must not queue without Enter")

            def teardown(server, root):
                events.append("teardown")
                self.assertFalse((root / "home/witness-continue.json").exists())
                (root / "teardown.json").write_text('{"processes":[],"socket_exists":false,"scan_complete":true}')
                return 0.1

            output = io.StringIO()
            with patch.object(t1, "SANDBOX_LOGIN", login), patch.object(sandbox, "SANDBOX_LOGIN", login), \
                    patch.object(t1, "RunTmux", FakeServer), patch.object(t1, "teardown_run", side_effect=teardown), \
                    patch.object(t1, "tool_identity", return_value={}), \
                    patch.object(t1, "cli_binaries", return_value={"codex": native}), \
                    patch.object(sandbox, "cli_binaries", return_value={"codex": native}), \
                    patch.object(t1, "wait_for_enter", return_value=False) as enter, \
                    contextlib.redirect_stdout(output):
                summary = t1.run_t1(runs_md=rows, witnessed_by="majkee", runs_root=base / "runs")
            self.assertEqual(events, ["start", "teardown"])
            enter.assert_called_once_with(timeout=120)
            self.assertIn("fixture attach -r", output.getvalue())
            self.assertIn("Model: codex-mini", output.getvalue())
            self.assertEqual(summary["model"], "codex-mini")
            self.assertIn("model: codex-mini", rows.read_text())
            self.assertEqual(summary["tokens"], 0)
            self.assertEqual(summary["cleanup"], "pass")
            self.assertIn("Enter not observed", summary["error"])
            self.assertEqual(set(summary["facts"].values()), {"unknown"})



if __name__ == "__main__":
    unittest.main()
