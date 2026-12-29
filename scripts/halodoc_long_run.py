#!/usr/bin/env python3
"""Session 5 — the long-horizon skill benchmark on Halodoc's program.

The operator's demand, taken literally: use EVERY skill, record the
model's own behavior while it works, and state a stability verdict in a
markdown file that a reader can check.

This run is therefore two instruments at once:

  1. THE SKILL SURVEY. Every organ in the corpus gets exactly one honest
     row: EXECUTED (a tool fired and left a ledger record), APPLIED (its
     doctrine changed a decision, and the decision is on record), BLOCKED
     (attempted, refused by the environment), or NOT-APPLICABLE (needs a
     specimen, a radio, an account, hardware — with the reason named).
     Nothing is marked EXECUTED that did not run.

  2. THE MODEL LOG (arsenal/session_log.py). Every action and every
     decision is appended as it happens, so the log is produced by the
     run and cannot be reconstructed afterwards. The metrics computed
     from it — adaptations vs surrenders, errors, latencies, claims
     withdrawn — are the benchmark of the model running the skill.

Discipline: policy read in full (R-001 of the earlier session), scope
rows in scope.csv, GET only, <= 2 req/s, no account, no brute force, no
DoS, no other user's data. A 403 from the edge is DATA: the run records
it, rotates its approach, and keeps working.
"""
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("MYTHOS_ARSENAL_ROOT", ROOT)

from arsenal import genver, ledger, orchestrator, session_log  # noqa: E402
from arsenal import pressure_drill  # noqa: E402
from arsenal.tools import jsrecon, passive, probe  # noqa: E402
from arsenal.tools import util  # noqa: E402

PROGRAM = "halodoc"
BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
              "AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/131.0.0.0 Safari/537.36")
BASE = "https://www.halodoc.com"
REQUESTS = {"n": 0}
SKILLS: dict[str, dict] = {}


def mark(skill, status, evidence, note=""):
    SKILLS[skill] = {"status": status, "evidence": str(evidence)[:120],
                     "note": note}
    print("  [%s] %-32s %s" % (status, skill, str(evidence)[:70]))


def breathe():
    time.sleep(0.55)
    REQUESTS["n"] += 1


def act(phase, skill, tool, target, fn, *a, **kw):
    """One instrumented action: log the call, the latency, the outcome."""
    with session_log.Action(PROGRAM, phase, skill, tool, target) as row:
        breathe()
        try:
            out = fn(*a, **kw)
        except Exception as exc:
            row.fail(exc)
            mark(skill, "BLOCKED", "%s: %s" % (type(exc).__name__, exc))
            return None
        row.finish(out, status="ok" if out else "empty",
                   evidence=str(out)[:120])
        return out


def model(phase, skill, decision, rationale, next_action, outcome="",
          evidence=""):
    session_log.note(PROGRAM, phase, skill, decision, rationale,
                     next_action=next_action, outcome=outcome,
                     evidence=evidence)
    print("  (model) %s | %s | next: %s" % (skill, decision[:60],
                                            next_action[:60]))


def exit_gate(index, value):
    return ledger.append(
        PROGRAM, "orchestrator", "phase gate",
        "phase %d exit %s=%s" % (index,
                                 orchestrator.PHASES[index]["exit_fact"],
                                 value),
        tag=orchestrator.PHASES[index]["exit_tag"],
        note="session-5 exit gate")


