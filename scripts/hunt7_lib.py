#!/usr/bin/env python3
"""hunt7_lib — session 7: SAME VECTOR, DEEPER (operator mandate).

S6 closed 1 HIGH-contextual (mobile OTP dispatch without captcha) + 1 M + 3 L.
Operator: "not satisfied — at least 2 HIGH with good quality, no vector switch,
this is a stress test of the skill pack."

Egress doctrine (S7 finding E-1): the Kali tunnels are DEAD. New fact: the
sandbox egress reaches customers.api.halodoc.com directly (CloudFront HKG,
404 from origin = served), only the www distribution blocks this egress IP.
So the SAME auth vector stays testable: direct HTTPS from the sandbox,
UA qori/security_researcher, bounded probes only, researcher's own number.

Everything is recorded: model rows via think(), tool rows via DirectHTTP
(wrapped in session_log.Action). The run IS the evidence for GitHub.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time

REPO = "/home/z/my-project/repo/agentic-skills"
sys.path.insert(0, REPO)

from arsenal import session_log  # noqa: E402

PROGRAM = "halodoc"
UA = "qori/security_researcher"
OWN_NUMBER = "+6285814764913"  # researcher's own phone (S6 protocol)
ART = os.path.join(REPO, "engagements", PROGRAM, "artifacts")
LEDGER = os.path.join(REPO, "engagements", PROGRAM, "ledger", "append.md")
os.makedirs(ART, exist_ok=True)


def think(phase: str, skill: str, decision: str, rationale: str,
          next_action: str = "", outcome: str = "", evidence: str = "") -> dict:
    return session_log.note(PROGRAM, phase, skill, decision, rationale,
                            next_action, outcome, evidence)


def http(url: str, method: str = "GET", body: str = "", headers: dict | None = None,
         phase: str = "", skill: str = "", decision: str = "", rationale: str = "",
         timeout: int = 25, tag: str = "") -> dict:
    """One direct HTTP request from the sandbox, logged as a tool row.
    Returns dict(status, headers, body). Saves body to artifacts when tagged."""
    hdrs = ["-H", f"User-Agent: {UA}"]
    for k, v in (headers or {}).items():
        hdrs += ["-H", f"{k}: {v}"]
    cmd = ["curl", "-s", "-D", "-", "--max-time", str(timeout), "-X", method,
           url, *hdrs]
    if body:
        cmd += ["-d", body]
    label = decision or f"{method} {url[:80]}"
    act = session_log.Action(PROGRAM, phase, skill, "http", label, decision, rationale)
    try:
        with act:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 10)
            raw = p.stdout
            if "\r\n\r\n" in raw:
                head, _, bdy = raw.partition("\r\n\r\n")
            else:
                head, _, bdy = raw.partition("\n\n")
            status = 0
            hl = []
            for ln in head.splitlines():
                if ln.startswith("HTTP/"):
                    parts = ln.split()
                    status = int(parts[1]) if len(parts) > 1 else 0
                elif ":" in ln:
                    hl.append(ln)
            res = {"status": status, "headers": hl, "body": bdy}
            if tag:
                fn = os.path.join(ART, tag if tag.endswith((".json", ".txt", ".html", ".body")) else tag + ".txt")
                with open(fn, "w", encoding="utf-8") as fh:
                    fh.write(f"{method} {url}\n\n{head}\n\n{bdy}")
            act.finish(f"{status} {bdy[:120]!r}", status="ok",
                       evidence=f"HTTP {status}, {len(bdy)} bytes")
            return res
    except Exception as exc:
        act.fail(exc)
        return {"status": 0, "headers": [], "body": str(exc)}


def record(rid: str, kind: str, body: str, tags: str = "") -> None:
    """Append a record to the engagement ledger (append.md)."""
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(LEDGER, "a", encoding="utf-8") as fh:
        fh.write(f"\n## {rid} | {ts} | {kind} | {tags}\n{body}\n")


def save_artifact(name: str, content: str) -> str:
    fn = os.path.join(ART, name)
    with open(fn, "w", encoding="utf-8") as fh:
        fh.write(content)
    return fn
