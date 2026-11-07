"""Cross-organ chain engine — the automated correlation layer (M6).

chain-architect's method layer was manual: the operator read one organ's
findings, noticed another organ's primitive, and designed the chain by
hand. This module mechanizes the noticing. Two pieces:

  * a per-engagement findings registry — organ-tagged, evidence-cited
    rows (F-NNN) living beside the ledger under
    engagements/<program>/chains/findings.json — written by any organ
    and readable by any organ through the MCP surface without operator
    relay (finding_register / finding_query);
  * a rule graph that joins registry findings across organs into
    CANDIDATE chains (chain_suggest): a GraphQL fragment-bypass from
    api-surface-mapper crossed with a custom auth header from
    mobile-hunter becomes an injection-lab candidate with the two
    findings' variable properties merged, a confidence ceiling, and the
    prerequisites attached.

Doctrine carried in code (the same refusal pattern as the spine's other
rails):

  * SUGGESTIONS, NOT ORDERS. The engine emits candidates; it never
    sends a request, never releases a payload, never writes experiment
    records. Confirmation routes through the hypothesis rail exactly as
    a hand-designed chain would — automation of noticing, not of
    striking.
  * EVIDENCE-CITED REGISTRATION. A finding whose evidence ids do not
    resolve to ledger records is refused at the door (no record, no
    finding — R4 applied to the registry).
  * KNOWN ORGANS ONLY. The organ tag must name an installed skill
    bundle — the registry is organ memory, not a free-text channel.
  * DECEPTION-AWARE PRUNING. A decoy-flagged route from
    orchestrator-deception-hunter prunes every candidate sourced from
    that route: report integrity rides the graph (a chain whose link
    was harvested from a decoy is fabricated impact, pruned before it
    is ever suggested).

Stdlib-only, lock-guarded writes, ids append-monotonic per file tail.
"""
from __future__ import annotations

import json
import os
import re
import threading
from datetime import datetime, timezone

from . import ledger, paths

try:  # POSIX
    import fcntl
except ImportError:  # pragma: no cover
    fcntl = None

_LOCAL = threading.Lock()
_FID_RE = re.compile(r"^(F-(\d{3,}))\b")
_ORGAN_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
_KNOWN_ORGANS: set[str] | None = None


class ChainRule:
    """One join rule: findings matching every spec compose a candidate."""

    def __init__(self, name, joins, target_skill, chain_class, weight,
                 prerequisites, rationale):
        self.name = name
        self.joins = joins
        self.target_skill = target_skill
        self.chain_class = chain_class
        self.weight = weight
        self.prerequisites = prerequisites
        self.rationale = rationale


