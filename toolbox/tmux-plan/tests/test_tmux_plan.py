"""Tests for tmux_plan. Run from the repo root:
    PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/tmux-plan/tests
Live tests use private tmux servers in a temporary socket dir only."""
import io
import contextlib
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import tmux_plan as tp  # noqa: E402


def run_main(args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = tp.main(args)
    return rc, out.getvalue(), err.getvalue()


class Parse(unittest.TestCase):
    def test_only_fenced_blocks_are_read(self):
        text = "# notes\nsession x\n```tmux-plan\nsession helloWorld\n  window new 2   # two\n```\n"
        steps = tp.parse(text)
        self.assertEqual([s["op"] for s in steps], ["window-new", "window-new"])
        self.assertEqual(steps[0]["session"], "helloWorld")

    def test_plain_file_without_fence(self):
        self.assertEqual(tp.parse("session a\nwindow kill @3\n")[0]["window"], "@3")

    def test_dot_in_name_refused(self):
        with self.assertRaises(tp.PlanError):
            tp.parse("session a\nwindow new lead.seswin\n")

    def test_window_before_session_refused(self):
        with self.assertRaises(tp.PlanError):
            tp.parse("window new x\n")

    def test_view_must_be_last_and_single(self):
        with self.assertRaises(tp.PlanError):
            tp.parse("session a\nview w1\nwindow new x\n")

    def test_unclosed_block(self):
        with self.assertRaises(tp.PlanError):
            tp.parse("```tmux-plan\nsession a\n")

    def test_count_bounds(self):
        with self.assertRaises(tp.PlanError):
            tp.parse("session a\nwindow new 21\n")

    def test_strict_grammar(self):
        for bad in ("session a\nwindow kill keep extra unexpected\n",
                    "session a\nwindow new x dir\n",
                    "session a\nwindow new x dir /tmp extra\n",
                    "session a\nwindow rename x\n",
                    "server a b\n",
                    "session a\nview w as\n"):
            with self.assertRaises(tp.PlanError, msg=bad):
                tp.parse(bad)


@unittest.skipUnless(shutil.which("tmux"), "tmux not installed")
class Live(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.plan = os.path.join(self.dir, "PLAN.md")
        self.tm = tp.Tmux(self.dir)
        self.old_receipts = tp.RECEIPTS
        tp.RECEIPTS = os.path.join(self.dir, "receipts")

    def tearDown(self):
        tp.RECEIPTS = self.old_receipts
        for name in os.listdir(self.dir):
            p = os.path.join(self.dir, name)
            if not os.path.isdir(p) and not name.endswith(".md"):
                subprocess.run(["tmux", "-S", p, "kill-server"], capture_output=True)
        shutil.rmtree(self.dir)

    def write(self, text):
        with open(self.plan, "w") as f:
            f.write(text)

    def windows(self, server, session):
        return sorted(name for _, name in self.tm.windows(server, session))

    def test_check_changes_nothing(self):
        self.write("```tmux-plan\nserver new lab\n  session new work\n    window new 2\n```\n")
        rc, out, _ = run_main(["check", self.plan, "--socket-dir", self.dir])
        self.assertEqual(rc, 0, out)
        self.assertIn("new-window", out)
        self.assertIn("warning: line 2: new server 'lab'", out)
        self.assertFalse(self.tm.alive("lab"))

    def test_apply_create_fallbacks_rename_kill(self):
        self.write("server new lab\nsession new work\nwindow new 3\nwindow new lead\n"
                   "window rename work-w1 audit\nwindow kill work-w2\n")
        rc, out, err = run_main(["apply", self.plan, "--socket-dir", self.dir])
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(self.windows("lab", "work"), ["audit", "lead", "shell", "work-w3"])
        self.assertTrue(os.listdir(tp.RECEIPTS))

    def test_existing_targets_validated(self):
        self.write("server new lab\nsession new work\n")
        self.assertEqual(run_main(["apply", self.plan, "--socket-dir", self.dir])[0], 0)
        for bad in ("server lab\nsession nope\nwindow new x\n",
                    "server lab\nsession work\nwindow new shell\n",
                    "server lab\nsession work\nwindow kill ghost\n",
                    "server lab\nsession new work\n",
                    "server new lab\nsession new other\n",
                    "server ghost\nsession a\nwindow new x\n"):
            self.write(bad)
            rc, _, err = run_main(["check", self.plan, "--socket-dir", self.dir])
            self.assertEqual(rc, 2, bad + err)

    def test_started_seat_protected_without_force(self):
        self.write("server new lab\nsession new work\nwindow new seat\n")
        self.assertEqual(run_main(["apply", self.plan, "--socket-dir", self.dir])[0], 0)
        orig = tp.Tmux.window_cli
        tp.Tmux.window_cli = lambda self, *a: {"codex"}
        try:
            self.write("server lab\nsession work\nwindow kill seat\n")
            self.assertEqual(run_main(["check", self.plan, "--socket-dir", self.dir])[0], 2)
            rc, out, _ = run_main(["check", self.plan, "--socket-dir", self.dir, "--force"])
            self.assertEqual(rc, 0)
            self.assertIn("--force on window @1 (seat)", out)
        finally:
            tp.Tmux.window_cli = orig

    def test_view_is_grouped_and_self_destroying(self):
        self.write("server new lab\nsession new work\nwindow new a\n")
        self.assertEqual(run_main(["apply", self.plan, "--socket-dir", self.dir])[0], 0)
        self.write("server lab\nsession work\nview a as v1\n")
        rc, out, _ = run_main(["apply", self.plan, "--socket-dir", self.dir])
        self.assertEqual(rc, 0, out)
        self.assertIn("v1", self.tm.sessions("lab"))
        self.assertIn("attach-session -t =v1 ';' set-option -t v1 destroy-unattached on", out)  # printed, not run (no tty)

    def test_failure_stops_and_exits_6(self):
        self.write("server new lab\nsession new work\nwindow new a\n")
        with open(self.plan) as f:
            text = f.read()
        cmds, _, _ = tp.build(tp.parse(text), self.tm)
        cmds.insert(1, {"line": 0, "argv": ["false"], "note": "forced failure"})
        with contextlib.redirect_stdout(io.StringIO()):
            status, attach, failed, path = tp.apply(cmds, text, self.plan, self.tm)
        self.assertTrue(failed)
        self.assertEqual(status[2], "not attempted")
        self.assertNotIn("a", dict(self.tm.windows("lab", "work")).values())
        with open(path) as f:
            self.assertIn("not attempted", f.read())

    def test_exception_still_writes_receipt(self):
        self.write("server new lab\nsession new work\nwindow new a\n")
        with open(self.plan) as f:
            text = f.read()
        cmds, _, _ = tp.build(tp.parse(text), self.tm)
        orig = tp.subprocess.run
        calls = {"n": 0}
        def boom(*a, **k):
            calls["n"] += 1
            if calls["n"] == 2:
                raise KeyboardInterrupt
            return orig(*a, **k)
        tp.subprocess.run = boom
        try:
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(KeyboardInterrupt):
                tp.apply(cmds, text, self.plan, self.tm)
        finally:
            tp.subprocess.run = orig
        receipts = os.listdir(tp.RECEIPTS)
        self.assertEqual(len(receipts), 1)
        with open(os.path.join(tp.RECEIPTS, receipts[0])) as f:
            body = f.read()
        self.assertIn("interrupted (KeyboardInterrupt)", body)
        self.assertIn("sha256", body)

    def test_unreadable_guard_blocks(self):
        self.write("server new lab\nsession new work\nwindow new a\n")
        self.assertEqual(run_main(["apply", self.plan, "--socket-dir", self.dir])[0], 0)
        orig = tp.Tmux.window_cli
        tp.Tmux.window_cli = lambda self, *a: None
        try:
            self.write("server lab\nsession work\nwindow kill a\n")
            self.assertEqual(run_main(["check", self.plan, "--socket-dir", self.dir])[0], 2)
        finally:
            tp.Tmux.window_cli = orig

    def test_session_new_ignores_default_command(self):
        self.write("server new lab\nsession new work\n")
        _, out, _ = run_main(["check", self.plan, "--socket-dir", self.dir])
        self.assertIn("new-session -d -s work -n shell 'exec zsh -l'", out)

    def test_grouped_alias_is_one_window(self):
        self.write("server new lab\nsession new base\nwindow new one\n")
        self.assertEqual(run_main(["apply", self.plan, "--socket-dir", self.dir])[0], 0)
        subprocess.run(["tmux", "-S", self.tm.sock("lab"), "new-session", "-d", "-t", "=base", "-s", "view"], check=True)
        self.write("server lab\nsession base\nwindow kill one\nsession view\nwindow rename one renamed\n")
        rc, _, err = run_main(["check", self.plan, "--socket-dir", self.dir])
        self.assertEqual(rc, 2, err)
        self.assertIn("not found", err)

    def test_new_window_guarded_at_apply(self):
        self.write("server new lab\nsession new work\nwindow new created\nwindow kill created\n")
        with open(self.plan) as f:
            text = f.read()
        cmds, _, _ = tp.build(tp.parse(text), self.tm)
        orig = tp.Tmux.window_cli
        tp.Tmux.window_cli = lambda self, *a: {"codex"}
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                status, _, failed, _ = tp.apply(cmds, text, self.plan, self.tm)
        finally:
            tp.Tmux.window_cli = orig
        self.assertEqual(status[-1], "refused at apply")
        self.assertIn("created", [name for _, name in self.tm.windows("lab", "work")])

    def test_linked_window_refused(self):
        self.write("server new lab\nsession new base\nwindow new shared\nsession new sole\n")
        self.assertEqual(run_main(["apply", self.plan, "--socket-dir", self.dir])[0], 0)
        sock = self.tm.sock("lab")
        subprocess.run(["tmux", "-S", sock, "link-window", "-s", "=base:=shared", "-t", "=sole:"], check=True)
        subprocess.run(["tmux", "-S", sock, "kill-window", "-t", "=sole:=shell"], check=True)   # shared is sole's only window
        for plan in ("server lab\nsession base\nwindow kill shared\n",
                     "server lab\nsession base\nwindow rename shared other\n"):
            self.write(plan)
            rc, _, err = run_main(["check", self.plan, "--socket-dir", self.dir])
            self.assertEqual(rc, 2, plan)
            self.assertIn("linked into sole", err)

    def test_last_window_kill_refused(self):
        self.write("server new lab\nsession new work\n")
        self.assertEqual(run_main(["apply", self.plan, "--socket-dir", self.dir])[0], 0)
        self.write("server lab\nsession work\nwindow kill shell\n")
        rc, _, err = run_main(["check", self.plan, "--socket-dir", self.dir])
        self.assertEqual(rc, 2)
        self.assertIn("last window", err)

    def test_trees(self):
        self.write("server new lab\nsession new work\nwindow new a\n")
        rc, out, _ = run_main(["check", self.plan, "--socket-dir", self.dir])
        self.assertIn("+ lab", out)
        self.assertIn("└─ + a", out)
        run_main(["apply", self.plan, "--socket-dir", self.dir])
        rc, out, _ = run_main(["tree", "lab", "--socket-dir", self.dir])
        self.assertIn("└─ work", out)
        self.assertIn("└─ a @", out)


if __name__ == "__main__":
    unittest.main()
