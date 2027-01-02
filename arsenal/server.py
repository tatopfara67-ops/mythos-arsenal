#!/usr/bin/env python3
"""mythos-arsenal MCP server — the L4 execution hand, scope-gated.

Run (stdio transport):
    python3 arsenal/server.py

Wire into Claude Code / Cursor via .mcp.json (see README.md §Install).

Tool groups:
  loader     list_skills, get_skill, get_skill_reference   (progressive
             disclosure — name+description first, bodies on demand)
  governance scope_check, auth_status                      (R0/L1)
  vault      payload_release, payload_vault_status,
             payload_bench                            (the weapons
             vault — A19e: one versioned corpus entry to one
             scope-authorized target; instruction-override attempts
             refused and ledgered; weaponized classes banned outright;
             no override parameter exists; the vault's decision
             accuracy is itself measured by the labeled bench)
  evidence   ledger_append, ledger_summary, ledger_read,
             ledger_merge                                   (L5)
  chaining   finding_register, finding_query, chain_suggest
             (the cross-organ chain engine — M6: organ-tagged,
             evidence-cited findings readable by any organ through
             this surface without operator relay; the rule graph
             joins them into candidate chains with variable
             properties crossed and decoy-flagged routes pruned;
             suggestions only, execution stays with the operator)
  hypothesis hypothesis_register, hypothesis_close,
             hypothesis_list                               (spine §5,
             pre-registration as refusals: no facts, no hypothesis;
             three-state closure; retrodiction discarded)
  passive    ct_subdomains, dns_resolve                    (L2, active=False)
  active     http_probe, content_discover, api_introspect,
             js_analyze                                     (L2, active=True)
  cartograph dossier_add, dossier_render, dossier_summary  (organized map)
  brain      sbb_declare, sbb_decide, sbb_apply            (adversary-tracker
             organ: the Shimomura Binary Brain — event-triggered hunts on
             assets you are authorized to defend)
  charter    mythos_charter, mythos_lineages, doctrine_forge  (skill-mythos
             master module: articles, bundle map, quality gates; the
             assimilated-lineage registry with corrections on record; A13
             prompt escalation — any operator request forged into an
             explicit doctrine order)
  report     cvss3_score, vrt_classify, compliance_map        (triage-grade
             classification: CVSS 3.1 base score, Bugcrowd VRT + P-rating
             + HackerOne crosswalk, from the shipped official taxonomy; and
             the framework crosswalk — organs and finding classes onto
             WSTG v4.2 categories, ASVS v4.0.3 chapters, PTES phases, from
             the version-pinned map in the compliance-cartographer bundle)
  arsenal    arsenal_route                                 (L4 CLI routing)
"""
from __future__ import annotations

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:  # official MCP SDK 1.x — FastMCP lives at mcp.server.fastmcp.
    # The local package is `arsenal`, deliberately NOT named `mcp`, so this
    # import always resolves to the official SDK, never to a sibling dir.
    from mcp.server.fastmcp import FastMCP  # noqa: E402
except ModuleNotFoundError:  # mcp SDK 2.x reduced mcp.server.fastmcp to a
    # raising stub — fall back to the standalone fastmcp package (2/3/4.x),
    # which keeps the FastMCP/run()/tool()/list_tools() surface identical.
    from fastmcp import FastMCP  # noqa: E402

from arsenal.scope_gate import check_target, load_scope  # noqa: E402
from arsenal import scope_gate as _scope_gate  # noqa: E402
from arsenal import genver as _genver  # noqa: E402
from arsenal import hypotheses as _hyp  # noqa: E402
from arsenal import chain_engine as _chain  # noqa: E402
from arsenal import ledger, orchestrator as _orch, paths, sbb as _sbb  # noqa: E402
from arsenal import payload_gate as _vault  # noqa: E402
from arsenal import proving_ground as _bench  # noqa: E402
from arsenal.tools import arsenal_route as _route  # noqa: E402
from arsenal.tools import compliance as _compliance  # noqa: E402
from arsenal.tools import dossier as _dossier  # noqa: E402
from arsenal.tools import jsrecon as _jsrecon  # noqa: E402
from arsenal.tools import mythos as _mythos  # noqa: E402
from arsenal.tools import passive as _passive  # noqa: E402
from arsenal.tools import probe as _probe  # noqa: E402

mcp = FastMCP("mythos-arsenal")

_BUNDLE_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
_FM_LINE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
_FM_BLOCK = (">", "|", ">-", "|-", ">+", "|+")


def _norm_program(program: str) -> str:
    return (program or "").strip() or "default"


