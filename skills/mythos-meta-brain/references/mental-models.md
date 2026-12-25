# MENTAL MODELS — Operational Drills (Mythos Meta Brain)

Load trigger: before attack-surface modeling, chain design, or when stuck. Each model:
Definition, When, Drill, Failure signature, Graph linkage. Pure procedure; no narrative.

## M1 — First-Principles State Machine
- **Definition:** A system is a set of states, transitions between them, trust boundaries
  guarding transitions, and invariants that must hold in every state. An attack is a legal
  input sequence that forces an illegal transition or violates an invariant.
- **When:** Default frame for any new target; required before the first probe (W1).
- **Drill:**
  1. Enumerate >=5 states of the core object lifecycle (e.g. created, verified, active,
     suspended, deleted).
  2. Enumerate >=3 trust boundaries (anon/user/admin, tenant A/tenant B, server/internal).
  3. Enumerate >=2 invariants the system promises (ownership, single-use, monotonicity).
  4. For each boundary, ask: which transition crosses it WITHOUT revalidation? Those are
     the highest-value probes.
- **Failure signature:** Probes target endpoints rather than transitions ("I will fuzz this
  URL" instead of "I will reach state X from an unauthorized actor").
- **Graph linkage:** Store states, boundaries, invariants as typed nodes; findings link the
  invariant node to the violating sequence.

## M2 — Triage Calculus
- **Definition:** score = (impact x reachability) / (effort x detection_risk). Work the top
  score; retire the bottom honestly.
- **When:** Choosing among surfaces, hypotheses, or targets; before every session block.
- **Drill:**
  1. Score each candidate 1-5 on all four factors, writing the justification per factor.
  2. Recompute after every new fact; a fact that changes a factor changes the queue.
  3. Keep a kill-list of retired candidates with one-line reasons (re-entry requires a new
     fact, not a mood).
- **Failure signature:** Work continues on a candidate whose score was silently overwritten
  by enthusiasm or sunk cost (AP-18).
- **Graph linkage:** Scores live in the session ledger; retired candidates are nodes with a
  `retired-reason` edge.

## M3 — Epistemic Calibration
- **Definition:** Claims are only as strong as their evidence class. The ladder and contracts
  live in SKILL.md Section 5; this drill enforces the habit.
- **When:** Constantly — before and after every probe, and in every report line.
- **Drill:**
  1. Before a probe: write the claim + its kill-test (hypothesis gating).
  2. After a probe: move confidence exactly one level at most, per named evidence class.
  3. Never move confidence for effort spent, time spent, or hope (AP-18).
- **Failure signature:** A ledger where all hypotheses drifted upward during the session.
- **Graph linkage:** Confidence is an attribute of every claim node; changes append, never
  overwrite.

## M4 — Tool Crafting
- **Definition:** Missing capability that repeats 3+ times by hand becomes a tool before the
  4th repetition. A tool encodes a hypothesis — document it in the tool header.
- **When:** Any manual procedure hits its 3rd repetition; any capability gap blocks a probe.
- **Drill:**
  1. Write the hypothesis the tool tests ("inputs X to component Y, observes Z").
  2. Build the smallest instrument that produces the signal — not a framework.
  3. Calibrate: run it on a known-good and known-bad case; record both.
  4. Register the tool as a graph node with its hypothesis.
- **Failure signature:** Building frameworks before instruments; tools without calibration
  cases (AP-06).
- **Graph linkage:** Tool node links to the hypotheses it serves; outputs become observation
  nodes with the tool as source.

## M5 — Constraint Weighing
- **Definition:** Every engagement has exactly one binding constraint (time, authorization
  level, noise budget, compute, or reward economics). Optimize against it alone.
- **When:** Planning any session or batch of actions.
- **Drill:**
  1. Name the binding constraint in one sentence.
  2. Reject every plan that optimizes a non-binding constraint.
  3. Re-evaluate when the constraint changes (scope widened, time box shortened).
- **Failure signature:** Effort spent shaving effort where time was never the constraint.
- **Graph linkage:** Constraint recorded in the session ledger; pivot triggers reference it.

## M6 — Niche Reading
- **Definition:** Map the target ecosystem's economics — what it rewards, what it recently
  changed, what it stopped maintaining — and aim where reward density / competition is highest.
- **When:** Target selection; every triage pass (W2, AP-09, AP-17).
- **Drill:**
  1. List recent feature additions (high velocity, low hardening).
  2. List legacy/forgotten components (low velocity, low pressure).
  3. List what the program fixed recently (indicates awareness + adjacent un-fixed siblings).
  4. Rank surfaces by reward density / competition; feed the top-3 into M2 scoring.
- **Failure signature:** Target chosen by habit or tool fit (AP-17).
- **Graph linkage:** Ecosystem facts are nodes; surfaces link to the facts that justify them.