# --- the rule graph -------------------------------------------------------
# Generic archetypes (chain composition classes, not engagement data):
# each rule names the two organs' finding kinds that compose, the skill
# the candidate routes to, and the operator prerequisites that ride
# along. The engine crosses the findings' variable properties itself.
RULES = (
    ChainRule(
        name="fragment-bypass x mobile-auth-header",
        joins=(
            {"organ": "api-surface-mapper", "kind": "graphql-fragment-bypass"},
            {"organ": "mobile-hunter", "kind": "custom-auth-header"},
        ),
        target_skill="injection-lab",
        chain_class="auth-bypass-candidate",
        weight=0.8,
        prerequisites=(
            "operator confirmation through the hypothesis rail",
            "scope row covering the auth surface the header addresses",
        ),
        rationale=(
            "a fragment-level GraphQL weakness plus the client's custom "
            "auth header shape compose an authorization-bypass candidate: "
            "the header carries the identity contract the fragment layer "
            "never revalidates"
        ),
    ),
    ChainRule(
        name="introspection x embedded-endpoint",
        joins=(
            {"organ": "api-surface-mapper",
             "kind": "graphql-introspection-exposed"},
            {"organ": "mobile-hunter", "kind": "embedded-endpoint"},
        ),
        target_skill="auth-boundary-mapper",
        chain_class="unauthorized-surface-candidate",
        weight=0.6,
        prerequisites=(
            "operator confirmation through the hypothesis rail",
            "dossier row for the surfaced internal surface",
        ),
        rationale=(
            "exposed introspection plus an endpoint the mobile build "
            "embeds (and the web app never shows) compose an "
            "unauthorized-surface candidate: the boundary matrix should "
            "price the hidden route, not just the public graph"
        ),
    ),
    ChainRule(
        name="hardcoded-credential x legacy-route",
        joins=(
            {"organ": "mobile-hunter", "kind": "hardcoded-credential"},
            {"organ": "api-surface-mapper", "kind": "legacy-route"},
        ),
        target_skill="auth-boundary-mapper",
        chain_class="credential-reuse-candidate",
        weight=0.7,
        prerequisites=(
            "operator confirmation through the hypothesis rail",
            "credential handling under the masking law before any probe",
        ),
        rationale=(
            "a credential baked into the client plus a legacy route that "
            "predates the current auth stack compose a credential-reuse "
            "candidate: old surfaces frequently still honor old tokens"
        ),
    ),
    ChainRule(
        name="internal-reach x parameter-reflection",
        joins=(
            {"organ": "ssrf-playbook", "kind": "internal-endpoint-reach"},
            {"organ": "api-surface-mapper", "kind": "parameter-reflection"},
        ),
        target_skill="ssrf-playbook",
        chain_class="chained-ssrf-candidate",
        weight=0.7,
        prerequisites=(
            "operator confirmation through the hypothesis rail",
            "named-scope row for the internal plane the reach lands on",
        ),
        rationale=(
            "a proven internal reach plus a reflecting parameter compose "
            "a chained-SSRF candidate: the reflection can carry the "
            "second hop's bytes where the first hop's sink refused them"
        ),
    ),
    ChainRule(
        name="timing-differential x cacheable-response",
        joins=(
            {"organ": "desync-hunter", "kind": "timing-differential"},
            {"organ": "cache-playbook", "kind": "cacheable-response"},
        ),
        target_skill="desync-hunter",
        chain_class="cache-poisoning-candidate",
        weight=0.75,
        prerequisites=(
            "operator confirmation through the hypothesis rail",
            "cache canary ownership before any poisoning proof",
        ),
        rationale=(
            "a front/back timing differential plus a cacheable response "
            "on the same surface compose a cache-poisoning candidate: "
            "the desync decides what the cache stores, the cache decides "
            "who else reads it"
        ),
    ),
)

DECEPTION_ORGAN = "orchestrator-deception-hunter"
DECEPTION_KINDS = ("decoy-flagged", "quarantined-route")


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _chains_dir(program: str) -> str:
    d = os.path.join(paths.program_dir(program), "chains")
    os.makedirs(d, exist_ok=True)
    return d


def _findings_path(program: str) -> str:
    return os.path.join(_chains_dir(program), "findings.json")


def _known_organs() -> set[str]:
    """Installed skill bundles — the registry's organ vocabulary."""
    global _KNOWN_ORGANS
    if _KNOWN_ORGANS is None:
        root = paths.skills_dir()
        organs = set()
        if os.path.isdir(root):
            for entry in os.listdir(root):
                if os.path.isfile(os.path.join(root, entry, "SKILL.md")):
                    organs.add(entry)
        _KNOWN_ORGANS = organs
    return _KNOWN_ORGANS


def _load(program: str) -> list[dict]:
    path = _findings_path(program)
    if not os.path.isfile(path):
        return []
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return []
    findings = data.get("findings", []) if isinstance(data, dict) else []
    return [f for f in findings if isinstance(f, dict)]


def _next_fid(rows: list[dict]) -> str:
    top = 0
    for row in rows:
        m = _FID_RE.match(str(row.get("id", "")))
        if m:
            top = max(top, int(m.group(2)))
    return "F-%03d" % (top + 1)


