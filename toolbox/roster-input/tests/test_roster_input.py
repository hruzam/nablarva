"""Tests for roster_input. Run from the repo root:
    PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover toolbox/roster-input/tests
Pure functions use fixtures; the one live test uses a private tmux server only."""
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import roster_input as ri  # noqa: E402

# Screen rows as tmux shows them (unjoined) and the caret row, as footer() returns them.
CLAUDE_ROWS = [
    "● done",
    "────────────────────────────────",
    "❯ ",
    "────────────────────────────────",
    "  Opus 5.5 high . ~/unikuklatrix/nablarva . ctx 44% left . hemr . 81154b1f-cd7f-4e80-b881-6953717db74e . ~/.cla…",
    "  ⏵⏵ auto mode on (shift+tab to cycle) · esc to interrupt",
]
CLAUDE_TRUNC_ROWS = [
    "────────────────────────────────",
    "❯ ",
    "────────────────────────────────",
    "  Opus 5.5 high . ~/ia-sync . ctx 16% left . claude-seniorDev . 62ad5b9f-14fc-4736-a…",
]
CODEX_ROWS = [
    "• done",
    "",
    "› Ask Codex to do anything",
    "",
    "  GPT-6.2-Sol xhigh · ~/unikuklatrix/nablarva · cartan-head · 01a248c9-05a0-7173-9b13-",
    "  a2aa9b7a6821 · Context 93% left · Main [default]",
    "  ← for agents · ? for shortcuts",
]


def row(pane, sid, name, group):
    return {"session_id": sid, "session_name": name, "session_group": group, "window_index": "1",
            "window_name": "w", "window_id": "@1", "pane_id": pane, "cmd": "zsh", "cwd": "/x",
            "title": "t", "dead": "0", "pid": "1"}


