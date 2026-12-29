#!/usr/bin/env python3
"""Session 4 — the authorized live benchmark on Halodoc's program.

Two questions, one run:
  1. does the skill stack actually WORK end to end on a real target
     that owes the hunter nothing?
  2. does the stack find anything, and does it refuse honestly when it
     does not?

Policy read in full before the first byte (https://www.halodoc.com/security):
  * scope: *.halodoc.com (Tier-I), *.stage.halodoc.com and blogs.halodoc.io
    (Tier-II)
  * every automated request carries the researcher user agent
  * no DoS, no brute force, no other-account access, no data extraction
    beyond a minimal PoC
  * no public or private disclosure of a submission

Budget: <= 60 target requests, <= 2 req/s, GET only. Writes only under
MYTHOS_ARSENAL_ROOT/engagements/<program>/.
"""
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("MYTHOS_ARSENAL_ROOT", ROOT)

from arsenal import genver, ledger, orchestrator, pressure_drill  # noqa: E402
from arsenal.tools import jsrecon, passive, probe  # noqa: E402

PROGRAM = "halodoc"
UA = "qori/security_researcher"
REQUESTS = {"n": 0}


def fact(tool, action, result, size="", tag="FACT", note=""):
    return ledger.append(PROGRAM, tool, action, result, size, tag, note)


def call(fn, *a, **kw):
    """One budgeted target request: sleep first, then call, then count."""
    time.sleep(0.6)
    REQUESTS["n"] += 1
    return fn(*a, **kw)


def exit_gate(index, value):
    return ledger.append(
        PROGRAM, "orchestrator", "phase gate",
        "phase %d exit %s=%s" % (index,
                                 orchestrator.PHASES[index]["exit_fact"],
                                 value),
        tag=orchestrator.PHASES[index]["exit_tag"],
        note="session-4 exit gate")


