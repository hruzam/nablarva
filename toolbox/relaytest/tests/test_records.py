"""The tolerant Codex record reader: termbrana fixtures as shape checks, edge cases by hand."""
import tempfile
import unittest
from pathlib import Path

import support
from relaytest.records import find_rollouts, parse_jsonl, read_rollout, walk_strings

CODEX = support.FIXTURES / "codex"


class Fixtures(unittest.TestCase):
    """Shape checks: termbrana's fixtures and T1 run 2's scrubbed record (SOURCE.md)."""

    def test_every_fixture_reads_with_line_numbers(self):
        expected = {"codex-native-0.167.jsonl": 9, "codex-native-source-derived.jsonl": 6,
                    "codex-approval.synthetic.jsonl": 2, "codex-0.166.synthetic.jsonl": 6,
                    "codex-native-0.172.t1-run2.jsonl": 39}
        for name, count in expected.items():
            rollout = read_rollout(CODEX / name)
            self.assertEqual(len(rollout.records), count, name)
            self.assertEqual([r.line for r in rollout.records], sorted(r.line for r in rollout.records))
            self.assertEqual(rollout.path, str(CODEX / name))

    def test_cut_off_last_line_is_kept_and_flagged(self):
        rollout = read_rollout(CODEX / "codex-0.166.synthetic.jsonl")
        self.assertTrue(rollout.unterminated_tail)
        [broken] = rollout.malformed
        self.assertEqual((broken.line, broken.unterminated), (7, True))
        self.assertTrue(broken.error.startswith("not JSON"))
        self.assertIn("deliberately incomplete", broken.raw)

    def test_unknown_vendor_events_survive_as_found(self):
        kinds = read_rollout(CODEX / "codex-0.166.synthetic.jsonl").kinds()
        self.assertEqual(kinds[("event_msg", "future_vendor_event")], 1)

    def test_records_without_payload_type_are_kept(self):
        rollout = read_rollout(CODEX / "codex-native-0.167.jsonl")
        meta = rollout.records[0]
        self.assertEqual((meta.kind, meta.subtype, meta.timestamp), ("session_meta", None, "t0"))

    def test_search_reaches_nested_strings(self):
        rollout = read_rollout(CODEX / "codex-native-0.167.jsonl")
        self.assertEqual([r.line for r in rollout.search("fixture://not-fetched")], [7])
        self.assertEqual(len(rollout.where({("event_msg", "item_completed")})), 6)


class Selectors(unittest.TestCase):
    """(type, payload.type) pairs, and triples that also name payload.role (POINT 16)."""

    def test_the_real_record_tells_roles_apart(self):
        rollout = read_rollout(CODEX / "codex-native-0.172.t1-run2.jsonl")
        self.assertTrue(rollout.whole)
        messages = rollout.where({("response_item", "message")})
        self.assertEqual(len(messages), 11)  # 5 developer, 3 user, 3 assistant
        self.assertEqual([r.line for r in rollout.where({("response_item", "message", "developer")})],
                         [4, 5, 6, 7, 20])
        self.assertEqual([r.line for r in rollout.where({("response_item", "message", "user")})], [8, 12, 23])
        self.assertEqual([r.line for r in rollout.where({("response_item", "message", "assistant")})], [15, 26, 36])
        self.assertEqual(rollout.records[22].label, "response_item/message/user")
        self.assertEqual(rollout.records[0].label, "session_meta/None")

    def test_pairs_and_triples_mix_in_one_set(self):
        rollout = parse_jsonl('{"type":"r","payload":{"type":"m","role":"user"}}\n'
                              '{"type":"r","payload":{"type":"m","role":"assistant"}}\n'
                              '{"type":"e","payload":{"type":"done"}}\n'
                              '{"type":"r","payload":{"type":"m","role":["user"]}}\n')
        self.assertEqual([r.line for r in rollout.where({("r", "m", "user"), ("e", "done")})], [1, 3])
        self.assertEqual([r.line for r in rollout.where({("r", "m")})], [1, 2, 4])
        self.assertIsNone(rollout.records[3].role)  # only a string is a role

    def test_whole_means_nothing_hidden(self):
        self.assertTrue(parse_jsonl('{"type":"a"}\n').whole)
        self.assertFalse(parse_jsonl('{"type":"a"}\nnot json\n').whole)
        self.assertFalse(parse_jsonl('{"type":"a"}').whole)


