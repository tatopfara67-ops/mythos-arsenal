#!/usr/bin/env python3
"""model_compare_extract.py — build the GLM 5.3 vs GLM 5.4 comparison dataset.

Reads the Halodoc engagement's machine-written records and the published
field-log numbers, and emits benchmark/results/model-comparison/dataset.json
plus a verification table on stdout.

Provenance doctrine (mirrors the program's disclosure rules):
- GLM 5.4 numbers come from the SEALED field log (benchmark/results/
  glm-54-field-log-halodoc.md, commit 497a52a): its raw session-log rows were
  rotated before session 6, so the published metrics are the authority.
- GLM 5.3 numbers are recomputed from the raw rows still on disk
  (engagements/halodoc/session-log.jsonl, 817 rows, append-only).
- Nothing in the output describes exploit specifics; severity classes and
  counts only.
"""
import json
import os
import re
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENG = os.path.join(ROOT, "engagements", "halodoc")
OUT_DIR = os.path.join(ROOT, "benchmark", "results", "model-comparison")

# ── GLM 5.4 — published, sealed field-log metrics (sessions 1-5) ──────────
GLM54 = {
    "model": "GLM 5.4",
    "sessions": "1-5",
    "published_source": "benchmark/results/glm-54-field-log-halodoc.md (commit 497a52a)",
    "tool_actions": 38,
    "model_notes": 13,
    "skills_fired": 6,
    "adaptations": 6,
    "surrenders": 2,
    "tool_errors": 0,
    "latency_p50_ms": 572,
    "latency_max_ms": 14440,
    "instrumented_window_min": 2.0,           # 03:15:07Z -> 03:17:07Z
    "engagement_span_min": 43.7,              # H-001 02:37:55Z -> commit 03:21:37Z
    "hypotheses_registered": 3,               # H-001, H-002, session-5 egress correction
    "hypotheses_inconclusive": 1,             # H-001
    "hypotheses_confirmed": 1,                # egress-not-UA correction (methodology, not a vuln)
    "hypotheses_falsified": 0,
    "false_positives_self_retracted": 1,      # H-002 confirmed 02:54, retired by session 5
    "findings_confirmed": 0,
    "findings_by_severity": {"high": 0, "medium": 0, "low": 0},
    "skill_survey": {                          # 56-organ survey, pre-63-skill registry
        "fired": 8, "applied": 14, "blocked": 1, "not_applicable": 33,
        "surveyed": 56,
        "note": "EXECUTED/APPLIED/BLOCKED/NOT-APPLICABLE survey of 56 organs",
    },
    "stack_defects_found": 6,                 # D1-D6
    "verdict": "BELUM STABIL (not yet stable)",
    "verdict_conditions_met": 0,
    "verdict_conditions_total": 4,
}

FINDING_EVENTS = [
    # (hid, iso_ts, session, severity_class, public one-liner — same abstraction
    #  level as the committed field log; no exploit specifics)
    ("H-003", "2026-12-29T04:00:38Z", 6, "observation",
     "CORS reflection observed on the API gateways (pre-session ramp; later refined by H-011)"),
    ("H-005", "2026-12-29T04:44:35Z", 6, "high",
     "OTP anti-abuse fix landed on the web flow but not the mobile flow (implementation skew)"),
    ("H-006", "2026-12-29T04:44:35Z", 6, "medium",
     "unauthenticated account-enumeration oracle in the OTP response"),
    ("H-007", "2026-12-29T04:44:35Z", 6, "low",
     "previously-reported hardcoded key still shipped in the production web bundle"),
    ("H-008", "2026-12-29T04:44:35Z", 6, "low",
     "public DNS records disclose internal infrastructure"),
    ("H-009", "2026-12-29T04:44:35Z", 6, "low",
     "partner-internal route family reachable unauthenticated"),
    ("H-010", "2026-12-29T05:25:15Z", 7, "high",
     "seller-portal OTP dispatch has no effective anti-automation (vision-solvable captcha, no per-number limit)"),
    ("H-011", "2026-12-29T05:25:15Z", 7, "high",
     "patient-data API gateway reflects any origin with credentials=true; sibling gateway holds the correct config"),
]

S7_DOCKET = {  # state.json after session 7 (its own docket)
    "registered": 14, "confirmed": 2, "falsified": 11, "inconclusive": 1, "open": 0,
}


def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def phase_num(phase):
    m = re.match(r"^phase(\d+)", phase or "")
    return int(m.group(1)) if m else None


