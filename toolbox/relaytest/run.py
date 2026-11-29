#!/usr/bin/env python3
"""Run offline tests by default; --live T0 is the only live entry."""
import argparse
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--watch", action="store_true")
    mode.add_argument("--live", choices=["T0"])
    parser.add_argument("--runs-md", type=Path, help="append the live summary to this bed file")
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[2]
    if args.watch:
        from relaytest.watch import watch_tests
        return watch_tests(repo)
    if args.live:
        from relaytest.live import run_t0
        from relaytest.cap import CapReached
        import json
        try:
            result = run_t0(runs_md=args.runs_md)
        except CapReached as error:
            print(str(error), file=sys.stderr)
            return 1
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if all(v == "pass" for v in result["facts"].values()) else 1
    return subprocess.call([sys.executable, "-m", "unittest", "discover",
                            "toolbox/relaytest/tests"], cwd=repo)


if __name__ == "__main__":
    raise SystemExit(main())