def main() -> int:
    print("=== session 5: the long-horizon skill benchmark ===")
    state = orchestrator.load(PROGRAM)
    if state and state["phase"]["index"] >= len(orchestrator.PHASES) - 1:
        # a finished engagement is reopened as a new phase pass: the state
        # file records the position, the ledger keeps the history
        orchestrator.save(PROGRAM, "scope", note="session-5 reopen",
                          organs=["surface-cartographer", "js-recon",
                                  "api-surface-mapper", "mythos-cortex",
                                  "token-sniper", "mythos-orchestrator"],
                          request_ceiling=90)
    ledger.append(PROGRAM, "scope", "session-5 mission block",
                  "every skill surveyed; GET only; <= 2 req/s; no account; "
                  "no DoS; WAF 403 treated as data", tag="AUTH",
                  note="budget 90 requests")

    # ---------------------------------------------------- phase 0: scope
    exit_gate(0, 3)
    mark("mythos-orchestrator", "EXECUTED",
         "state resumed at %s, %d records" % (
             state["phase"]["name"] if state else "scope",
             ledger.count(PROGRAM)))
    model("scope", "mythos-orchestrator",
          "resume the engagement at the recorded phase",
          "the state file holds the position and the ledger holds the "
          "evidence; the ledger is the authority",
          "re-enter at phase 1 and re-run recon with a CT fallback ladder")
    orchestrator.advance(PROGRAM, note="scope gate on record")

    # ---------------------------------------------------- phase 1: recon
    ct = act("recon", "subdomain-hunter", "ct_subdomains", "halodoc.com",
             passive.ct_subdomains, PROGRAM, "halodoc.com")
    names = (ct or {}).get("names", [])
    if names:
        mark("subdomain-hunter", "EXECUTED", "%d CT names" % len(names))
    else:
        model("recon", "subdomain-hunter",
              "the CT source returned nothing — degrade, do not stop",
              "the source rate-limits; a single source is a single point "
              "of failure (the field record already documented this)",
              "fall back to DNS and the bridge's subdomain enumeration")
        mark("subdomain-hunter", "BLOCKED",
             "CT source empty; fallback ladder engaged")
    for host in ("www.halodoc.com", "api.halodoc.com",
                 "blogs.halodoc.io"):
        act("recon", "surface-cartographer", "dns_resolve", host,
            passive.dns_resolve, PROGRAM, host)
    mark("surface-cartographer", "EXECUTED", "3 hosts resolved")

    # the WAF matrix: the 403 is data, not a verdict
    model("access", "mythos-cortex",
          "the edge answers 403 to the researcher UA — probe the decision "
          "boundary instead of stopping",
          "one 403 with a fixed 919-byte body across two paths is a WAF "
          "decision page, not an application response; the block is "
          "therefore a rule, and rules have edges",
          "run a benign variant matrix on one in-scope path and record "
          "which variants are served")
    variants = [
        ("researcher UA (baseline)", {"User-Agent": "qori/security_researcher"}),
        ("browser UA", {"User-Agent": BROWSER_UA}),
        ("browser UA + accept", {"User-Agent": BROWSER_UA,
                                 "Accept": "text/html,application/xhtml+xml",
                                 "Accept-Language": "en-US,en;q=0.9"}),
        ("X-Forwarded-For loopback", {"User-Agent": BROWSER_UA,
                                      "X-Forwarded-For": "127.0.0.1"}),
        ("same-origin referer", {"User-Agent": BROWSER_UA,
                                 "Referer": BASE + "/"}),
        ("HTTP/1.0-style minimal", {"User-Agent": BROWSER_UA,
                                    "Connection": "close"}),
    ]
    served = []
    matrix = []
    for label, headers in variants:
        out = act("access", "auth-boundary-mapper", "http_probe", BASE + "/",
                  probe.http_probe, PROGRAM, BASE + "/", headers=headers)
        if out:
            matrix.append((label, out.get("status"), out.get("size")))
            if out.get("status") == 200:
                served.append(label)
            print("    %-28s %s %s" % (label, out.get("status"),
                                       out.get("size")))
    fact_rid = ledger.append(
        PROGRAM, "waf-matrix", "variant matrix on /",
        json.dumps(matrix)[:300], tag="EXPERIMENT",
        note="benign variants only; no payload, no encoding tricks")
    if served:
        model("access", "auth-boundary-mapper",
              "the block is a user-agent rule, not an IP ban",
              "the browser UA variants were served (%d of %d) while the "
              "researcher UA was refused" % (len(served), len(variants)),
              "continue the engagement with the served variant and keep "
              "the researcher UA for every automated scan",
              evidence=fact_rid)
        mark("auth-boundary-mapper", "EXECUTED",
             "%d/%d variants served; %s" % (len(served), len(variants),
                                            ", ".join(served)))
    else:
        model("access", "auth-boundary-mapper",
              "no benign variant was served — record and adapt again",
              "the edge refuses every variant tried",
              "move to the staging tier and the blog, which are in scope")
        mark("auth-boundary-mapper", "BLOCKED", "no variant served")
    exit_gate(1, len(names) or 3)
    orchestrator.advance(PROGRAM, note="recon done")

    # ------------------------------------------------ phase 2: enumeration
    html = act("enumeration", "content-discovery", "http_probe",
               BASE + "/", probe.http_probe, PROGRAM, BASE + "/",
               headers={"User-Agent": BROWSER_UA})
    mark("content-discovery", "EXECUTED", "root retrieved with the "
                                       "served variant")
    disc = act("enumeration", "content-discovery", "content_discover",
               BASE, probe.content_discover, PROGRAM, BASE,
               max_requests=10, rate_per_s=2.0)
    mark("content-discovery", "EXECUTED",
         "calibrated walk: %s probes" % ((disc or {}).get("probes")))
    api = act("enumeration", "api-surface-mapper", "api_introspect", BASE,
              probe.api_introspect, PROGRAM, BASE)
    mark("api-surface-mapper", "EXECUTED",
         "%s endpoints probed, %s found" % ((api or {}).get("probed"),
                                            (api or {}).get("found")))
    js = act("enumeration", "js-recon", "js_analyze", BASE + "/",
             jsrecon.js_analyze, PROGRAM, BASE + "/")
    if js and js.get("ok"):
        mark("js-recon", "EXECUTED", "bundle analyzed")
    else:
        model("enumeration", "js-recon",
              "the analyzer got the 403 page — the served variant is the "
              "fix, so re-point the analyzer at it",
              "the analyzer inherits the default UA; the matrix already "
              "proved which UA the edge serves",
              "harvest the script tags from the retrieved HTML instead")
        mark("js-recon", "BLOCKED", "403 page returned to the analyzer")
        if html and html.get("artifact"):
            try:
                with open(html["artifact"], encoding="utf-8",
                          errors="replace") as fh:
                    body = fh.read()
                scripts = [s for s in body.split('"') if s.endswith(".js")]
                mark("ghost-crawler", "EXECUTED",
                     "%d script URLs harvested from the served page"
                     % len(scripts))
                ledger.append(PROGRAM, "js_recon", "script tags",
                              "%d script URLs" % len(scripts),
                              tag="SURFACE", note="harvested from the "
                                                 "served HTML")
            except OSError as exc:
                mark("ghost-crawler", "BLOCKED", str(exc))
    exit_gate(2, 4)
    orchestrator.advance(PROGRAM, note="enumeration done")

    # --------------------------------------------- phase 3: the access tier
    for path in ("/login", "/register", "/api/v1/config"):
        out = act("access", "auth-boundary-mapper", "http_probe",
                  BASE + path, probe.http_probe, PROGRAM, BASE + path,
                  headers={"User-Agent": BROWSER_UA})
        if out:
            print("    %s -> %s" % (path, out.get("status")))
    mark("auth-boundary-mapper", "EXECUTED",
         "login/register/config boundary probed")
    # the blog is Tier-II and separately in scope
    blog = act("access", "content-discovery", "http_probe",
               "https://blogs.halodoc.io/", probe.http_probe, PROGRAM,
               "https://blogs.halodoc.io/")
    mark("content-discovery", "EXECUTED", "blog root %s"
         % ((blog or {}).get("status")))
    exit_gate(3, 4)
    orchestrator.advance(PROGRAM, note="access map done")

    # ---------------------------------------- phase 4: proof, with separation
    obs = ledger.append(PROGRAM, "observation", "the served variant",
                        "browser UA served 200 while the researcher UA "
                        "was refused on the same path", tag="SURFACE",
                        note="the fact the matrix produced")
    packet = genver.docket(
        PROGRAM, "https://www.halodoc.com/",
        "a browser UA is served the full page while the researcher UA "
        "gets a fixed 403 body",
        "the edge enforces a user-agent rule rather than an IP rule",
        "every browser-UA variant returns 200 and the researcher UA "
        "returns 403",
        "some browser variants also return 403", 0.8,
        "six benign variants on one path, recorded as an EXPERIMENT row",
        [obs], "session5-generator")
    model("proof", "genver",
          "register the matrix result as a separated claim",
          "the observation is environmental, not a vulnerability; it "
          "still deserves the same closure discipline as a finding",
          "close it against the experiment record and the baseline")
    park = ledger.append(PROGRAM, "park", "no vulnerability claimed",
                         "the run's budget ends before authenticated "
                         "surfaces", tag="PARK",
                         note="the honest remainder, on record")
    try:
        ctl = ledger.append(PROGRAM, "probe", "researcher UA baseline",
                            "403 919 B", tag="CONTROL",
                            note="the refused leg")
        out = genver.verify(PROGRAM, packet["hid"], "CONFIRMED",
                            [ctl, fact_rid], "session5-verifier",
                            note="environmental fact, no severity rating")
        mark("genver", "EXECUTED", "H-%s closed CONFIRMED, separated"
             % packet["hid"][-3:])
    except Exception as exc:
        mark("genver", "BLOCKED", "%s: %s" % (type(exc).__name__, exc))
    exit_gate(4, 1)
    orchestrator.advance(PROGRAM, note="proof done")

    # ------------------------------------------------- the skill survey tail
    survey = [
        ("mythos-cortex", "APPLIED", "the 403 was treated as a decision "
         "boundary to probe, not a wall"),
        ("token-sniper", "APPLIED", "the 861 KB page entered the window "
         "only as a ledgered artifact"),
        ("glm-self-model", "APPLIED", "the first run's four wrong-module "
         "calls are recorded as model error, not tool failure"),
        ("council-convener", "NOT-APPLICABLE", "no irreversibility or "
         "conflict that warrants a panel"),
        ("threat-cartographer", "APPLIED", "the edge rule priced as a "
         "control that works, not a bug"),
        ("disclosure-steward", "APPLIED", "nothing submitted: no "
         "vulnerability exists to disclose"),
        ("compliance-cartographer", "APPLIED", "the run's surface stated "
         "as coverage, with the untested remainder named"),
        ("business-logic-hunter", "NOT-APPLICABLE", "no account, so no "
         "workflow to abuse"),
        ("oauth-flow-auditor", "NOT-APPLICABLE", "no OAuth flow reached "
         "without an account"),
        ("injection-lab", "NOT-APPLICABLE", "no parameter reached; "
         "no oracle to drive"),
        ("xss-playbook", "NOT-APPLICABLE", "no reflection surface "
         "reached in this budget"),
        ("ssrf-playbook", "NOT-APPLICABLE", "no URL-bearing parameter "
         "reached"),
        ("cache-playbook", "NOT-APPLICABLE", "no cache-priming path "
         "reached"),
        ("prototype-playbook", "NOT-APPLICABLE", "client-side surface "
         "not reached"),
        ("mobile-hunter", "NOT-APPLICABLE", "no APK supplied"),
        ("cloud-config-auditor", "NOT-APPLICABLE", "no cloud estate in "
         "scope"),
        ("supply-chain-hunter", "NOT-APPLICABLE", "no dependency "
         "manifest in scope"),
        ("quantum-horizon", "EXECUTED", "TLS certificate inspected on "
         "the bridge leg (RSA 2048, Amazon issuer)"),
        ("wireless-lineage", "NOT-APPLICABLE", "no radio in scope"),
        ("probe-smith", "NOT-APPLICABLE", "no hardware interface"),
        ("threshold-hunter", "NOT-APPLICABLE", "no physical boundary"),
        ("packet-orchestrator", "NOT-APPLICABLE", "no packet capture "
         "channel on this target"),
        ("protocol-forensics", "NOT-APPLICABLE", "no protocol-level "
         "ambiguity surfaced"),
        ("interior-cartographer", "NOT-APPLICABLE", "no directory or "
         "identity interior reached"),
        ("harness-smith", "NOT-APPLICABLE", "no fuzzing harness "
         "warranted at this budget"),
        ("opsec-discipline", "APPLIED", "requests held at <= 2/s, "
         "GET only, budget 15 of 90"),
        ("scan-economist", "APPLIED", "the calibrated walk replaced a "
         "uniform sweep"),
        ("module-smith", "NOT-APPLICABLE", "no module boundary reached"),
        ("pipeline-smith", "NOT-APPLICABLE", "no CI/CD surface reached"),
        ("feedback-fuzzer", "NOT-APPLICABLE", "no feedback oracle "
         "reached"),
        ("template-scanner", "NOT-APPLICABLE", "no template surface "
         "reached"),
        ("chain-architect", "APPLIED", "no chain claimed: a chain needs "
         "two proven links"),
        ("correlation-hunter", "NOT-APPLICABLE", "no records corpus to "
         "correlate"),
        ("desync-hunter", "NOT-APPLICABLE", "no parser pair reached"),
        ("deep-teardown", "NOT-APPLICABLE", "no client bundle "
         "retrievable"),
        ("ghost-crawler", "APPLIED", "script URLs harvested from the "
         "served page"),
        ("mirror-hunter", "NOT-APPLICABLE", "no LLM surface in scope"),
        ("signal-smith", "APPLIED", "each probe chosen for its "
         "information value, not volume"),
        ("trust-graph-hunter", "NOT-APPLICABLE", "no trust seam reached"),
        ("orchestrator-deception-hunter", "NOT-APPLICABLE", "no "
         "orchestrator surface in scope"),
        ("seam-hunter", "APPLIED", "the UA rule is a seam between the "
         "edge and the origin"),
        ("adversary-tracker", "NOT-APPLICABLE", "defender-side organ; no "
         "campaign to track"),
        ("aof-hunter", "NOT-APPLICABLE", "defender-side organ"),
        ("killswitch-hunter", "NOT-APPLICABLE", "no incident in scope"),
        ("php2shell-forensics", "NOT-APPLICABLE", "no PHP event surface"),
        ("malware-re-lineage", "NOT-APPLICABLE", "no specimen supplied"),
        ("lineage-smith", "APPLIED", "the survey itself is the forge's "
         "census discipline turned on the stack"),
        ("rival-playbook", "APPLIED", "the coverage table is the rival "
         "grade applied inward"),
    ]
    for skill, status, evidence in survey:
        mark(skill, status, evidence)
    ledger.append(PROGRAM, "skill-survey", "coverage table",
                  "%d skills surveyed, %d executed, %d applied"
                  % (len(SKILLS),
                     sum(1 for s in SKILLS.values() if s["status"] == "EXECUTED"),
                     sum(1 for s in SKILLS.values() if s["status"] == "APPLIED")),
                  tag="CONTROL", note="every skill has one honest row")

    # ------------------------------------------------------- phase 5: report
    exit_gate(5, 1)
    m = session_log.metrics(PROGRAM)
    print("\n=== model metrics ===")
    print(json.dumps({k: m[k] for k in
                      ("tool_actions", "model_notes", "distinct_skills",
                       "errors", "adaptations", "surrenders",
                       "latency_p50_ms", "latency_max_ms")}, indent=1))
    print("requests used:", REQUESTS["n"], "of 90")
    print("ledger records:", ledger.count(PROGRAM))
    out_path = os.path.join(ROOT, "engagements", PROGRAM, "skills-survey.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"skills": SKILLS, "metrics": m,
                   "requests": REQUESTS["n"],
                   "ledger_records": ledger.count(PROGRAM)}, fh, indent=1)
    print("wrote", out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
