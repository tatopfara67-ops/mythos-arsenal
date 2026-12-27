#!/usr/bin/env python3
"""veritas - verify evidence chains, gate verdicts, render reports.

Usage:
  python -m mythos_veritas verify  <chain.json>      structural + digest check
  python -m mythos_veritas gate    <chain.json>      is the verdict EARNED?
  python -m mythos_veritas report  <chain.json> [-o out.md]

Exit codes: 0 = pass, 1 = fail/blocked, 2 = usage error.
"""
from __future__ import annotations

import argparse
import pathlib
import sys

from .gate import gate_chain
from .report import render_report
from .verify import load_chain, verify_chain


def cmd_verify(args) -> int:
    chain = load_chain(args.chain)
    problems = verify_chain(chain)
    if problems:
        print("STRUCTURE: INVALID (%s)" % args.chain)
        for problem in problems:
            print("  - %s" % problem)
        return 1
    print("STRUCTURE: VALID (%s)" % args.chain)
    print("  chain_id : %s" % chain.get("chain_id", "-"))
    print("  verdict  : %s (structure only; run `gate` for verdict discipline)"
          % chain.get("verdict", "-"))
    return 0


def cmd_gate(args) -> int:
    chain = load_chain(args.chain)
    result = gate_chain(chain)
    status = "PASS" if result["passed"] else "FAIL"
    print("GATE: %s  chain=%s  verdict=%s" % (status, result["chain_id"], result["verdict"]))
    for problem in result["structural_problems"]:
        print("  [structural] %s" % problem)
    for reason in result["blocking"]:
        print("  [blocking]   %s" % reason)
    for item in result["advisory"]:
        print("  [advisory]   %s" % item)
    return 0 if result["passed"] else 1


def cmd_report(args) -> int:
    chain = load_chain(args.chain)
    result = gate_chain(chain)
    text = render_report(chain, result)
    if args.out:
        pathlib.Path(args.out).write_text(text, encoding="utf-8")
        state = "PASS" if result["passed"] else "BLOCKED"
        print("report written: %s (gate %s)" % (args.out, state))
        return 0 if result["passed"] else 1
    sys.stdout.write(text)
    return 0 if result["passed"] else 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="veritas",
        description="Verifiable evidence chains for AI-assisted security testing.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_verify = subparsers.add_parser("verify", help="structural + digest check")
    p_verify.add_argument("chain")
    p_verify.set_defaults(func=cmd_verify)

    p_gate = subparsers.add_parser("gate", help="verdict discipline check")
    p_gate.add_argument("chain")
    p_gate.set_defaults(func=cmd_gate)

    p_report = subparsers.add_parser("report", help="render gate-aware markdown")
    p_report.add_argument("chain")
    p_report.add_argument("-o", "--out")
    p_report.set_defaults(func=cmd_report)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
