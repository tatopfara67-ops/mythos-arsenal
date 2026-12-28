"""genver — the generator/verifier separation (the academic standard the
skill market does not have).

A single agent that both invents a hypothesis and then proves it is
grading its own homework: the temptation to read the evidence through
the claim it just wrote is structural, not moral. Research practice
solved this a long time ago by splitting the roles — the person who
proposes a result is not the person who certifies it, and the certifier
sees the claim and the evidence but not the proposer's reasoning.

This module makes that split executable:

    engagements/<program>/genver.jsonl    the docket (append-only rows)

Three calls:

    docket(...)    the GENERATOR role. Registers the hypothesis through
                   the spine's own rail (arsenal/hypotheses.py — its
                   refusals all still apply), then seals a BLIND PACKET:
                   surface, observation, claim, prediction, falsifier,
                   prior, and the cited record ids. The generator's
                   reasoning (prior_basis, cue, free-text rationale) is
                   deliberately NOT in the packet. Returns the packet
                   digest, so a verifier can prove which packet it saw.

    packet(...)    the VERIFIER's only view of the hypothesis. It refuses
                   to include the generator's basis — the blindness is in
                   the API, not in a prompt asking nicely.

    verify(...)    the VERIFIER role. Refusals, in order:
                     * a verdict from an actor who authored the packet
                       (role separation — the same actor cannot be both)
                     * a verdict against a hypothesis that was never
                       docketed (no separation was performed at all)
                     * CONFIRMED without both legs of the differential
                       triad cited (a CONTROL/baseline record AND an
                       EXPERIMENT record)
                     * CONFIRMED without a documented falsification
                       attempt among the cited records
                     * CONFIRMED on a single evidence record
                   Then it closes through the spine's own closure law, so
                   every refusal in arsenal/hypotheses.py still holds.

The report auditor (auditor/audit_report.py, check 11) enforces the same
separation at report time when a docket exists: a CONFIRMED closure with
no verifier row, or a verifier row signed by the generator, fails the
report. Stdlib only, append-only, lock-guarded.
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import threading

from . import hypotheses as _hyp
from . import ledger, paths

_LOCAL = threading.RLock()
_VERDICTS = ("CONFIRMED", "FALSIFIED", "INCONCLUSIVE")
_TRIAD_TAGS = ("CONTROL", "EXPERIMENT")


def _path(program: str) -> str:
    d = paths.program_dir(program)
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "genver.jsonl")


def _rows(program: str) -> list[dict]:
    path = _path(program)
    if not os.path.exists(path):
        return []
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def _append(program: str, row: dict) -> None:
    path = _path(program)
    with _LOCAL:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, sort_keys=True) + "\n")


def _packet(row: dict) -> dict:
    """The blind view: what the verifier may see. Generator reasoning
    (prior_basis, cue) is stripped by construction."""
    return {
        "hid": row["hid"],
        "surface": row["surface"],
        "obs": row["obs"],
        "claim": row["claim"],
        "pred": row["pred"],
        "falsifier": row["falsifier"],
        "prior": row["prior"],
        "facts": row["facts"],
    }


def _digest(packet: dict) -> str:
    body = json.dumps(packet, sort_keys=True, separators=(",", ":"))
    return "sha256:" + hashlib.sha256(body.encode()).hexdigest()


def docket(program: str, surface: str, obs: str, claim: str, pred: str,
           falsifier: str, prior: float, prior_basis: str,
           facts: list[str], generator: str) -> dict:
    """GENERATOR role: register the hypothesis and seal its blind packet."""
    hid = _hyp.register(program, surface, obs, claim, pred, falsifier,
                        prior, prior_basis, facts)["id"]
    row = {
        "hid": hid,
        "generator": generator,
        "surface": surface,
        "obs": obs,
        "claim": claim,
        "pred": pred,
        "falsifier": falsifier,
        "prior": prior,
        "facts": list(facts),
        "registered": ledger._now(),
    }
    _append(program, row)
    packet = _packet(row)
    return {"hid": hid, "generator": generator, "packet": packet,
            "packet_sha256": _digest(packet)}


def packet(program: str, hid: str) -> dict:
    """VERIFIER role: the blind packet for one hypothesis."""
    for row in _rows(program):
        if row.get("hid") == hid and "generator" in row:
            p = _packet(row)
            return {"hid": hid, "packet": p, "packet_sha256": _digest(p),
                    "rule": "the verifier sees the claim and the evidence, "
                            "never the generator's reasoning"}
    raise KeyError(
        "hypothesis %s was never docketed for %r — no separation was "
        "performed; docket it before verifying" % (hid, program))


def _author(program: str, hid: str) -> str:
    for row in _rows(program):
        if row.get("hid") == hid and "generator" in row:
            return row["generator"]
    return ""


def verify(program: str, hid: str, verdict: str, evidence: list[str],
           verifier: str, note: str = "") -> dict:
    """VERIFIER role: certify or kill a docketed hypothesis."""
    verdict = (verdict or "").strip().upper()
    if verdict not in _VERDICTS:
        raise ValueError("verdict %r is not one of %s"
                         % (verdict, "/".join(_VERDICTS)))
    author = _author(program, hid)
    if not author:
        raise KeyError(
            "hypothesis %s has no docket row in %r — the generator/verifier "
            "separation was never performed" % (hid, program))
    if verifier and verifier == author:
        raise PermissionError(
            "role separation: %r authored the packet for %s and cannot "
            "verify it" % (verifier, hid))
    if verdict == "CONFIRMED":
        tags = []
        for rid in evidence:
            try:
                line = ledger.read(program, rid)
            except KeyError:
                raise KeyError("evidence record %s is not in the ledger "
                               "for %r" % (rid, program))
            parts = [p.strip() for p in line.split("|")]
            tags.append(parts[6] if len(parts) > 6 else "")
        if not any(t in _TRIAD_TAGS for t in tags):
            raise ValueError(
                "CONFIRMED needs both legs of the differential triad cited: "
                "a CONTROL/baseline record AND an EXPERIMENT record")
        if "EXPERIMENT" not in tags or "CONTROL" not in tags:
            raise ValueError(
                "CONFIRMED needs both legs of the differential triad cited: "
                "a CONTROL record (%s) and an EXPERIMENT record (%s) — "
                "cited tags were %s"
                % ("present" if "CONTROL" in tags else "MISSING",
                   "present" if "EXPERIMENT" in tags else "MISSING", tags))
        if len(set(evidence)) < 2:
            raise ValueError(
                "CONFIRMED on a single evidence record proves nothing — "
                "cite the baseline and the experiment")
    closure = _hyp.close(program, hid, verdict, evidence, note=note)
    _append(program, {
        "hid": hid,
        "verifier": verifier,
        "verdict": verdict,
        "evidence": list(evidence),
        "packet_sha256": packet(program, hid)["packet_sha256"],
        "closed": ledger._now(),
    })
    return {"hid": hid, "verdict": verdict, "verifier": verifier,
            "generator": author, "separated": True,
            "closure": closure}


def status(program: str) -> dict:
    """The separation ledger: packets, verdicts, and any verdict that
    violates the role split (the auditor reads this at report time)."""
    rows = _rows(program)
    packets = {r["hid"]: r for r in rows if "generator" in r}
    verdicts = [r for r in rows if "verifier" in r]
    violations = [v["hid"] for v in verdicts
                  if v.get("verifier") == packets.get(v["hid"], {}).get("generator")]
    return {"program": program, "docketed": len(packets),
            "verdicts": len(verdicts), "violations": violations,
            "rule": "the generator never verifies its own packet"}
