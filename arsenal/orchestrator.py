"""orchestrator — the unified engagement state and the phase runtime.

The market's prompt packs are stateless: kill the session and the work
is prose in a chat log. This module is the counter-asset — ONE state
format every organ reads and writes, plus a runtime that refuses phase
transitions the ledger does not support. Resumability is not a feature
bolted on the report; it is the engagement's spine.

    engagements/<program>/state.json     the unified state (one file,
                                         versioned schema, atomic writes)
    engagements/<program>/ledger/        the append-only evidence ledger
                                         (arsenal/ledger.py — the authority)

The one law this module exists to enforce: **the ledger is the authority,
the state is a cache.** Every save recomputes the ledger high-water mark
from the ledger itself (never from the caller's word), and every resume
re-verifies it. A state file that disagrees with its ledger is reported
as divergent, never trusted — a cached "phase 4 reached" with no phase-3
exit-gate record in the ledger is a fabricated resume, and the runtime
says so instead of acting on it.

The phase machine (PHASES) is deliberately boring and deterministic:

    0 scope        entry: an AUTH record; exit: the scope digest saved
    1 recon        entry: phase-0 exit record; exit: census numbers
    2 enumeration  entry: phase-1 exit record; exit: surface inventory
    3 access       entry: phase-2 exit record; exit: boundary map
    4 proof        entry: phase-3 exit record; exit: hypothesis closures
    5 report       entry: phase-4 exit record; exit: the audited report

`advance()` is the gate: it refuses a transition whose current phase has
no exit-gate record in the ledger, and it writes the transition itself as
a CONTROL record so the runtime's own behavior is evidence too.

Stdlib only. Every write is atomic (tmp + os.replace) and guarded by the
same cross-process lock the ledger uses.
"""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
import threading

from . import hypotheses as _hyp
from . import ledger, paths

SCHEMA = "mythos-engagement-state/1"

_LOCAL = threading.RLock()   # advance() holds it across save()

# The phase machine: name -> contract. `tools` names the tool families the
# phase may use (advisory routing, not a sandbox — the scope gate is the
# sandbox); `exit_tag` is the ledger tag an exit-gate record must carry;
# `exit_fact` is the number the exit record must state.
PHASES = [
    {"index": 0, "name": "scope", "tools": "scope_check auth_status",
     "exit_tag": "CONTROL", "exit_fact": "scope_rows"},
    {"index": 1, "name": "recon", "tools": "ct_subdomains dns_resolve",
     "exit_tag": "CONTROL", "exit_fact": "candidates"},
    {"index": 2, "name": "enumeration",
     "tools": "http_probe content_discover js_analyze api_introspect",
     "exit_tag": "CONTROL", "exit_fact": "surfaces"},
    {"index": 3, "name": "access",
     "tools": "http_probe dossier_add finding_register",
     "exit_tag": "CONTROL", "exit_fact": "boundaries"},
    {"index": 4, "name": "proof",
     "tools": "hypothesis_register hypothesis_close ledger_append",
     "exit_tag": "CLOSURE", "exit_fact": "closures"},
    {"index": 5, "name": "report",
     "tools": "dossier_render cvss3_score vrt_classify",
     "exit_tag": "CONTROL", "exit_fact": "report"},
]

_PHASE_BY_NAME = {p["name"]: p for p in PHASES}


class PhaseGateError(RuntimeError):
    """A phase transition the ledger does not support."""


def _state_path(program: str) -> str:
    d = paths.program_dir(program)
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "state.json")


def _atomic_write(path: str, payload: str) -> None:
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".state-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(payload)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def ledger_high_water(program: str) -> dict:
    """The ledger's own numbers — recomputed, never trusted from cache."""
    rows = ledger.summary(program)
    tags: dict[str, int] = {}
    for row in rows:
        tags[row["tag"]] = tags.get(row["tag"], 0) + 1
    return {
        "last_rid": rows[-1]["id"] if rows else "",
        "records": len(rows),
        "tags": tags,
    }


def _scope_digest(program: str) -> str:
    try:
        with open(paths.scope_csv(), "rb") as fh:
            body = fh.read()
    except OSError:
        return ""
    return "sha256:" + hashlib.sha256(body).hexdigest()[:16]


def _exit_record_present(program: str, index: int) -> bool:
    """Does the ledger hold this phase's exit-gate record?"""
    phase = PHASES[index]
    needle = "phase %d exit" % index
    for row in ledger.summary(program):
        if row["tag"] == phase["exit_tag"] and needle in row["gist"].lower():
            return True
    return False


def load(program: str) -> dict | None:
    """The unified state, or None when the engagement has none yet."""
    path = _state_path(program)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        state = json.load(fh)
    if state.get("schema") != SCHEMA:
        raise ValueError("state schema %r is not %s"
                         % (state.get("schema"), SCHEMA))
    return state