def _write(program: str, rows: list[dict]) -> None:
    """Atomic replace of the registry file. CALLER HOLDS _LOCAL (the
    threading lock is taken once, in register(), around the whole
    read-modify-write — taking it again here would self-deadlock)."""
    path = _findings_path(program)
    payload = {"program": program, "findings": rows}
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1)
        fh.write("\n")
        fh.flush()
        os.fsync(fh.fileno())
    if fcntl is not None:  # advisory cross-process guard
        lock = open(path + ".lock", "a+")
        try:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            os.replace(tmp, path)
        finally:
            fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
            lock.close()
    else:
        os.replace(tmp, path)


def register(program: str, organ: str, kind: str, asset: str,
             evidence: list[str], confidence: float,
             props: dict | None = None, note: str = "") -> dict:
    """Append one organ-tagged finding. Refusals, all with reasons:

    unknown organ (not an installed skill bundle); empty evidence (no
    record, no finding); evidence ids that resolve to no ledger record;
    confidence outside (0, 1]. Returns the finding row with its F-NNN id.
    """
    organ = (organ or "").strip()
    kind = re.sub(r"\s+", "-", (kind or "").strip().lower())
    asset = str(asset or "").strip()
    if not _ORGAN_RE.match(organ) or organ not in _known_organs():
        raise ValueError(
            "unknown organ %r — the findings registry accepts installed "
            "skill bundles only (organ memory, not a free-text channel)"
            % organ)
    if not kind:
        raise ValueError("finding kind is required (the rule graph joins "
                         "on organ + kind)")
    rids = [str(r).strip() for r in (evidence or []) if str(r).strip()]
    if not rids:
        raise ValueError("evidence is required — a finding without ledger "
                         "records is structurally impossible (R4)")
    missing = [rid for rid in rids if not ledger.exists(program, rid)]
    if missing:
        raise ValueError(
            "evidence %s resolves to no ledger record in engagement %r — "
            "no record, no finding" % (", ".join(missing), program))
    try:
        confidence = float(confidence)
    except (TypeError, ValueError):
        raise ValueError("confidence must be a number in (0, 1]")
    if not (0 < confidence <= 1):
        raise ValueError("confidence must sit in (0, 1] — stated, never "
                         "implied")
    clean_props = {}
    for key, value in (props or {}).items():
        if isinstance(value, (str, int, float, bool, list)):
            clean_props[str(key)] = value

    with _LOCAL:
        rows = _load(program)
        fid = _next_fid(rows)
        rows.append({
            "id": fid,
            "ts": _now(),
            "organ": organ,
            "kind": kind,
            "asset": asset,
            "evidence": rids,
            "confidence": round(confidence, 4),
            "props": clean_props,
            "note": str(note or "").strip(),
        })
        _write(program, rows)
    return {"id": fid, "organ": organ, "kind": kind, "asset": asset,
            "evidence": rids, "confidence": round(confidence, 4),
            "props": clean_props, "registered": True}


def query(program: str, organ: str = "", kind: str = "") -> list[dict]:
    """Cross-organ read: compact findings rows, optionally filtered.

    Any organ reads any other organ's findings — the state sharing the
    chain engine runs on; bodies stay compact for context discipline."""
    organ = (organ or "").strip()
    kind = re.sub(r"\s+", "-", (kind or "").strip().lower())
    out = []
    for row in _load(program):
        if organ and row.get("organ") != organ:
            continue
        if kind and row.get("kind") != kind:
            continue
        out.append({
            "id": row.get("id", ""),
            "organ": row.get("organ", ""),
            "kind": row.get("kind", ""),
            "asset": row.get("asset", ""),
            "confidence": row.get("confidence", 0.0),
            "evidence": row.get("evidence", []),
        })
    return out


