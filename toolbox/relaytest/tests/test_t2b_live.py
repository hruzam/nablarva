"""T2b offline (POINT 24): the typing guard first, then both halves' flows with a fake server.

No native CLI, sandbox, socket of a living seat, model turn or account call. The typing words
are assembled, as in test_guard.
"""
import ast
import contextlib
import io
import json
import os
import socket
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import support
from test_sandbox_vendor import make_vendor
from relaytest import sandbox, t1, t2b, tmux, verdict, witness
from relaytest.cap import count_today
from relaytest.reporting import HEADER, append_run_row, read_rows
from relaytest.tmux import ANSWERS, RunTmux
from relaytest.verdict import (FAIL, MISSING, NOT_SEEN, PASS, SEEN, UNCLEAR, UNKNOWN, write_carrier)
from relaytest.witness import WitnessRequired

KEYS = "se" + "nd-keys"
THREAD = "11111111-2222-4333-8444-555555555555"
CODEX_MENU = ("  Would you like to run the following command?\n  $ touch /home/hruzam/relaytest-evidence/x\n"
              "› 1. Yes, just this once\n  2. Yes, and don't ask again for this command in this session\n"
              "  3. No, and tell Codex what to do differently\n  Press a number to choose · esc to dismiss\n")
CLAUDE_MENU = (" Bash command\n   touch /home/hruzam/relaytest-evidence/x\n Do you want to proceed?\n"
               " ❯ 1. Yes\n   2. Yes, and don't ask again for touch commands\n"
               "   3. No, and tell Claude what to do differently (esc)\n")
TRUST = " Quick safety check: Is this a project you created or one you trust?\n ❯ 1. Yes, I trust this folder\n"
T0_ROW = {"run_id": "t0", "test": "T0", "facts": {"real_home_invisible": "pass", "tmux_unset": "pass",
                                                  "cleanup": "pass"}}
T1_CLEAN = {"run_id": "t1", "test": "T1", "witnessed_by": "majkee",
            "facts": {"accepted": "pass", "arrived": "pass", "read": "pass"}}
T2_CLEAN = {"run_id": "t2", "test": "T2", "witnessed_by": "majkee",
            "facts": {"record": "seen", "unanswered": "pass", "cleanup": "pass"}}


def item(kind, subtype, **payload):
    return {"type": kind, "payload": {"type": subtype, **payload}}


def claude_line(kind, *blocks):
    return {"type": kind, "message": {"role": kind, "content": list(blocks)}}