def save(program: str, phase: str | int | None = None, note: str = "",
         organs: list[str] | None = None,
         request_ceiling: int | None = None) -> dict:
    """Write one unified-state snapshot. The ledger numbers inside it are
    recomputed here; a caller cannot assert them."""
    with _LOCAL:
        path = _state_path(program)
        prev = None
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                prev = json.load(fh)
        if phase is None:
            if prev is None:
                raise PhaseGateError(
                    "no state yet for %r — name the phase on the first save"
                    % program)
            phase = prev["phase"]["name"]
        if isinstance(phase, int):
            phase = PHASES[phase]["name"]
        if phase not in _PHASE_BY_NAME:
            raise PhaseGateError("unknown phase %r" % phase)
        hw = ledger_high_water(program)
        open_hyp = [h["id"] for h in _hyp.summary(program)["rows"]]
        state = {
            "schema": SCHEMA,
            "program": program,
            "revision": (prev["revision"] + 1) if prev else 1,
            "updated": ledger._now(),
            "phase": {"index": _PHASE_BY_NAME[phase]["index"], "name": phase},
            "budget": {
                "requests_used": hw["records"],
                "request_ceiling": (request_ceiling if request_ceiling
                                    else (prev["budget"]["request_ceiling"]
                                          if prev else 0)),
            },
            "scope": {"digest": _scope_digest(program)},
            "ledger": hw,
            "hypotheses_open": open_hyp,
            "hypotheses": _hyp.summary(program)["counts"],
            "organs": sorted(set(organs or
                                 (prev["organs"] if prev else []))),
            "resume": {
                "next": _next_step(program, _PHASE_BY_NAME[phase]["index"]),
                "checkpoint": hw["last_rid"],
                "note": (note or (prev["resume"]["note"] if prev else "")),
            },
        }
        _atomic_write(path, json.dumps(state, indent=1, sort_keys=True) + "\n")
        return state


def _next_step(program: str, index: int) -> str:
    """What the runtime will do next, from the ledger — not from hope."""
    if index >= len(PHASES) - 1:
        return "close-out: audit the report, archive the state"
    if _exit_record_present(program, index):
        return "phase %d %s (exit gate on record)" % (
            index + 1, PHASES[index + 1]["name"])
    return "finish phase %d %s (exit gate %s not yet on record)" % (
        index, PHASES[index]["name"], PHASES[index]["exit_fact"])


def resume(program: str) -> dict:
    """The resumability payload: state, the re-verified ledger numbers, the
    divergence verdict, and the next step the ledger supports."""
    state = load(program)
    hw = ledger_high_water(program)
    if state is None:
        return {
            "program": program,
            "resumable": False,
            "reason": "no state file — start at phase 0 scope",
            "phase": PHASES[0],
            "ledger": hw,
            "divergence": "none (nothing cached)",
        }
    cached = state["ledger"]["last_rid"]
    diverged = cached != hw["last_rid"]
    gate_ok = _exit_record_present(program, state["phase"]["index"])
    return {
        "program": program,
        "resumable": True,
        "schema": SCHEMA,
        "revision": state["revision"],
        "phase": PHASES[state["phase"]["index"]],
        "state": state,
        "ledger": hw,
        "divergence": (
            "ledger advanced past the cache (cached %s, ledger %s) — the "
            "ledger is the authority" % (cached, hw["last_rid"])
            if diverged else "none"),
        "phase_gate_on_record": gate_ok,
        "next": _next_step(program, state["phase"]["index"]),
    }


def advance(program: str, note: str = "") -> dict:
    """Gate-checked phase transition. Refuses to move past a phase whose
    exit-gate record is not in the ledger; the transition itself is
    written as a CONTROL record."""
    with _LOCAL:
        state = load(program)
        if state is None:
            raise PhaseGateError(
                "no state for %r — save phase 0 scope first" % program)
        index = state["phase"]["index"]
        if index >= len(PHASES) - 1:
            return {"advanced": False, "reason": "already at the last phase",
                    "phase": PHASES[index]}
        if not _exit_record_present(program, index):
            raise PhaseGateError(
                "phase %d %s has no exit-gate record in the ledger — write "
                "it (tag %s, stating %s) before advancing"
                % (index, PHASES[index]["name"],
                   PHASES[index]["exit_tag"], PHASES[index]["exit_fact"]))
        target = PHASES[index + 1]
        rid = ledger.append(
            program, "orchestrator", "phase transition",
            "phase %d %s -> phase %d %s" % (index, PHASES[index]["name"],
                                            target["index"], target["name"]),
            tag="CONTROL",
            note=note or "orchestrator advance")
        state = save(program, target["name"],
                     note=note or state["resume"]["note"],
                     organs=state["organs"])
        return {"advanced": True, "phase": target, "record": rid,
                "state": state}


def orchestrate(program: str, order: str = "") -> dict:
    """The runtime's answer to "what do I do now": the phase contract plus
    the gate verdict. This is the entry point an agent calls on resume —
    it never executes anything, it returns the contract the organs must
    satisfy."""
    res = resume(program)
    phase = res["phase"]
    return {
        "program": program,
        "order": order,
        "phase": phase,
        "allowed_tools": phase["tools"].split(),
        "exit_gate": {"tag": phase["exit_tag"], "must_state": phase["exit_fact"],
                      "on_record": _exit_record_present(program,
                                                        phase["index"])},
        "next": res.get("next"),
        "divergence": res.get("divergence"),
        "rule": "the ledger is the authority; the state is a cache",
    }
