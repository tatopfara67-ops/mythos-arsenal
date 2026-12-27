"""Mythos Veritas - verifiable evidence chains for AI-assisted security testing.

Part of the Mythos Arsenal ecosystem ("NO MORE HALLUCINATION").

Three artifacts:
  1. A standard      - schema/chain.schema.json (Evidence Chain Standard v0.1)
  2. A verifier      - structure check + sha256 digest replay of every artifact
  3. A report gate   - a verdict is only shippable when the chain EARNED it:
                       no invariant, no finding; no chain, no ship.

Stdlib only. No dependencies, no network, no trust required.
"""

__version__ = "0.1.0"
