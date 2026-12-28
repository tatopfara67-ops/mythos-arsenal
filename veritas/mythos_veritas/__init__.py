"""Mythos Veritas - verifiable evidence chains for AI-assisted security testing.

Part of the Mythos Arsenal ecosystem ("NO MORE HALLUCINATION").

Five artifacts:
  1. A standard      - schema/chain.schema.json (Evidence Chain Standard v0.1)
  2. A verifier      - structure check + sha256 digest replay of every artifact
  3. A report gate   - a verdict is only shippable when the chain EARNED it:
                       no invariant, no finding; no chain, no ship.
  4. Provenance      - v0.2: canonical serialization (byte-stable documents),
                       Ed25519 detached signatures (the optional layer; the
                       core stays stdlib-only), multi-chain report bundles
                       (one engagement, many findings, one signature), and
                       the curl transcript adapter (captures in, suspected
                       skeletons out - never fabricated verdicts).
  5. Adapters        - curl today; Burp XML / ZAP stay open on the roadmap
                       with reasons (byte-honest parsing or nothing).

Stdlib only for the core. No network, no trust required. Signing is
the optional layer and its refusal message is the contract.
"""

__version__ = "0.2.0"