class Tolerance(unittest.TestCase):
    def test_bad_lines_are_reported_and_reading_continues(self):
        data = b'{"type":"a"}\nnot json\n[1, 2]\n\xff\xfe\n\n   \n{"type":"b"}\n'
        rollout = parse_jsonl(data)
        self.assertEqual([(r.line, r.kind) for r in rollout.records], [(1, "a"), (7, "b")])
        self.assertEqual([(m.line, m.error.split(":")[0]) for m in rollout.malformed],
                         [(2, "not JSON"), (3, "not a JSON object"), (4, "not UTF-8")])
        self.assertFalse(rollout.unterminated_tail)
        self.assertFalse(any(m.unterminated for m in rollout.malformed))

    def test_complete_last_line_without_newline_is_a_record_but_flagged(self):
        rollout = parse_jsonl('{"type":"a"}\n{"type":"b"}')
        self.assertEqual(len(rollout.records), 2)
        self.assertTrue(rollout.unterminated_tail)

    def test_empty_input(self):
        rollout = parse_jsonl(b"")
        self.assertEqual((rollout.records, rollout.malformed, rollout.unterminated_tail), ([], [], False))

    def test_odd_but_valid_shapes_do_not_raise(self):
        rollout = parse_jsonl('{"type": 7, "payload": "text"}\n{"payload": {"type": ["x"]}}\n')
        self.assertEqual([(r.kind, r.subtype, r.payload) for r in rollout.records],
                         [(None, None, None), (None, None, {"type": ["x"]})])

    def test_walk_strings_gives_paths(self):
        value = {"a": ["x", {"b": "y"}], "n": 1, "c": None}
        self.assertEqual(list(walk_strings(value)), [(("a", 0), "x"), (("a", 1, "b"), "y")])


class Finding(unittest.TestCase):
    def setUp(self):
        self._scratch = tempfile.TemporaryDirectory()
        self.base = Path(self._scratch.name)
        self.home = self.base / "home" / ".codex"
        self.day = self.home / "sessions" / "2026" / "11" / "29"
        self.day.mkdir(parents=True)

    def tearDown(self):
        self._scratch.cleanup()

    def test_finds_only_regular_rollouts_inside_the_home(self):
        (self.day / "rollout-b.jsonl").write_text("{}\n")
        (self.day / "rollout-a.jsonl").write_text("{}\n")
        (self.day / "history.jsonl").write_text("{}\n")
        outside = self.base / "real-home-rollout.jsonl"
        outside.write_text("{}\n")
        (self.day / "rollout-link.jsonl").symlink_to(outside)
        elsewhere = self.base / "elsewhere"
        elsewhere.mkdir()
        (elsewhere / "rollout-hidden.jsonl").write_text("{}\n")
        (self.home / "sessions" / "2027").symlink_to(elsewhere)
        self.assertEqual([p.name for p in find_rollouts(self.home)], ["rollout-a.jsonl", "rollout-b.jsonl"])

    def test_missing_or_symlinked_sessions_folder_finds_nothing(self):
        self.assertEqual(find_rollouts(self.base / "absent"), [])
        other = self.base / "other"
        (other / "sessions").mkdir(parents=True)
        (other / "sessions" / "rollout-x.jsonl").write_text("{}\n")
        linked = self.base / "linked"
        linked.mkdir()
        (linked / "sessions").symlink_to(other / "sessions")
        self.assertEqual(find_rollouts(linked), [])


if __name__ == "__main__":
    unittest.main()