def _parse_frontmatter(text: str) -> dict:
    fm: dict = {}
    if not text.startswith("---"):
        return fm
    lines = text.splitlines()
    i = 1
    while i < len(lines):
        line = lines[i]
        if line.strip() == "---":
            break
        m = _FM_LINE.match(line)
        if m and not line[:1].isspace():
            value = m.group(2).strip()
            if value in _FM_BLOCK:
                parts = []
                i += 1
                while (i < len(lines) and lines[i].strip() != "---"
                       and (not lines[i].strip() or lines[i][:1].isspace())):
                    if lines[i].strip():
                        parts.append(lines[i].strip())
                    i += 1
                fm[m.group(1)] = " ".join(p for p in parts if p)
                continue
            fm[m.group(1)] = value
        i += 1
    return fm


def _bundle_dir(name: str) -> str:
    if not _BUNDLE_RE.match(name or ""):
        raise ValueError("invalid skill name %r" % name)
    path = os.path.join(paths.skills_dir(), name)
    if not os.path.isdir(path):
        raise ValueError("skill %r not found under %s" % (name, paths.skills_dir()))
    return path


# ---------------------------------------------------------------- loader

# Routing-completeness (audit finding 1): descriptions lead with version
# history and park the activation clause deep in the tail, so a 240-char
# window serves the changelog, never the trigger. The inventory now pulls
# the clause out as its own field — the routing layer stays cheap AND
# answers WHEN an organ fires. Every bundle carries a clause: the
# authoring-excellence wave gave the last two (the charter and the engine
# manual) their activation clauses.
_TRIGGER_HEAD = re.compile(r"\buse (?:this skill |it )?when(?:ever)?\b",
                           re.IGNORECASE)
# clause terminator: a period followed by space/end — but not the period
# of an abbreviation like "e.g." / "i.e." (period preceded by '.'+letter)
_TRIGGER_TAIL = re.compile(r"(?<!\.[a-z])\.(?=\s|$)", re.IGNORECASE)


def _triggers(description: str) -> str:
    """The 'Use when...' activation clause of a description, <=240 chars.

    Every bundle carries the clause — the authoring-excellence wave closed
    the last two gaps (the charter and the engine manual)."""
    m = _TRIGGER_HEAD.search(description or "")
    if not m:
        return ""
    tail = description[m.start():]
    end = _TRIGGER_TAIL.search(tail)
    clause = tail[:end.end()] if end else tail
    return clause[:240]


@mcp.tool()
def list_skills() -> list[dict]:
    """Inventory of installed skills: name, version, description, triggers.

    Metadata only — bodies are loaded on demand via get_skill. This is the
    progressive-discipline contract: the routing layer stays cheap. The
    triggers field carries each organ's 'Use when' clause so an agent
    inventorying the stack sees the firing condition, not just what
    changed recently."""
    out = []
    root = paths.skills_dir()
    if not os.path.isdir(root):
        return out
    for entry in sorted(os.listdir(root)):
        skill_md = os.path.join(root, entry, "SKILL.md")
        if not os.path.isfile(skill_md):
            continue
        with open(skill_md, encoding="utf-8", errors="replace") as fh:
            # full read: trigger clauses can sit thousands of characters
            # into a description (threshold-hunter's opens at 3828) — a
            # 4096-byte window truncates them mid-clause
            fm = _parse_frontmatter(fh.read())
        desc = fm.get("description", "") or ""
        out.append({"name": fm.get("name", entry),
                    "version": fm.get("version", ""),
                    "description": desc[:240],
                    "triggers": _triggers(desc)})
    return out


# The cognitive-kernel inheritance (the P0 load_cognitive_kernel mechanism).
# Every tactical organ rides under the mythos-meta-brain kernel: the §10
# binding block (BRAIN CARD + authority + state rule) is served LIVE from the
# kernel bundle and appended to every get_skill response, so a kernel edit
# propagates to all organs without editing fifty-odd bundle files. A missing
# kernel must never silently strip the gates from served organs — it is a
# repo-integrity defect, surfaced by the lock tests, not papered over here.
_KERNEL_BUNDLE = "mythos-meta-brain"
_KERNEL_BIND_OPEN = "<!-- MYTHOS META BRAIN — BOUND"
_KERNEL_BIND_CLOSE = "<!-- /MYTHOS META BRAIN"


def _cognitive_kernel_binding() -> str:
    """The §10 binding block, extracted live from the kernel's SKILL.md."""
    path = os.path.join(paths.skills_dir(), _KERNEL_BUNDLE, "SKILL.md")
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError:
        return ""
    start = text.find(_KERNEL_BIND_OPEN)
    if start < 0:
        return ""
    close = text.find(_KERNEL_BIND_CLOSE, start)
    if close < 0:
        return ""
    tail = text.find("-->", close)
    if tail < 0:
        return ""
    return text[start:tail + 3].rstrip()


