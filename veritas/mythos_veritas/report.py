"""Markdown report renderer - gate-aware.

A chain that fails the gate renders with a GATE-BLOCKED header and the
reasoning, and never renders a shippable CONFIRMED line. The renderer has no
opinions of its own: it shows what the gate decided.
"""
from __future__ import annotations

from .verify import SLOTS


def _artifact_line(artifact, max_chars: int) -> str:
    if not isinstance(artifact, dict):
        return "not captured"
    raw = (artifact.get("raw") or "").strip()
    digest = artifact.get("sha256") or "-"
    if not raw:
        return "no raw artifact (sha256: %s)" % digest
    shown = raw if len(raw) <= max_chars else raw[:max_chars] + " ...[truncated]"
    return "`%s` (sha256: %s)" % (shown, digest)


def render_report(chain: dict, gate_result: dict, max_chars: int = 400) -> str:
    blocked = not gate_result.get("passed")
    lines = []

    if blocked:
        lines.append("# REPORT - GATE-BLOCKED (verdict not shippable)")
    else:
        lines.append("# REPORT - %s (chain verified)" % gate_result["verdict"].upper())

    target_name = (chain.get("target") or {}).get("name", "-")
    lines.append("")
    lines.append(
        "**chain_id:** `%s` | **verdict:** `%s` | **target:** `%s`"
        % (gate_result["chain_id"], gate_result["verdict"], target_name)
    )
    lines.append("")
    lines.append("**Hypothesis:** %s" % (chain.get("hypothesis") or "-").strip())
    lines.append("**Invariant at stake:** %s" % (chain.get("invariant") or "-").strip())
    lines.append("")
    lines.append("## Evidence chain")

    evidence = chain.get("evidence") or {}
    for slot in SLOTS:
        lines.append("- **%s:** %s" % (slot, _artifact_line(evidence.get(slot), max_chars)))

    action = (chain.get("action") or "").strip()
    if action:
        lines.append("- **action:** %s" % action)
    delta = (chain.get("delta") or "").strip()
    if delta:
        lines.append("- **delta:** %s" % delta)

    falsification = chain.get("falsification") or {}
    if falsification:
        lines.append("")
        lines.append("## Falsification")
        lines.append("- attempt: %s" % falsification.get("attempt", "-"))
        lines.append("- result: **%s**" % falsification.get("result", "-"))
        observation = (falsification.get("observation") or "").strip()
        if observation:
            lines.append("- observation: %s" % observation)

    lines.append("")
    lines.append("## Impact")
    lines.append("%s" % (chain.get("impact") or "-").strip())

    if blocked:
        lines.append("")
        lines.append("## Why the gate blocked this report")
        for problem in gate_result.get("structural_problems", []):
            lines.append("- [structural] %s" % problem)
        for reason in gate_result.get("blocking", []):
            lines.append("- [gate] %s" % reason)
        lines.append("")
        lines.append(
            "> The gate refuses to print a shippable verdict for a chain that "
            "has not earned it. Fix the chain, then re-run."
        )

    if gate_result.get("advisory"):
        lines.append("")
        lines.append("## Path to CONFIRMED (advisory)")
        for item in gate_result["advisory"]:
            lines.append("- %s" % item)

    lines.append("")
    return "\n".join(lines)
