# psychology-catalog.md — the lens set's evidence classes, the three-pillar
# output, and the deep-psych layer (v2)

The five lenses (L1–L5) name WHAT to read in a figure's documented
behavior. This catalog fixes, per dimension, WHICH evidence classes are
admissible and which are not — plus the OPINION quarantine that keeps
unartifacted readings out of distillation, the three-pillar output
taxonomy every psych-read now assembles (Wins / Scars / Pivot, the
operator's v1.11.0 directive), the cognitive extension (C1–C6), and the
deep-psych layer (D1–D6) with the behavior floor restated. A psych-read
without this gate produces vibes, and vibes do not forge organs.

## Part 1 — The lens dimensions with evidence classes

| Lens | Dimension | Admissible evidence | NOT admissible |
| --- | --- | --- | --- |
| L1 heuristics | which shortcuts repeat | the same choice pattern across ≥ 3 independent artifacts, each cited | one-off cleverness; press retellings of cleverness |
| L2 obsession | which problem class spans the years | multi-year corpus arc: the figure's own artifacts returning to the class, cited per return | topics amplified by coverage but not by the figure's own output |
| L3 aesthetics | what they call elegant or ugly | quoted statements, cited to artifact and year — checked against what they actually built | aphorisms quoted out of context (context is the evidence) |
| L4 failure mode | how being wrong is handled | documented post-mortems, corrections, retractions, silence-with-dates — the record of what happened next | folklore about character; "they never admit mistakes" (check the record first) |
| L5 cadence | when the hunt stops and disclosure ships | public timelines where one exists: disclosure dates vs discovery windows, cited | assumed dates; the figure's self-reported speed unchecked |
| (cross-lens) | risk appetite | documented choices under uncertainty: target picks, tooling bets, disclosed tradeoffs in their own writing | press adjectives ("bold", "cautious") |
| (cross-lens) | evidence standard | what they accept as proof in their own writeups: differentials, PoCs, instrumentation — cited | their rhetorical confidence |
| (cross-lens) | composition habit | documented compositions in their own work (X plus Y becomes Z) — the chain shown, not just claimed | impact headlines without the composition shown |

## Part 2 — The quarantine gate (OPINION, on record, quarantined)

A psych-read line without its artifact is labeled OPINION and
quarantined:

```
OPINION figure=<name> lens=<L1..L5|C1..C6|D1..D6|cross> reading=<the claim>
  artifact=NONE status=quarantined next=<what evidence would admit
  it: which artifact class, where it might exist>
```

Opinions are allowed — they often point where evidence should be
gathered next (the `next` field exists for exactly this). But they
never feed P4's distillation record: a distillation line citing a
quarantined opinion fails the forge gate. This is the difference
between a lineage organ and every "think like a hacker" blog post
ever written.

## Part 3 — Reading the lenses together (the assembly crosswalk)

The lenses cross at the assembly-relevant traits — the ones the
operator's doctrine says to convert into method:

1. **Risk appetite × evidence standard** → the organ's confirmation
   rigor: how many controls, which thresholds, when a lead ships;
2. **Obsession (L2) × composition habit** → the organ's unit of work
   and chain doctrine: what counts as one finding, what composes
   into impact;
3. **Cadence (L5) × search-space ordering** → the organ's pacing and
   stop rules: sweeps versus campaigns, saturation gates;
4. **Aesthetics (L3) × abstraction level** → the organ's record
   shapes: what a finding must cite, where generalization stops.

Each crosswalk line cites BOTH lens lines that feed it — the
crosswalk is analysis with provenance, not a projection.

## Part 4 — The three-pillar output taxonomy (v1.11.0, operator-directed)

Every psych-read now ASSEMBLES its distillation feed in three pillars.
The pillars are output classes over the same evidence, not new lenses:
the Wins ride L1/L2/L3 and the positive half of the cross-lens rows;
the Scars ride L4 and the failure halves; the Pivot is the new
cross-lens dimension, stated below.

| Pillar | The output rows | Evidence floor | Assembly target |
| --- | --- | --- | --- |
| **The Wins** | positive heuristics: the choices that repeat and the methods that carried them | ≥ 3 independent artifacts, per L1 | the organ's method layer (M-steps) and runtime rules (R-rules) |
| **The Scars** | negative constraints: documented dead-ends, misjudgments, retracted claims, career costs, and the OPSEC/ethical blunders on the record | one DOCUMENTED failure artifact is enough to open a scar row; a scar row with zero artifacts is OPINION and quarantined | the organ's refusals, the critique's W-list, the anti-pattern rows |
| **The Pivot** | adaptability triggers: documented strategy changes when the environment moved (era retirement, tool death, publication, arrest, reformation) — what changed, in what order, and what the figure did FIRST after the turn | the before/after artifacts, each cited | the organ's re-route conditions and the runtime's failure-reaction rules |

Two hard rules ride the pillars:

* **The survivorship-bias guard.** A census of wins only is VOID: the
  P2 census must hunt scar-class artifacts — retractions, post-
  mortems, controversies, career breaks, court records — and record
  their presence or their searched-and-not-found absence ON THE
  RECORD. The curated-successes-only corpus is the exact failure mode
  this catalog exists to refuse.
* **The contrastive rule (wrong-path pairs).** Every scar row that
  feeds a distillation pairs the wrong-path artifact with the
  right-path counterpart on the record: what the figure did that
  failed, and what they later stated or demonstrated as the corrected
  move. A scar without its pair teaches avoidance, not judgment; the
  pair teaches the DECISION BOUNDARY. (The 1995 essay vs the 2010
  tempering rule; the web-inject refusal vs the sunk-cost slide and
  the 2019 court statement — both pairs are the standing examples.)

## Part 5 — The cognitive extension (C1–C6)

Six dimensions over documented behavior, named by the operator's
directive. Same floors as the lenses: every line cites artifact and
year; fewer than three artifacts keeps the row a hypothesis.

| Dim | The question | Admissible evidence | NOT admissible |
| --- | --- | --- | --- |
| C1 first principles & mental models | how does the figure DECOMPOSE a system in their own words — what are its parts, its invariants, its trust seams? | the figure's own structural descriptions in writing/talks, checked against what they built | output style read as cognition (long essays ≠ deep models) |
| C2 attention allocation & triage | what do they SKIP in the first minutes; what do they open first; when do they stop reading and start probing? | demonstrated first-moves across artifacts (what they opened, in what order, on the record); stated priorities | press characterizations of focus ("obsessive", "lazy") |
| C3 epistemic calibration | how do they separate hypothesis from fact; what do they accept as proof; do they pre-state what would change their mind? | their own correction records, stated evidence standards, documented falsification behavior | rhetorical confidence; forum applause |
| C4 tempo & tool-crafting | how long is their observe→hypothesis→script loop; when do they write custom tooling instead of working by hand? | dated artifacts vs dated tools (the gaps between them), their own stated tooling reasons | productivity folklore |
| C5 constraint & trade-off navigation | which constraint do they protect FIRST under pressure — time, scope, ethics, noise, cost? | documented choices under documented pressure, in their own account or the record | inferred motives for the choice |
| C6 social & ecosystem reading | how do they read the HUMANS in the system — vendors, maintainers, opponents — and does that reading appear in their method? | their own documented predictions about others' behavior, verified by what followed | armchair psychoanalysis of third parties |

## Part 6 — The deep-psych layer (D1–D6, the behavior floor restated)

The operator's directive asks for the deepest layer: core drives,
blind spots, stress responses, identity, symbolic thinking, theory of
mind. The house doctrine answers with the same law the lenses obey,
made stricter: **inner life is not evidence until the figure put it
on the record themselves.** A D-line lands only as one of the two
admissible classes (the A21 evidence contract,
references/meta-brain-protocol.md 3.2): the figure's OWN on-record
self-disclosure — self-stated motives in the autobiography, the dated
interview, their own prose — or a behavioral pattern across three or
more independent artifacts (repeated choices under documented
incentives, public conduct in documented crisis). A wound narrative
the figure themselves told on the record is self-disclosure; a wound
narrative told ABOUT them is not. Where the evidence would require
speculation about unverifiable inner states, the line is OPINION,
quarantined, with its `next` field naming what would admit it.
Press-class sources NEVER satisfy a D-line, not even as corroboration.

| Dim | The question | Admissible evidence | NOT admissible (hard refusals) |
| --- | --- | --- | --- |
| D1 core drive & shadow motivation | what does the figure THEMSELVES say drives the work; what recognition or attention incentives do their documented choices track? | self-stated motives, cited; documented repeated choices under recognition/incentive pressure (anonymity kept or shed, credit refused or taken) | childhood-root-cause claims by third parties; wound narratives told ABOUT the figure (the figure's own on-record telling is self-disclosure, admissible); inferred repression |
| D2 cognitive biases & blind spots | which REPEATED misjudgments are on the record, and did the figure notice them? | documented repeated misjudgments with artifacts; self-corrections on the record (the tempering rule) | personality typing (MBTI/enneagram/any taxonomy); "he obviously believed X" |
| D3 affective regulation & stress response | what did they DO under documented setback, attack, or crisis — continue, pivot, collapse, double down? | public conduct in documented crisis: the arrest-morning record, the retraction handling, the campaign-under-fire behavior | inferred emotional states; "he must have felt" |
| D4 identity & archetype | what self-mythology do they STATE about themselves; how do they justify their own gray-zone decisions on the record — and do they later repudiate that justification? | self-descriptions in their own words; stated rationalizations PAIRED with their later repudiation or confirmation artifacts | assigning Jungian archetypes; reading persona as truth; moral verdicts from the forge |
| D5 associative memory & symbolic thinking | which recurring metaphors and symbols organize THEIR OWN account of the work? | the figure's own named metaphors (the book titles they chose, the terms they coined, the images they repeat), each cited | inventing metaphors FOR the figure; poetry about them |
| D6 theory of mind | how do they model the OTHER side — the developer behind the bug, the vendor behind the patch, the opponent behind the campaign — and does the record verify the model? | documented adversary/operator modeling in their method (bait designed to a stated adversary interest; persuasion attempts on the record; leverage read correctly or wrongly), with outcomes | empathy folklore; "he could read anyone" press lines |

The anti-style clause, restated as law: the distillation ships decision
logic ONLY. The figure's voice — dialect, jokes, catchphrases,
performance style — never enters an organ; an operator runtime that
imitates how the figure TALKS instead of how they DECIDED is the
style-hallucination failure, and the A17 universality guard rejects it
at audit.

## Falsifiers — what would prove this catalog wrong

* A psych-read line cites press coverage as its only evidence →
  mythology-class; delete or re-source from primary artifacts (P2's
  census knows which artifacts are primary).
* Two lens lines cite the same artifact but contradict each other →
  the artifact was read partially; re-read in full before either line
  stands.
* A distillation line survives while citing a quarantined OPINION →
  the forge gate failed on audit; the distillation line is withdrawn
  until its evidence arrives.
* A three-pillar assembly whose Scars pillar is empty while the census
  shows failure artifacts exist in the corpus → the survivorship-bias
  guard failed; the census is re-run with the scar-hunt classes
  before the assembly stands.
* A D-line admitted on press-class evidence → the deep-psych floor
  was bypassed; the line is deleted, not quarantined (press never
  satisfies D).
* A scar row shipped without its right-path counterpart where one
  exists in the record → the contrastive rule failed; the row is
  held until the pair is written or the record's absence of a pair
  is stated on the row itself.
