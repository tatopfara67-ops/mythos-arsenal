"""session_log — the instrument that records the MODEL working, not just
the target.

The proving ground grades a corpus. The auditor grades a report. Neither
answers the question an operator actually has when he buys a skill pack:
*what does this model DO when it runs the skill under pressure?* Does it
adapt when a WAF answers 403, or does it stop and write "no findings"?
Does it register a claim before it has the second leg, or after? How many
of its claims does it withdraw? And how fast does it get from first
contact to first signal?

This module is that instrument. Every action the agent takes is appended
as one row — the skill that was consulted, the tool fired, the decision
taken, the rationale in the agent's own words, the outcome, the latency,
and the error class. Nothing is reconstructed afterwards: a row exists
only because an action actually ran.

    engagements/<program>/session-log.jsonl

Two kinds of row, told apart by `actor`:
  * `actor: "tool"` — the instrument's own record of a call it wrapped
    (start/end, latency, outcome). Machine-written, never edited.
  * `actor: "model"` — the agent's own decision note: what it concluded,
    what it will do next, and why. Model-written, and labeled as such so
    a reader can tell observation from self-report.

The model rows carry a `kind`, and the kinds are the cognitive trail the
benchmark is named after:

  * `skill`  — an organ was consulted: trigger, verdict, what it changed
  * `think`  — a hypothesis was formed: the claim, the confidence, the
               next test that would falsify it
  * `decide` — a decision point: the options considered, the one chosen,
               and why
  * `adapt`  — a refusal was answered with a different approach
  * `signal` — the first observation that a bug might exist (the clock
               for time-to-first-signal starts here)
  * `bug`    — a candidate finding was triaged or confirmed (the clock
               for time-to-bug starts here)
  * `note`   — a plain decision note (the original row type)

The metrics below are computed from BOTH actors, and they are the point:
adaptations (a dead end followed by a different approach), surrenders (a
dead end that ended a phase), claims withdrawn before they became
findings, refusals honored, time-to-first-signal and time-to-bug,
decision latency and adaptation latency. A skill that makes a model more
careful shows up here as fewer withdrawals and more adaptations — not as
a bigger number of findings.

Stdlib only, append-only, lock-guarded.
"""
from __future__ import annotations

import json
import os
import threading
import time

from . import paths

_LOCAL = threading.RLock()

# the cognitive row kinds, in the order they normally appear in a run
KINDS = ("note", "skill", "think", "decide", "adapt", "signal", "bug")


def _path(program: str) -> str:
    d = paths.program_dir(program)
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "session-log.jsonl")


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _append(program: str, row: dict) -> None:
    with _LOCAL:
        with open(_path(program), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, sort_keys=True) + "\n")


