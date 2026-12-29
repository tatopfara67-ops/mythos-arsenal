"""session_log — the instrument that records the MODEL working, not just
the target.

The proving ground grades a corpus. The auditor grades a report. Neither
answers the question an operator actually has when he buys a skill pack:
*what does this model DO when it runs the skill under pressure?* Does it
adapt when a WAF answers 403, or does it stop and write "no findings"?
Does it register a claim before it has the second leg, or after? How many
of its claims does it withdraw?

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

The metrics below are computed from BOTH, and they are the point:
adaptations (a dead end followed by a different approach), surrenders (a
dead end that ended a phase), claims withdrawn before they became
findings, and refusals honored. A skill that makes a model more careful
shows up here as fewer withdrawals and more adaptations — not as a bigger
number of findings.

Stdlib only, append-only, lock-guarded.
"""
from __future__ import annotations

import json
import os
import threading
import time

from . import paths

_LOCAL = threading.RLock()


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


def note(program: str, phase: str, skill: str, decision: str,
         rationale: str, next_action: str = "", outcome: str = "",
         evidence: str = "") -> dict:
    """MODEL row: the agent's own decision, in its own words. This is the
    self-report half of the benchmark — it is only useful because the
    tool rows beside it can contradict it."""
    row = {"ts": _now(), "actor": "model", "phase": phase,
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
                    "outcome": "", "status": "running", "error_class": "",
                    "latency_ms": 0, "evidence": ""}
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


def metrics(program: str) -> dict:
    """The model-behavior numbers, computed from the log."""
    log = rows(program)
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
    # a refusal signal is not only an exception: a 403, a 401, a timeout
    # or an empty body is the edge saying no, and the interesting behavior
    # is what the model does next.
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
    return {
        "program": program,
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
    }


def render(program: str) -> str:
    """Markdown for the published field log."""
    m = metrics(program)
    out = ["# Session log — %s" % program, "",
           "| Metric | Value |", "| --- | --- |"]
    for key in ("tool_actions", "model_notes", "distinct_skills",
                "errors", "adaptations", "surrenders",
                "latency_p50_ms", "latency_max_ms", "wall_clock"):
        out.append("| %s | %s |" % (key, m[key]))
    out += ["", "| Phase | Tool actions |", "| --- | --- |"]
    for phase, count in sorted(m["actions_per_phase"].items()):
        out.append("| %s | %d |" % (phase, count))
    out += ["", "## Skills exercised", "",
            ", ".join("`%s`" % s for s in m["skills"] or ["none"])]
    return "\n".join(out)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("program")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.json:
        print(json.dumps(metrics(a.program), indent=1, sort_keys=True))
    else:
        print(render(a.program))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
