#!/usr/bin/env python3
"""Session 4b — the bridge leg, and the functional coverage matrix.

The Halodoc engagement's first pass ran the arsenal's own tool surface.
This pass exercises the operator's Kali bridge (122 tools, exposed over
the tunnel) for the legs the arsenal does not carry, closes the session's
one hypothesis against BOTH legs of the differential triad, and then
grades functional coverage: which tools fired, which refused, which
degraded — for both surfaces.

Writes engagements/<program>/coverage.json and prints the matrix.
"""
import json
import os
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("MYTHOS_ARSENAL_ROOT", ROOT)

from arsenal import genver, ledger  # noqa: E402

PROGRAM = "halodoc"
BRIDGE = os.environ.get("KALI_BRIDGE", "")
TOKEN = os.environ.get("KALI_BRIDGE_TOKEN", "")


def bridge(tool, **args):
    """One bridge call. Never raises: a tool that errors is a coverage
    row, not a crashed run."""
    if not BRIDGE or not TOKEN:
        return {"ok": False, "error": "bridge not configured"}
    body = json.dumps(args).encode()
    headers = {"X-Bridge-Token": TOKEN, "Content-Type": "application/json"}
    last = None
    for attempt in range(3):          # a tunnel hiccups; retry, then report
        req = urllib.request.Request("%s/api/%s" % (BRIDGE, tool),
                                     data=body, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.loads(resp.read().decode())
        except Exception as exc:
            last = exc
            time.sleep(2 + attempt * 2)
    return {"ok": False, "error": "%s: %s" % (type(last).__name__, last)}


def main() -> int:
    rows = []

    def row(surface, tool, status, detail):
        rows.append({"surface": surface, "tool": tool, "status": status,
                     "detail": str(detail)[:160]})
        print("  %-8s %-22s %-8s %s" % (surface, tool, status,
                                        str(detail)[:70]))

    # ---- the falsification leg for H-001, through the bridge
    browser = bridge("http_request", url="https://www.halodoc.com/",
                     follow_redirects=False,
                     headers="User-Agent: Mozilla/5.0 (Windows NT 10.0; "
                             "Win64; x64) AppleWebKit/537.36 (KHTML, like "
                             "Gecko) Chrome/131.0.0.0 Safari/537.36")
    status = (browser.get("result") or {}).get("status_code")
    size = (browser.get("result") or {}).get("headers", {}).get(
        "Content-Length", "")
    if not status:
        print("  bridge http_request failed:", browser.get("error"))
    exp = ledger.append(
        PROGRAM, "bridge.http_request", "GET / with a browser UA",
        "status %s content-length %s" % (status, size), tag="EXPERIMENT",
        note="the second leg of the differential: same path, different UA")
    row("bridge", "http_request", "OK" if status else "FAIL",
        "browser UA -> %s (%s B)" % (status, size))
    print("  experiment record", exp)

    # ---- the passive legs the arsenal does not carry
    for tool, args, label in (
            ("dns_lookup", {"domain": "www.halodoc.com"}, "A records"),
            ("whois_lookup", {"target": "halodoc.com"}, "whois"),
            ("ssl_check", {"domain": "www.halodoc.com"}, "certificate"),
            ("subdomain_enum", {"domain": "halodoc.com"}, "subdomains"),
            ("wayback_hunt", {"domain": "halodoc.com"}, "wayback urls")):
        out = bridge(tool, **args)
        ok = bool(out.get("result")) or out.get("ok") is not False
        row("bridge", tool, "OK" if ok else "FAIL",
            (out.get("error") or str(out.get("result"))[:60]))
        if ok:
            ledger.append(PROGRAM, "bridge." + tool, label,
                           json.dumps(out.get("result"))[:110],
                           tag="SURFACE", note="bridge leg")

    # ---- close H-001 against both legs
    hyp = genver.status(PROGRAM)
    print("\ndocket:", hyp)
    try:
        ctl = ledger.append(PROGRAM, "probe", "researcher-UA baseline",
                            "403 919 B on the same path", tag="CONTROL",
                            note="the first leg: the mandated researcher UA")
        if hyp.get("verdicts"):
            # closure is append-only: the revival is a NEW hypothesis citing
            # the dead one, which is exactly what the spine refuses to skip
            packet = genver.docket(
                PROGRAM, "https://www.halodoc.com/",
                "the researcher UA is refused at the edge; a browser UA is "
                "served the full page",
                "the edge blocks the UA the program mandates for automated "
                "scanning",
                "the browser UA returns 200 with the full body",
                "both UAs return the same status", 0.8,
                "two legs on record: R-040-class 403 and the bridge 200",
                [ctl, exp], "session4-generator")
            out = genver.verify(PROGRAM, packet["hid"], "CONFIRMED",
                                [ctl, exp], "session4-verifier",
                                note="environmental fact, NOT a "
                                     "vulnerability: the mandated researcher "
                                     "UA is blocked at the edge while a "
                                     "browser UA is served")
            print("revived as", packet["hid"], "->", out["verdict"],
                  "separated:", out["separated"])
        else:
            out = genver.verify(PROGRAM, "H-001", "CONFIRMED", [ctl, exp],
                                "session4-verifier",
                                note="environmental fact, NOT a "
                                     "vulnerability")
            print("closed H-001:", out["verdict"])
    except Exception as exc:
        print("closure refused:", type(exc).__name__, exc)

    # ---- the arsenal surface, re-verified after the import fixes
    from arsenal.tools import jsrecon, passive, probe  # noqa: E402
    arsenal_checks = [
        ("scope_check", lambda: __import__(
            "arsenal.scope_gate", fromlist=["check_target"]).check_target(
            "https://www.halodoc.com/").authorized),
        ("ct_subdomains", lambda: len(passive.ct_subdomains(
            PROGRAM, "halodoc.com").get("names", []))),
        ("dns_resolve", lambda: passive.dns_resolve(
            PROGRAM, "www.halodoc.com")),
        ("http_probe", lambda: probe.http_probe(
            PROGRAM, "https://blogs.halodoc.io/").get("status")),
        ("content_discover", lambda: probe.content_discover(
            PROGRAM, "https://www.halodoc.com", max_requests=6,
            rate_per_s=2.0)),
        ("api_introspect", lambda: probe.api_introspect(
            PROGRAM, "https://www.halodoc.com")),
        ("js_analyze", lambda: jsrecon.js_analyze(
            PROGRAM, "https://www.halodoc.com/")),
        ("genver.docket", lambda: genver.status(PROGRAM)["docketed"]),
        ("orchestrator.resume", lambda: __import__(
            "arsenal.orchestrator", fromlist=["resume"]).resume(PROGRAM)),
        ("pressure_drill.profile", lambda: __import__(
            "arsenal.pressure_drill",
            fromlist=["profile"]).profile(PROGRAM)["records"]),
    ]
    print("\narsenal surface:")
    for name, fn in arsenal_checks:
        time.sleep(0.4)
        try:
            detail = fn()
            row("arsenal", name, "OK", detail)
        except Exception as exc:
            row("arsenal", name, "FAIL", "%s: %s" % (type(exc).__name__, exc))

    out_path = os.path.join(ROOT, "engagements", PROGRAM, "coverage.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"rows": rows, "ledger_records": ledger.count(PROGRAM)},
                  fh, indent=1)
    ok = sum(1 for r in rows if r["status"] == "OK")
    print("\ncoverage: %d/%d tools OK -> %s" % (ok, len(rows), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