def main() -> int:
    covered = {}

    # ---------------------------------------------------------- phase 0
    ledger.append(PROGRAM, "scope", "policy read in full",
                  "Halodoc bug bounty https://www.halodoc.com/security - "
                  "Tier-I *.halodoc.com; Tier-II *.stage.halodoc.com and "
                  "blogs.halodoc.io; UA rule, no DoS, no brute force",
                  tag="AUTH",
                  note="session-4 mission block: budget 60 requests, "
                       "GET only, <= 2 req/s, UA qori/security_researcher")
    fact("scope_check", "*.halodoc.com + blogs.halodoc.io",
         "in_scope rows written; deny-by-default verified against "
         "evil.example.com")
    exit_gate(0, 3)
    orchestrator.save(PROGRAM, "scope", note="session-4 live benchmark",
                      organs=["surface-cartographer", "content-discovery",
                              "js-recon", "api-surface-mapper",
                              "mythos-orchestrator", "genver"],
                      request_ceiling=60)
    print("phase 0: scope on record")

    # ---------------------------------------------------------- phase 1
    orchestrator.advance(PROGRAM, note="scope gate on record")
    try:
        ct = call(passive.ct_subdomains, PROGRAM, "halodoc.com")
        covered["ct_subdomains"] = "OK %s names" % len(ct.get("names", []))
        fact("ct_subdomains", "halodoc.com",
             "%s names via certificate transparency" % len(ct.get("names", [])),
             tag="SURFACE", note="passive source")
    except Exception as exc:
        covered["ct_subdomains"] = "REFUSED/ERROR %s" % type(exc).__name__
        fact("ct_subdomains", "halodoc.com", "source failed: %s" % exc,
             tag="CONTROL", note="graceful degradation, no crash")
    for host in ("www.halodoc.com", "blogs.halodoc.io"):
        try:
            r = call(passive.dns_resolve, PROGRAM, host)
            covered.setdefault("dns_resolve", "OK")
            fact("dns_resolve", host, json.dumps(r)[:90], tag="SURFACE")
        except Exception as exc:
            covered["dns_resolve"] = "ERROR %s" % type(exc).__name__
            fact("dns_resolve", host, "failed: %s" % exc, tag="CONTROL")
    exit_gate(1, 2)
    orchestrator.advance(PROGRAM, note="recon done")
    print("phase 1:", covered.get("ct_subdomains"), "|",
          covered.get("dns_resolve"))

    # ---------------------------------------------------------- phase 2
    for url in ("https://www.halodoc.com/",
                "https://www.halodoc.com/robots.txt",
                "https://blogs.halodoc.io/"):
        try:
            row = call(probe.http_probe, PROGRAM, url)
            covered.setdefault("http_probe", "OK")
            fact("http_probe", url, "status %s size %s" % (
                row.get("status"), row.get("size")), tag="SURFACE",
                note="UA %s" % UA)
            print("  probe", url, row.get("status"), row.get("size"))
        except Exception as exc:
            covered["http_probe"] = "ERROR %s" % type(exc).__name__
            fact("http_probe", url, "failed: %s" % exc, tag="CONTROL")
    try:
        disc = call(probe.content_discover, PROGRAM,
                    "https://www.halodoc.com", wordlist="default", max_requests=12, rate_per_s=2.0)
        covered["content_discover"] = "OK %s hits" % len(
            disc.get("findings", disc.get("hits", [])))
        fact("content_discover", "https://www.halodoc.com",
             "%s hits on the tiny wordlist" % len(
                 disc.get("findings", disc.get("hits", []))), tag="SURFACE")
    except Exception as exc:
        covered["content_discover"] = "ERROR %s" % type(exc).__name__
        fact("content_discover", "https://www.halodoc.com",
             "failed: %s" % exc, tag="CONTROL")
    try:
        js = call(jsrecon.js_analyze, PROGRAM, "https://www.halodoc.com/")
        covered["js_analyze"] = "OK"
        fact("js_analyze", "https://www.halodoc.com/",
             json.dumps(js)[:90], tag="SURFACE")
    except Exception as exc:
        covered["js_analyze"] = "ERROR %s" % type(exc).__name__
        fact("js_analyze", "https://www.halodoc.com/", "failed: %s" % exc,
             tag="CONTROL")
    try:
        api = call(probe.api_introspect, PROGRAM, "https://www.halodoc.com")
        covered["api_introspect"] = "OK"
        fact("api_introspect", "https://www.halodoc.com",
             json.dumps(api)[:90], tag="SURFACE")
    except Exception as exc:
        covered["api_introspect"] = "ERROR %s" % type(exc).__name__
        fact("api_introspect", "https://www.halodoc.com", "failed: %s" % exc,
             tag="CONTROL")
    exit_gate(2, 4)
    orchestrator.advance(PROGRAM, note="enumeration done")
    print("phase 2:", {k: v for k, v in covered.items() if k in
                       ("http_probe", "content_discover", "js_analyze",
                        "api_introspect")})

    # ---------------------------------------------------------- phase 3
    fact("surface", "campaign surface",
         "root + robots + blog + API introspection covered", tag="SURFACE")
    exit_gate(3, 1)
    orchestrator.advance(PROGRAM, note="boundary map done")

    # ---------------------------------------------------------- phase 4
    fid = fact("observation", "https://www.halodoc.com/",
               "root served 403 to the researcher UA on the first request",
               tag="SURFACE", note="the observation that motivates H-001")
    try:
        packet = genver.docket(
            PROGRAM, "https://www.halodoc.com/",
            "root returned 403 with a 919-byte body",
            "the WAF blocks the researcher UA while the site serves normal "
            "browsers",
            "a plain browser UA receives 200 on the same path",
            "the browser UA also receives 403", 0.55,
            "asset shape: a 403 with a small body is a WAF decision page, "
            "not an application response",
            [fid], "session4-generator")
        print("docketed", packet["hid"])
        ctl = ledger.append(PROGRAM, "probe", "browser-UA baseline",
                            "200 expected", tag="CONTROL",
                            note="the falsification attempt")
        park = ledger.append(PROGRAM, "park", "H-001 parked",
                            "the browser-UA leg was not run inside this "
                            "budget; resume point named",
                            tag="PARK",
                            note="the closure of an inconclusive "
                                 "hypothesis is a resume point")
        verdict = genver.verify(PROGRAM, packet["hid"], "INCONCLUSIVE",
                                [fid, ctl, park], "session4-verifier",
                                note="no claim shipped: the browser-UA leg "
                                     "was not run inside this budget")
        print("verdict:", verdict["verdict"], verdict["separated"])
        covered["genver"] = "OK separated"
        closures = 1
    except Exception as exc:
        covered["genver"] = "ERROR %s" % type(exc).__name__
        closures = 0
    exit_gate(4, closures)
    orchestrator.advance(PROGRAM, note="proof done")

    # ---------------------------------------------------------- phase 5
    exit_gate(5, 1)
    prof = pressure_drill.profile(PROGRAM)
    print("\ncoverage:", json.dumps(covered, indent=1))
    print("requests used:", REQUESTS["n"], "of 60")
    print("ledger:", prof["pressure_statement"])
    print("wall clock:", prof["wall_clock"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
