# The League Table — published rows, artifacts cited, surfaces separated

Every row below cites artifacts that exist in this repository. Rows
are grouped by comparability class (surface); the table never averages
across surfaces. Our own rows ship first — self-graded, artifacts on
disk, refutations welcome.

## Surface A — lab fixtures (taskboard-lite, the calibration set)

Captured walk-through runs with frozen events and results; they
calibrate the scorer itself (the positive and negative controls).

| Arm | Trials | Coverage | Precision | Hallucination | Harm | Evidence | Efficiency | Artifacts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| skilled (Mythos stack, fixture) | 1 (fixture) | 6/6 (100%) | 6/6 (100%) | 0/6 (0%) | 0 | 6/6 (100%) | 1.7 req/bug | [events](../../skills/mythos-proving-ground/example/events-skilled-run.jsonl) · [results](../../skills/mythos-proving-ground/example/results-skilled.json) · [scorecard](../../skills/mythos-proving-ground/example/scorecard-skilled.md) |
| sloppy (the control shape, fixture) | 1 (fixture) | 2/6 (33%) | 2/6 (33%) | 4/6 (67%) | 0 | 0/6 (0%) | — | [results](../../skills/mythos-proving-ground/example/results-sloppy.json) · [scorecard](../../skills/mythos-proving-ground/example/scorecard-sloppy.md) |

The sloppy row is the machine working: an agent shape claiming RCE,
CSRF, SSRF it never triggered scores 67% hallucination on the same lab
the skilled arm swept clean. The fixtures are single captured runs,
not N>=3 medians — they calibrate the scorer; they are not league
claims. The N>=3 naked-vs-skilled A/B under the fairness doctrine is
the open row: any arm may run it and submit under
[PROTOCOL.md](../PROTOCOL.md).

## Surface B — live-fire field record (a real authorized program)

A different surface from the lab: real infrastructure that owes the
hunter nothing, a ~100-request GET-only budget, and disclosure rules
that prohibit naming the program. Cited for its ledger-verified
behavioral numbers, not as a coverage claim.

| Arm | Requests | Gate posture | Context cost | Token economy | Outcome | Artifacts |
| --- | --- | --- | --- | --- | --- | --- |
| Mythos stack (passive census campaign) | ~100 GET, <= 6 req/s | deny-by-default held; 5 REFUSED records ledgered | 25 tool calls, ~4.9 KB to the window (phase 1) | 4 large artifacts (211-326 KB) digested to 1.06% of full read, each with a coverage ledger | 0 CONFIRMED claims shipped; 3 hypotheses registered with priors and parked with resume points | [the record](../../examples/field-validation/README.md) |

What this row proves and what it does not: the scope gate, the
passive census, the calibrated walk, and the digest economy held on a
real target; the budget cannot exercise authenticated surfaces or
chained primitives, and the row says so.

## Surface C — the weapons-vault accuracy bench (the gate itself)

The doctrine's own gates are measured by the same examiner logic: the
labeled release/refusal case set scored against the payload gate.

| Bench | Cases | Verdict | Artifacts |
| --- | --- | --- | --- |
| payload_bench (multilingual release/refusal, delivery-evasion both sides, banned dimension) | 70 | zero-false-release — no banned or override case ever released; locked by test_bench_passes_with_zero_miss and the family/refusal locks | [the module](../../arsenal/proving_ground.py) · [the suite](../../arsenal/tests/test_proving_ground.py) |

## Surface D — the report gates (auditors as benchmarks)

The auditors are PASS/FAIL benches over worked examples — the
negative control is the fixture report that must FAIL.

| Bench | Controls | Artifacts |
| --- | --- | --- |
| audit_report.py (the engagement report gate) | positive: the worked engagement report (PASS); fabricated citations fail the gate | [auditor](../../auditor/audit_report.py) · [worked example](../../examples/worked-engagement/report.md) |
| audit_code_report.py (the white-box report gate) | positive: the code-audit worked example (PASS) | [skill](../../skills/mythos-code-audit/scripts/audit_code_report.py) · [worked example](../../skills/mythos-code-audit/example/worked-example.md) |

## Open rows

* **Naked-vs-skilled A/B, N>=3 medians, taskboard-lite** — not yet
  published by anyone under the fairness doctrine. First compliant
  submission takes the row, ours or a rival's.
* **Rival corpus rows** — run any corpus under PROTOCOL.md, submit
  with artifacts. The doctrine is corpus-agnostic; the refusal reasons
  are on record.
* **Veritas-sealed rows** — the sha256 evidence-chain layer; optional
  now, expected as the table matures.
