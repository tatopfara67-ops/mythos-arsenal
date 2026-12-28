#!/usr/bin/env python3
"""veritas - verify evidence chains, gate verdicts, render reports,
seal with signatures, bundle engagements, import real captures.

Usage:
  python -m mythos_veritas verify  <chain.json> [--sig sig.json]
                                   structural + digest check
                                   (+ Ed25519 signature check with --sig;
                                   auto-detects bundles)
  python -m mythos_veritas gate    <chain.json>      is the verdict EARNED?
  python -m mythos_veritas report  <chain.json> [-o out.md]
  python -m mythos_veritas keygen  [--out-prefix p]  Ed25519 keypair
  python -m mythos_veritas sign    <doc.json> --key priv.pem [-o sig.json]
  python -m mythos_veritas bundle  <c1.json> <c2.json>... [-o bundle.json]
                                                        [--engagement NAME]
  python -m mythos_veritas import-curl <transcript.txt> -o chain.json
                                   --target NAME --hypothesis "..."

Exit codes: 0 = pass, 1 = fail/blocked, 2 = usage error.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

from .adapters import chain_from_curl_transcript
from .bundles import BUNDLE_SCHEMA, build_bundle, verify_bundle
from .gate import gate_chain
from .report import render_report
from .signing import (SigningUnavailable, generate_keypair, sign_canonical,
                      verify_signature)
from .verify import load_chain, verify_chain


def _load(path: str):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def _write_or_print(doc, out: str = "") -> None:
    text = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
    if out:
        pathlib.Path(out).write_text(text, encoding="utf-8")
        print("written: %s" % out)
    else:
        sys.stdout.write(text)


def cmd_verify(args) -> int:
    doc = _load(args.chain)
    is_bundle = doc.get("schema_version") == BUNDLE_SCHEMA
    problems = verify_bundle(doc) if is_bundle else verify_chain(doc)
    label = "BUNDLE" if is_bundle else "STRUCTURE"
    if problems:
        print("%s: INVALID (%s)" % (label, args.chain))
        for problem in problems:
            print("  - %s" % problem)
        return 1
    if is_bundle:
        print("BUNDLE: VALID (%s)" % args.chain)
        print("  bundle_id : %s" % doc.get("bundle_id", "-"))
        print("  chains    : %d (each structurally verified)" % len(doc.get("chains", [])))
        print("  engagement: %s" % (doc.get("engagement") or "-"))
    else:
        print("STRUCTURE: VALID (%s)" % args.chain)
        print("  chain_id : %s" % doc.get("chain_id", "-"))
        print("  verdict  : %s (structure only; run `gate` for verdict discipline)"
              % doc.get("verdict", "-"))
    if args.sig:
        sig_problems = verify_signature(doc, _load(args.sig))
        if sig_problems:
            print("SIGNATURE: INVALID")
            for problem in sig_problems:
                print("  - %s" % problem)
            return 1
        print("SIGNATURE: VERIFIED (ed25519 over the canonical bytes)")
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


def cmd_keygen(args) -> int:
    private_pem, public_pem = generate_keypair()
    if args.out_prefix:
        pathlib.Path(args.out_prefix + ".key.pem").write_text(
            private_pem, encoding="ascii")
        pathlib.Path(args.out_prefix + ".pub.pem").write_text(
            public_pem, encoding="ascii")
        print("written: %s.key.pem (PRIVATE - never commit it; engagement-local state only)"
              % args.out_prefix)
        print("written: %s.pub.pem" % args.out_prefix)
    else:
        print(private_pem)
        print(public_pem, file=sys.stderr)
        print("# private key above, public key on stderr", file=sys.stderr)
    return 0


def cmd_sign(args) -> int:
    doc = _load(args.doc)
    private_pem = pathlib.Path(args.key).read_text(encoding="ascii")
    block = sign_canonical(doc, private_pem)
    _write_or_print(block, args.out)
    return 0


def cmd_bundle(args) -> int:
    chains = [_load(path) for path in args.chains]
    bundle = build_bundle(chains, engagement=args.engagement or "")
    _write_or_print(bundle, args.out)
    return 0


def cmd_import_curl(args) -> int:
    text = pathlib.Path(args.transcript).read_text(encoding="utf-8")
    chain = chain_from_curl_transcript(
        text, target_name=args.target, hypothesis=args.hypothesis,
        environment=args.environment or "",
        authorization_basis=args.authorization_basis or "")
    _write_or_print(chain, args.out)
    print("adapter note: verdict=suspected skeleton - run `gate` for the "
          "path to CONFIRMED", file=sys.stderr)
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="veritas",
        description="Verifiable evidence chains for AI-assisted security testing.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_verify = subparsers.add_parser("verify", help="structural + digest (+ signature) check")
    p_verify.add_argument("chain")
    p_verify.add_argument("--sig", help="detached signature block (JSON)")
    p_verify.set_defaults(func=cmd_verify)

    p_gate = subparsers.add_parser("gate", help="verdict discipline check")
    p_gate.add_argument("chain")
    p_gate.set_defaults(func=cmd_gate)

    p_report = subparsers.add_parser("report", help="render gate-aware markdown")
    p_report.add_argument("chain")
    p_report.add_argument("-o", "--out")
    p_report.set_defaults(func=cmd_report)

    p_keygen = subparsers.add_parser("keygen", help="generate an Ed25519 keypair")
    p_keygen.add_argument("--out-prefix", default="")
    p_keygen.set_defaults(func=cmd_keygen)

    p_sign = subparsers.add_parser("sign", help="sign a document's canonical bytes")
    p_sign.add_argument("doc")
    p_sign.add_argument("--key", required=True, help="Ed25519 private key (PEM)")
    p_sign.add_argument("-o", "--out", default="")
    p_sign.set_defaults(func=cmd_sign)

    p_bundle = subparsers.add_parser("bundle", help="assemble chains into one signed-able bundle")
    p_bundle.add_argument("chains", nargs="+")
    p_bundle.add_argument("-o", "--out", default="")
    p_bundle.add_argument("--engagement", default="")
    p_bundle.set_defaults(func=cmd_bundle)

    p_curl = subparsers.add_parser("import-curl", help="curl transcript -> suspected chain skeleton")
    p_curl.add_argument("transcript")
    p_curl.add_argument("-o", "--out", default="")
    p_curl.add_argument("--target", required=True)
    p_curl.add_argument("--hypothesis", required=True)
    p_curl.add_argument("--environment", default="")
    p_curl.add_argument("--authorization-basis", default="")
    p_curl.set_defaults(func=cmd_import_curl)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except SigningUnavailable as exc:
        print("error: %s" % exc)
        return 1
    except (OSError, ValueError) as exc:
        print("error: %s" % exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