class Footer(unittest.TestCase):
    def test_claude_full_id_and_name(self):
        f = ri.parse_footer(CLAUDE_ROWS, 2, "claude")
        self.assertEqual(f["native"], "81154b1f-cd7f-4e80-b881-6953717db74e")
        self.assertEqual(f["name"], "hemr")
        self.assertEqual(f["ctx"], "44% left")
        self.assertEqual(f["model"], "Opus 5.5 high")

    def test_claude_labelled_top_border(self):
        rows = ["─" * 70 + " eSharp|* ──", "❯ fine", "────────────────────────────────",
                "  Fable 5.2 medium . ~/x . ctx 63% left . eSharp|* . d94ea5ee-8f…"]
        f = ri.parse_footer(rows, 1, "claude")
        self.assertEqual((f["native"], f["name"]), ("d94ea5ee-8f…", "eSharp|*"))

    def test_claude_truncated_id_kept_as_prefix(self):
        f = ri.parse_footer(CLAUDE_TRUNC_ROWS, 1, "claude")
        self.assertEqual(f["native"], "62ad5b9f-14fc-4736-a…")
        self.assertEqual(f["name"], "claude-seniorDev")

    def test_codex_wrapped_uuid_rejoined(self):
        f = ri.parse_footer(CODEX_ROWS, 2, "codex")
        self.assertEqual(f["native"], "01a248c9-05a0-7173-9b13-a2aa9b7a6821")
        self.assertEqual(f["name"], "cartan-head")
        self.assertEqual(f["ctx"], "93% left")

    def test_unknown_caret_is_unknown(self):
        self.assertEqual(ri.parse_footer(CODEX_ROWS, None, "codex")["native"], "")

    def test_transcript_uuid_without_footer_is_unknown(self):
        rows = ["see 11111111-1111-1111-1111-111111111111 here", "› "]
        self.assertEqual(ri.parse_footer(rows, 1, "codex")["native"], "")

    def test_codex_draft_line_is_not_the_identity(self):
        rows = ["› investigate 11111111-1111-1111-1111-111111111111", "",
                "  GPT-6.1-Sol high · ~/x · heml · 22222222-2222-2222-2222-222222222222 · Context 71% left",
                "  ← for agents · ? for shortcuts"]
        self.assertEqual(ri.parse_footer(rows, 0, "codex")["native"], "22222222-2222-2222-2222-222222222222")

    def test_codex_moved_caret_in_wrapped_draft_is_unknown(self):
        rows = ["› please inspect this pasted footer:",
                "  GPT-6.2-Sol high · ~/other · wrong-seat · 11111111-1111-1111-1111-111111111111 · Context 93% left",
                "", "  GPT-6.1-Sol high · ~/x · heml · 22222222-2222-2222-2222-222222222222 · Context 71% left",
                "  ← for agents · ? for shortcuts"]
        for caret in (0, 1):
            f = ri.parse_footer(rows, caret, "codex")
            self.assertEqual((f["native"], f["name"]), ("", ""), caret)

    def test_codex_multi_paragraph_draft_is_unknown(self):
        rows = ["› a", "", "  M · ~/o · fake · 11111111-1111-1111-1111-111111111111 · Context 1% left", "",
                "  M · ~/x · real · 22222222-2222-2222-2222-222222222222 · Context 7% left",
                "  ← for agents · ? for shortcuts"]
        self.assertEqual(ri.parse_footer(rows, 0, "codex")["native"], "")

    def test_claude_fake_border_in_draft_is_unknown(self):
        rows = ["────────────────────", "❯ a", "────────────────────",
                "  Opus . ~/o . ctx 1% left . fake . 11111111-1111-1111-1111-111111111111",
                "────────────────────",
                "  Opus . ~/x . ctx 44% left . hemr . 22222222-2222-2222-2222-222222222222"]
        self.assertEqual(ri.parse_footer(rows, 1, "claude")["native"], "")

    def test_codex_wrapped_draft_with_fake_footer_is_unknown(self):
        rows = ["› please inspect this pasted footer:",
                "  GPT-6.2-Sol high · ~/other · wrong-seat · 11111111-1111-1111-1111-111111111111 · Context 93% left"]
        f = ri.parse_footer(rows, 1, "codex")       # caret at the end of the draft: nothing below it
        self.assertEqual((f["native"], f["name"]), ("", ""))

    def test_claude_input_box_id_is_not_the_identity(self):
        rows = ["────────────────────",
                "❯ check 11111111-1111-1111-1111-111111111111",
                "────────────────────",
                "  Opus 5.5 high . ~/x . ctx 44% left . hemr . 22222222-2222-2222-2222-222222222222"]
        self.assertEqual(ri.parse_footer(rows, 1, "claude")["native"], "22222222-2222-2222-2222-222222222222")

    def test_two_full_ids_is_unknown(self):
        rows = ["› ", "", "  M · ~/x · n · 11111111-1111-1111-1111-111111111111 · "
                "22222222-2222-2222-2222-222222222222 · Context 5% left", "  ? for shortcuts"]
        self.assertEqual(ri.parse_footer(rows, 0, "codex")["native"], "")

    def test_two_incompatible_prefixes_is_unknown(self):
        rows = ["› ", "", "  M · n · 11111111-1111-1111-a… · 22222222-2222-2222-b… · Context 5% left", "  ? for shortcuts"]
        self.assertEqual(ri.parse_footer(rows, 0, "codex")["native"], "")

    def test_full_id_with_incompatible_prefix_is_unknown(self):
        rows = ["› ", "", "  M · n · 11111111-1111-1111-1111-111111111111 · 22222222-2222-2222-b… · Context 5% left", "  ? for shortcuts"]
        self.assertEqual(ri.parse_footer(rows, 0, "codex")["native"], "")


class Dedupe(unittest.TestCase):
    def test_group_base_wins_and_views_counted(self):
        rows = [row("%5", "$40", "hw-40", "hw"), row("%5", "$36", "hw", "hw"), row("%5", "$73", "hw-73", "hw")]
        out = ri.dedupe_panes(rows)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["session_name"], "hw")
        self.assertEqual(out[0]["views"], 3)

    def test_lowest_session_id_without_group(self):
        out = ri.dedupe_panes([row("%7", "$9", "b", ""), row("%7", "$2", "a", "")])
        self.assertEqual(out[0]["session_name"], "a")


class Checklist(unittest.TestCase):
    def test_only_ticked_rows_export(self):
        text = ("# Roster input — hruzam — 2026-12-10T00:00:00Z\n"
                "- [ ] %1 | server=default | cli=codex | name=a\n"
                "- [x] %2 | server=default | cli=claude | name=b | native=abc\n"
                "- [X] %3 | server=lab | cli=shell\n")
        picked, meta = ri.parse_checklist(text)
        self.assertEqual([p["pane"] for p in picked], ["%2", "%3"])
        self.assertEqual(picked[0]["native"], "abc")
        self.assertIn("hruzam", meta["title"])

    def test_pipe_in_value_is_neutralised(self):
        self.assertNotIn("|", ri.clean("heml | nablarva"))

    def test_substrate_has_hand_fields(self):
        sub = ri.render_substrate([{"pane": "%2", "name": "b", "cli": "claude"}], "x.md", "now", "h")
        for key, _ in ri.HAND_FIELDS:
            self.assertIn("**%s:**" % key, sub)
        self.assertIn("host `h`", sub)

    def test_same_basename_servers_stay_distinct_and_observed_kept(self):
        r = row("%0", "$0", "s", "")
        r.update(cli="shell", views=1, observed="2026-12-10T00:00:00Z")
        a = ri.pane_line({"name": "sock", "path": "/tmp/one/sock"}, r)
        b = ri.pane_line({"name": "sock", "path": "/tmp/two/sock"}, r)
        picked, _ = ri.parse_checklist(a.replace("[ ]", "[x]") + "\n" + b.replace("[ ]", "[x]"))
        self.assertEqual([p["socket"] for p in picked], ["/tmp/one/sock", "/tmp/two/sock"])
        sub = ri.render_substrate(picked, "x.md", "2026-12-10T08:00:00Z", "h")
        self.assertIn("/tmp/one/sock", sub)
        self.assertIn("/tmp/two/sock", sub)
        self.assertIn("observed 2026-12-10T00:00:00Z", sub)


