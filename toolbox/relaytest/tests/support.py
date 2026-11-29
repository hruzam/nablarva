"""Shared test setup: makes the `relaytest` package importable and names fixture paths.

`unittest discover toolbox/relaytest/tests` puts this folder on sys.path, not the
tool folder, so every test module imports this first.
"""
from pathlib import Path
import sys

TESTS = Path(__file__).resolve().parent
TOOL_ROOT = TESTS.parent
FIXTURES = TESTS / "fixtures"

if str(TOOL_ROOT) not in sys.path:
    sys.path.insert(0, str(TOOL_ROOT))
