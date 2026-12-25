# DECISION HEURISTICS (Mythos Meta Brain)

Load trigger: before triage, prioritization, or report scoring. Pure procedure.

## 1. Triage calculus — worked micro-example

score = (impact x reachability) / (effort x detection_risk), each factor 1-5.

| Surface | impact | reach | effort | detection | score | verdict |
|---|---|---|---|---|---|---|
| Legacy export endpoint (auth'd, boring) | 4 | 4 | 2 | 1 | 8.0 | work first |
| New SSO flow (shiny) | 4 | 3 | 4 | 3 | 1.0 | queue |
| Internal API mirror (forgotten) | 5 | 2 | 3 | 1 | 3.3 | queue |

Rules:
- Justify every factor in one line. A factor without justification is ASSUMED (AP-13).
- Recompute after every new fact; a changed factor re-orders the queue immediately.
- Kill-list entries carry one-line reasons; re-entry requires a new fact (M2).

## 2. Epistemic ladder — evidence classes

| Level | Requires | Moves on |
|---|---|---|
| ASSUMED | nothing | naming a mechanism |
| HYPOTHESIZED | mechanism named | one execution with the predicted signal |
| TESTED | 1 execution + signal | 2nd independent execution, same signal |
| REPRODUCED | 2 independent executions | >=4-node chain + stability across environment variation |
| CONFIRMED | chain + stability | nothing higher; report-gate eligible |

Independent = different session/cache/account context, not identical replay.
Environment variation examples: fresh session, cleared cache, fresh account, cold start.

## 3. Signal quotient (AP-14 operationalized)

- Commit effort to a lead only at: >=3 corroborating signals, OR 1 signal + 1 named
  mechanism, OR an explicit statement that waiting costs more than the signal is worth.
- Signals are observations with node IDs. Vibes are not signals.

## 4. Effort ladder — cheapest falsification first (W3 operationalized)

Order every hypothesis's tests by cost:
1. static read (docs, code, prior graph nodes)
2. unauthenticated probe (no state change)
3. authenticated probe (no state change)
4. differential pair (two contexts, one variable)
5. state-mutating test (undo path required, AP-10)
6. full exploit (report-gate eligible only)

Never skip rungs: a hypothesis killed at rung 1-3 saves the cost of 4-6.
Exception: when rung N's result is meaningless without rung N-1's state, say so and jump
with the reason logged.

## 5. Noise budget

- Before a state model exists (M1 drill incomplete): max 3 loud actions per session.
- After the model exists: loud actions must each map to a transition being tested.
- Exceeding the budget triggers P2 (pivot) — automatically.

## 6. Session ledger — format contract

Emitted at session end (SKILL.md Section 7), exactly:

```
# META BRAIN SESSION LEDGER
## Verdicts
| # | Hypothesis | Verdict | Evidence nodes | Kill-test status |
## Graph updates
- nodes added: N (sources: ...) - edges added: N
## Pivots
| from | to | trigger (P1-P4) | falsifying node |
## Next session
- top surface: ... - open hypotheses: ... - scheduled kill-tests: ...
```

Verdict vocabulary: CONFIRMED / REPRODUCED / TESTED / SUSPECTED / DISPROVEN.
Any hypothesis row with verdict TESTED or SUSPECTED must carry "Kill-test pending: ...".

## 7. Pivot triggers (recap from SKILL.md 3.3)

- P1: 3 consecutive falsified hypotheses on the current frame.
- P2: 45 minutes / one block without new state information (noise budget exceeded).
- P3: evidence contradicts the model — model is wrong, evidence is not.
- P4: marginal return of current surface < adjacent surface.

Pivot the LAYER, not the tool (P5): endpoint surface -> application logic -> trust boundary
-> ecosystem economics. Log the falsifying node with the pivot (P6).

## 8. Report-readiness gate (W6 + Section 5 contracts)

A finding may enter a report only when ALL hold:
1. One-sentence impact with a concrete scenario (not adjectives).
2. Reproduction steps re-run at least twice from clean state.
3. Verdict CONFIRMED (chain >=4 nodes, stability shown).
4. Fingerprint pass exists for the affected surface (W9).
5. Scope covers the finding (AP-15).
6. Anti-pattern scan of the draft finds no AP-11 lines.

Fail any → back to lab with the named gap. Rejection returns the finding to the queue,
never to the trash.
