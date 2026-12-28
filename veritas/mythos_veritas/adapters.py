"""Transcript adapters (v0.2) - real captures in, chain skeletons out.

The curl adapter parses a shell transcript of the shape:

    $ curl -sS 'http://127.0.0.1:3101/search?q=%3Ch1%3Evx%3C/h1%3E'
    HTTP/1.1 200 OK
    <html>... body ...</html>
    $ curl -sS 'http://127.0.0.1:3101/api/notes?id=7'
    HTTP/1.1 200 OK
    {"note": "..."}

Every line starting with "$ curl" opens a new capture: the command
line itself is the request artifact, everything up to the next "$ curl"
(or EOF) is the response artifact. Both are digest-sealed with
computed sha256 values - the adapter never carries a hand-typed
digest.

The adapter's honesty rule: it produces a verdict="suspected"
SKELETON and nothing more. Turning a captured request/response pair
into a CONFIRMED finding requires the discipline the gate enforces
(invariant, falsification attempt, reproductions) - an adapter that
confects verdicts would be a hallucination machine with a curl
facade. state_before / state_after are left ABSENT on purpose: the
verifier treats slot presence as a gate concern, and the gate's
advisory names every missing slot on the path to CONFIRMED.

Burp XML and ZAP export adapters are deliberately NOT shipped yet:
their export formats vary by product version and the v0.2 contract is
byte-honest parsing or nothing (see ROADMAP.md - the rows stay open
with reasons, not promises).
"""
from __future__ import annotations

import datetime
import re

from .verify import sha256_of

_CURL_LINE = re.compile(r"^\$\s+curl\b")


def _seal(raw: str, tool: str, at: str) -> dict:
    return {"raw": raw, "sha256": sha256_of(raw),
            "tool": tool, "captured_at": at}


def parse_curl_transcript(text: str) -> list:
    """Split a curl transcript into (request, response) capture pairs."""
    captures = []
    current = None
    for line in text.splitlines():
        if _CURL_LINE.match(line):
            if current is not None:
                captures.append(current)
            current = {"request": line.strip(),
                       "response_lines": []}
        elif current is not None:
            current["response_lines"].append(line)
    if current is not None:
        captures.append(current)
    out = []
    for capture in captures:
        response = "\n".join(capture["response_lines"]).strip("\n")
        out.append((capture["request"], response))
    return out


def chain_from_curl_transcript(text: str, target_name: str,
                               hypothesis: str,
                               chain_id: str = "",
                               environment: str = "",
                               authorization_basis: str = "") -> dict:
    """Build a verdict="suspected" chain skeleton from the FIRST
    capture in a curl transcript (multi-capture transcripts: call once
    per capture and carry your own chain ids - one chain is one
    hypothesis, not one transcript)."""
    captures = parse_curl_transcript(text)
    if not captures:
        raise ValueError(
            "transcript carries no '$ curl' capture lines - the adapter "
            "parses shell transcripts, not prose")
    request, response = captures[0]
    if not response.strip():
        raise ValueError(
            "capture has a request but no response text - an unanswered "
            "request is not evidence")
    if not (hypothesis or "").strip():
        raise ValueError(
            "hypothesis required - even a suspected finding needs one "
            "(the gate enforces the same law)")
    now = datetime.datetime.now(datetime.timezone.utc) \
                  .strftime("%Y-%m-%dT%H:%M:%SZ")
    digest8 = sha256_of(request + "\n" + response)[:8]
    chain = {
        "schema_version": "0.1",
        "chain_id": chain_id or "MV-CURL-%s" % digest8,
        "adapter": "curl-transcript/0.2",
        "target": {
            "name": target_name,
            "environment": environment,
            "authorization_basis": authorization_basis,
        },
        "hypothesis": hypothesis.strip(),
        "evidence": {
            "request": _seal(request, "curl", now),
            "response": _seal(response, "curl", now),
        },
        "verdict": "suspected",
        "created_at": now,
    }
    # the un-captured slots stay ABSENT by design: the verifier skips
    # absent slots (presence is a gate concern) and the gate's advisory
    # names each one on the path to CONFIRMED
    return chain
