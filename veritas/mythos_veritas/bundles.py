"""Multi-chain report bundles (v0.2) - one engagement, many findings,
one signature.

A bundle is a thin, verifiable envelope around N chains:

  {
    "schema_version": "veritas-bundle/0.2",
    "bundle_id": "MVB-<date>-<digest8>",
    "engagement": "<name>",
    "chains": [ ...chain documents... ],
    "created_at": "<ISO 8601>"
  }

The build refuses to include a structurally invalid chain - a bundle
is a claim surface exactly like a report, and it inherits the
verifier's law: the envelope never launders broken paper. The bundle
itself is a canonical-signable document: sign its canonical bytes and
every chain inside is covered by one signature.
"""
from __future__ import annotations

import datetime

from .canonical import canonical_digest
from .verify import verify_chain

BUNDLE_SCHEMA = "veritas-bundle/0.2"


def build_bundle(chains, engagement: str = "", created_at: str = "") -> dict:
    """Assemble chains into a bundle. Raises ValueError naming every
    structurally invalid chain - the refusal lists the problems, it
    does not summarize them away."""
    if not chains:
        raise ValueError("bundle: no chains to carry")
    invalid = {}
    for chain in chains:
        problems = verify_chain(chain)
        if problems:
            invalid[chain.get("chain_id", "<missing chain_id>")] = problems
    if invalid:
        lines = []
        for chain_id, problems in invalid.items():
            for problem in problems:
                lines.append("%s: %s" % (chain_id, problem))
        raise ValueError(
            "bundle refuses to include invalid chains (fix the paper, "
            "not the envelope):\n  - " + "\n  - ".join(lines))
    chain_ids = [c.get("chain_id", "") for c in chains]
    stamp = created_at or datetime.datetime.now(
        datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    digest8 = canonical_digest({"chains": chain_ids,
                                "engagement": engagement})[:8]
    return {
        "schema_version": BUNDLE_SCHEMA,
        "bundle_id": "MVB-%s-%s" % (
            stamp.split("T")[0].replace("-", ""), digest8),
        "engagement": engagement,
        "chains": list(chains),
        "created_at": stamp,
    }


def verify_bundle(bundle) -> list:
    """Structural verification of the envelope and every chain in it.
    Returns a list of problems; empty list == the bundle is sound."""
    problems = []
    if not isinstance(bundle, dict):
        return ["bundle: not a JSON object"]
    if bundle.get("schema_version") != BUNDLE_SCHEMA:
        problems.append(
            "bundle.schema_version: %r != %r"
            % (bundle.get("schema_version"), BUNDLE_SCHEMA))
    chains = bundle.get("chains")
    if not isinstance(chains, list) or not chains:
        problems.append("bundle.chains: must be a non-empty list")
        chains = chains if isinstance(chains, list) else []
    for index, chain in enumerate(chains):
        chain_id = (chain or {}).get("chain_id", "<missing chain_id>")
        for problem in verify_chain(chain or {}):
            problems.append("chain[%s] %s" % (chain_id, problem))
    return problems