class Terminal(unittest.TestCase):
    def test_live_table_lists_agents_first(self):
        r1 = row("%1", "$0", "s", ""); r1.update(cli="shell", views=1)
        r2 = row("%9", "$0", "s", ""); r2.update(cli="codex", views=1, name="heml", native="abc")
        text = ri.render_terminal([{"name": "default", "path": "/tmp/x", "alive": True, "sessions": [{}], "panes": [r1, r2]}])
        lines = text.splitlines()
        self.assertIn("server default", lines[0])
        self.assertIn("%9", lines[1])
        self.assertIn("heml", lines[1])


class OutFolder(unittest.TestCase):
    def test_private_by_default_bed_only_on_request(self):
        d = tempfile.mkdtemp()
        try:
            bed = os.path.join(d, ".dev", "session", "team-Z")
            os.makedirs(os.path.join(bed, "_bus"))
            self.assertEqual(ri.resolve_out(None, os.path.join(bed, "_bus")), ri.FALLBACK)
            self.assertEqual(ri.resolve_out(None, os.path.join(bed, "_bus"), bed=True), os.path.join(bed, "raw"))
            self.assertEqual(ri.resolve_out(None, d, bed=True), ri.FALLBACK)
            self.assertEqual(ri.resolve_out("/tmp/x"), "/tmp/x")
        finally:
            shutil.rmtree(d)


class Writer(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_existing_file_untouched(self):
        p = os.path.join(self.d, "f.md")
        with open(p, "w") as f:
            f.write("old")
        with self.assertRaises(SystemExit):
            ri.write(self.d, "f.md", "new")
        with open(p) as f:
            self.assertEqual(f.read(), "old")

    def test_dangling_symlink_not_followed(self):
        target = os.path.join(self.d, "outside")
        os.symlink(target, os.path.join(self.d, "f.md"))
        with self.assertRaises(SystemExit):
            ri.write(self.d, "f.md", "new")
        self.assertFalse(os.path.exists(target))


class Failure(unittest.TestCase):
    def test_list_panes_failure_is_partial_not_empty(self):
        orig = ri.run
        def fake(argv):
            if "list-sessions" in argv:
                return "$0\ts\t\t1\t0\n"
            return None
        ri.run = fake
        try:
            servers = ri.collect(["/tmp/none/sock"])
        finally:
            ri.run = orig
        self.assertNotEqual(servers[0]["alive"], True)
        self.assertIn("partial", ri.render_checklist(servers, "h", "now"))


@unittest.skipUnless(shutil.which("tmux"), "tmux not installed")
class LivePrivateServer(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.sock = os.path.join(self.dir, "sock")
        subprocess.run(["tmux", "-S", self.sock, "new-session", "-d", "-s", "base", "-n", "win", "sleep 60"], check=True)
        subprocess.run(["tmux", "-S", self.sock, "new-session", "-d", "-t", "base", "-s", "view"], check=True)
        time.sleep(0.3)

    def tearDown(self):
        subprocess.run(["tmux", "-S", self.sock, "kill-server"], capture_output=True)
        shutil.rmtree(self.dir)

    def test_list_writes_checklist_with_one_row_per_pane(self):
        out = os.path.join(self.dir, "out")
        rc = ri.main(["list", "--socket", self.sock, "--out", out])
        self.assertEqual(rc, 0)
        files = os.listdir(out)
        self.assertEqual(len(files), 1)
        with open(os.path.join(out, files[0])) as f:
            text = f.read()
        self.assertEqual(text.count("- [ ] %"), 1)          # grouped view folded
        self.assertIn("session=base", text)
        self.assertIn("views=2", text)
        self.assertEqual(oct(os.stat(out).st_mode & 0o777), "0o700")


if __name__ == "__main__":
    unittest.main()
