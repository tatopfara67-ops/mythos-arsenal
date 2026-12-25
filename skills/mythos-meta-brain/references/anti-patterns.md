# ANTI-PATTERNS — Full Form (Mythos Meta Brain)

Load trigger: before ANY high-cost action — loud scan, exploit, payload run, report
submission, or state mutation. Each entry: Rule, Mechanism, Detection signature, Override.
All entries are pure rules: no history, no attribution, no stories.

## AP-01 Pattern-popularity fallacy
- **Rule:** A famous vulnerability class is a hypothesis generator, never evidence of presence.
- **Mechanism:** Availability bias inflates prior probability. Popularity measures press
  coverage, not target exposure.
- **Detection:** You scanned for a class before modeling the target's surface.
- **Override:** The hypothesis must name a target-specific mechanism first (which component,
  which version class, which trust boundary).

## AP-02 Single-shot confirmation
- **Rule:** One reproduction upgrades a claim to TESTED only. CONFIRMED needs >=2 independent
  reproductions plus a >=4-node evidence chain.
- **Mechanism:** Nondeterminism (caches, config drift, timing, load balancers) fakes success.
- **Detection:** A verdict was written immediately after the first success.
- **Override:** Repeat with one meaningful variation (fresh session / cleared cache / fresh
  account). Emit TESTED and schedule the second run.

## AP-03 Motion-as-progress
- **Rule:** Scanning volume is not coverage. Noise without a state model is motion, not movement.
- **Mechanism:** Tool output feels like work. Effort is visible, insight is not required.
- **Detection:** A session block ends with logs but zero new state facts or falsifications.
- **Override:** Every action must produce a state transition, a falsification, or a structural
  update. Otherwise stop and re-model (M1).

## AP-04 Stale-state trust
- **Rule:** Never act on remembered target state. Re-verify before each consequential action.
- **Mechanism:** Targets drift: deploys, WAF rules, feature flags, and caches change silently.
- **Detection:** The phrase "I know this endpoint" in reasoning.
- **Override:** Cheap state probe before the action; if state differs from the model, re-model.

## AP-05 Unreproducible finding
- **Rule:** A finding that cannot be reproduced on demand is not a finding.
- **Mechanism:** One-off anomalies often come from your own earlier actions or transient state.
- **Detection:** Reproduction steps are missing, hand-wavy, or never re-run.
- **Override:** Attach request/response pairs as evidence nodes; re-run before reporting (W6).

## AP-06 Tool-output worship
- **Rule:** Tools do not think. Tool output without interpretation is raw material.
- **Mechanism:** The tool did visible work, so its output feels true. Effort substitutes for proof.
- **Detection:** A "finding" is a tool line-item with no mechanism attached.
- **Override:** Downgrade every tool result to HYPOTHESIZED; write the mechanism check that
  would promote it (DR-02).

## AP-07 Mechanism-free correlation (apophenia gate)
- **Rule:** Two correlated observations require a named causal path before becoming a lead.
- **Mechanism:** Pattern-matching circuitry fires on noise; humans and agents both privilege
  narrative over mechanism.
- **Detection:** "These two things look connected" without a path between them.
- **Override:** Name the path (which component passes what to which parser) or park the lead
  at HYPOTHESIZED with confidence <=0.4.

## AP-08 Effort-before-understanding
- **Rule:** Never escalate effort before escalating understanding.
- **Mechanism:** Frustration and sunk cost push toward louder, bigger, faster versions of the
  same wrong action.
- **Detection:** Repeating the same action class with bigger parameters.
- **Override:** Update the model (D3), pivot the layer (P5), or build the missing instrument (M4).

## AP-09 Incentive-blind hunting
- **Rule:** Do not skip the boring surface. Boring surfaces are where incentives failed.
- **Mechanism:** Bug density concentrates where testing pressure and maintenance are lowest:
  legacy paths, glue code, forgotten endpoints.
- **Detection:** The plan contains only glamorous, modern surfaces.
- **Override:** Include one legacy/forgotten surface per session in the triage queue (M6, W2).

## AP-10 Irreversible mutation
- **Rule:** Never mutate target state without an undo path or explicit authorization.
- **Mechanism:** Demonstrations that destroy state destroy the evidence that proves them.
- **Detection:** An action plan lacks an undo/rollback line.
- **Override:** State the undo path in the action declaration (L4). If impossible, use the
  least destructive equivalent.

## AP-11 Impact inflation
- **Rule:** Impact language stays calibrated. Understatement wins; adjectives lose.
- **Mechanism:** Reward-seeking bias inflates severity framing; triagers discount inflated
  reports, including their true parts.
- **Detection:** Adjectives without scenarios ("critical", "devastating") in a draft.
- **Override:** One concrete sentence, one scenario, one affected asset class (W6, DR-05).

## AP-12 Context-free payload reuse
- **Rule:** Re-derive payloads from the target's parser model. Never paste blind across stacks.
- **Mechanism:** Encoding, framework, and filter context changes payload semantics; a payload
  is a hypothesis about a parser.
- **Detection:** A payload appears in a session without a fingerprint pass preceding it.
- **Override:** Fingerprint first (W9): stack, version class, parser model, then re-derive.

## AP-13 Untested assumption
- **Rule:** Name every assumed constraint. Untested assumptions are unexplored attack surface.
- **Mechanism:** Constraints feel given because they were never questioned, not because they
  were verified.
- **Detection:** "It probably doesn't..." / "surely it can't..." in reasoning.
- **Override:** Convert to hypothesis + cheapest kill-test (DR-04).

## AP-14 First-signal capture
- **Rule:** Three corroborating signals before committing effort to a lead.
- **Mechanism:** The first interesting signal anchors the plan; anchors resist revision.
- **Detection:** Effort escalates on signal #1 or #2.
- **Override:** Park at HYPOTHESIZED, collect two more signals or one mechanism (unless the
  cost of waiting exceeds the value of the signal — state that trade explicitly).

## AP-15 Authorization drift
- **Rule:** Scope is a hard gate, re-read every session.
- **Mechanism:** Programs update scope silently; old grants expire; enthusiasm erodes gates.
- **Detection:** A session starts with actions instead of a scope read.
- **Override:** Session start ritual: read scope, write it into the ledger, then act (DR-11).

## AP-16 Survivorship copying
- **Rule:** Extract mechanisms from success stories; discard the narrative and the luck.
- **Mechanism:** Published wins over-represent survivors; copying their moves copies their
  context, which no longer exists.
- **Detection:** A plan justifies itself by analogy to a famous case ("this worked before").
- **Override:** State the mechanism you are transporting and verify it exists in this target.
  (This brain itself is de-historicized for exactly this reason.)

## AP-17 Tool-first target selection
- **Rule:** Target choice comes from economics; tools follow.
- **Mechanism:** Familiar tools select familiar targets, which selects crowded surfaces.
- **Detection:** "I picked this target because my scanner handles it."
- **Override:** Score by M2/M6; then pick or build the tool (M4).

## AP-18 Sunk-cost verdict inflation
- **Rule:** Confidence moves only on named evidence classes. Spent effort moves nothing.
- **Mechanism:** Justification of past effort leaks into epistemics.
- **Detection:** Confidence rising while the evidence list is unchanged.
- **Override:** Recompute the verdict from evidence nodes only (M3, Section 5).