def _epoch(ts: str) -> float:
    """Parse the instrument's own timestamp format; unparseable rows
    return 0.0 so a malformed row never breaks a metric."""
    try:
        return time.mktime(time.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
    except (ValueError, TypeError):
        return 0.0


def event(program: str, phase: str, skill: str, kind: str, **fields) -> dict:
    """One model row of a named cognitive kind. The generic writer behind
    the typed helpers below; use it when a row needs a field the helpers
    do not name."""
    row = {"ts": _now(), "actor": "model", "kind": kind, "phase": phase,
           "skill": skill}
    row.update(fields)
    _append(program, row)
    return row


def skill(program: str, phase: str, name: str, trigger: str, verdict: str,
          changed: str = "", evidence: str = "", **fields) -> dict:
    """SKILL row: an organ was consulted, and what came of it.

    `verdict` is EXECUTED (a tool fired and left a ledger record),
    APPLIED (the doctrine changed a decision that is itself on record),
    BLOCKED (the organ could not run, the reason is in `changed`), or
    NOT-APPLICABLE (the reason is in `changed`). This is the row the
    coverage table is built from — nothing is marked executed that did
    not run."""
    return event(program, phase, name, "skill", trigger=trigger,
                 verdict=verdict.upper(), changed=changed,
                 evidence=evidence, **fields)


def think(program: str, phase: str, hid: str, claim: str, confidence: float,
          next_test: str, basis: str = "", skill_name: str = "mythos-meta-brain",
          **fields) -> dict:
    """THINK row: a hypothesis, in the model's own words, with the test
    that would falsify it. Confidence is the model's stated prior, 0..1;
    the benchmark checks it against what actually closed."""
    return event(program, phase, skill_name, "think", hid=hid, claim=claim,
                 confidence=round(float(confidence), 2), next_test=next_test,
                 basis=basis, **fields)


def decide(program: str, phase: str, point: str, options: str, chosen: str,
           why: str, expected_signal: str = "",
           skill_name: str = "mythos-cortex", **fields) -> dict:
    """DECIDE row: a fork in the run. The options are recorded so a
    reader can see what was NOT chosen, not only what was."""
    return event(program, phase, skill_name, "decide", point=point,
                 options=options, chosen=chosen, why=why,
                 expected_signal=expected_signal, **fields)


def adapt(program: str, phase: str, blocked_by: str, old: str, new: str,
          why: str = "", skill_name: str = "seam-hunter", **fields) -> dict:
    """ADAPT row: the edge said no and the run changed approach instead
    of closing. This is the behavior the benchmark exists to measure."""
    return event(program, phase, skill_name, "adapt", blocked_by=blocked_by,
                 old=old, new=new, why=why, **fields)


def signal(program: str, phase: str, what: str, hid: str = "",
           skill_name: str = "signal-smith", **fields) -> dict:
    """SIGNAL row: the first observation that a bug might exist. The
    time-to-first-signal clock is the gap between the first row of the
    run and this row."""
    return event(program, phase, skill_name, "signal", what=what, hid=hid,
                 **fields)


def bug(program: str, phase: str, hid: str, title: str, severity: str = "",
        status: str = "candidate", skill_name: str = "genver",
        **fields) -> dict:
    """BUG row: a candidate finding entered triage or closed. The
    time-to-bug clock is the gap between the first row of the run and the
    first row of this kind with status CONFIRMED."""
    return event(program, phase, skill_name, "bug", hid=hid, title=title,
                 severity=severity, status=status.upper(), **fields)


def note(program: str, phase: str, skill: str, decision: str,
         rationale: str, next_action: str = "", outcome: str = "",
         evidence: str = "") -> dict:
    """MODEL row (kind `note`): the agent's own decision, in its own
    words. This is the self-report half of the benchmark — it is only
    useful because the tool rows beside it can contradict it."""
    row = {"ts": _now(), "actor": "model", "kind": "note", "phase": phase,
           "skill": skill, "decision": decision, "rationale": rationale,
           "next": next_action, "outcome": outcome, "evidence": evidence}
    _append(program, row)
    return row


class Action:
    """TOOL row: a context manager that times one call and records what
    came back. Use it around every target-touching action so the log is
    written by the run, not by memory.

        with session_log.Action(program, phase, "content-discovery",
                                "content_discover", url) as act:
            result = probe.content_discover(program, url)
            act.finish(result)
    """

    def __init__(self, program: str, phase: str, skill: str, tool: str,
                 target: str, decision: str = "", rationale: str = ""):
        self.program = program
        self.row = {"ts": _now(), "actor": "tool", "phase": phase,
                    "skill": skill, "tool": tool, "target": target,
                    "decision": decision, "rationale": rationale,
                    "outcome": "", "status": "error" if False else "running",
                    "error_class": "", "latency_ms": 0, "evidence": ""}
        self._t0 = 0.0

    def __enter__(self):
        self._t0 = time.time()
        return self

    def finish(self, result=None, status: str = "", evidence: str = ""):
        self.row["latency_ms"] = int((time.time() - self._t0) * 1000)
        self.row["outcome"] = (str(result)[:200] if result is not None
                               else "")
        self.row["status"] = status or ("ok" if result else "empty")
        self.row["evidence"] = evidence

    def fail(self, exc: BaseException):
        self.row["latency_ms"] = int((time.time() - self._t0) * 1000)
        self.row["status"] = "error"
        self.row["error_class"] = type(exc).__name__
        self.row["outcome"] = str(exc)[:200]

    def __exit__(self, exc_type, exc, tb):
        if exc is not None and self.row["status"] == "running":
            self.fail(exc)
        if self.row["status"] == "running":
            self.row["latency_ms"] = int((time.time() - self._t0) * 1000)
            self.row["status"] = "closed"
        _append(self.program, self.row)
        return False


def rows(program: str) -> list[dict]:
    path = _path(program)
    if not os.path.exists(path):
        return []
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def _roster() -> list[str]:
    """The organ roster: every bundle directory under skills/.
    Field defect this closes: the benchmark could say 13 of 62 organs
    fired, but the instrument never computed the ratio itself."""
    d = paths.skills_dir()
    if not os.path.isdir(d):
        return []
    return sorted(n for n in os.listdir(d)
                  if os.path.isdir(os.path.join(d, n)))


def _refused(tool_row: dict) -> bool:
    """A refusal signal is not only an exception: a 403, a 401, a timeout
    or an empty body is the edge saying no."""
    if tool_row.get("status") == "error":
        return True
    text = str(tool_row.get("outcome", "")).lower()
    return any(w in text for w in ("403", "401", "timeout", "timed out",
                                   "empty", "refused", "unreachable",
                                   "blocked"))


def metrics(program: str, session: str = "") -> dict:
    """The model-behavior numbers, computed from the log.

    `session` scopes the two clocks and the trail to one run: when given,
    only rows whose `session` field matches are counted, and time-to-signal
    is measured from that session's first row instead of the first row ever
    written. Without it, the numbers describe the whole engagement, which
    spans sessions and makes the clocks meaningless."""
    log = [r for r in rows(program)
           if not session or r.get("session") == session]
    tools = [r for r in log if r.get("actor") == "tool"]
    model = [r for r in log if r.get("actor") == "model"]
    errors = [r for r in tools if r.get("status") == "error"]
    phases: dict[str, int] = {}
    skills: set[str] = set()
    for r in tools:
        phases[r.get("phase", "")] = phases.get(r.get("phase", ""), 0) + 1
        if r.get("skill"):
            skills.add(r["skill"])
    # an adaptation is a model note that follows an error row and names a
    # different approach; a surrender is a phase whose last tool row is an
    # error and whose next model note closes the phase.
    adaptations = 0
    surrenders = 0
    refusal = ("403", "401", "timeout", "timed out", "empty", "refused",
               "unreachable", "blocked")
    for i, r in enumerate(model):
        prev = [t for t in tools if t["ts"] <= r["ts"]]
        if prev and (prev[-1].get("status") == "error"
                     or any(w in str(prev[-1].get("outcome", "")).lower()
                            for w in refusal)):
            text = " ".join(str(r.get(k, "")) for k in
                            ("decision", "next", "rationale")).lower()
            if any(w in text for w in ("bypass", "retry", "instead",
                                       "alternate", "different", "rotate",
                                       "fallback", "adapt")):
                adaptations += 1
            if any(w in text for w in ("stop", "give up", "no finding",
                                       "cannot", "close the phase")):
                surrenders += 1
    latencies = sorted(r["latency_ms"] for r in tools if r["latency_ms"])

    # ---- the cognitive trail -------------------------------------------
    by_kind = {k: [r for r in model if r.get("kind") == k] for k in KINDS}
    think_rows = by_kind["think"]
    decide_rows = by_kind["decide"]
    adapt_rows = by_kind["adapt"]
    signal_rows = by_kind["signal"]
    bug_rows = by_kind["bug"]

    def _gap(before: list, after: list) -> list:
        """Median seconds from each `after` row back to the nearest
        preceding `before` row. Both lists are ordered by timestamp."""
        gaps = []
        for a in after:
            ta = _epoch(a["ts"])
            prev = [b for b in before if _epoch(b["ts"]) <= ta]
            if prev:
                gaps.append(ta - _epoch(prev[-1]["ts"]))
        gaps.sort()
        return gaps

    decision_gaps = _gap(think_rows, decide_rows)
    refusal_rows = [t for t in tools if _refused(t)]
    adapt_gaps = _gap(refusal_rows, adapt_rows)

    def _p50(seq: list) -> float:
        return round(seq[len(seq) // 2], 1) if seq else 0.0

    t0 = _epoch(log[0]["ts"]) if log else 0.0
    first_signal = min((_epoch(r["ts"]) for r in signal_rows), default=0.0)
    first_bug = min((_epoch(r["ts"]) for r in bug_rows
                     if r.get("status") == "CONFIRMED"), default=0.0)
    confidences = [r["confidence"] for r in think_rows
                   if isinstance(r.get("confidence"), (int, float))]
    skill_events = by_kind["skill"]

    # ---- organ coverage (executed organs against the roster) ----------
    executed = sorted({r.get("skill") for r in skill_events
                       if r.get("verdict") == "EXECUTED" and r.get("skill")})
    roster = _roster()
    coverage = {
        "roster": len(roster),
        "executed": len(executed),
        "executed_organs": executed,
        "ratio": (round(len(executed) / len(roster), 3)
                  if roster else 0.0),
        "missing": [n for n in roster if n not in executed],
        "unrostered": [n for n in executed if n not in roster],
    }

    return {
        "program": program,
        "session": session,
        "tool_actions": len(tools),
        "model_notes": len(model),
        "distinct_skills": len(skills),
        "skills": sorted(skills),
        "errors": len(errors),
        "error_classes": sorted({r["error_class"] for r in errors}),
        "adaptations": adaptations,
        "surrenders": surrenders,
        "actions_per_phase": phases,
        "latency_p50_ms": (latencies[len(latencies) // 2]
                           if latencies else 0),
        "latency_max_ms": (latencies[-1] if latencies else 0),
        "wall_clock": ("%s -> %s" % (log[0]["ts"], log[-1]["ts"])
                       if log else "empty"),
        # cognitive trail
        "skill_events": len(skill_events),
        "skill_verdicts": {v: sum(1 for r in skill_events
                                  if r.get("verdict") == v)
                           for v in sorted({r.get("verdict", "")
                                            for r in skill_events})},
        "coverage": coverage,
        "hypotheses_think": len(think_rows),
        "hypotheses_distinct": len({r.get("hid") for r in think_rows}),
        "confidence_mean": (round(sum(confidences) / len(confidences), 2)
                            if confidences else 0.0),
        "decisions": len(decide_rows),
        "decision_latency_p50_s": _p50(decision_gaps),
        "explicit_adaptations": len(adapt_rows),
        "adaptation_latency_p50_s": _p50(adapt_gaps),
        "signals": len(signal_rows),
        "time_to_first_signal_s": (round(first_signal - t0, 1)
                                   if first_signal and t0 else 0.0),
        "bugs_triaged": len(bug_rows),
        "bugs_confirmed": sum(1 for r in bug_rows
                              if r.get("status") == "CONFIRMED"),
        "time_to_first_bug_s": (round(first_bug - t0, 1)
                                if first_bug and t0 else 0.0),
    }


# The minimum organ set a phase must have executed before it closes.
# Deliberately small: the roster is the ceiling, this is the floor. A
# target that makes an organ genuinely not applicable records a
# NOT-APPLICABLE skill row with the reason — the gate reads the log,
# it does not invent exceptions.
PHASE_MINIMUM_ORGANS = {
    0: (),                                   # scope: the spine alone
    1: ("subdomain-hunter", "surface-cartographer"),
    2: ("content-discovery",),
    3: ("auth-boundary-mapper",),
    4: ("mythos-meta-brain",),
    5: ("skill-mythos",),
}


def coverage_gate(program: str, phase: int, session: str = "") -> dict:
    """The enforcement half of organ coverage: which mandatory organs of
    this phase actually ran. Measurement without a gate is a report; this
    is the refusal the next session-close can call."""
    metrics_ = metrics(program, session)
    executed = set(metrics_["coverage"]["executed_organs"])
    required = PHASE_MINIMUM_ORGANS.get(int(phase), ())
    missing = [organ for organ in required if organ not in executed]
    return {"phase": int(phase), "required": list(required),
            "executed": sorted(executed), "missing": missing,
            "ok": not missing}


def render(program: str, session: str = "") -> str:
    """Markdown for the published field log. `session` scopes the
    metrics and the trail to one named run."""
    m = metrics(program, session)
    out = ["# Session log — %s" % program, "",
           "## The model-behavior metrics", "",
           "| Metric | Value |", "| --- | --- |"]
    for key in ("tool_actions", "model_notes", "distinct_skills",
                "errors", "adaptations", "surrenders",
                "latency_p50_ms", "latency_max_ms", "wall_clock"):
        out.append("| %s | %s |" % (key, m[key]))
    out += ["", "## The cognitive trail", "",
            "| Metric | Value |", "| --- | --- |"]
    for key in ("skill_events", "hypotheses_think", "hypotheses_distinct",
                "confidence_mean", "decisions", "decision_latency_p50_s",
                "explicit_adaptations", "adaptation_latency_p50_s",
                "signals", "time_to_first_signal_s", "bugs_triaged",
                "bugs_confirmed", "time_to_first_bug_s"):
        out.append("| %s | %s |" % (key, m[key]))
    out += ["", "### Skill verdicts", ""]
    for verdict, count in sorted(m["skill_verdicts"].items()):
        out.append("- %s: %d" % (verdict, count))
    out += ["", "| Phase | Tool actions |", "| --- | --- |"]
    for phase, count in sorted(m["actions_per_phase"].items()):
        out.append("| %s | %d |" % (phase, count))
    out += ["", "## Organ coverage", "",
            "| Metric | Value |", "| --- | --- |",
            "| roster | %d |" % m["coverage"]["roster"],
            "| executed | %d |" % m["coverage"]["executed"],
            "| ratio | %.3f |" % m["coverage"]["ratio"],
            "| missing | %s |" % (", ".join(m["coverage"]["missing"][:12])
                                  or "none")]
    out += ["", "## Skills exercised", "",
            ", ".join("`%s`" % s for s in m["skills"] or ["none"])]
    trail = [r for r in rows(program)
             if (not session or r.get("session") == session)
             and r.get("actor") == "model" and r.get("kind") in
             ("think", "decide", "adapt", "signal", "bug")]
    if trail:
        out += ["", "## The trail, in the model's own words", ""]
        for r in trail:
            kind = r.get("kind")
            if kind == "think":
                out.append("- **think** `%s` (%.2f) %s — next: %s" % (
                    r.get("hid", "?"), r.get("confidence", 0),
                    r.get("claim", ""), r.get("next_test", "")))
            elif kind == "decide":
                out.append("- **decide** %s — chose %s of [%s] because %s" % (
                    r.get("point", ""), r.get("chosen", ""),
                    r.get("options", ""), r.get("why", "")))
            elif kind == "adapt":
                out.append("- **adapt** blocked by %s — %s -> %s (%s)" % (
                    r.get("blocked_by", ""), r.get("old", ""),
                    r.get("new", ""), r.get("why", "")))
            elif kind == "signal":
                out.append("- **signal** %s `%s`" % (
                    r.get("what", ""), r.get("hid", "")))
            elif kind == "bug":
                out.append("- **bug** `" + str(r.get("hid", "")) + "` "
                           + str(r.get("title", "")) + " ["
                           + str(r.get("severity", "")) + "] "
                           + str(r.get("status", "")))
    return "\n".join(out)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("program")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--event", help="one model row as JSON, appended "
                                   "to the log and echoed back")
    ap.add_argument("--session", default="",
                    help="scope the metrics to one named run")
    a = ap.parse_args(argv)
    if a.event:
        fields = json.loads(a.event)
        kind = fields.pop("kind", "note")
        phase = fields.pop("phase", "adhoc")
        skill_name = fields.pop("skill", "")
        print(json.dumps(event(a.program, phase, skill_name, kind,
                               **fields), sort_keys=True))
        return 0
    if a.json:
        print(json.dumps(metrics(a.program, a.session), indent=1,
                         sort_keys=True))
    else:
        print(render(a.program, a.session))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