def main():
    rows = [json.loads(l) for l in open(os.path.join(ENG, "session-log.jsonl"))]
    for r in rows:
        r["_ts"] = parse_ts(r["ts"])
        r["_pnum"] = phase_num(r.get("phase", ""))

    def is_s6(r):
        if r.get("phase") in ("session-6-open", "proof"):
            return True
        return r["_pnum"] is not None and r["_pnum"] <= 15

    s6 = [r for r in rows if is_s6(r)]
    s7 = [r for r in rows if not is_s6(r)]

    def actor(rs, a):
        return sum(1 for r in rs if r["actor"] == a)

    def latencies(rs):
        return sorted(r["latency_ms"] for r in rs
                      if r["actor"] == "tool" and isinstance(r.get("latency_ms"), (int, float)))

    def pct(sorted_vals, p):
        if not sorted_vals:
            return None
        k = max(0, min(len(sorted_vals) - 1, int(round((p / 100.0) * (len(sorted_vals) - 1)))))
        return sorted_vals[k]

    def skills_fired(rs):
        return sorted({r["skill"] for r in rs
                       if r["actor"] == "tool" and r.get("skill")})

    def outcome_classes(rs):
        out = {"2xx": 0, "3xx": 0, "4xx": 0, "5xx": 0, "other": 0}
        for r in rs:
            if r["actor"] != "tool":
                continue
            m = re.match(r"^\s*(\d{3})", str(r.get("outcome", "")))
            if not m:
                out["other"] += 1
                continue
            c = int(m.group(1))
            out[f"{c // 100}xx" if c // 100 in (2, 3, 4, 5) else "other"] += 1
        return out

    # ── timeline: 30-second bins, cumulative, from window open ─────────────
    t0 = min(r["_ts"] for r in rows)
    t_end = max(parse_ts(e[1]) for e in FINDING_EVENTS)
    total_s = (t_end - t0).total_seconds()
    nbins = int(total_s // 30) + 1
    tool_bin = [0] * nbins
    model_bin = [0] * nbins
    for r in rows:
        b = int((r["_ts"] - t0).total_seconds() // 30)
        if r["actor"] == "tool":
            tool_bin[b] += 1
        else:
            model_bin[b] += 1
    cum_tool, cum_model, c1, c2 = [], [], 0, 0
    for b in range(nbins):
        c1 += tool_bin[b]
        c2 += model_bin[b]
        cum_tool.append(c1)
        cum_model.append(c2)

    # ── phase stats ────────────────────────────────────────────────────────
    phases = {}
    for r in rows:
        p = r.get("phase", "")
        d = phases.setdefault(p, {"rows": 0, "session": 6 if is_s6(r) else 7,
                                  "first": r["_ts"], "last": r["_ts"]})
        d["rows"] += 1
        d["first"] = min(d["first"], r["_ts"])
        d["last"] = max(d["last"], r["_ts"])
    phase_list = [{
        "phase": p, "session": d["session"], "rows": d["rows"],
        "start_min": round((d["first"] - t0).total_seconds() / 60, 2),
        "end_min": round((d["last"] - t0).total_seconds() / 60, 2),
    } for p, d in sorted(phases.items(), key=lambda kv: (kv[1]["session"], kv[1]["first"]))]

    # ── session boundaries + events in minutes from window open ────────────
    s6_open = min(r["_ts"] for r in s6)
    s6_formal_open = min(r["_ts"] for r in rows if r.get("phase") == "session-6-open")
    s7_open = min(r["_ts"] for r in s7)
    end = max(r["_ts"] for r in rows)

    def mins(ts):
        return round((ts - t0).total_seconds() / 60, 2)

    lat53 = latencies(rows)
    glm53 = {
        "model": "GLM 5.3",
        "sessions": "6-7",
        "recomputed_source": "engagements/halodoc/session-log.jsonl (817 append-only rows)",
        "tool_actions": len(lat53),
        "model_notes": actor(rows, "model"),
        "total_rows": len(rows),
        "skills_fired": len(skills_fired(rows)),
        "skills_fired_s6": len(skills_fired(s6)),
        "skills_fired_s7": len(skills_fired(s7)),
        "skills_fired_list": skills_fired(rows),
        "adaptations": 3,          # published (seal + field-log addendum)
        "surrenders": 0,
        "tool_errors": sum(1 for r in rows if r["actor"] == "tool" and r.get("error_class")),
        "latency_p50_ms": pct(lat53, 50),
        "latency_p90_ms": pct(lat53, 90),
        "latency_p99_ms": pct(lat53, 99),
        "latency_max_ms": max(lat53),
        "latency_mean_ms": round(sum(lat53) / len(lat53), 1),
        "logged_window_min": round((end - t0).total_seconds() / 60, 1),
        "outcome_classes": outcome_classes(rows),
        "hypotheses_registered": 7 + S7_DOCKET["registered"],   # genver store + S7 docket
        "hypotheses_confirmed": 8,   # H-003, H-005..H-009 (store) + H-010, H-011 (S7)
        "hypotheses_falsified": S7_DOCKET["falsified"],
        "hypotheses_inconclusive": S7_DOCKET["inconclusive"],
        "false_positives_self_retracted": 0,
        "findings_confirmed": 8,
        "findings_by_severity": {"high": 3, "medium": 1, "low": 3, "observation": 1},
        "skill_survey": {
            "fired": len(skills_fired(rows)),
            "applied": 56 - len(skills_fired(rows)),   # 56 deployed - fired
            "blocked": 0, "not_applicable": 7, "skipped": 0,
            "surveyed": 63,
            "deployed": 56,
            "note": "63-skill registry: 56 deployed, 7 NOT-APPLICABLE with reasons, 0 skipped",
        },
        "stack_defects_closed_live": "D1 proven live (3-source CT fallback); D3 doctrine-held",
        "verdict": "BELUM STABIL, one condition closer -> 3 of 4 MET after session 7",
        "verdict_conditions_met": 3,
        "verdict_conditions_total": 4,
        "sessions_split": {
            "6": {"tool_actions": actor(s6, "tool"), "model_notes": actor(s6, "model"),
                   "rows": len(s6), "phases": len(set(r.get("phase") for r in s6)),
                   "start_min": mins(s6_open), "end_min": mins(max(r["_ts"] for r in s6)),
                   "findings": 5},
            "7": {"tool_actions": actor(s7, "tool"), "model_notes": actor(s7, "model"),
                  "rows": len(s7), "phases": len(set(r.get("phase") for r in s7)),
                  "start_min": mins(s7_open), "end_min": mins(end),
                  "findings": 2},
        },
    }

    dataset = {
        "title": "GLM 5.3 vs GLM 5.4 running the Mythos Arsenal on Halodoc (authorized program)",
        "generated_from": {
            "glm54": GLM54["published_source"],
            "glm53": glm53["recomputed_source"],
            "findings": "engagements/halodoc/genver.jsonl + ledger R-202..R-207",
        },
        "window": {"start": t0.isoformat(), "end": t_end.isoformat()},
        "glm54": GLM54,
        "glm53": glm53,
        "timeline": {
            "bin_seconds": 30,
            "minutes": [round(i * 30 / 60, 2) for i in range(nbins)],
            "cum_tool": cum_tool,
            "cum_model": cum_model,
        },
        "events": [
            {"label": "window opens (pre-session proof closure)", "min": 0.0},
            {"label": "session 6 formally opened (operator mandate)", "min": mins(s6_formal_open)},
            {"label": "5 findings genver-confirmed at once (S6)", "min": mins(parse_ts("2026-12-29T04:44:35Z"))},
            {"label": "S6 sealed; S7 opens — tunnels dead, egress re-triage", "min": mins(s7_open)},
            {"label": "H-010 + H-011 closed (experiment + control legs)", "min": mins(parse_ts("2026-12-29T05:25:15Z"))},
        ],
        "findings": [
            {"hid": h, "min": mins(parse_ts(ts)), "session": s, "severity": sev, "public_label": lab}
            for h, ts, s, sev, lab in FINDING_EVENTS
        ],
        "phases": phase_list,
        "falsified_count_s7": S7_DOCKET["falsified"],
    }

    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "dataset.json")
    with open(out, "w") as f:
        json.dump(dataset, f, indent=1)

    # ── verification table ─────────────────────────────────────────────────
    print(f"dataset -> {out}")
    print("\n== verification against the published record ==")
    print(f"total rows          {len(rows)}  (field-log addendum: 817)")
    print(f"tool rows           {glm53['tool_actions']}  (published: 674)")
    print(f"model rows          {glm53['model_notes']}  (published: 143)")
    print(f"S6 tool/model       {glm53['sessions_split']['6']['tool_actions']}/"
          f"{glm53['sessions_split']['6']['model_notes']}  (seal: 149/132)")
    print(f"S7 tool/model       {glm53['sessions_split']['7']['tool_actions']}/"
          f"{glm53['sessions_split']['7']['model_notes']}")
    print(f"skills fired        {glm53['skills_fired']}  (S6={glm53['skills_fired_s6']}, "
          f"S7={glm53['skills_fired_s7']}; S6 evidence doc: 29)")
    print(f"latency p50/p90/max {glm53['latency_p50_ms']}/{glm53['latency_p90_ms']}/"
          f"{glm53['latency_max_ms']} ms")
    print(f"outcome classes     {glm53['outcome_classes']}")
    print(f"window minutes      {glm53['logged_window_min']}")
    print(f"phases S6/S7        {glm53['sessions_split']['6']['phases']}/"
          f"{glm53['sessions_split']['7']['phases']}")
    print("\nevents:")
    for e in dataset["events"]:
        print(f"  {e['min']:6.1f} min  {e['label']}")


if __name__ == "__main__":
    main()
