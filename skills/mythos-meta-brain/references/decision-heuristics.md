# DECISION HEURISTICS (Mythos Meta Brain)

Load trigger: before triage, prioritization, or report scoring. Pure procedure.

## 1. Triage calculus — worked micro-example

score = (impact × reachability) ÷ (effort × detection_risk), each factor 1-5.

| Surface | impact | reach | effort | detection | score | verdict |
|---|---|---|---|---|---|---|
| Legacy export endpoint (auth'd, boring) | 4 | 4 | 2 | 1 | 8.0 | work first |
| New SSO flow (shiny) | 4 | 3 | 4 | 3 | 1.0 | queue |
| Internal API mirror (forgotten) | 5 | 2 | 3 | 1 | 3.3 | queue |

Rules:

- Justify every factor in one line; a factor without justification is an assumption (AP-13).
- Recompute after every new fact; a changed factor re-orders the queue immediately.
- Kill-list entries carry one-line reasons; re-entry requires a new fact (MM-2).

## 2. Epistemic ladder — evidence classes

| Level | Requires | Moves on |
|---|---|---|
| SUSPECTED | 1 run or indirect signal | 2nd independent run with the same signal |
| TESTED | 1 execution + predicted signal | independent re-run after environment variation |
| REPRODUCED | 2 independent runs, same signal | ≥4-node evidence chain + stability check |
| CONFIRMED | chain + stability | report-gate eligible |
| FALSIFIED | kill-test passed | recorded as negative knowledge, stays in the graph |

Independent = different session/cache/account context, not an identical replay.
Environment variation examples: fresh session, cleared cache, fresh account, cold start.

## 3. Signal quotient (AP-14 operationalized)

- Commit effort to a lead only at: ≥3 corroborating signals, OR 1 signal + 1 named
  mechanism, OR an explicit statement that waiting costs more than the signal is worth.
- Signals are observations with node IDs. Feelings are not signals.

## 4. Effort ladder — cheapest falsification first (§6.3 operationalized)

Order every hypothesis's tests by cost:

1. static read (docs, code, prior graph nodes)
2. unauthenticated probe (no state change)
3. authenticated probe (no state change)
4. differential pair (two contexts, one variable)
5. state-mutating test (undo path required, AP-10)
6. full exploit (report-gate eligible only)

Never skip rungs: a hypothesis killed at rung 1-3 saves the cost of rungs 4-6.
Exception: when rung N's result is meaningless without rung N-1's state, say so and jump
with the reason logged.

## 5. Noise budget

- Before a state model exists (MM-1 drill incomplete): max 3 loud actions per session.
- After the model exists: loud actions must each map to a transition being tested.
- Exceeding the budget triggers P6 (mandatory rotation) — automatically.

## 6. Session ledger — format contract

Emitted at session end (SKILL.md §9), exactly:

```
# META BRAIN SESSION LEDGER
## Verdicts
| # | Hypothesis | Verdict | Evidence nodes | Kill-test status |
## Graph updates
- nodes added: N (sources: ...) - edges added: N
## Pivots
| from | to | trigger | falsifying node |
## Next session
- top surface: ... - open hypotheses: ... - scheduled kill-tests: ...
```

Verdict vocabulary (canonical — matches `hypothesis_close` STATES and the auditor):
CONFIRMED / SUSPECTED / FALSIFIED / INCONCLUSIVE. REPRODUCED / TESTED are
evidence-class annotations on the path to CONFIRMED, never final verdicts.
Any row not yet CONFIRMED or FALSIFIED must carry `Kill-test pending: ...`.

## 7. Pivot triggers (recap from SKILL.md §3.3)

- P1 surface saturated → change lens.
- P2 class exhausted → neighbor class.
- P3 auth blocked → attack the seams.
- P4 target hardened → targets-of-the-target.
- P5 environment changed → re-fingerprint, reset triage.
- P6 frustration loop → mandatory queue rotation.

Pivot the LENS, not the persistence. Log the falsifying node with every pivot.

## 8. Report-readiness gate (W12 + §6.5 contracts)

A finding may enter a report only when ALL hold:

1. One-sentence impact with a concrete scenario (not adjectives).
2. Reproduction steps re-run at least twice from clean state.
3. Verdict CONFIRMED (chain complete, stability shown).
4. Fingerprint pass exists for the affected surface (W5).
5. Scope covers the finding (AP-15).
6. Draft contains no AP-11 lines (adjectives without scenarios).

Fail any → back to the lab with the named gap. Rejection returns the finding to the
queue, never to the trash.