def _decoy_routes(rows: list[dict]) -> dict[str, str]:
    """{route asset -> decoy finding id} for every flagged route."""
    routes: dict[str, str] = {}
    for row in rows:
        if (row.get("organ") == DECEPTION_ORGAN
                and row.get("kind") in DECEPTION_KINDS):
            for route in (row.get("props") or {}).get("routes", []):
                routes[str(route)] = str(row.get("id", ""))
            if row.get("asset"):
                routes[str(row["asset"])] = str(row.get("id", ""))
    return routes


def _rule_candidates(rule: ChainRule, rows: list[dict]) -> list[dict]:
    """Every finding combination that satisfies the rule's join specs.

    Findings missing from a spec yield nothing (AND semantics); the
    matched findings' props are crossed into one variables dict — the
    engine's whole point — and the confidence is the weight ceiling
    times the product of the findings' confidences (the weakest link
    drags, never inflates)."""
    pools = []
    for spec in rule.joins:
        pool = [r for r in rows
                if r.get("organ") == spec["organ"]
                and r.get("kind") == spec["kind"]]
        if not pool:
            return []
        pools.append(pool)
    candidates = []
    idx = [0] * len(pools)
    while True:
        picked = [pools[i][idx[i]] for i in range(len(pools))]
        variables: dict = {}
        conf = rule.weight
        for finding in picked:
            for key, value in (finding.get("props") or {}).items():
                variables["%s.%s" % (finding.get("organ", ""), key)] = value
            conf *= float(finding.get("confidence", 0.0) or 0.0)
        candidates.append({
            "rule": rule.name,
            "target_skill": rule.target_skill,
            "chain_class": rule.chain_class,
            "confidence": round(conf, 4),
            "matched_findings": [str(f.get("id", "")) for f in picked],
            "matched_evidence": sorted({rid for f in picked
                                        for rid in f.get("evidence", [])}),
            "variables": variables,
            "prerequisites": list(rule.prerequisites),
            "rationale": rule.rationale,
        })
        # odometer increment over the pools (cross-product, bounded by
        # registry size; pools are per-kind so this stays small)
        i = len(pools) - 1
        while i >= 0:
            idx[i] += 1
            if idx[i] < len(pools[i]):
                break
            idx[i] = 0
            i -= 1
        if i < 0:
            return candidates
    return candidates


def suggest(program: str) -> dict:
    """Run the rule graph over the registry. Returns candidates (ranked),
    pruned (deception-filtered, with the decoy finding cited), and the
    counts. Suggestions only — execution stays with the operator and
    the hypothesis rail."""
    rows = _load(program)
    decoys = _decoy_routes(rows)
    candidates = []
    for rule in RULES:
        candidates.extend(_rule_candidates(rule, rows))
    live, pruned = [], []
    for cand in sorted(candidates, key=lambda c: -c["confidence"]):
        by_id = {str(r.get("id", "")): r for r in rows}
        assets = [by_id.get(fid, {}).get("asset", "")
                  for fid in cand["matched_findings"]]
        hits = sorted({decoys[a] for a in assets if a in decoys})
        if hits:
            cand = dict(cand)
            cand["pruned_by"] = hits
            cand["prune_reason"] = (
                "a matched finding cites a route flagged decoy by "
                "orchestrator-deception-hunter — a chain whose link was "
                "harvested from a decoy is fabricated impact; the "
                "candidate stays pruned until the route is re-sourced on "
                "a real surface")
            pruned.append(cand)
        else:
            live.append(cand)
    return {
        "candidates": live,
        "pruned": pruned,
        "rules_total": len(RULES),
        "findings_total": len(rows),
        "policy": "suggestions, not orders: the engine automates the "
                  "noticing (cross-organ joins with variable properties "
                  "crossed); confirmation and execution route through "
                  "the hypothesis rail with operator approval — the "
                  "engine sends no request, releases no payload, writes "
                  "no experiment record",
    }