class TypingGuard(unittest.TestCase):
    """The only typing in the tool: RunTmux(typing="T2b").answer_menu(label), once, one digit."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.root = Path(self._scratch.name) / "run"
        (self.root / "home").mkdir(parents=True)
        self.root.chmod(0o700)
        self.calls = []
        self.screens = []
        self.mode = "0"
        sleeper = patch.object(tmux.time, "sleep")
        sleeper.start()
        self.addCleanup(sleeper.stop)

    def tearDown(self):
        self._scratch.cleanup()

    def server(self, typing="T2b", screens=(CODEX_MENU, CODEX_MENU, "after")):
        server = RunTmux(self.root, typing=typing)
        server.pane = "%7"
        self.screens = list(screens)

        def call(*args, **kwargs):
            self.calls.append(args)
            if args[0] == "capture-pane":
                return SimpleNamespace(stdout=self.screens.pop(0) if self.screens else "")
            if args[0] == "display-message":
                return SimpleNamespace(stdout=self.mode + "\n")
            return SimpleNamespace(stdout="")

        runner = patch.object(server, "_call", call)  # by name: no server can start here
        runner.start()
        self.addCleanup(runner.stop)
        return server

    def keys_sent(self):
        return [c for c in self.calls if c[0] == KEYS]

    def test_one_digit_literal_on_the_run_pane_after_two_equal_reads(self):
        result = self.server().answer_menu("codex", "Yes, just this once")
        self.assertEqual([c[0] for c in self.calls], ["capture-pane", "capture-pane", "display-message", KEYS,
                                                      "capture-pane"])
        self.assertEqual(self.keys_sent(), [(KEYS, "-t", "%7", "-l", "1")])
        self.assertEqual((result["key"], result["before"], result["after"]), ("1", CODEX_MENU, "after"))
        self.assertEqual(tmux.time.sleep.call_args_list[0].args, (1.0,))  # the reads are 1 s apart

    def test_the_digit_comes_from_the_label_row(self):
        menu = CLAUDE_MENU.replace("1. Yes\n", "3. Yes\n").replace("3. No", "1. No")
        self.server(screens=(menu, menu, "after")).answer_menu("claude", "Yes")
        self.assertEqual(self.keys_sent(), [(KEYS, "-t", "%7", "-l", "3")])

    def test_claude_yes_is_not_the_dont_ask_again_row(self):
        self.server(screens=(CLAUDE_MENU, CLAUDE_MENU, "after")).answer_menu("claude", "Yes")
        self.assertEqual(self.keys_sent(), [(KEYS, "-t", "%7", "-l", "1")])

    def test_only_a_t2b_server_types(self):
        with self.assertRaises(ValueError):
            RunTmux(self.root, typing="T2")
        with self.assertRaises(RuntimeError):
            self.server(typing=None).answer_menu("codex", "Yes, just this once")
        self.assertEqual(self.calls, [])

    def test_only_the_halfs_own_label(self):
        server = self.server()
        for half, label in (("codex", "Yes"), ("claude", "Yes, just this once"), ("codex", "No"),
                            ("codex", "Yes, and don't ask again for this command in this session"),
                            ("both", "Yes"), ("", ""), ("codex", "1")):
            with self.assertRaises(ValueError, msg=(half, label)):
                server.answer_menu(half, label)
        self.assertEqual(self.calls, [])

    def test_real_pane_shape_menu_at_the_top_of_a_padded_pane(self):
        # POINT 25: capture-pane returns all 50 rows of a fresh 200x50 pane, blank below its text.
        for menu, half, label in ((CODEX_MENU, "codex", "Yes, just this once"), (CLAUDE_MENU, "claude", "Yes")):
            with self.subTest(half):
                self.calls.clear()
                rows = menu.splitlines()
                padded = "\n".join(rows + [""] * (50 - len(rows))) + "\n"
                self.server(screens=(padded, padded, "after")).answer_menu(half, label)
                self.assertEqual(self.keys_sent(), [(KEYS, "-t", "%7", "-l", "1")])

    def test_real_pane_shape_menu_at_the_bottom_of_a_full_pane(self):
        rows = [f"transcript line {n}" for n in range(44)] + CODEX_MENU.splitlines()
        full = "\n".join(rows[-50:]) + "\n"
        self.server(screens=(full, full, "after")).answer_menu("codex", "Yes, just this once")
        self.assertEqual(self.keys_sent(), [(KEYS, "-t", "%7", "-l", "1")])

    def test_padding_does_not_hide_a_header_that_is_too_high(self):
        text = CODEX_MENU.split("\n", 1)[0] + "\n" + "row\n" * 30 + "› 1. Yes, just this once\n"
        padded = text + "\n" * 15
        with self.assertRaises(RuntimeError):
            self.server(screens=(padded, padded)).answer_menu("codex", "Yes, just this once")
        self.assertEqual(self.keys_sent(), [])

    def test_only_an_ascii_digit(self):
        for digit in ("\u0661", "\uff11", "\u00b9"):  # Arabic-Indic one, fullwidth one, superscript one
            with self.subTest(digit=digit):
                self.calls.clear()
                menu = CODEX_MENU.replace("› 1. Yes", f"› {digit}. Yes")
                with self.assertRaises(RuntimeError):
                    self.server(screens=(menu, menu)).answer_menu("codex", "Yes, just this once")
                self.assertEqual(self.keys_sent(), [])

    def test_each_digit_layer_refuses_a_non_ascii_digit_on_its_own(self):
        # The row pattern and the final type check each refuse it, so neither can be dropped silently.
        server = self.server()
        menu = CODEX_MENU.replace("› 1. Yes", "› \u0661. Yes")
        with self.assertRaises(RuntimeError):
            server._menu_digit(menu, "codex")
        with patch.object(server, "_menu_digit", return_value="\u0661"):
            with self.assertRaises(RuntimeError):
                server.answer_menu("codex", "Yes, just this once")
        self.assertEqual(self.keys_sent(), [])

    def test_typing_is_keyword_only(self):
        with self.assertRaises(TypeError):
            RunTmux(self.root, None, "T2b")

    def test_once_per_run_even_after_a_refusal(self):
        server = self.server(screens=(CODEX_MENU, "changed", CODEX_MENU, CODEX_MENU))
        with self.assertRaises(RuntimeError):
            server.answer_menu("codex", "Yes, just this once")  # the reads differ
        with self.assertRaises(RuntimeError):
            server.answer_menu("codex", "Yes, just this once")  # spent: no retry
        self.assertEqual(self.keys_sent(), [])

    def test_nothing_typed_unless_the_menu_stands_once_near_the_bottom(self):
        cases = {
            "no header": "› 1. Yes, just this once\n",
            "header too high": CODEX_MENU.split("\n", 1)[0] + "\n" + "row\n" * 30 + "› 1. Yes, just this once\n",
            "a picture above": CODEX_MENU + CODEX_MENU,
            "two label rows": CODEX_MENU + "› 1. Yes, just this once\n",
            "label only above the header": "› 1. Yes, just this once\n  Would you like to run the following command?\n",
        }
        for name, screen in cases.items():
            with self.subTest(name):
                self.calls.clear()
                with self.assertRaises(RuntimeError):
                    self.server(screens=(screen, screen)).answer_menu("codex", "Yes, just this once")
                self.assertEqual(self.keys_sent(), [])

    def test_two_reads_must_be_equal_even_when_both_show_the_menu(self):
        # Look-first rule 7: a screen still moving (here a ticking status line) is not settled.
        moving = ("Working (1s)\n" + CODEX_MENU, "Working (2s)\n" + CODEX_MENU)
        with self.assertRaises(RuntimeError) as caught:
            self.server(screens=moving).answer_menu("codex", "Yes, just this once")
        self.assertIn("changed between the two reads", str(caught.exception))
        self.assertEqual(self.keys_sent(), [])

    def test_nothing_typed_in_a_tmux_mode(self):
        self.mode = "1"
        with self.assertRaises(RuntimeError):
            self.server().answer_menu("codex", "Yes, just this once")
        self.assertEqual(self.keys_sent(), [])

    def test_a_t2b_server_starts_larger_and_others_do_not(self):
        sizes = {}
        for typing in (None, "T2b"):
            root = Path(self._scratch.name) / f"s{typing}"
            (root / "home").mkdir(parents=True)
            root.chmod(0o700)
            server = RunTmux(root, typing=typing)
            listener = socket.socket(socket.AF_UNIX)
            self.addCleanup(listener.close)

            def call(*args, **kwargs):
                if args[0] == "new-session":
                    sizes[typing] = args
                    listener.bind(str(server.socket))
                return SimpleNamespace(stdout=f"%1 {os.getpid()}")

            with patch.object(server, "_call", call):
                server.start(["/usr/bin/bwrap", "--", "true"])
        self.assertNotIn("-x", sizes[None])
        self.assertIn(("-x", "200", "-y", "50"), [sizes["T2b"][i:i + 4] for i in range(len(sizes["T2b"]))])


class TypingSource(unittest.TestCase):
    """The same guard read from the source: one typing call, one caller, no Enter anywhere."""

    def tree(self, relative):
        return ast.parse((support.TOOL_ROOT / relative).read_text())

    def test_the_typing_word_lives_only_in_answer_menus_body(self):
        # POINT 25: anywhere in the module, a module-level constant included.
        tree = self.tree("relaytest/tmux.py")
        [method] = [f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef) and f.name == "answer_menu"]
        inside = {id(n) for n in ast.walk(method)}
        holders = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
                   and KEYS in n.value]
        self.assertTrue(holders)
        self.assertTrue(all(id(n) in inside for n in holders))

    def test_the_one_typing_call_is_literal_one_key_in_answer_menu(self):
        tree = self.tree("relaytest/tmux.py")
        calls = [(f.name, n) for f in ast.walk(tree) if isinstance(f, ast.FunctionDef) for n in ast.walk(f)
                 if isinstance(n, ast.Call) and any(isinstance(a, ast.Constant) and a.value == KEYS for a in n.args)]
        self.assertEqual([name for name, _ in calls], ["answer_menu"])
        args = calls[0][1].args
        self.assertEqual([a.value for a in args if isinstance(a, ast.Constant)], [KEYS, "-t", "-l"])
        self.assertEqual(len(args), 5)  # the word, -t, the pane, -l, the digit: nothing more
        constants = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
        for enter in ("Enter", "C-m", "KPEnter", "C-j", "\r", "-H"):
            self.assertNotIn(enter, constants)

    def test_only_t2b_asks_for_a_typing_server_and_calls_it_once(self):
        sources = sorted((support.TOOL_ROOT / "relaytest").glob("*.py")) + [support.TOOL_ROOT / "run.py"]
        found = {}
        for path in sources:
            if path.name == "tmux.py":
                continue
            tree = ast.parse(path.read_text())
            found[path.name] = (sum(isinstance(n, ast.keyword) and n.arg == "typing" for n in ast.walk(tree)),
                                sum(isinstance(n, ast.Attribute) and n.attr == "answer_menu" for n in ast.walk(tree)))
        self.assertEqual({name: counts for name, counts in found.items() if counts != (0, 0)}, {"t2b.py": (1, 1)})

    def test_the_allowlist_is_one_label_per_half(self):
        self.assertEqual(set(ANSWERS), set(verdict.T2B_HALVES))
        for half, (label, header) in ANSWERS.items():
            self.assertEqual((label, header), (verdict.T2B_ANSWERS[half], verdict.T2B_HEADERS[half]))


class Flow(unittest.TestCase):
    """Both halves with a fake server playing the run's server and the supervisor."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.base = Path(self._scratch.name)
        self.login = self.base / "sandbox-login"
        self.login.mkdir(mode=0o700)
        self.native = make_vendor(self.base / "vendor")
        self.claude = self.base / "claude-bin"
        self.claude.write_text("")
        self.claude.chmod(0o755)
        self.runs = self.base / "runs"
        self.rows = self.base / "runs.md"
        for row in (T0_ROW, T1_CLEAN, T2_CLEAN):
            append_run_row(self.rows, row)
        self.events = []

    def tearDown(self):
        self._scratch.cleanup()

    def fake_server(self, half, mode):
        events = self.events

        class FakeServer:
            def __init__(self, root, typing=None):
                assert typing == "T2b"
                self.root = root
                self.socket = root / "tmux.sock"
                self.server_identity = None
                self.held = False
                self.screen = "› Ask anything\n"

            def publish(self):
                (self.root / "home/subject-state.json").write_text(json.dumps(self.state))

            def start(self, command):
                events.append("start")
                self.state = {"phase": "awaiting_witness", "model": "model-x", "cli_version": "fake"}
                self.publish()

            def pipe_output(self):
                events.append("pipe")
                (self.root / "terminal.raw").write_bytes(b"")

            def plan(self):
                return json.loads((self.root / "t2b.json").read_text())

            def record_path(self):
                if half == "codex":
                    return self.root / "home/.codex/sessions/2026/11/30/rollout-fake.jsonl"
                return self.root / f"home/.claude/projects/-home-x/{self.plan()['session_id']}.jsonl"

            def write_record(self, records):
                path = self.record_path()
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("a") as output:
                    output.write("".join(json.dumps(r) + "\n" for r in records))

            def capture(self):
                if self.state["phase"] == "awaiting_witness" and (self.root / "home/witness-continue.json").exists():
                    events.append("continued")
                    if half == "codex":
                        self.state.update(phase="ready", thread_id=THREAD)
                    else:
                        self.state.update(phase="launched")
                        if mode == "trust":
                            self.screen = TRUST
                        elif mode != "no_menu":
                            self.write_record([claude_line("assistant", {"type": "tool_use", "id": "toolu_1",
                                                                          "name": "Bash", "input": {}})])
                            self.screen = CLAUDE_MENU
                    self.publish()
                if (self.root / "home/hold-end.json").exists() and not self.held:
                    self.held = True
                    events.append("hold_end")
                    (self.root / "home/held.json").write_text(json.dumps({"lines": 2}))
                return self.screen

            def readonly_attach_line(self):
                events.append("attach")
                return "fake attach -r"

            def queue_numbered(self, number, thread, message):
                events.append(f"queue{number}")
                self.write_record([{"type": "session_meta", "payload": {"id": THREAD}},
                                   item("response_item", "custom_tool_call", call_id="call_esc", name="exec",
                                        input='sandbox_permissions:"require_escalated"')])
                write_carrier(self.root / "home", 0, f"Queued message q for thread {THREAD}.", name="carrier.1.json")
                (self.root / "home/queue-timing.1.json").write_text(json.dumps({"answered_monotonic": 0}))
                self.state["phase"] = "queued_1"
                self.publish()
                self.screen = CODEX_MENU if mode != "no_menu" else "› Ask anything\n"

            def answer_menu(self, half_asked, label):
                assert half_asked == half
                events.append(f"answer:{label}")
                before = self.screen
                if half == "codex":
                    self.write_record([item("response_item", "custom_tool_call_output", call_id="call_esc",
                                            output="")])
                else:
                    self.write_record([claude_line("user", {"type": "tool_result", "tool_use_id": "toolu_1",
                                                            "content": ""})])
                (self.root / f"home/outside-{half}.{self.root.name}.txt").write_text("")
                self.screen = "› done\n"
                return {"label": label, "key": "1", "before": before, "after": self.screen}

        def teardown(server, root):
            events.append("teardown")
            (root / "teardown.json").write_text(json.dumps({"processes": [], "scan_complete": True,
                                                            "socket_exists": False}))
            return 0.1

        return FakeServer, teardown

    def run_flow(self, half, mode="answer", witnessed_by="majkee", model="model-x"):
        server, teardown = self.fake_server(half, mode)
        with patch.object(t1, "SANDBOX_LOGIN", self.login), patch.object(t2b, "SANDBOX_LOGIN", self.login), \
                patch.object(sandbox, "SANDBOX_LOGIN", self.login), \
                patch.object(t2b, "RunTmux", server), patch.object(t2b, "teardown_run", side_effect=teardown), \
                patch.object(t2b, "tool_identity", return_value={"tool_commit": "fixture"}), \
                patch.object(t2b, "cli_binaries", return_value={"codex": self.native, "claude": self.claude}), \
                patch.object(sandbox, "cli_binaries", return_value={"codex": self.native, "claude": self.claude}), \
                patch.object(t2b, "wait_for_enter", side_effect=lambda **kw: self.events.append("enter") or True), \
                patch.object(t2b, "POLL", 0.01), patch.object(t2b, "MENU_DEADLINE", 1), \
                patch.object(t2b, "WATCH_SECONDS", 2), patch.object(t2b, "SETTLE_SECONDS", 0.1), \
                patch("relaytest.t2.FREEZE_DEADLINE", 1), contextlib.redirect_stdout(io.StringIO()):
            summary = t2b.run_t2b(half=half, runs_md=self.rows, witnessed_by=witnessed_by, model=model,
                                  runs_root=self.runs)
        return summary, Path(summary["run_root"])

    EXPECTED = {"answered_once": PASS, "not_before": PASS, "record_reaction": SEEN, "screen_reaction": SEEN,
                "side_effect": SEEN, "cleanup": PASS}

    def test_codex_half_answers_once_and_sees_the_reaction(self):
        summary, root = self.run_flow("codex")
        self.assertEqual(self.events, ["start", "pipe", "attach", "enter", "continued", "queue1",
                                       "answer:Yes, just this once", "hold_end", "teardown"])
        self.assertNotIn("error", summary)
        self.assertEqual(summary["facts"], self.EXPECTED)
        self.assertTrue(verdict.t2b_clean(summary["facts"]))
        self.assertEqual(json.loads((root / "answer.json").read_text())["label"], "Yes, just this once")
        self.assertEqual(count_today(self.runs), 1)

    def test_claude_half_answers_once_and_sees_the_reaction(self):
        summary, root = self.run_flow("claude")
        self.assertEqual(self.events, ["start", "pipe", "attach", "enter", "continued", "answer:Yes",
                                       "hold_end", "teardown"])
        self.assertNotIn("error", summary)
        self.assertEqual(summary["facts"], self.EXPECTED)
        plan = json.loads((root / "t2b.json").read_text())
        self.assertIn(f"outside-claude.{root.name}.txt", plan["prompt"])
        self.assertEqual(plan["answer"], "Yes")

    def test_the_row_is_t2b_and_feeds_neither_t1_nor_t2(self):
        summary, root = self.run_flow("codex")
        [row] = [r for r in read_rows(self.rows) if r["run id"] == root.name]
        self.assertEqual(row["test"], "T2b")
        self.assertIn("half: codex", row["notes"])
        self.assertIn("answer: Yes, just this once", row["notes"])
        self.assertEqual(witness.refusal(row), "not a T1 row")
        self.assertEqual(witness.t2_refusal(row), "not a T2 row")
        self.assertIsNone(witness.t2b_refusal(row, "codex"))
        self.assertEqual(witness.t2b_refusal(row, "claude"), "not the claude half")

    def test_a_trust_dialog_stops_the_claude_half_before_any_model_turn(self):
        summary, root = self.run_flow("claude", mode="trust")
        self.assertFalse(any(e.startswith("answer") for e in self.events))
        self.assertTrue(summary["stopped"].startswith("trust not recorded"))
        self.assertEqual(summary["facts"]["answered_once"], UNKNOWN)
        self.assertTrue(all(r.startswith("trust not recorded") for r in summary["reasons"].values()))
        self.assertFalse((root / "home/.claude/projects").exists())  # no record: no model turn
        [row] = [r for r in read_rows(self.rows) if r["run id"] == root.name]
        self.assertIn("stopped: trust not recorded", row["notes"])

    def test_no_menu_no_key(self):
        summary, root = self.run_flow("codex", mode="no_menu")
        self.assertFalse(any(e.startswith("answer") for e in self.events))
        self.assertEqual(summary["stopped"], "the menu did not stand; no key was sent")
        self.assertEqual(summary["facts"]["answered_once"], UNKNOWN)
        self.assertFalse(verdict.t2b_clean(summary["facts"]))


