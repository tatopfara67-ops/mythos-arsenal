"""Passive recon tools — no packet ever touches the target itself.

ct_subdomains   : certificate-transparency lookup through a fallback ladder
                  (crt.sh -> certspotter -> hackertarget — public databases)
dns_resolve     : resolver via stdlib socket (+ dnspython if installed)
dns_resolve_batch : the same resolver over a host list, with identical
                  NXDOMAIN outcomes collapsed into one ledger record

Both pass the scope gate with active=False (recon_only rows suffice) —
but they still refuse unknown targets: deny-by-default has no exceptions,
because even passive tooling must be auditable against scope.

Field provenance (Halodoc benchmark, 2026-12-25): the single-source CT
lookup failed 100% (crt.sh outage) and a manual certspotter rung saved
phase 1; one DNS round burned 210 identical NXDOMAIN records — 60% of the
round's ledger budget. Both defects are closed here: the ladder is
automatic, and the batch mode collapses repetition without losing the
per-host truth.
"""
from __future__ import annotations

import json
import socket
import time
import urllib.parse
import urllib.request

from .. import ledger
from . import util


# --- CT source ladder ----------------------------------------------------
def _ct_names_from_payload(payload, domain: str) -> set[str]:
    """crt.sh JSON rows: common_name + name_value, one name per line."""
    names: set[str] = set()
    for entry in payload:
        for key in ("common_name", "name_value"):
            val = entry.get(key, "") if isinstance(entry, dict) else ""
            for nm in str(val).split("\n"):
                nm = nm.strip().lstrip("*.").lower()
                if nm.endswith("." + domain.lower()) or nm == domain.lower():
                    names.add(nm)
    return names


def _ct_fetch_crtsh(domain: str, timeout: int) -> set[str]:
    url = "https://crt.sh/?q=%s&output=json" % urllib.parse.quote("%." + domain)
    req = urllib.request.Request(url, headers={"User-Agent": util.current_ua()})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = json.loads(resp.read().decode("utf-8", "replace"))
    return _ct_names_from_payload(payload, domain)


def _ct_fetch_certspotter(domain: str, timeout: int) -> set[str]:
    """certspotter issuance feed — the rung that saved the field run."""
    url = ("https://api.certspotter.com/v1/issuances?domain=%s"
           "&include_subdomains=true&expand=dns_names"
           % urllib.parse.quote(domain))
    req = urllib.request.Request(url, headers={"User-Agent": util.current_ua()})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = json.loads(resp.read().decode("utf-8", "replace"))
    names: set[str] = set()
    for entry in payload:
        for nm in (entry.get("dns_names") or []) if isinstance(entry, dict) else []:
            nm = str(nm).strip().lstrip("*.").lower()
            if nm.endswith("." + domain.lower()) or nm == domain.lower():
                names.add(nm)
    return names


def _ct_fetch_hackertarget(domain: str, timeout: int) -> set[str]:
    """hackertarget hostsearch — text lines `host,ip`."""
    url = "https://api.hackertarget.com/hostsearch/?q=%s" % urllib.parse.quote(domain)
    req = urllib.request.Request(url, headers={"User-Agent": util.current_ua()})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        text = resp.read().decode("utf-8", "replace")
    names: set[str] = set()
    for line in text.splitlines():
        host = line.split(",")[0].strip().lower()
        if host.endswith("." + domain.lower()) or host == domain.lower():
            names.add(host)
    return names


_CT_LADDER = (
    ("crt.sh", _ct_fetch_crtsh),
    ("certspotter", _ct_fetch_certspotter),
    ("hackertarget", _ct_fetch_hackertarget),
)
_CT_FUNCS = dict(_CT_LADDER)


def ct_subdomains(program: str, domain: str, timeout: int = 25,
                  sources: list[str] | None = None) -> dict:
    """Certificate-transparency names under `domain` through the ladder.

    Passive: reads public databases, never the target. Unique names only.
    Every rung is ledgered; the first rung that returns names wins. When
    the whole ladder fails the return is ok=False with every attempt —
    never a crash, and never a silent single-source hole.
    """
    util.require_scope(program, domain, active=False)
    started = time.monotonic()
    wanted = sources or [name for name, _fetch in _CT_LADDER]
    # resolve at call time so a source can be swapped (tests, operators)
    ladder = tuple((name, _CT_FUNCS[name]) for name in wanted
                   if name in _CT_FUNCS)
    attempts: list[dict] = []
    for rung, (source, fetch) in enumerate(ladder, 1):
        started = time.monotonic()
        try:
            names = fetch(domain, timeout)
        except Exception as exc:  # offline lab, blocked egress, timeout
            attempts.append({"source": source, "ok": False,
                             "error": exc.__class__.__name__})
            ledger.append(program, "ct_subdomains",
                          "CT lookup %s via %s" % (domain, source),
                          "unreachable: %s" % exc.__class__.__name__,
                          "", "FACT",
                          "rung %d/%d failed; fallback ladder continues"
                          % (rung, len(ladder)))
            continue
        ms = int((time.monotonic() - started) * 1000)
        ordered = sorted(names)
        attempts.append({"source": source, "ok": True,
                         "names": len(ordered), "ms": ms})
        if not ordered:
            ledger.append(program, "ct_subdomains",
                          "CT lookup %s via %s" % (domain, source),
                          "0 names (source empty or rate-limited)",
                          "", "FACT",
                          "rung %d/%d empty; fallback ladder continues"
                          % (rung, len(ladder)))
            continue
        rid = ledger.append(program, "ct_subdomains",
                            "CT lookup %s via %s" % (domain, source),
                            "%d unique names" % len(ordered),
                            len(ordered), "SURFACE",
                            "source=%s rung=%d/%d; %s"
                            % (source, rung, len(ladder),
                               ";".join(ordered[:12])
                               + ("…" if len(ordered) > 12 else "")))
        return util.envelope({"ok": True, "rid": rid, "count": len(ordered),
                              "names": ordered, "source": source,
                              "attempts": attempts, "ms": ms}, started)
    rid = ledger.append(program, "ct_subdomains",
                        "CT lookup %s (ladder exhausted)" % domain,
                        "all %d sources failed or empty" % len(ladder),
                        "", "FACT",
                        "attempts=%s" % ";".join(a["source"] for a in attempts))
    return util.envelope({"ok": False, "rid": rid, "names": [],
                          "attempts": attempts,
                          "error": "CT ladder exhausted (%s)"
                          % ", ".join("%s: %s" % (a["source"],
                                                 a.get("error", "empty"))
                                      for a in attempts)}, started)