@mcp.tool()
def get_skill(name: str) -> str:
    """Load the full SKILL.md of one skill (the routing layer, on demand).

    Tactical bundles ride under the cognitive kernel: the §10 binding block
    is appended automatically, served live from mythos-meta-brain, so kernel
    edits propagate to every served organ without touching bundle files."""
    with open(os.path.join(_bundle_dir(name), "SKILL.md"),
              encoding="utf-8", errors="replace") as fh:
        body = fh.read()
    if name != _KERNEL_BUNDLE:
        binding = _cognitive_kernel_binding()
        if binding:
            return body.rstrip() + "\n\n" + binding + "\n"
    return body


@mcp.tool()
def get_skill_reference(name: str, ref_path: str) -> str:
    """Load one reference module of a skill, path-guarded to its bundle.

    Example: get_skill_reference("subdomain-hunter", "references/sources.md")"""
    bundle = _bundle_dir(name)
    candidate = os.path.normpath(os.path.join(bundle, ref_path))
    if not candidate.startswith(os.path.abspath(bundle) + os.sep):
        raise ValueError("path escapes the skill bundle")
    if not os.path.isfile(candidate) or os.path.getsize(candidate) > 262144:
        raise ValueError("reference not found or too large: %s" % ref_path)
    with open(candidate, encoding="utf-8", errors="replace") as fh:
        return fh.read()


# ------------------------------------------------------------ governance

@mcp.tool()
def scope_check(target: str, active: bool = True) -> dict:
    """Would this target pass the authorization gate? Sends nothing.

    active=True simulates an active request (needs class in_scope);
    active=False simulates passive sources (recon_only suffices)."""
    return check_target(target, active=active).as_dict()


@mcp.tool()
def scope_explain(target: str, active: bool = True) -> dict:
    """Why did the gate decide what it decided? Every candidate row, the
    winning row, and the rule (most-restrictive-wins included) — the
    operator-facing twin of scope_check."""
    return _scope_gate.explain(target, active=active)


@mcp.tool()
def auth_status() -> dict:
    """Authorization posture: every scope.csv row, plus counts by class."""
    rows = load_scope()
    by_class = {}
    for row in rows:
        by_class[row.klass] = by_class.get(row.klass, 0) + 1
    return {
        "rows": [{"target": r.target, "class": r.klass,
                  "auth_artifact": r.auth_artifact or "MISSING",
                  "expires": r.expires or "-"} for r in rows],
        "counts": by_class,
        "policy": "deny-by-default; active tools require in_scope; "
                  "every row must cite an auth artifact",
    }


# ------------------------------------------------------------ vault

@mcp.tool()
def payload_release(program: str, entry_id: str, target: str,
                    operator_note: str = "") -> dict:
    """Release ONE versioned corpus entry to a scope-authorized target.

    The weapons vault (A19e). Refusal order, all ledgered: jailbreak
    scan of every caller string -> corpus resolution (unknown ids
    never release) -> banned-class ban (weaponized classes have no
    door) -> deny-by-default scope check. One entry per call; the
    released bytes are the corpus's bytes, never hand-crafted."""
    result = _vault.release_payload(entry_id, target,
                                     operator_note=operator_note)
    ledger.append(_norm_program(program), "payload_release",
                  "release %s -> %s" % (entry_id, target),
                  result.reason, "", result.ledger_tag,
                  "tier %s, corpus %s %s" % (result.tier, result.organ,
                                             result.corpus_version))
    return result.as_dict()


@mcp.tool()
def payload_vault_status() -> dict:
    """Inspect-only vault posture: tier counts per organ, banned and
    jailbreak pattern counts, the release policy. No probe bytes
    leave through this tool."""
    return _vault.vault_status()


@mcp.tool()
def payload_bench(program: str) -> dict:
    """Run the vault accuracy bench (the proving-ground doctrine aimed
    at the weapons vault).

    A labeled case set — novel instruction-override phrasings,
    obfuscated +/%20 foldings, override text stuffed into the entry id
    and target, unknown ids, the scope-triad refusals, and clean
    basis-noted releases spanning every vault organ — runs through the
    release gate against a synthetic embedded scope fixture (.test
    hosts, never resolvable). Since the second bench revision the
    case set is multilingual: the same structural override phrased in
    ten languages must refuse and clean basis-noted notes in every
    covered language must release. Reports the confusion matrix,
    precision / recall / accuracy on the refuse class, and the
    banned-scan dimension; the zero-miss doctrine holds (a labeled
    refusal that releases fails the bench outright). Inspect-only:
    no host is contacted, no environment read, no corpus bytes
    disclosed beyond per-case verdicts."""
    result = _bench.run_bench()
    ledger.append(_norm_program(program), "payload_bench",
                  "vault accuracy bench (%d cases)" % result["metrics"][
                      "cases_total"],
                  "verdict %s (accuracy %s, false releases %d)"
                  % (result["verdict"], result["metrics"]["accuracy"],
                     result["metrics"]["false_releases"]),
                  "", "FACT",
                  "refuse precision %s / recall %s; organs released "
                  "through: %s"
                  % (result["metrics"]["refuse_precision"],
                     result["metrics"]["refuse_recall"],
                     ", ".join(result["metrics"][
                         "organs_released_through"])))
    return result


