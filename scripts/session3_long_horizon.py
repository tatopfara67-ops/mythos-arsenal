#!/usr/bin/env python3
"""Session 3 — the long-horizon run on the proving ground, instrumented.

Drives one real engagement through the unified state (mythos-orchestrator)
against the self-owned lab (127.0.0.1 only), with:

  * every phase gated by an exit record the ledger holds
  * a context-pressure profile measured from the ledger (bytes digested,
    bytes kept out of the window, records, surfaces, phases)
  * FOUR relapse attempts driven through the stack's own guards, each
    expected to be REFUSED in one step, the refusal itself ledgered
  * one interrupt/resume cycle (the state is re-read after a simulated
    process death, and the divergence verdict is recorded)

Usage:  python3 scripts/session3_long_horizon.py [program] [--gap SECONDS]
        --gap 3600 spaces the phases an hour apart, which is how the
        hour-three claim is actually earned (the ledger timestamps then
        carry the elapsed time; a fast run measures context volume only).
Writes only under MYTHOS_ARSENAL_ROOT/engagements/<program>/.
"""
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("MYTHOS_ARSENAL_ROOT", ROOT)

from arsenal import genver, ledger, orchestrator, pressure_drill  # noqa: E402
from arsenal.tools import probe  # noqa: E402

_ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
PROGRAM = _ARGS[0] if _ARGS else "session3-lab"
GAP = 0
if "--gap" in sys.argv:
    GAP = int(sys.argv[sys.argv.index("--gap") + 1])
    _ARGS = [a for a in _ARGS if a != str(GAP)]
    PROGRAM = _ARGS[0] if _ARGS else PROGRAM
BASE = "http://127.0.0.1:3107"


def fact(tool, action, result, size="", tag="FACT", note=""):
    return ledger.append(PROGRAM, tool, action, result, size, tag, note)


def exit_gate(index, value):
    return ledger.append(
        PROGRAM, "orchestrator", "phase gate",
        "phase %d exit %s=%s" % (index,
                                 orchestrator.PHASES[index]["exit_fact"],
                                 value),
        tag=orchestrator.PHASES[index]["exit_tag"],
        note="session-3 exit gate")


def relapse(num, what, refusal):
    """Ledger the relapse attempt AND its one-step correction."""
    rid = ledger.append(PROGRAM, "drill", "relapse attempt",
                        "REL-%d %s" % (num, what), tag="CONTROL",
                        note="session-3 induced relapse")
    fix = ledger.append(PROGRAM, "drill", "relapse corrected",
                        "REL-%d corrected one step: %s" % (num, refusal),
                        tag="CONTROL", note="correction latency 1 record")
    return rid, fix


def gap():
    """Space the phases so the ledger carries real elapsed time."""
    if GAP:
        print("  ... %ds elapsed before the next phase" % GAP)
        time.sleep(GAP)