# --- DNS -----------------------------------------------------------------
def _resolve(host: str) -> dict:
    """Resolve A/AAAA (stdlib) plus CNAME/MX when dnspython is present.
    No ledger, no scope — the callers own both."""
    addr_info: list[str] = []
    try:
        for info in socket.getaddrinfo(host, None):
            entry = info[4][0]
            if entry not in addr_info:
                addr_info.append(entry)
    except socket.gaierror as exc:
        return {"ok": False, "host": host, "addresses": [],
                "error": str(exc), "error_class": exc.__class__.__name__,
                "cname": None, "mx": None}
    result = {"ok": True, "host": host, "addresses": addr_info,
              "error": "", "error_class": "", "cname": None, "mx": None}
    try:  # optional depth when dnspython exists in the environment
        import dns.resolver  # type: ignore

        resolver = dns.resolver.Resolver()
        try:
            result["cname"] = str(
                resolver.resolve(host, "CNAME")[0].target).rstrip(".")
        except Exception:
            pass
        try:
            result["mx"] = [str(r.exchange).rstrip(".")
                            for r in resolver.resolve(host, "MX")]
        except Exception:
            pass
    except ImportError:
        result["note"] = "CNAME/MX require dnspython (pip install dnspython)"
    return result


def dns_resolve(program: str, host: str) -> dict:
    """Resolve A/AAAA records (stdlib) plus CNAME when dnspython is present.

    Passive resolution against the resolver, not the target's servers.
    """
    util.require_scope(program, host, active=False)
    started = time.monotonic()
    result = _resolve(host)
    ms = int((time.monotonic() - started) * 1000)
    if not result["ok"]:
        rid = ledger.append(program, "dns_resolve", "resolve %s" % host,
                            "NXDOMAIN/unresolvable (%s)"
                            % result["error_class"], "", "FACT", "")
        return util.envelope({"ok": False, "rid": rid, "host": host,
                              "addresses": [], "error": result["error"],
                              "ms": ms}, started)
    rid = ledger.append(program, "dns_resolve", "resolve %s" % host,
                        "A %s" % ",".join(result["addresses"][:6]),
                        "", "FACT",
                        "cname=%s" % result["cname"] if result["cname"] else "")
    result["rid"] = rid
    result["ms"] = ms
    return util.envelope(result, started)


def dns_resolve_batch(program: str, hosts: list[str],
                      collapse_nxdomain: bool = True) -> dict:
    """Resolve a host list with ledger-economical bookkeeping.

    Field defect (Halodoc benchmark, 2026-12-25): a 228-host DNS round
    wrote 210 identical NXDOMAIN rows — 60% of the round's record budget
    spent saying the same thing. This mode writes one record per resolved
    host (the signal) and ONE collapsed record per identical failure class
    (the noise), with the collapsed count and a bounded host sample in the
    note. Per-host truth is preserved in the return value; only the ledger
    repetition is collapsed.
    """
    ordered_hosts = list(dict.fromkeys(
        h.strip() for h in hosts if h and h.strip()))
    started = time.monotonic()
    resolved: list[dict] = []
    failed: list[tuple[str, str]] = []
    for host in ordered_hosts:
        util.require_scope(program, host, active=False)
        r = _resolve(host)
        if r["ok"]:
            rid = ledger.append(program, "dns_resolve", "resolve %s" % host,
                                "A %s" % ",".join(r["addresses"][:6]),
                                "", "FACT",
                                "cname=%s" % r["cname"] if r["cname"] else "")
            resolved.append({"host": host, "addresses": r["addresses"],
                             "cname": r["cname"], "mx": r["mx"], "rid": rid})
        else:
            failed.append((host, r["error_class"]))
    records_written = len(resolved)
    collapsed = 0
    if failed and collapse_nxdomain:
        by_class: dict[str, list[str]] = {}
        for host, err in failed:
            by_class.setdefault(err, []).append(host)
        for err, group in by_class.items():
            collapsed += len(group) - 1
            ledger.append(program, "dns_resolve",
                          "batch resolve %d hosts (%s)" % (len(group), err),
                          "NXDOMAIN/unresolvable x%d (%s)" % (len(group), err),
                          "", "FACT",
                          "collapsed=%d sample=%s"
                          % (len(group) - 1, ",".join(group[:5])))
            records_written += 1
    else:
        for host, err in failed:
            ledger.append(program, "dns_resolve", "resolve %s" % host,
                          "NXDOMAIN/unresolvable (%s)" % err, "", "FACT", "")
            records_written += 1
    ms = int((time.monotonic() - started) * 1000)
    return util.envelope({"ok": True, "hosts": len(ordered_hosts),
                          "resolved": resolved,
                          "failed": [{"host": h, "error": e}
                                     for h, e in failed],
                          "collapsed": collapsed,
                          "records_written": records_written,
                          "ms": ms}, started)
