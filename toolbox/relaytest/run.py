#!/usr/bin/env python3
"""Run offline tests by default; live tests are demand-only and witness-gated."""
import argparse
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--watch", action="store_true")
    mode.add_argument("--live", choices=["T0", "T1", "T2", "T2b"])
    parser.add_argument("--runs-md", type=Path, help="append the live summary to this bed file")
    parser.add_argument("--witnessed-by", choices=["majkee"])
    parser.add_argument("--model", help="resolve a tie among the smallest advertised models; "
                                         "required for T2b's Claude half")
    parser.add_argument("--half", choices=["codex", "claude"], help="T2b only: which recipient")
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[2]
    if args.watch:
        from relaytest.watch import watch_tests
        return watch_tests(repo)
    if args.live:
        from relaytest.live import run_t0, run_t1, run_t2, run_t2b
        from relaytest.cap import CapReached
        from relaytest.witness import require_witness, WitnessRequired
        import json
        try:
            witness = require_witness(args.live, args.runs_md, args.witnessed_by)
            if args.live == "T0":
                result = run_t0(runs_md=args.runs_md)
            elif args.live == "T1":
                result = run_t1(runs_md=args.runs_md, witnessed_by=witness, model=args.model)
            elif args.live == "T2b":
                from relaytest.witness import require_t2b_order
                if args.half is None:
                    raise ValueError("T2b needs --half codex or --half claude")
                if args.half == "claude" and not args.model:
                    raise ValueError("the Claude half needs --model, named by Majkee at the call")
                require_t2b_order(args.runs_md, witness, args.half)  # run_t2b checks it again
                result = run_t2b(half=args.half, runs_md=args.runs_md, witnessed_by=witness, model=args.model)
            else:
                from relaytest.witness import require_t2_order
                require_t2_order(args.runs_md, witness)  # run_t2 checks it again; the CLI refuses first
                result = run_t2(runs_md=args.runs_md, witnessed_by=witness, model=args.model)
        except (CapReached, WitnessRequired, RuntimeError, ValueError) as error:
            print(str(error), file=sys.stderr)
            return 1
        print(json.dumps(result, indent=2, sort_keys=True))
        if args.live == "T2b":  # one planned key, the request open when it went, nothing failed
            from relaytest.verdict import t2b_clean
            return 0 if t2b_clean(result["facts"]) and result.get("cleanup", "pass") == "pass" else 1
        if args.live == "T2":  # observations read seen / not seen; success is nothing answered, nothing failed
            from relaytest.verdict import t2_clean
            return 0 if t2_clean(result["facts"]) and result.get("cleanup", "pass") == "pass" else 1
        return 0 if (all(v == "pass" for v in result["facts"].values())
                     and result.get("cleanup", "pass") == "pass") else 1
    return subprocess.call([sys.executable, "-m", "unittest", "discover",
                            "toolbox/relaytest/tests"], cwd=repo)


if __name__ == "__main__":
    raise SystemExit(main())
