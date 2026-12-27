"""Chain verifier: structural checks + artifact digest seal check.

stdlib only. A chain is structurally VALID when:
  - required top-level keys are present
  - verdict is one of confirmed / suspected / disproven
  - schema_version is supported
  - every evidence artifact that carries "raw" also carries a "sha256"
    digest that matches sha256(raw) exactly

The verifier does NOT judge whether the finding is real or whether the
verdict is earned - that is the gate's job (gate.py). Separation of powers:
the verifier checks the paper, the gate checks the claim.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re

DIGEST_RE = re.compile(r"^[a-f0-9]{64}$")
VERDICTS = {"confirmed", "suspected", "disproven"}
SLOTS = ("request", "response", "state_before", "state_after")
TOP_REQUIRED = ("schema_version", "chain_id", "target", "hypothesis", "verdict", "created_at")


def sha256_of(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_chain(path: str) -> dict:
    """Load a chain document from disk."""
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def verify_chain(chain: dict) -> list:
    """Return a list of structural problems. Empty list == structurally valid."""
    problems = []
    if not isinstance(chain, dict):
        return ["chain: not a JSON object"]

    for key in TOP_REQUIRED:
        if key not in chain:
            problems.append("missing required key: " + key)

    verdict = chain.get("verdict")
    if verdict is not None and verdict not in VERDICTS:
        problems.append(
            "verdict: unknown value %r (allowed: confirmed / suspected / disproven)" % (verdict,)
        )

    if chain.get("schema_version") not in (None, "0.1"):
        problems.append(
            "schema_version: unsupported %r (supported: 0.1)" % (chain.get("schema_version"),)
        )

    evidence = chain.get("evidence", {})
    if not isinstance(evidence, dict):
        evidence = {}
        problems.append("evidence: must be an object")

    for slot in SLOTS:
        artifact = evidence.get(slot)
        if artifact is None:
            # Slot presence is a GATE concern (verdict-dependent), not structural.
            continue
        if not isinstance(artifact, dict):
            problems.append("evidence.%s: must be an object" % slot)
            continue
        raw = artifact.get("raw")
        digest = artifact.get("sha256")
        if digest is not None and not DIGEST_RE.match(str(digest)):
            problems.append(
                "evidence.%s.sha256: malformed digest (want 64 lowercase hex chars)" % slot
            )
            continue
        if raw is None:
            if digest is not None:
                problems.append(
                    "evidence.%s: digest declared but raw artifact missing - "
                    "not replay-verifiable" % slot
                )
            continue
        if digest is None:
            problems.append("evidence.%s: raw artifact carries no sha256 digest seal" % slot)
        elif digest != sha256_of(raw):
            problems.append(
                "evidence.%s: DIGEST MISMATCH - declared %s, computed %s "
                "(artifact fabricated or tampered)" % (slot, digest, sha256_of(raw))
            )
    return problems
