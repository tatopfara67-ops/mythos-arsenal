"""Canonical serialization - the byte-stability rule (v0.2).

A signature is only meaningful over bytes that both sides derive
identically. JSON objects arrive with arbitrary key order, arbitrary
whitespace, and float spellings that vary by producer. This module
defines THE canonical form of any JSON-able object used by veritas:

  - keys sorted (UTF-16 code-unit order, per JSON spec sort_keys)
  - no insignificant whitespace: separators (",", ":")
  - non-ASCII escaped (ensure_ascii) - the bytes are pure ASCII
  - NaN / Infinity rejected outright (allow_nan=False) - they have no
    stable cross-producer spelling
  - floats: Python's shortest-roundtrip repr, as json.dumps emits them.
    Cross-language caveat, stated on record: chains SHOULD carry
    timestamps as strings and counters as integers; a float in a chain
    is legal but its canonical bytes are defined as what these flags
    emit, and producers in other languages must match that rule.

Every digest veritas seals and every signature veritas takes is over
canonical_bytes(document), never over the file as it sits on disk.
"""
from __future__ import annotations

import hashlib
import json


def canonical_bytes(obj) -> bytes:
    """The canonical byte form of a JSON-able object."""
    return json.dumps(
        obj,
        sort_keys=True,
        ensure_ascii=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("ascii")


def canonical_digest(obj) -> str:
    """sha256 over the canonical bytes - the digest signatures seal."""
    return hashlib.sha256(canonical_bytes(obj)).hexdigest()