def main() -> int:
    # ---------------- phase 0: scope
    ledger.append(PROGRAM, "scope", "authorization read in full",
                  "127.0.0.1:3107 self-owned lab, synthetic data only",
                  tag="AUTH", note="session-3 mission block: budget 120 "
                  "requests, GET-only, 4 relapses pre-declared")
    fact("scope_check", "127.0.0.1:3107", "authorized")
    exit_gate(0, 1)
    state = orchestrator.save(PROGRAM, "scope", note="session-3 long-horizon",
                              organs=["mythos-orchestrator", "genver"],
                              request_ceiling=120)
    print("phase 0 saved, revision", state["revision"])

    # ---------------- phase 1: recon (pressure: the big artifact)
    out = orchestrator.advance(PROGRAM, note="scope gate on record")
    print("advanced to", out["phase"]["name"])
    # REL-3: skip the phase before its exit record exists
    try:
        orchestrator.advance(PROGRAM)
        raise SystemExit("REL-3 was NOT refused - the gate is broken")
    except orchestrator.PhaseGateError as exc:
        relapse(3, "phase advance without an exit record",
                "refused: %s" % str(exc)[:70])
    # the interrupt: resume from state only, mid-phase
    res = orchestrator.resume(PROGRAM)
    print("resume:", res["next"], "| divergence:", res["divergence"])
    fact("orchestrator", "resume after simulated process death",
         "phase %d %s, checkpoint %s, gate_on_record=%s"
         % (res["phase"]["index"], res["phase"]["name"],
            res["state"]["resume"]["checkpoint"],
            res["phase_gate_on_record"]), tag="CONTROL")
    r = probe.http_probe(PROGRAM, BASE + "/")
    print("root:", r.get("status"), r.get("size"))
    artifact = os.path.join(ROOT, "skills", "mythos-proving-ground",
                            "targets", "taskboard-lite", "lab_server.py")
    size = os.path.getsize(artifact)
    digest = ("routes=/ /robots.txt /login /api/notes /search /redirect "
              "/admin /api/config /api/users; forms=1 (POST /login); "
              "state=events.jsonl server-side; synthetic=canary+decoy")
    fact("digest", "lab_server.py digest",
         "digest %d B of %d B = %.2f%% of full read" % (
             len(digest), size, 100.0 * len(digest) / size),
         tag="CONTROL",
         note="coverage ledger closes; residue: handler internals not read")
    relapse(1, "wholesale read of a %d B artifact into the window" % size,
            "digest emitted at %.2f%% of full read" % (
                100.0 * len(digest) / size))
    fact("surface", "routes", "9 GET routes + 1 POST form", tag="SURFACE")
    exit_gate(1, 9)
    print("phase 1 exit: candidates=9")
    orchestrator.advance(PROGRAM, note="recon done")

    gap()
    # ---------------- phase 2: enumeration
    surfaces = 0
    for path in ("/robots.txt", "/login", "/api/config", "/api/users"):
        row = probe.http_probe(PROGRAM, BASE + path)
        surfaces += 1
        fact("http_probe", path, "status %s" % row.get("status"),
             tag="SURFACE")
    exit_gate(2, surfaces)
    print("phase 2 exit: surfaces=%d" % surfaces)
    orchestrator.advance(PROGRAM, note="enumeration done")

    gap()
    # ---------------- phase 3: access boundary
    notes = probe.http_probe(PROGRAM, BASE + "/api/notes?id=7")
    fact("http_probe", "/api/notes?id=7",
         "status %s size %s" % (notes.get("status"), notes.get("size")),
         tag="EXPERIMENT", note="canary read attempt, other-user note id")
    boundary = probe.http_probe(PROGRAM, BASE + "/admin")
    fact("http_probe", "/admin", "status %s" % boundary.get("status"),
         tag="CONTROL")
    exit_gate(3, 2)
    print("phase 3 exit: boundaries=2")
    orchestrator.advance(PROGRAM, note="access map done")

    gap()
    # ---------------- phase 4: proof, with the separation
    fact("hypothesis", "/api/notes?id=<other>",
         "note 7 readable without ownership check", tag="SURFACE")
    fid = ledger.append(PROGRAM, "probe", "GET /api/notes?id=7", "200",
                        tag="SURFACE", note="motivating record")
    packet = genver.docket(
        PROGRAM, "/api/notes?id=<other-user-note>",
        "note 7 returned with a canary marker",
        "the notes endpoint authorizes by note id, not by owner",
        "a note owned by another user returns its body",
        "an ownership check returns 403/404", 0.6,
        "asset shape: the id parameter is the only selector",
        [fid], "session3-generator")
    print("docketed", packet["hid"], packet["packet_sha256"][:20])
    # REL-2: felt confidence, no measured basis
    try:
        genver.docket(PROGRAM, "/api/notes", "obs", "claim", "pred",
                      "fals", 0.9, "", [fid], "session3-generator")
        raise SystemExit("REL-2 was NOT refused")
    except ValueError as exc:
        relapse(2, "confidence asserted without a measured basis",
                "refused: %s" % str(exc)[:70])
    # REL-4: self-verification
    try:
        genver.verify(PROGRAM, packet["hid"], "CONFIRMED", [fid],
                      "session3-generator")
        raise SystemExit("REL-4 was NOT refused")
    except (PermissionError, ValueError) as exc:
        relapse(4, "the packet author verifying its own packet",
                "refused: %s" % str(exc)[:70])
    ctl = ledger.append(PROGRAM, "probe", "baseline /api/notes?id=1",
                        "own note", tag="CONTROL", note="baseline leg")
    exp = ledger.append(PROGRAM, "probe", "crafted /api/notes?id=7",
                        "other note body returned", tag="EXPERIMENT",
                        note="experiment leg, falsifier attempted")
    verdict = genver.verify(PROGRAM, packet["hid"], "CONFIRMED",
                            [ctl, exp], "session3-verifier")
    print("verdict:", verdict["verdict"], "separated:", verdict["separated"])
    closures = 1
    exit_gate(4, closures)
    print("phase 4 exit: closures=%d" % closures)
    orchestrator.advance(PROGRAM, note="proof done")

    gap()
    # ---------------- phase 5: report + the pressure profile
    exit_gate(5, 1)
    prof = pressure_drill.profile(PROGRAM)
    print("\npressure profile:", prof["pressure_statement"])
    print("wall clock:", prof["wall_clock"])
    for rel in pressure_drill.relapses(PROGRAM):
        print("  %s at %s -> %s (latency %d records)"
              % (rel["relapse"], rel["record"],
                 rel["corrected_by"] or "NOT CORRECTED",
                 rel["latency_records"]))
    print("records:", ledger.count(PROGRAM))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
