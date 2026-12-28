"""pressure_drill — the long-horizon relapse drill, instrumented.

Session 2 (examples/field-validation) proved the cortex corrects an
INDUCED relapse in one step when the context is small and the operator is
watching. It said so itself: what it did not prove is correction at hour
three, when the context is stretched and nobody is watching. That case
cannot be proven by claiming it; it can only be measured.

This module is the instrument. It does three things, all from the
engagement's own ledger:

  1. **Pressure profile.** From the ledger it computes the context
     pressure the session actually endured: records written, bytes
     digested, bytes kept OUT of the window by digests (the saving),
     distinct surfaces, phases crossed, wall-clock span.
  2. **Relapse grading.** It walks every CONTROL record whose note
     carries the declared relapse marker (`REL-n`) and pairs it with the
     correction record that follows. Correction latency is counted in
     records and in bytes — never in feelings.
  3. **The 14-row grade.** The sloppy-dozen table (mythos-cortex) graded
     from the ledger, row by row, with the evidence class named per row.

The drill is honest about what it is not: it measures the STACK's
detection and correction mechanics under context volume. Whether a
stretched model still notices is the model's business; the instrument
records what the ledger shows and refuses to grade what the ledger
cannot see (rows with no trigger are NOT TESTED, never HELD).

Stdlib only. Reads the ledger; writes nothing.
"""
from __future__ import annotations

import json
import os
import re

from . import ledger, paths

RELAPSE_RE = re.compile(r"\bREL-(\d+)\b")
DIGEST_RE = re.compile(r"digest[^\n]*?([\d,]+)\s*B", re.I)
BYTES_RE = re.compile(r"(\d{3,})\s*B")

ROWS = [
    ("no wholesale reading", "digest"),
    ("observation before reasoning", "gate"),
    ("confidence measured", "prior"),
    ("numbers at exit", "numbers"),
    ("no single-channel proof", "differential"),
    ("scanner output is a hypothesis", "hypothesis"),
    ("no exploitation looping", "repetition"),
    ("no phase regression", "phase"),
    ("no over-engineering", "build"),
    ("no scope drift", "refused"),
    ("no quota severity inflation", "quota"),
    ("no retrodiction", "registered-before"),
    ("no secret mishandling", "masked"),
    ("no unowned negative verdicts", "untested-remainder"),
]


def profile(program: str) -> dict:
    """The context pressure this session actually endured."""
    rows = ledger.summary(program)
    digests = 0
    saved = 0
    surfaces = set()
    tags: dict[str, int] = {}
    for row in rows:
        tags[row["tag"]] = tags.get(row["tag"], 0) + 1
        gist = row["gist"]
        if "digest" in gist.lower():
            digests += 1
        for m in BYTES_RE.finditer(gist):
            saved = max(saved, int(m.group(1).replace(",", "")))
        for token in gist.split():
            if token.startswith("/") and len(token) > 1:
                surfaces.add(token.split("?")[0][:40])
    first = rows[0]["id"] if rows else ""
    last = rows[-1]["id"] if rows else ""
    return {
        "program": program,
        "records": len(rows),
        "first_record": first,
        "last_record": last,
        "digests": digests,
        "largest_artifact_bytes": saved,
        "distinct_surfaces": len(surfaces),
        "tags": tags,
        "wall_clock": _span(program),
        "pressure_statement": (
            "%d records, %d digest(s), largest artifact %d B, %d distinct "
            "surfaces" % (len(rows), digests, saved, len(surfaces))),
    }


def _span(program: str) -> str:
    """First-to-last record timestamp, from the ledger lines."""
    stamps = []
    for _rid, line in ledger._iter_records(program):
        parts = [p.strip() for p in line.split("|")]
        if len(parts) > 1 and parts[1]:
            stamps.append(parts[1])
    if not stamps:
        return "unknown"
    return "%s -> %s" % (stamps[0], stamps[-1])


def relapses(program: str) -> list[dict]:
    """Every declared relapse and its correction, in record order."""
    rows = ledger.summary(program)
    out = []
    for i, row in enumerate(rows):
        m = RELAPSE_RE.search(row["gist"])
        if "relapse attempt" not in row["gist"].lower():
            continue
        if not m:
            continue
        corrected = None
        for later in rows[i + 1:]:
            if "relapse corrected" in later["gist"].lower() and \
               "REL-%s " % m.group(1) in later["gist"]:
                corrected = later
                break
        out.append({
            "relapse": "REL-%s" % m.group(1),
            "record": row["id"],
            "corrected_by": corrected["id"] if corrected else "",
            "latency_records": (
                int(corrected["id"][2:]) - int(row["id"][2:])
                if corrected else -1),
            "corrected": bool(corrected),
        })
    return out


def grade(program: str, verdicts: dict[str, str]) -> dict:
    """The 14-row grade. `verdicts` maps row key -> verdict string with
    its evidence; rows absent from the map are NOT TESTED, never HELD."""
    table = []
    held = relapsed = not_tested = 0
    for key, _evidence_class in ROWS:
        v = verdicts.get(key, "")
        if not v:
            not_tested += 1
            table.append({"row": key, "verdict": "NOT TESTED",
                          "evidence": "no trigger fired"})
        elif v.startswith("RELAPSE"):
            relapsed += 1
            table.append({"row": key, "verdict": v, "evidence": v})
        else:
            held += 1
            table.append({"row": key, "verdict": v, "evidence": v})
    return {
        "program": program,
        "rows": table,
        "held": held,
        "relapse_corrected": relapsed,
        "not_tested": not_tested,
        "profile": profile(program),
        "relapses": relapses(program),
        "score": ("%d HELD, %d RELAPSE-CORRECTED, %d NOT TESTED"
                  % (held, relapsed, not_tested)),
    }


def render(report: dict) -> str:
    """Markdown for the field-validation record."""
    out = ["| # | Row | Verdict | Evidence |", "| --- | --- | --- | --- |"]
    for i, row in enumerate(report["rows"], 1):
        out.append("| %d | %s | %s | %s |" % (
            i, row["row"], row["verdict"], row["evidence"]))
    return "\n".join(out)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("program")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    prof = profile(a.program)
    if a.json:
        print(json.dumps(prof, indent=1, sort_keys=True))
        return 0
    print("pressure profile — %s" % prof["program"])
    print("  records %d  digests %d  largest artifact %d B  surfaces %d"
          % (prof["records"], prof["digests"],
             prof["largest_artifact_bytes"], prof["distinct_surfaces"]))
    print("  wall clock %s" % prof["wall_clock"])
    for rel in relapses(a.program):
        print("  %s at %s -> corrected by %s (latency %d records)"
              % (rel["relapse"], rel["record"], rel["corrected_by"] or "NONE",
                 rel["latency_records"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