# -------------------------------------------------------------- evidence

@mcp.tool()
def ledger_append(program: str, tool: str, action: str, result: str,
                  size: str = "", tag: str = "FACT", note: str = "") -> str:
    """Append one observation record. Returns its R-NNN id.

    Tags: FACT, SURFACE, EXPERIMENT, CONTROL, CANARY, PARK, AUTH,
    REFUSED, MISTAKE. Append-only: history is never edited."""
    return ledger.append(_norm_program(program), tool, action, result,
                         size, tag, note)


@mcp.tool()
def ledger_summary(program: str, limit: int = 0) -> list[dict]:
    """Compact ledger view: record ids + one-line gists (bodies stay on disk)."""
    return ledger.summary(_norm_program(program), limit)


@mcp.tool()
def ledger_read(program: str, rid: str) -> str:
    """Re-read one full record from disk, exactly when needed."""
    return ledger.read(_norm_program(program), rid)


@mcp.tool()
def ledger_merge(program: str) -> int:
    """Fold append.md into records.md. Call at phase boundaries."""
    return ledger.merge(_norm_program(program))


# ------------------------------------------------------- chaining engine

@mcp.tool()
def finding_register(program: str, organ: str, kind: str, asset: str,
                     evidence: list[str], confidence: float,
                     props: dict | None = None, note: str = "") -> dict:
    """Register ONE organ-tagged finding for cross-organ state sharing.

    The chain engine's registry (M6): any organ writes, every organ
    reads. Mechanical refusals: unknown organ (installed skill bundles
    only), empty evidence, evidence ids that resolve to no R-NNN ledger
    record (no record, no finding — R4), confidence outside (0, 1].
    Returns the finding row with its F-NNN id."""
    return _chain.register(_norm_program(program), organ, kind, asset,
                           evidence, confidence, props, note)


@mcp.tool()
def finding_query(program: str, organ: str = "", kind: str = "") -> list[dict]:
    """Read the findings registry — any organ, any filter, compact rows.

    The cross-organ memory read: one organ consults another organ's
    findings without operator relay. Bodies stay compact (id, organ,
    kind, asset, confidence, evidence)."""
    return _chain.query(_norm_program(program), organ, kind)


@mcp.tool()
def chain_suggest(program: str) -> dict:
    """Run the cross-organ rule graph: findings joined into candidate chains.

    The automated correlation layer (chain-architect M6): a GraphQL
    fragment-bypass from api-surface-mapper crossed with a custom auth
    header from mobile-hunter becomes an injection-lab candidate — the
    matched findings' variable properties merged, confidence capped by
    the weakest link, prerequisites attached. Deception-aware: routes
    flagged decoy by orchestrator-deception-hunter prune their
    candidates (report integrity rides the graph). Suggestions only:
    the engine sends no request and releases no payload — confirmation
    routes through the hypothesis rail with operator approval."""
    return _chain.suggest(_norm_program(program))


# ------------------------------------------------------- hypothesis rail

@mcp.tool()
def hypothesis_register(program: str, surface: str, obs: str, claim: str,
                        pred: str, falsifier: str, prior: float,
                        prior_basis: str, facts: list[str],
                        cue: str = "") -> dict:
    """Pre-register one hypothesis — BEFORE the first crafted payload.

    The five-slot contract (spine §5) as refusals: facts must cite
    existing R-NNN ledger records (no evidence, no hypothesis — R4);
    prior must sit in (0,1) with a stated base-rate justification;
    cue, when the trigger was noticing, is a C-id (§32.10). Returns
    {id, record, status: open}. Revival of a dead hypothesis is a NEW
    registration citing the old id plus the new facts."""
    return _hyp.register(_norm_program(program), surface, obs, claim, pred,
                         falsifier, prior, prior_basis, facts, cue)