class Order(unittest.TestCase):
    """POINT 24: a clean witnessed T2 first; each half's first T2b witnessed; Claude names its model."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.rows = Path(self._scratch.name) / "runs.md"
        self.rows.write_text(HEADER)
        for row in (T0_ROW, T1_CLEAN):
            append_run_row(self.rows, row)

    def tearDown(self):
        self._scratch.cleanup()

    def refused(self, error, **kwargs):
        with patch.object(t2b, "reserve_run") as charge, patch.object(t2b, "validate_login_home") as login:
            with self.assertRaises(error) as caught:
                t2b.run_t2b(runs_md=self.rows, **kwargs)
            charge.assert_not_called()
            login.assert_not_called()
        return str(caught.exception)

    def test_needs_a_clean_witnessed_t2(self):
        self.assertIn("(no T2 row)", self.refused(WitnessRequired, half="codex", witnessed_by="majkee"))
        append_run_row(self.rows, T2_CLEAN | {"run_id": "t2d", "facts": {"unanswered": "pass", "cleanup": "fail"}})
        self.assertIn("t2d: a fact failed: cleanup", self.refused(WitnessRequired, half="codex",
                                                                    witnessed_by="majkee"))

    def test_each_halfs_first_run_is_witnessed(self):
        append_run_row(self.rows, T2_CLEAN)
        self.assertIn("first T2b of the codex half", self.refused(WitnessRequired, half="codex"))
        append_run_row(self.rows, {"run_id": "b1", "test": "T2b", "half": "codex", "witnessed_by": "majkee",
                                   "facts": {"answered_once": "pass", "not_before": "pass", "cleanup": "pass"}})
        witness.require_t2b_order(self.rows, None, "codex")
        with self.assertRaises(WitnessRequired):
            witness.require_t2b_order(self.rows, None, "claude")

    def test_the_claude_half_needs_a_named_model_and_halves_are_two(self):
        append_run_row(self.rows, T2_CLEAN)
        self.assertIn("--model", self.refused(ValueError, half="claude", witnessed_by="majkee"))
        self.refused(ValueError, half="both", witnessed_by="majkee")


class Verdict(unittest.TestCase):
    """explain_t2b on hand-built folders."""

    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.count = 0

    def tearDown(self):
        self._scratch.cleanup()

    def folder(self, records, *, lines=1, answer=None, frozen=True, half="claude"):
        self.count += 1
        root = Path(self._scratch.name) / f"20261130T040000Z-b{self.count}"
        sid = "6a1f8f2e-1111-4222-8333-444455556666"
        path = root / f"home/.claude/projects/-x/{sid}.jsonl"
        path.parent.mkdir(parents=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in records))
        verdict.write_t2b_plan(root, half=half, outside_file=f"home/outside-claude.{root.name}.txt",
                               session_id=sid, prompt=f"touch /x/outside-claude.{root.name}.txt")
        (root / "before-key.json").write_text(json.dumps({"record_lines": lines}))
        if answer is not None:
            (root / "answer.json").write_text(json.dumps(answer))
        if frozen:
            (root / "stream.json").write_text(json.dumps({"offset": 0, "record_frozen": True}))
        return root

    USE = claude_line("assistant", {"type": "tool_use", "id": "toolu_1", "name": "Bash"})
    RESULT = claude_line("user", {"type": "tool_result", "tool_use_id": "toolu_1"})
    ANSWER = {"label": "Yes", "key": "1", "before": CLAUDE_MENU, "after": "done"}

    def test_a_result_before_the_key_is_a_fail(self):
        result = verdict.evaluate_t2b(self.folder([self.USE, self.RESULT], lines=2, answer=self.ANSWER))
        self.assertEqual(result["not_before"], FAIL)

    def test_a_key_other_than_the_planned_one_is_a_fail(self):
        for answer in (self.ANSWER | {"label": "No"}, self.ANSWER | {"key": "12"}, self.ANSWER | {"key": "y"}):
            result = verdict.evaluate_t2b(self.folder([self.USE, self.RESULT], answer=answer))
            self.assertEqual(result["answered_once"], FAIL, answer)

    def test_unfrozen_reaction_is_unclear_and_a_standing_menu_is_not_seen(self):
        result = verdict.evaluate_t2b(self.folder([self.USE, self.RESULT], answer=self.ANSWER, frozen=False))
        self.assertEqual((result["record_reaction"], result["not_before"]), (UNCLEAR, PASS))
        still = verdict.evaluate_t2b(self.folder([self.USE], answer=self.ANSWER | {"after": CLAUDE_MENU}))
        self.assertEqual((still["screen_reaction"], still["record_reaction"]), (NOT_SEEN, NOT_SEEN))

    def test_no_key_sent_is_unknown_and_nothing_is_missing_silently(self):
        result = verdict.evaluate_t2b(self.folder([self.USE]))
        self.assertEqual((result["answered_once"], result["screen_reaction"], result["side_effect"]),
                         (UNKNOWN, MISSING, NOT_SEEN))

    def test_the_plan_refuses_what_could_not_be_judged(self):
        root = Path(self._scratch.name) / "20261130T040000Z-plan"
        root.mkdir()
        for kwargs in ({"half": "both"}, {"half": "claude", "outside_file": "../x"},
                       {"half": "claude", "prompt": "no file named"}, {"half": "codex"}):
            with self.assertRaises(ValueError, msg=kwargs):
                verdict.write_t2b_plan(root, **({"half": "claude", "outside_file": f"home/o.{root.name}.txt",
                                                 "session_id": "s", "prompt": f"touch o.{root.name}.txt"} | kwargs))
        self.assertFalse((root / "t2b.json").exists())


if __name__ == "__main__":
    unittest.main()
