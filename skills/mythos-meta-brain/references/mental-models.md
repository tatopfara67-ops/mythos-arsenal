# MENTAL MODELS — Operational Drills (Mythos Meta Brain)

Load trigger: before attack-surface modeling, chain design, or when stuck. Each model:
Definition, Apply, Avoid, Graph linkage. Pure procedure; no narrative.

## MM-1 — First-Principles State Machine
- Definition: a system is a set of states, transitions between them, trust boundaries
  guarding transitions, and invariants that must hold in every state. An attack is a
  legal input sequence that forces an illegal transition or violates an invariant.
- Apply (drill):
  1. Enumerate ≥5 states of the core object lifecycle (created, verified, active,
     suspended, transferred, deleted).
  2. Enumerate ≥3 trust boundaries (anon/user/admin, tenant A/tenant B, server/internal).
  3. Enumerate ≥2 invariants the system promises (ownership, single-use, monotonicity).
  4. For each boundary, ask: which transition crosses it WITHOUT revalidation? Those are
     the highest-value probes.
- Avoid: probing endpoints without a transition model — that is guessing with volume.
- Graph linkage: store states, boundaries, invariants as typed nodes; findings link the
  invariant node to the violating sequence.

## MM-2 — Triage Calculus
- Definition: expected value = (impact × reachability) ÷ (cost × time-to-decisive-probe).
  Work the top score; retire the bottom honestly.
- Apply (drill):
  1. Score each candidate on all four factors, one-line justification per factor.
  2. Recompute after every new fact; a fact that changes a factor changes the queue.
  3. Keep a kill-list of retired candidates with one-line reasons; re-entry requires a
     new fact, not a mood.
- Avoid: testing in the order the surface presents itself — list order is not value order.
- Graph linkage: scores live in the session ledger; retired candidates are nodes with a
  `retired-reason` edge.

## MM-3 — Epistemic Calibration
- Definition: claims are only as strong as their evidence class; the verdict ladder and
  its contracts live in SKILL.md §6.
- Apply (drill):
  1. Before a probe: write the claim + its `Refutes:` line (hypothesis gating).
  2. After a probe: move confidence at most one level, per named evidence class.
  3. Never move confidence for effort spent, time spent, or hope (AP-18).
- Avoid: a ledger where all hypotheses drifted upward during the session.
- Graph linkage: confidence is an attribute of every claim node; changes append, never
  overwrite.

## MM-4 — Tool Crafting Instinct
- Definition: a missing capability that repeats 3+ times by hand becomes a tool before
  the 4th repetition. A tool encodes a hypothesis — document it.
- Apply (drill):
  1. Write the hypothesis the tool tests ("inputs X to component Y, observes Z").
  2. Build the smallest instrument that produces the signal — not a framework.
  3. Calibrate: run it on a known-good and known-bad case; record both.
  4. Register the tool as a graph node with its hypothesis.
- Avoid: building frameworks before instruments; tools without calibration cases (AP-06).
- Graph linkage: tool node links to the hypotheses it serves; outputs become observation
  nodes with the tool as source.

## MM-5 — Constraint Trade-offs
- Definition: every engagement has exactly one binding constraint (time, authorization
  level, noise budget, compute, reward economics). Optimize against it alone.
- Apply (drill):
  1. Name the binding constraint in one sentence.
  2. Reject every plan that optimizes a non-binding constraint.
  3. Re-evaluate when the constraint changes (scope widened, time box shortened).
- Avoid: effort spent shaving effort where time was never the constraint.
- Graph linkage: constraint recorded in the session ledger; pivot triggers reference it.

## MM-6 — Ecosystem Reading
- Definition: map the target ecosystem's economics — what it rewards, what it recently
  changed, what it stopped maintaining — and aim where reward density ÷ competition is
  highest.
- Apply (drill):
  1. List recent feature additions (high velocity, low hardening).
  2. List legacy/forgotten components (low velocity, low pressure).
  3. List what the program fixed recently (awareness + adjacent un-fixed siblings).
  4. Rank surfaces by reward density ÷ competition; feed the top-3 into MM-2 scoring.
- Avoid: target chosen by habit or tool fit (AP-17).
- Graph linkage: ecosystem facts are nodes; surfaces link to the facts that justify them.