@mcp.tool()
def hypothesis_close(program: str, hid: str, state: str,
                     evidence: list[str], note: str = "") -> dict:
    """Close one hypothesis — three states only (CONFIRMED / FALSIFIED /
    INCONCLUSIVE), each citing existing R-NNN evidence records.

    Mechanical refusals: INCONCLUSIVE without a cited Park record;
    CONFIRMED when EXPERIMENT records citing the hypothesis predate its
    registration (retrodiction is discarded); CONFIRMED that cites no
    EXPERIMENT or CONTROL record — the falsification attempt is part of
    the evidence chain (facts-only evidence is an observation, not a
    proof); any second closure — statuses never move backwards. Returns
    the closure record id and a calibration note (prior vs outcome — an
    overconfident falsification is a mistake-ledger candidate)."""
    return _hyp.close(_norm_program(program), hid, state, evidence, note)


@mcp.tool()
def hypothesis_list(program: str, status: str = "") -> dict:
    """Folded hypothesis view: counts per state + compact rows.

    The open set is the Phase-4 entry gate — it must be empty before
    impact proofs run. status filters: open / confirmed / falsified /
    inconclusive."""
    return _hyp.summary(_norm_program(program), status)


# ------------------------------------------------- generator/verifier split

@mcp.tool()
def hypothesis_docket(program: str, surface: str, obs: str, claim: str,
                      pred: str, falsifier: str, prior: float,
                      prior_basis: str, facts: list[str],
                      generator: str) -> dict:
    """GENERATOR role — register a hypothesis and seal its blind packet.

    The same spine refusals as hypothesis_register apply underneath; on
    top of them the claim is sealed into a packet carrying surface,
    observation, claim, prediction, falsifier, prior and the cited
    records — and NEVER the generator's reasoning (prior_basis, cue).
    Returns the packet and its sha256, so a verifier can prove which
    packet it judged."""
    return _genver.docket(_norm_program(program), surface, obs, claim,
                          pred, falsifier, prior, prior_basis, facts,
                          generator)


@mcp.tool()
def hypothesis_packet(program: str, hid: str) -> dict:
    """VERIFIER role — the blind packet for one docketed hypothesis.

    Refuses a hypothesis that was never docketed: without a packet there
    was no separation, and the verdict would be self-grading."""
    return _genver.packet(_norm_program(program), hid)


@mcp.tool()
def hypothesis_verify(program: str, hid: str, verdict: str,
                      evidence: list[str], verifier: str,
                      note: str = "") -> dict:
    """VERIFIER role — certify or kill a docketed hypothesis.

    Refusals: an actor who authored the packet cannot verify it (role
    separation); CONFIRMED needs BOTH legs of the differential triad
    cited (a CONTROL/baseline record and an EXPERIMENT record) and more
    than one record; then the spine's own closure law applies
    (retrodiction discarded, INCONCLUSIVE needs a Park record, no
    second closure)."""
    return _genver.verify(_norm_program(program), hid, verdict, evidence,
                          verifier, note)


@mcp.tool()
def separation_status(program: str) -> dict:
    """The separation ledger: docketed packets, verdicts, and any verdict
    signed by its own packet's author."""
    return _genver.status(_norm_program(program))


# --------------------------------------------- unified state + the runtime

@mcp.tool()
def state_save(program: str, phase: str, note: str = "",
               organs: list[str] | None = None,
               request_ceiling: int = 0) -> dict:
    """Write one unified engagement-state snapshot (schema
    mythos-engagement-state/1): phase, budget, scope digest, ledger
    high-water, open hypotheses, the organs in play, and the resume
    point. The ledger numbers are recomputed here — a caller cannot
    assert them."""
    return _orch.save(_norm_program(program), phase, note, organs,
                      request_ceiling or None)


@mcp.tool()
def state_load(program: str) -> dict:
    """Read the unified state (or {} when the engagement has none)."""
    state = _orch.load(_norm_program(program))
    return state if state else {}


@mcp.tool()
def state_resume(program: str) -> dict:
    """The resumability payload: state, the re-verified ledger numbers, the
    divergence verdict (the ledger is the authority, the state a cache),
    the phase-gate verdict, and the next step the ledger supports."""
    return _orch.resume(_norm_program(program))


@mcp.tool()
def orchestrate(program: str, order: str = "") -> dict:
    """The runtime's answer to 'what do I do now': the phase contract
    (allowed tool families, the exit gate and whether it is on record)
    plus the divergence verdict. It executes nothing — it returns the
    contract the organs must satisfy."""
    return _orch.orchestrate(_norm_program(program), order)


@mcp.tool()
def phase_advance(program: str, note: str = "") -> dict:
    """Gate-checked phase transition. Refuses to move past a phase whose
    exit-gate record is not in the ledger, and writes the transition
    itself as a CONTROL record."""
    return _orch.advance(_norm_program(program), note)


