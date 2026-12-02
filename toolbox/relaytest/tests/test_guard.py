"""The guard: tmux is reached only through the wrapper module, and typing only there.

It reads the tool's own source. Outside `relaytest/tmux.py` it fails on:
  * a string naming the tmux executable, as an argv item or a shell command word;
  * an import of any other tmux library;
  * a call to the wrapper's private `_call` (that would bypass its methods);
  * the typing commands (TYPING_WORDS) anywhere in the text, comments
    included, and their short aliases (TYPING_ALIASES) as plain strings. Since
    POINT 36 the key is pasted, so the commands that load a paste buffer count too.
Docstrings and paths such as /tmp/tmux-1000 are not calls and are allowed.
Known limit: tmux accepts unambiguous abbreviations of a command; the `_call` and
executable rules are what stop those from running outside the wrapper.

The forbidden words are assembled here so this file does not trip its own rules.
"""
import ast
import os
import re
import unittest
from pathlib import Path

import support

TMUX = "tm" + "ux"
TYPING_WORDS = ("se" + "nd-keys", "paste" + "-buffer", "set" + "-buffer", "load" + "-buffer")
TYPING_ALIASES = {"se" + "nd", "paste" + "b", "set" + "b", "load" + "b"}
WRAPPER = Path("relaytest") / (TMUX + ".py")
SKIPPED_DIRS = {"__pycache__", "fixtures"}
SHELL_WORD = re.compile(r"(?:^|[\s;&|(`$])(?:\S*/)?" + TMUX + r"(?:\s|$)")


def _docstring_ids(tree) -> set[int]:
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
                    and isinstance(body[0].value.value, str):
                found.add(id(body[0].value))
    return found


def _names_tmux(text: str) -> bool:
    stripped = text.strip()
    if stripped and not any(c.isspace() for c in stripped) and os.path.basename(stripped) == TMUX:
        return True
    return bool(SHELL_WORD.search(text))


def violations(relative: Path, source: str) -> list[str]:
    """Rule breaks in one file of the tool; the wrapper itself is exempt."""
    if Path(relative) == WRAPPER:
        return []
    found = []
    for word in TYPING_WORDS:
        if word in source:
            found.append(f"{relative}: typing command {word!r} outside the wrapper")
    if Path(relative).suffix == ".sh":
        if SHELL_WORD.search(source):
            found.append(f"{relative}: shell script calls {TMUX}")
        return found
    tree = ast.parse(source, filename=str(relative))
    docstrings = _docstring_ids(tree)
    for node in ast.walk(tree):
        line = getattr(node, "lineno", "?")
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings:
            if _names_tmux(node.value):
                found.append(f"{relative}:{line}: names the {TMUX} executable: {node.value[:60]!r}")
            if node.value.strip() in TYPING_ALIASES:
                found.append(f"{relative}:{line}: typing alias {node.value!r} outside the wrapper")
        elif isinstance(node, ast.Attribute) and node.attr == "_call":
            found.append(f"{relative}:{line}: calls the wrapper's private _call outside the wrapper")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if TMUX in alias.name:
                    found.append(f"{relative}:{line}: imports {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            is_wrapper = module in (TMUX, "relaytest." + TMUX) and (node.level == 1 or module.startswith("relaytest."))
            if TMUX in module and not is_wrapper:
                found.append(f"{relative}:{line}: imports from {module}")
    return found


def tool_sources(root: Path):
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if SKIPPED_DIRS.intersection(relative.parts) or path.suffix not in (".py", ".sh"):
            continue
        yield relative, path.read_text(encoding="utf-8")


class Guard(unittest.TestCase):
    def test_tool_source_has_no_tmux_call_outside_the_wrapper(self):
        problems = [p for relative, source in tool_sources(support.TOOL_ROOT)
                    for p in violations(relative, source)]
        self.assertEqual(problems, [])

    def test_wrapper_exists_where_the_guard_expects_it(self):
        # A renamed wrapper would silently widen the exemption; fail loudly instead.
        self.assertTrue((support.TOOL_ROOT / WRAPPER).is_file())

    def test_guard_scans_the_live_side(self):
        scanned = {str(relative) for relative, _ in tool_sources(support.TOOL_ROOT)}
        for name in ("run.py", "relaytest/live.py", "relaytest/sandbox.py", "tests/test_guard.py"):
            self.assertIn(name, scanned)


class GuardCatches(unittest.TestCase):
    """The detector itself, on hand-written sources."""

    def bad(self, source, name="relaytest/live.py"):
        self.assertNotEqual(violations(Path(name), source), [], source)

    def good(self, source, name="relaytest/live.py"):
        self.assertEqual(violations(Path(name), source), [], source)

    def test_catches_direct_calls(self):
        self.bad(f"import subprocess\nsubprocess.run(['{TMUX}', 'ls'])\n")
        self.bad(f"import subprocess\nsubprocess.run(['/usr/bin/{TMUX}', '-S', 's', 'ls'])\n")
        self.bad(f"import os\nos.system('{TMUX} kill-server')\n")
        self.bad(f"import os\nos.system('cd /x && exec {TMUX} -L t ls')\n")
        self.bad(f"import shutil\nshutil.which('{TMUX}')\n")
        self.bad(f"name = f'{TMUX} {{verb}}'\n")

    def test_catches_typing_anywhere(self):
        self.bad(f"# later: {TYPING_WORDS[0]} the pointer\n")
        self.bad(f"args = ['{TYPING_WORDS[1]}', '-t', '%1']\n")
        self.bad("server.cmd('send', '-t', '%1')\n")

    def test_catches_the_buffer_loaders_too(self):
        # POINT 36: a buffer loaded outside the wrapper could be pasted as a key.
        self.bad(f"args = ['{TYPING_WORDS[2]}', '-b', 'k', '--', '1']\n")
        self.bad(f"# later: {TYPING_WORDS[3]} from a file\n")
        self.bad("server.cmd('setb', '-b', 'k')\n")
        self.bad("server.cmd('loadb', '-')\n")

    def test_catches_bypassing_the_wrapper(self):
        self.bad("server._call('display', '-p')\n")
        self.bad(f"import lib{TMUX}\n")
        self.bad(f"from lib{TMUX} import Server\n")

    def test_shell_scripts_are_checked_too(self):
        self.bad(f"#!/bin/sh\n{TMUX} ls\n", name="helpers/x.sh")

    def test_allows_what_is_not_a_call(self):
        self.good(f'"""The {TMUX} wrapper is the only way in."""\n')
        self.good(f"def f():\n    '''Kill only this run's {TMUX} server.'''\n")
        self.good(f"TARGETS = ('/tmp/{TMUX}-1000',)\n")
        self.good(f"from .{TMUX} import RunTmux\nfrom relaytest.{TMUX} import RunTmux\n")
        self.good("SOCKET = 'tmux.sock'\n")

    def test_wrapper_itself_is_exempt(self):
        self.good(f"import subprocess\nsubprocess.run(['/usr/bin/{TMUX}', '{TYPING_WORDS[0]}'])\n",
                  name=str(WRAPPER))


if __name__ == "__main__":
    unittest.main()
