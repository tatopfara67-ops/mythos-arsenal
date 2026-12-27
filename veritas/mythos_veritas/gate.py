"""The reportability gate: is the verdict EARNED by the chain?

Hard laws (the Mythos meta-brain evidence protocol, made executable):

  confirmed  -> invariant named
                + all four slots captured (request, response, state_before,
                  state_after), each digest-sealed
                + impact stated in one concrete sentence
                + a falsification attempt was made and survived
                + reproduced >= 2 times (or 1x with artifact-level proof)

  suspected  -> a hypothesis exists. The gate PASSES a suspected chain (a lead
                is shippable as a lead) but lists the advisory path to
                CONFIRMED.

  falsified  -> a refuting observation is recorded. Dead hypotheses are
                knowledge; unlabeled silence is not. (Legacy chains may
                say `disproven`; it normalizes to `falsified`.)

Fabricated artifacts (digest mismatch found by the verifier) block every
verdict - a chain that lies about its paper cannot be trusted on its word.
"""
from __future__ import annotations

from .verify import SLOTS, normalize_verdict, verify_chain


def _confirmed_requirements(chain: dict) -> list:
    """Checklist a chain must satisfy for verdict=confirmed.

    Returns a list of (ok, message) tuples so the same checklist can serve
    both as blocking reasons (confirmed) and as an advisory path (suspected).
    """
    checks = []

    invariant = (chain.get("invariant") or "").strip()
    checks.append(
        (
            bool(invariant),
            "invariant named (a bug is a broken invariant; no invariant, no finding)",
        )
    )

    evidence = chain.get("evidence") or {}
    for slot in SLOTS:
        artifact = evidence.get(slot)
        ok = (
            isinstance(artifact, dict)
            and bool((artifact.get("raw") or "").strip())
            and bool(artifact.get("sha256"))
        )
        label = "captured raw + digest-sealed" if ok else "not captured (or not digest-sealed)"
        checks.append((ok, "evidence.%s: %s" % (slot, label)))

    impact = (chain.get("impact") or "").strip()
    checks.append((bool(impact), "impact stated in one concrete sentence"))

    falsification = chain.get("falsification") or {}
    attempt = bool((falsification.get("attempt") or "").strip())
    checks.append(
        (
            attempt,
            "falsification attempt recorded (a hypothesis you have not tried "
            "to kill is unproven)",
        )
    )
    checks.append(
        (
            falsification.get("result") == "survived",
            "falsification result == survived (the kill-attempt failed to kill it)",
        )
    )

    reproductions = chain.get("reproductions") or 0
    artifact_proof = bool(chain.get("artifact_proof"))
    checks.append(
        (
            reproductions >= 2 or artifact_proof,
            "reproduced >= 2 independent times (or 1x with artifact-level proof) - "
            "one run is a lead, not a verdict",
        )
    )
    return checks


def gate_chain(chain: dict) -> dict:
    """Judge a chain. Returns a gate result dict (never raises on bad input)."""
    structural = verify_chain(chain)
    verdict = normalize_verdict((chain.get("verdict") or "").strip().lower())
    blocking = []
    advisory = []

    if verdict == "confirmed":
        blocking = [message for ok, message in _confirmed_requirements(chain) if not ok]
    elif verdict == "suspected":
        if not (chain.get("hypothesis") or "").strip():
            blocking.append("hypothesis present (even a suspected finding needs one)")
        advisory = [message for ok, message in _confirmed_requirements(chain) if not ok]
    elif verdict == "falsified":
        falsification = chain.get("falsification") or {}
        refuting = (chain.get("refuting_observation") or "").strip()
        if not (falsification.get("result") == "broke" or refuting):
            blocking.append(
                "refuting observation recorded (say FALSIFIED with the same "
                "precision as CONFIRMED - record what killed it)"
            )
    else:
        blocking.append(
            "verdict present and one of confirmed / suspected / falsified"
        )

    return {
        "chain_id": chain.get("chain_id", "<missing chain_id>"),
        "verdict": verdict or "<missing>",
        "passed": not structural and not blocking,
        "structural_problems": structural,
        "blocking": blocking,
        "advisory": advisory,
    }