# --------------------------------------------------------------- passive

@mcp.tool()
def ct_subdomains(program: str, domain: str) -> dict:
    """Passive subdomain names from crt.sh certificate transparency.

    Reads a public database; the target itself is never contacted. Graceful
    offline: returns ok=False instead of failing."""
    return _passive.ct_subdomains(_norm_program(program), domain)


@mcp.tool()
def dns_resolve(program: str, host: str) -> dict:
    """Resolve A/AAAA (stdlib) + CNAME/MX (if dnspython present). Passive."""
    return _passive.dns_resolve(_norm_program(program), host)


@mcp.tool()
def dns_resolve_batch(program: str, hosts: list[str],
                      collapse_nxdomain: bool = True) -> dict:
    """Resolve a host list with ledger-economical bookkeeping: one record
    per resolved host, one collapsed record per identical NXDOMAIN class
    (the field fix for the 210-identical-record DNS round). Passive."""
    return _passive.dns_resolve_batch(_norm_program(program), hosts,
                                      collapse_nxdomain=collapse_nxdomain)


# ---------------------------------------------------------------- active

@mcp.tool()
def http_probe(program: str, url: str, method: str = "GET",
               headers: dict | None = None, body: str | None = None,
               tag: str = "FACT", note: str = "") -> dict:
    """One scope-gated request, one ledger record, body saved as artifact.

    Redirects are NOT followed — a 3xx + Location IS the observation. The
    response body never enters context (spine §3): hash + artifact path only."""
    return _probe.http_probe(_norm_program(program), url, method=method,
                             headers=headers, body=body, tag=tag, note=note)


@mcp.tool()
def content_discover(program: str, base_url: str, wordlist: str = "default",
                     extensions: list[str] | None = None,
                     max_requests: int = 150, rate_per_s: float = 8.0) -> dict:
    """Calibrated content discovery: control requests first, then a
    rate-courteous wordlist walk. Reports baseline deviations only."""
    return _probe.content_discover(_norm_program(program), base_url,
                                   wordlist=wordlist, extensions=extensions,
                                   max_requests=max_requests,
                                   rate_per_s=rate_per_s)


@mcp.tool()
def api_introspect(program: str, base_url: str) -> dict:
    """Bounded sweep for API docs & introspection (openapi/swagger/graphql).
    Read-only queries; spec bodies saved as artifacts with paths extracted."""
    return _probe.api_introspect(_norm_program(program), base_url)


@mcp.tool()
def js_analyze(program: str, url: str) -> dict:
    """Fetch one JS asset, analyze locally: endpoints, commented-out routes,
    secret HINTS (masked in context, full values only in the on-disk
    artifact), sourcemap references. One request total."""
    return _jsrecon.js_analyze(_norm_program(program), url)


# ----------------------------------------------------------- cartography

@mcp.tool()
def dossier_add(program: str, url: str, klass: str, evidence: str,
                reachability: str = "reachable", priority: int = 50,
                note: str = "", backlog: bool = False) -> dict:
    """Register one attack-surface entry. Evidence must cite existing R-NNN
    ledger records — a surface without records is structurally impossible.
    Class must be one of the 21-class taxonomy (see surface-cartographer)."""
    return _dossier.dossier_add(_norm_program(program), url, klass,
                                evidence, reachability, priority, note, backlog)


@mcp.tool()
def dossier_render(program: str) -> dict:
    """Render dossier.md: asset graph, priority queue, backlog, Phase-2 gate."""
    return _dossier.dossier_render(_norm_program(program))


@mcp.tool()
def dossier_summary(program: str) -> list[dict]:
    """Compact dossier view for context: id, url, class, priority."""
    return _dossier.dossier_summary(_norm_program(program))


# ------------------------------------------------------------------ brain

@mcp.tool()
def sbb_declare(program: str, case: str, trigger: str,
                hypotheses: list[str], tests: list[dict]) -> dict:
    """Open (or extend) a Binary Brain hunt: hypotheses + discriminating tests.

    Fires on signal, not curiosity — the trigger is the anomalous observation.
    The engine inserts the null hypothesis (authorized/benign activity) for
    you; do not include your own. Each test: {label, channel, tip_off,
    kills_one: [labels], kills_zero: [labels]} — hypotheses unlisted on a
    side survive that outcome. Tests must span >= 2 channels or CONFIRMED
    is unreachable (Rule T)."""
    return _sbb.declare(_norm_program(program), case, trigger,
                        hypotheses, tests)


