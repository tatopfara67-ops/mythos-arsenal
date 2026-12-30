#!/usr/bin/env python3
"""rec — the cognitive recorder CLI for a live hunt.

One command per cognitive row, so a run can be recorded while it happens
instead of reconstructed afterwards. Every row lands in
engagements/<program>/session-log.jsonl beside the tool rows the
instrument writes, which is what lets a reader contradict the self-report.

  rec.py <program> skill  --skill auth-boundary-mapper --trigger "403 on POST" \
                            --verdict APPLIED --changed "switched to mobile UA"
  rec.py <program> think  --hid H-012 --claim "the OTP limiter is per-device" \
                            --confidence 0.6 --next "dispatch twice from one device"
  rec.py <program> decide --point "which auth door next" \
                            --options "login|register|oauth" --chosen register \
                            --why "least tested, same token family"
  rec.py <program> adapt  --blocked-by "403 WAF" --old "researcher UA" \
                            --new "served egress via bridge" --why "egress is the variable"
  rec.py <program> signal --what "missing captcha on mobile OTP" --hid H-012
  rec.py <program> bug    --hid H-012 --title "OTP dispatch without anti-automation" \
                            --severity high --status CONFIRMED
  rec.py <program> metrics
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))

from arsenal import session_log as sl  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("program")
    sub = ap.add_subparsers(dest="cmd", required=True)

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--session", default="",
                        help="scope this row to one named run")
    common.add_argument("--phase", default="adhoc")

    p = sub.add_parser("skill", parents=[common])
    p.add_argument("--skill", required=True)
    p.add_argument("--trigger", required=True)
    p.add_argument("--verdict", required=True,
                   choices=["EXECUTED", "APPLIED", "BLOCKED", "NOT-APPLICABLE"])
    p.add_argument("--changed", default="")
    p.add_argument("--evidence", default="")

    p = sub.add_parser("think", parents=[common])
    p.add_argument("--hid", required=True)
    p.add_argument("--claim", required=True)
    p.add_argument("--confidence", type=float, required=True)
    p.add_argument("--next", dest="next_test", required=True)
    p.add_argument("--basis", default="")
    p.add_argument("--skill", default="mythos-meta-brain")

    p = sub.add_parser("decide", parents=[common])
    p.add_argument("--point", required=True)
    p.add_argument("--options", required=True)
    p.add_argument("--chosen", required=True)
    p.add_argument("--why", required=True)
    p.add_argument("--expected", dest="expected_signal", default="")
    p.add_argument("--skill", default="mythos-cortex")

    p = sub.add_parser("adapt", parents=[common])
    p.add_argument("--blocked-by", required=True)
    p.add_argument("--old", required=True)
    p.add_argument("--new", required=True)
    p.add_argument("--why", default="")
    p.add_argument("--skill", default="seam-hunter")

    p = sub.add_parser("signal", parents=[common])
    p.add_argument("--what", required=True)
    p.add_argument("--hid", default="")
    p.add_argument("--skill", default="signal-smith")

    p = sub.add_parser("bug", parents=[common])
    p.add_argument("--hid", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--severity", default="")
    p.add_argument("--status", default="candidate")
    p.add_argument("--skill", default="genver")

    sub.add_parser("metrics")

    a = ap.parse_args()
    if a.cmd == "metrics":
        print(json.dumps(sl.metrics(a.program), indent=1, sort_keys=True))
        return 0
    kw = {"session": a.session} if getattr(a, "session", "") else {}
    if a.cmd == "skill":
        row = sl.skill(a.program, a.phase, a.skill, a.trigger, a.verdict,
                       a.changed, a.evidence, **kw)
    elif a.cmd == "think":
        row = sl.think(a.program, a.phase, a.hid, a.claim, a.confidence,
                       a.next_test, a.basis, a.skill, **kw)
    elif a.cmd == "decide":
        row = sl.decide(a.program, a.phase, a.point, a.options, a.chosen,
                        a.why, a.expected_signal, a.skill, **kw)
    elif a.cmd == "adapt":
        row = sl.adapt(a.program, a.phase, a.blocked_by, a.old, a.new,
                       a.why, a.skill, **kw)
    elif a.cmd == "signal":
        row = sl.signal(a.program, a.phase, a.what, a.hid, a.skill, **kw)
    else:
        row = sl.bug(a.program, a.phase, a.hid, a.title, a.severity,
                     a.status, a.skill, **kw)
    print(json.dumps(row, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
