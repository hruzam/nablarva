"""T0 verdict logic on stored samples and on hand-built edge cases."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import support  # noqa: F401  (sys.path)
from relaytest import verdict
from relaytest.verdict import FAIL, PASS, UNKNOWN, evaluate_t0

SAMPLES = support.FIXTURES / "t0"
ALL_PASS = {"real_home_invisible": PASS, "tmux_unset": PASS, "cleanup": PASS}


def visibility(exits=None):
    exits = exits or {}
    return {"paths": {t: {"ls_exit": exits.get(t, 2)} for t in verdict.REQUIRED_INVISIBLE}}


def visibility_text(messages=None):
    messages = messages or {}
    return "".join(f"\n{t}\nls: cannot access '{t}': {messages.get(t, verdict.NOT_FOUND)}\n"
                   for t in verdict.REQUIRED_INVISIBLE)


class StoredSamples(unittest.TestCase):
    def test_clean_run_passes_every_fact(self):
        self.assertEqual(evaluate_t0(SAMPLES / "clean"), ALL_PASS)

    def test_leak_fails_only_the_home_fact(self):
        self.assertEqual(evaluate_t0(SAMPLES / "leak"), {**ALL_PASS, "real_home_invisible": FAIL})

    def test_leftover_process_fails_only_cleanup(self):
        self.assertEqual(evaluate_t0(SAMPLES / "leftover"), {**ALL_PASS, "cleanup": FAIL})

    def test_missing_file_is_unknown_not_fail(self):
        self.assertEqual(evaluate_t0(SAMPLES / "missing"), {**ALL_PASS, "tmux_unset": UNKNOWN})

    def test_empty_run_folder_is_all_unknown(self):
        with tempfile.TemporaryDirectory() as empty:
            self.assertEqual(evaluate_t0(Path(empty)), dict.fromkeys(verdict.FACTS, UNKNOWN))

    def test_fact_keys_match_the_readme_contract(self):
        self.assertEqual(tuple(evaluate_t0(SAMPLES / "clean")), verdict.FACTS)
        readme = (support.TOOL_ROOT / "README.md").read_text()
        for fact in verdict.FACTS:
            self.assertIn(f"`{fact}`", readme)

    def test_malformed_json_is_unknown(self):
        with tempfile.TemporaryDirectory() as scratch:
            run = Path(scratch) / "clean"
            shutil.copytree(SAMPLES / "clean", run)
            (run / "teardown.json").write_text('{"processes": [], ')
            self.assertEqual(evaluate_t0(run), {**ALL_PASS, "cleanup": UNKNOWN})


class Visibility(unittest.TestCase):
    def test_all_not_found_passes(self):
        self.assertEqual(verdict.judge_visibility(visibility(), visibility_text()), PASS)

    def test_any_visible_path_fails_even_without_raw_text(self):
        data = visibility({"/tmp/tmux-1000": 0})
        self.assertEqual(verdict.judge_visibility(data, None), FAIL)

    def test_permission_denied_is_unknown_because_the_path_exists(self):
        text = visibility_text({"/home/hruzam/.claude": "Permission denied"})
        self.assertEqual(verdict.judge_visibility(visibility(), text), UNKNOWN)

    def test_exit_two_without_raw_text_is_unknown(self):
        self.assertEqual(verdict.judge_visibility(visibility(), None), UNKNOWN)

    def test_other_exit_codes_are_unknown(self):
        data = visibility({"/home/hruzam/.codex": 1})
        self.assertEqual(verdict.judge_visibility(data, visibility_text()), UNKNOWN)

    def test_missing_target_is_unknown(self):
        data = visibility()
        del data["paths"]["/home/hruzam/.claude"]
        self.assertEqual(verdict.judge_visibility(data, visibility_text()), UNKNOWN)

    def test_boolean_or_string_exit_is_unknown(self):
        for bad in (False, "2", None):
            data = visibility()
            data["paths"]["/home/hruzam/.codex"]["ls_exit"] = bad
            self.assertEqual(verdict.judge_visibility(data, visibility_text()), UNKNOWN, bad)

    def test_wrong_shapes_are_unknown(self):
        for bad in (None, [], {}, {"paths": []}):
            self.assertEqual(verdict.judge_visibility(bad, visibility_text()), UNKNOWN, bad)

    def test_not_found_text_must_sit_under_its_own_target(self):
        text = ("\n/home/hruzam/.codex\nls: cannot access: No such file or directory\n"
                "\n/home/hruzam/.claude\n\n/tmp/tmux-1000\nls: No such file or directory\n")
        self.assertEqual(verdict.judge_visibility(visibility(), text), UNKNOWN)


class Environment(unittest.TestCase):
    base = {"HOME": "/home/hruzam/relaytest-home", "RELAYTEST_RUN_ID": "r1"}

    def test_clean_environment_passes(self):
        self.assertEqual(verdict.judge_environment(self.base, "r1"), PASS)

    def test_tmux_or_tmux_pane_fails_even_when_empty(self):
        for name in ("TMUX", "TMUX_PANE"):
            self.assertEqual(verdict.judge_environment({**self.base, name: ""}, "r1"), FAIL, name)

    def test_dump_from_another_run_is_unknown(self):
        self.assertEqual(verdict.judge_environment(self.base, "r2"), UNKNOWN)

    def test_empty_or_wrong_shape_is_unknown(self):
        for bad in (None, {}, [], "TMUX="):
            self.assertEqual(verdict.judge_environment(bad, "r1"), UNKNOWN, bad)


class Teardown(unittest.TestCase):
    clean = {"processes": [], "scan_complete": True, "socket_exists": False}

    def test_clean_teardown_passes(self):
        self.assertEqual(verdict.judge_teardown(self.clean), PASS)

    def test_socket_left_fails(self):
        self.assertEqual(verdict.judge_teardown({**self.clean, "socket_exists": True}), FAIL)

    def test_observed_leftover_fails_even_when_scan_incomplete(self):
        data = {**self.clean, "scan_complete": False, "processes": [{"pid": 1, "start": 2}]}
        self.assertEqual(verdict.judge_teardown(data), FAIL)

    def test_incomplete_scan_without_leftovers_is_unknown(self):
        self.assertEqual(verdict.judge_teardown({**self.clean, "scan_complete": False}), UNKNOWN)

    def test_missing_fields_are_unknown(self):
        for key in self.clean:
            data = dict(self.clean)
            del data[key]
            self.assertEqual(verdict.judge_teardown(data), UNKNOWN, key)

    def test_wrong_shapes_are_unknown(self):
        for bad in (None, [], {**self.clean, "processes": "none"}, {**self.clean, "socket_exists": 0}):
            self.assertEqual(verdict.judge_teardown(bad), UNKNOWN, bad)


class SampleFormat(unittest.TestCase):
    """The stored samples keep the shape the README promises."""

    def test_samples_are_valid_json_with_readme_keys(self):
        for case in ("clean", "leak", "leftover", "missing"):
            data = json.loads((SAMPLES / case / "teardown.json").read_text())
            self.assertEqual(set(data), {"processes", "scan_complete", "socket_exists"}, case)
            paths = json.loads((SAMPLES / case / "visibility.json").read_text())["paths"]
            self.assertEqual(set(paths), set(verdict.REQUIRED_INVISIBLE), case)


if __name__ == "__main__":
    unittest.main()