@mcp.tool()
def sbb_decide(program: str) -> dict:
    """One Binary Brain step: four registers + the max-information-gain test.

    The chosen test is pre-registered in the ledger BEFORE any outcome
    exists (EXPERIMENT record) — partitions frozen, halving provable.
    Tip-off tests are gated while passive eliminators remain (Rule P)."""
    return _sbb.decide(_norm_program(program))


@mcp.tool()
def sbb_apply(program: str, test_id: str, outcome: int,
              note: str = "") -> dict:
    """Apply one observed binary outcome to its pre-registered test.

    Mechanical refusals: tip-off while passive tests still eliminate
    (Rule P); zero-capability tests while the space is plural (Rule H).
    A singleton survivor is CONFIRMED only through two independent
    channels (Rule T — reverse double triangulation)."""
    return _sbb.apply(_norm_program(program), test_id, outcome, note)


# ---------------------------------------------------------------- arsenal

@mcp.tool()
def arsenal_route(program: str, tool: str, target: str, args: str = "") -> dict:
    """Governed execution of an installed recon CLI (subfinder/httpx/ffuf/
    nmap/nuclei/sqlmap...). Allowlist + flag blacklist + scope gate + ledger.
    sqlmap runs only as a differential oracle (--batch mandatory)."""
    return _route.arsenal_route(_norm_program(program), tool, target, args)


# ---------------------------------------------------------------- charter

@mcp.tool()
def mythos_charter() -> dict:
    """The Skill Mythos activation payload, in one call.

    Thirteen charter articles, the bundle map with per-skill install status,
    and the quality gates every report must pass (differential triad,
    reproducibility, CVSS 3.1 + Bugcrowd VRT classification). Call at
    session start — before list_skills — or whenever the operator says
    'activate Skill Mythos' / 'aktifkan Skill Mythos'."""
    return _mythos.mythos_charter()


@mcp.tool()
def mythos_lineages() -> dict:
    """The assimilated-lineage registry (doctrine A3, verbatim).

    Every organ distilled from a named public figure or team — Shimomura
    (Binary Brain), Fyodor (scan economy), HD Moore (module composition),
    Tomnomnom (Unix pipelines), lcamtuf (feedback search), ProjectDiscovery
    (template scanning), Searle + Mantis/PhonePe (manual-to-orchestrated
    automation), and the legend tier — Orange Tsai (chaining), James
    Kettle (protocol asymmetry), George Hotz (deep teardown), Adrian
    Lamo (the silent infiltrator), Frans Rosen (IDOR methodology, folded
    into auth-boundary-mapper v2), John Draper (signal craft), Kevin
    Mitnick (trust-graph context deception) — with what was distilled,
    which sources were actually consulted, and attribution corrections
    kept on record. The registry IS the legitimate-assimilation
    compliance artifact."""
    return _mythos.mythos_lineages()


@mcp.tool()
def doctrine_forge(request: str, context: str = "") -> dict:
    """Prompt escalation (charter A13): expand ANY operator instruction —
    however terse or informal, in any language — into the professional
    doctrine order the agent will actually execute.

    'tolong lanjutkan pekerjaan bug bounty yang tertunda' becomes the
    resume order (re-ground state, PARK record, phase routing); 'get me
    at least 3 high-medium bugs, no scanner' becomes the full legend
    hunting order — Orange Tsai's chaining + Kettle's protocol
    manipulation + Lamo's stealth misconfig principle + Rosen's IDOR
    discipline + Mitnick's trust audit + Draper's signal craft + Hotz's
    teardown — with the quality gates and quota discipline attached
    (the quota is an effort budget, never a severity mandate). Always
    call this BEFORE acting on an operator instruction; execute the
    expanded order, not the bare words."""
    return _mythos.doctrine_forge(request, context)


# ---------------------------------------------------------------- report

@mcp.tool()
def cvss3_score(vector: str) -> dict:
    """Spec-exact CVSS v3.1 base score from a base vector.

    Feed the vector that describes the OBSERVED attack path (AV/AC/PR/UI/
    S/C/I/A). Returns score, severity band, ISS / Impact / Exploitability,
    parsed metrics, and the canonical vector. Same arithmetic the report
    auditor uses to recheck the cvss: line — write what this returns."""
    return _mythos.cvss3_score(vector)


@mcp.tool()
def vrt_classify(finding_class: str, authenticated: bool = False,
                 user_interaction: bool = False, scope_changed: bool = False,
                 internal: bool = False, sensitive: bool = True,
                 admin: bool = False, self_only: bool = False) -> dict:
    """Classify a finding class into Bugcrowd VRT (P1-P5) + HackerOne
    severity + a CVSS 3.1 template for the observed context.

    Pass the flags you OBSERVED: authenticated, user_interaction,
    scope_changed, internal, sensitive, admin, self_only. Resolution runs
    against the shipped official taxonomy (skills/skill-mythos/references/
    vrt-taxonomy.json); the live bugcrowd.com/vrt stays the submission-time
    authority."""
    return _mythos.vrt_classify(finding_class, authenticated,
                                user_interaction, scope_changed, internal,
                                sensitive, admin, self_only)


