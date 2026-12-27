# ANTI-PATTERNS — Expanded Scar Rules

Runtime self-check table. Consult before and after every test cycle.
Each entry: Rule, Mechanism, Detection signature, Override. All entries are pure rules:
no history, no attribution, no stories.

## AP-01 Pattern-popularity fallacy
- Rule: a famous vulnerability class is a hypothesis generator, never evidence of presence.
- Mechanism: availability bias inflates prior probability; popularity measures press
  coverage, not target exposure.
- Detection: you scanned for a class before modeling the target's surface.
- Override: the hypothesis must name a target-specific mechanism first (which component,
  which version class, which trust boundary).

## AP-02 Single-shot confirmation
- Rule: one reproduction upgrades a claim to TESTED only; CONFIRMED needs ≥2 independent
  reproductions plus a complete evidence chain.
- Mechanism: nondeterminism (caches, config drift, timing, load balancers) fakes success.
- Detection: a verdict was written immediately after the first success.
- Override: repeat with one meaningful variation (fresh session / cleared cache / fresh
  account), then tag.

## AP-03 Motion-as-progress
- Rule: scanning volume is not coverage; noise without a state model is motion, not movement.
- Mechanism: tool output feels like work; effort is visible, insight is not required.
- Detection: a session block ends with logs but zero new state facts or falsifications.
- Override: every action must produce a state transition, a falsification, or a structural
  update; otherwise stop and re-model (MM-1).

## AP-04 Stale-state trust
- Rule: never act on remembered target state; re-verify before each consequential action.
- Mechanism: targets drift — deploys, WAF rules, feature flags, caches change silently.
- Detection: the phrase "I know this endpoint" in reasoning.
- Override: cheap state probe before the action; if state differs from the model, re-model.

## AP-05 Unreproducible finding
- Rule: a finding that cannot be reproduced on demand is not a finding.
- Mechanism: one-off anomalies often come from your own earlier actions or transient state.
- Detection: reproduction steps are missing, hand-wavy, or never re-run.
- Override: attach request/response pairs as evidence nodes; re-run before reporting (W12).

## AP-06 Tool-output worship
- Rule: tools do not think; tool output without interpretation is raw material.
- Mechanism: the tool did visible work, so its output feels true — effort substitutes for proof.
- Detection: a "finding" is a tool line-item with no mechanism attached.
- Override: downgrade every tool result to SUSPECTED; write the mechanism check that
  would promote it.

## AP-07 Mechanism-free correlation (apophenia gate)
- Rule: two correlated observations require a named causal path before becoming a lead.
- Mechanism: pattern-matching circuitry fires on noise; agents privilege narrative over mechanism.
- Detection: "these two things look connected" without a path between them.
- Override: name the path (which component passes what to which parser) or park the lead
  at SUSPECTED with low confidence.

## AP-08 Effort-before-understanding
- Rule: never escalate effort before escalating understanding.
- Mechanism: frustration and sunk cost push toward louder, bigger, faster versions of the
  same wrong action.
- Detection: repeating the same action class with bigger parameters.
- Override: update the model (D3), pivot the layer (P1), or build the missing instrument (MM-4).

## AP-09 Incentive-blind hunting
- Rule: do not skip the boring surface; boring surfaces are where incentives failed.
- Mechanism: bug density concentrates where testing pressure and maintenance are lowest —
  legacy paths, glue code, forgotten endpoints.
- Detection: the plan contains only glamorous, modern surfaces.
- Override: include one legacy/forgotten surface per session in the triage queue (MM-6, W7).

## AP-10 Irreversible mutation
- Rule: never mutate target state without an undo path or explicit authorization.
- Mechanism: demonstrations that destroy state destroy the evidence that proves them.
- Detection: an action plan lacks an undo/rollback line.
- Override: state the undo path in the action declaration; if impossible, use the least
  destructive equivalent.

## AP-11 Impact inflation
- Rule: impact language stays calibrated; understatement wins, adjectives lose.
- Mechanism: reward-seeking bias inflates severity framing; triagers discount inflated
  reports, including their true parts.
- Detection: adjectives without scenarios ("critical", "devastating") in a draft.
- Override: one concrete sentence, one scenario, one affected asset class (W12).

## AP-12 Context-free payload reuse
- Rule: re-derive payloads from the target's parser model; never paste blind across stacks.
- Mechanism: encoding, framework, and filter context change payload semantics; a payload
  is a hypothesis about a parser.
- Detection: a payload appears in a session without a fingerprint pass preceding it.
- Override: fingerprint first (W5) — stack, version class, parser model — then re-derive.

## AP-13 Untested assumption
- Rule: name every assumed constraint; untested assumptions are unexplored attack surface.
- Mechanism: constraints feel given because they were never questioned, not because they
  were verified.
- Detection: "it probably doesn't..." / "surely it can't..." in reasoning.
- Override: convert to hypothesis + cheapest kill-test.

## AP-14 First-signal capture
- Rule: three corroborating signals before committing effort to a lead.
- Mechanism: the first interesting signal anchors the plan; anchors resist revision.
- Detection: effort escalates on signal #1 or #2.
- Override: park at SUSPECTED, collect two more signals or one mechanism — unless the
  cost of waiting exceeds the value of the signal; state that trade explicitly.

## AP-15 Authorization drift
- Rule: scope is a hard gate; re-read it every session.
- Mechanism: programs update scope silently; old grants expire; enthusiasm erodes gates.
- Detection: a session starts with actions instead of a scope read.
- Override: session start ritual — read scope, write it into the ledger, then act.

## AP-16 Survivorship copying
- Rule: extract mechanisms from success stories; discard the narrative and the luck.
- Mechanism: published wins over-represent survivors; copying their moves copies their
  context, which no longer exists.
- Detection: a plan justifies itself by analogy to a famous case ("this worked before").
- Override: state the mechanism being transported and verify it exists in this target.
  (This kernel itself is de-historicized for exactly this reason.)

## AP-17 Tool-first target selection
- Rule: target choice comes from economics; tools follow.
- Mechanism: familiar tools select familiar targets, which selects crowded surfaces.
- Detection: "I picked this target because my scanner handles it."
- Override: score by MM-2/MM-6; then pick or build the tool (MM-4).

## AP-18 Sunk-cost verdict inflation
- Rule: confidence moves only on named evidence classes; spent effort moves nothing.
- Mechanism: justification of past effort leaks into epistemics.
- Detection: confidence rising while the evidence list is unchanged.
- Override: recompute the verdict from evidence nodes only (MM-3, §6).
