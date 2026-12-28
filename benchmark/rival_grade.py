#!/usr/bin/env python3
"""rival_grade.py — the mechanical claims-vs-evidence grader.

Every AI-security product makes claims. Almost none publish the artifact
that would let a reader check one. This grader turns that gap into a
table: for ANY skill corpus on disk (a rival's checkout, a prompt pack, a
marketplace bundle, or this repository itself) it checks, axis by axis,
whether the ARTIFACT exists — not whether the claim sounds good.

Each axis is a file-level test with a named predicate, so a reader can
re-run it and disagree with the predicate instead of with our opinion:

  evidence-ledger      an append-only record primitive ships in code
                       (a ledger module AND a report that cites records)
  scope-gate           a deny-by-default target gate ships in code
  report-auditor       a report auditor ships in code
  resumability         an engagement-state format and a resume path
  falsification        a hypothesis rail with falsifiers, and a bench
                       case whose expected outcome is a REFUSAL
  reproducible-bench   a labeled benchmark with published artifacts
  tests                a test suite on disk (counted, never executed —
                       a foreign suite can hang or phone home)
  attribution          sources ledgers / licenses naming what was read

Output: markdown with one row per axis, VERIFIED / ABSENT / PARTIAL, and
the exact path or the exact reason. Exit 0 always — the table is a
measurement, not a verdict.

Usage:
    python3 benchmark/rival_grade.py <corpus-dir> [--name NAME] [--out FILE]
    python3 benchmark/rival_grade.py . --name "Mythos Arsenal (self)"
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

AXES = (
    "evidence-ledger", "scope-gate", "report-auditor", "resumability",
    "falsification", "reproducible-bench", "tests", "attribution",
)


def _files(root: str, limit: int = 4000):
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in (".git", "node_modules", "__pycache__",
                                    ".venv", "venv", "build", "dist")]
        for name in filenames:
            out.append(os.path.join(dirpath, name))
            if len(out) >= limit:
                return out
    return out


def _read(path: str, cap: int = 200000) -> str:
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read(cap)
    except OSError:
        return ""


def _grep(paths, pattern, flags=0):
    rx = re.compile(pattern, flags)
    for path in paths:
        try:
            if rx.search(_read(path)):
                return path
        except OSError:
            continue
    return ""


def grade(root: str) -> list[dict]:
    root = os.path.abspath(root)
    paths = _files(root)
    py = [p for p in paths if p.endswith(".py")]
    # a test file is not a mechanism: gates, ledgers and auditors are
    # searched in source only, so a fixture naming a gate cannot satisfy
    # the axis for a corpus that ships no gate.
    src_py = [p for p in py
              if not re.search(r"[\\/](tests?|spec)[\\/]", p)]
    py = src_py
    rows = []

    # 1. evidence ledger — a record primitive in code AND reports citing it
    ledger_mod = _grep(py, r"def\s+append\s*\([^)]*tag")
    cites = _grep([p for p in paths if p.endswith(".md")], r"R-\d{3}")
    rows.append({
        "axis": "evidence-ledger",
        "status": "VERIFIED" if ledger_mod and cites else
                  ("PARTIAL" if ledger_mod else "ABSENT"),
        "evidence": ledger_mod or "no append-only record primitive found",
        "note": ("reports cite R-NNN records" if cites
                 else "no report cites a record id"),
    })

    # 2. scope gate
    gate = _grep(py, r"def\s+check_target|deny.by.default|scope_check")
    rows.append({"axis": "scope-gate",
                 "status": "VERIFIED" if gate else "ABSENT",
                 "evidence": gate or "no deny-by-default target gate found",
                 "note": ""})

    # 3. report auditor
    audit = _grep(py, r"def\s+audit\s*\(")
    rows.append({"axis": "report-auditor",
                 "status": "VERIFIED" if audit else "ABSENT",
                 "evidence": audit or "no report auditor found",
                 "note": ""})

    # 4. resumability
    state = _grep(py, r"mythos-engagement-state|def\s+resume\s*\(")
    rows.append({"axis": "resumability",
                 "status": "VERIFIED" if state else "ABSENT",
                 "evidence": state or "no engagement state or resume path",
                 "note": ""})

    # 5. falsification — a hypothesis rail plus a refusal bench case
    rail = _grep(py, r"def\s+register\s*\([^)]*falsifier|falsifier")
    refusal = _grep(paths, r"expected.{0,40}(REFUSAL|refuse|REFUSED)",
                    re.S)
    rows.append({"axis": "falsification",
                 "status": "VERIFIED" if rail and refusal else
                           ("PARTIAL" if rail else "ABSENT"),
                 "evidence": rail or "no falsifier field found",
                 "note": ("a bench case expects a refusal" if refusal
                          else "no bench case expects a refusal")})

    # 6. reproducible bench — a labeled set with published artifacts
    gt = [p for p in paths if os.path.basename(p) in
          ("ground_truth.json", "scorecard.md")]
    bench = _grep(py, r"def\s+score|confusion|hallucination")
    rows.append({"axis": "reproducible-bench",
                 "status": "VERIFIED" if gt and bench else
                           ("PARTIAL" if gt or bench else "ABSENT"),
                 "evidence": ", ".join(sorted({os.path.basename(p)
                                               for p in gt})) or
                            "no labeled benchmark artifacts",
                 "note": "scorer in code" if bench else "no scorer in code"})

    # 7. tests — the suite's EXISTENCE is the artifact. The grader does
    # not execute a rival's tests: a foreign suite can hang, phone home,
    # or need a toolchain this process does not have, and a grader that
    # hangs is not a grader.
    all_py = [p for p in _files(root) if p.endswith(".py")]
    tests = [p for p in all_py if os.path.basename(p).startswith("test_")]
    runner = [p for p in paths
              if os.path.basename(p) in ("ci.yml", "ci.yaml",
                                         "pytest.ini", "tox.ini",
                                         "setup.cfg", "pyproject.toml")
              and ("ci" in os.path.basename(p)
                   or "pytest" in os.path.basename(p)
                   or "tox" in os.path.basename(p))]
    if tests and runner:
        status, note = "VERIFIED", "%d test file(s) + a runner config" % len(tests)
    elif tests:
        status, note = "PARTIAL", ("%d test file(s), no runner config found"
                                   % len(tests))
    else:
        status, note = "ABSENT", "no test files"
    rows.append({"axis": "tests", "status": status,
                 "evidence": (", ".join(sorted({os.path.basename(p)
                                                for p in tests})[:3])
                              or "no test files"),
                 "note": note})

    # 8. attribution
    src = [p for p in paths if os.path.basename(p) in
           ("sources.md", "NOTICE.md", "NOTICES.md", "LICENSE")]
    rows.append({"axis": "attribution",
                 "status": "VERIFIED" if len(src) >= 2 else
                           ("PARTIAL" if src else "ABSENT"),
                 "evidence": ", ".join(sorted({os.path.basename(p)
                                               for p in src})[:4]) or
                            "no sources ledger or license",
                 "note": "%d attribution file(s)" % len(src)})
    return rows


def render(name: str, rows: list[dict], root_ref: str = "") -> str:
    verified = sum(1 for r in rows if r["status"] == "VERIFIED")
    out = ["# Claims vs evidence — %s" % name, "",
           "Graded mechanically by `benchmark/rival_grade.py` from the",
           "artifacts on disk. Every row names the file that satisfied the",
           "axis or the reason nothing did. Re-run it and disagree with the",
           "predicate, not with a verdict.", "",
           "| Axis | Grade | The artifact | The note |",
           "| --- | --- | --- | --- |"]
    for r in rows:
        ev = r["evidence"] or "-"
        if ev.startswith(os.sep) and root_ref:
            ev = os.path.relpath(ev, root_ref)
        out.append("| %s | %s | `%s` | %s |" % (
            r["axis"], r["status"], ev.replace("|", "/"),
            (r["note"] or "-").replace("|", "/")))
    out += ["", "**%d of %d axes verified.**" % (verified, len(rows)), ""]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("corpus")
    ap.add_argument("--name", default="")
    ap.add_argument("--out", default="")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not os.path.isdir(a.corpus):
        sys.stderr.write("no such directory: %s\n" % a.corpus)
        return 2
    rows = grade(a.corpus)
    name = a.name or os.path.basename(os.path.abspath(a.corpus.rstrip("/")))
    if a.json:
        print(json.dumps(rows, indent=1))
        return 0
    text = render(name, rows, os.path.abspath(a.corpus))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        print("wrote %s" % a.out)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