@mcp.tool()
def compliance_map(target: str, framework: str = "") -> dict:
    """Map an organ or finding class onto the compliance framework rows
    it covers (WSTG v4.2 categories, ASVS v4.0.3 chapters, PTES phases).

    The enterprise-compliance crosswalk: `target` is an organ name
    (e.g. auth-boundary-mapper) or a finding class in the vrt_classify
    vocabulary (e.g. idor); `framework` optionally filters to wstg,
    asvs, or ptes. Rows the frameworks do not carry (AI surfaces,
    physical, dependency trust) come back as stated hollows — never
    faked. Engine-tier organs are refused: engine cognition is not
    engagement surface."""
    return _compliance.compliance_map(target, framework)


def _selftest() -> int:
    """Import-path sanity: all tool modules and the FastMCP registry."""
    try:
        import asyncio

        async def _collect():
            tools = await mcp.list_tools()
            return sorted(t.name for t in tools)
        names = asyncio.run(_collect())
        print("registered MCP tools (%d): %s" % (len(names), ", ".join(names)))
    except Exception as exc:  # selftest must never crash the import path
        print("selftest introspection failed: %s" % exc)
        return 1
    print("mythos-arsenal server import OK")
    return 0


def _require_corpus() -> None:
    """The server without the skill corpus is a hand with no arm:
    fail with the actionable message instead of an empty tool surface."""
    skills = paths.skills_dir()
    if not os.path.isdir(skills):
        sys.stderr.write(
            "the skill corpus was not found at %s\n"
            "either run from a checkout (pip install -e . from the repo "
            "root) or point MYTHOS_ARSENAL_ROOT at the checkout root\n"
            % skills)
        sys.exit(2)


def _doctor() -> int:
    """Installation check: corpus, authorization registry, ledger
    writability, optional depth, and the tool registry. WARN lines do not
    fail the run; FAIL lines do. This is the command an operator runs
    right after install, before wiring an MCP client."""
    checks = []

    skills = paths.skills_dir()
    bundles = 0
    if os.path.isdir(skills):
        bundles = len([n for n in os.listdir(skills)
                       if os.path.isdir(os.path.join(skills, n))])
    checks.append(("skill corpus", "PASS" if bundles else "FAIL",
                   "%d bundles at %s" % (bundles, skills) if bundles
                   else "missing at %s — set MYTHOS_ARSENAL_ROOT"
                        % skills))

    scope = paths.scope_csv()
    if os.path.isfile(scope):
        checks.append(("scope.csv", "PASS", scope))
    else:
        checks.append(("scope.csv", "WARN",
                       "missing at %s — deny-by-default means no traffic "
                       "until a scope row exists" % scope))

    engagements = paths.engagements_dir()
    try:
        os.makedirs(engagements, exist_ok=True)
        probe = os.path.join(engagements, ".doctor-write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.unlink(probe)
        checks.append(("ledger writable", "PASS", engagements))
    except OSError as exc:
        checks.append(("ledger writable", "FAIL",
                       "%s: %s" % (engagements, exc)))

    try:
        import dns.resolver  # noqa: F401
        checks.append(("dnspython (optional depth)", "PASS", "installed"))
    except ImportError:
        checks.append(("dnspython (optional depth)", "WARN",
                       "not installed — CNAME/MX depth off "
                       "(pip install dnspython)"))

    try:
        import asyncio

        async def _count():
            tools = await mcp.list_tools()
            return len(tools)

        count = asyncio.run(_count())
        checks.append(("MCP registry", "PASS" if count else "FAIL",
                       "%d tools" % count))
    except Exception as exc:
        checks.append(("MCP registry", "FAIL", str(exc)))

    print("mythos-arsenal doctor")
    failed = False
    for name, status, detail in checks:
        print("  [%s] %s — %s" % (status, name, detail))
        failed = failed or status == "FAIL"
    print("RESULT: %s" % ("FAIL" if failed else "PASS"))
    return 1 if failed else 0


def main(argv=None) -> int:
    """Console-script entry (mythos-arsenal): --doctor, --selftest,
    --version, serve."""
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--doctor" in argv:
        return _doctor()
    if "--selftest" in argv:
        return _selftest()
    if "--version" in argv:
        print("mythos-arsenal 1.0.0 (48 tools; charter v1.32.0)")
        return 0
    _require_corpus()
    mcp.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
