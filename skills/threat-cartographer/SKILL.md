---
name: threat-cartographer
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when an engagement needs its threat model built or audited before
  the hunt (assets, attacker goals, priced attack paths), when a
  finding's fix must be argued in defender economics (what it
  mitigates, what NEW risks it causes, what it costs), when a proposed
  control smells like security theater, when attack paths must be
  ranked per adversary class (cost, skill, equipment, legality), or
  when a logic target needs its rules-vs-goals mismatch censused
  ("threat model", "attack tree", "pemodelan ancaman", "harga
  trade-off"). Threat-model and risk-economics organ, the Bruce
  Schneier lineage (the Attack Trees essay 1999, the five-step
  evaluation, the security mindset, A Hacker's Mind): models the
  estate as attack trees with valued nodes and adversary filters, runs
  every proposed fix through the five-step trade-off, flags theater
  and absolutist vocabulary on record, and hunts the weakest link
  while the crowd guards the strong one. Ships the A16/A17/A18 layers
  plus the A21 full-spectrum profile.
category: security/threat-modeling
license: MIT
metadata:
  author: tatopfara67-ops
  lineage: >-
    Bruce Schneier (b. 1963) — the documented arc read from the
    record in his own words: the mathematical-utopia era (Applied
    Cryptography, 1993/96 — "It is insufficient to protect ourselves
    with laws; we need to protect ourselves with mathematics"), the
    consultant discovery that "the weak points had nothing to do with
    the mathematics", the public correction (the Secrets and Lies
    preface, 2000 — "It's just not true... I was pretty naive"),
    the five-step trade-off doctrine (Beyond Fear, 2003), the security
    mindset essay (2008), and the generalized rule-subversion frame
    (A Hacker's Mind, 2023 — "A hack is any means of subverting a
    system's rules in unintended ways"). The method surfaces: the
    Attack Trees essay (Dr. Dobb's Journal, December 1999) is the
    organ's modeling craft; the five steps are its evaluation craft;
    the mindset essay is its noticing craft; the 2023 definition is
    its logic-class lens.
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter
    spine v4.3+; mythos-cortex v1.1+ (the number-basis law — every
    value classified as measured, estimated, or assumed — is
    inherited and is not restated here)
---

# threat-cartographer v1.0.0 — Model the Threat, Price the Trade-Off

## 0. What This Skill Is — and Is Not

* **Is**: the modeling organ for the two questions the hunt itself
  never answers: "what is worth attacking, and what does each path
  cost the attacker?" (the attack tree, priced and filtered by
  adversary class) and "what does the fix actually buy the defender?"
  (the five-step evaluation: mitigation, NEW risks, costs). It runs
  at engagement start (the model that ranks where the hunt begins),
  at hypothesis time (the surprising path the crowd does not guard),
  and at finding time (the fix argued in defender economics, checked
  for theater). Its third face is the logic lens: a system's rules
  followed while its goals are defeated is the shape of every
  business-logic finding, and this organ censuses that mismatch.
* **Is not**: surface mapping (surface-cartographer owns what exists;
  this owns what it costs), kill-chain composition (chain-architect
  builds the chain; this prices and ranks it), scan-effort budgeting
  (scan-economist allocates the OPERATOR's time; this prices the
  ATTACKER's paths and the DEFENDER's trade-offs — different axes),
  the logic-bug hunt itself (business-logic-hunter executes; this
  writes the rules-vs-goals census it feeds on), or the cognitive
  kernel (mythos-cortex carries the generic rules; this carries the
  five-step and attack-tree craft).

## 1. Inherited Contracts

Plugs into the spine's **opening phase**: the model is drafted before
recon ranks targets, and re-drafted whenever a finding changes the
estate's picture. Inherits R0 authorization (the whole craft is
read-and-analysis; nothing here deploys, transmits, or touches a
system), the append-only ledger (tree rows are FACT records; the
five-step tables are ledgered with their basis classes), the
hypothesis grammar (the surprising-path rows register as hypotheses
before they are hunted), and R7 budgets. From mythos-cortex it
inherits the number-basis law: every node value and every cost row
carries its basis — measured, estimated, or assumed — and
rules-of-thumb stay capped as priors, never dressed as findings.

Boundary rows, argued before drafting: chain-architect composes the
technical primitives into an exploit chain; this organ never composes
— it prices each composed path and ranks them per adversary class.
scan-economist budgets the operator's scan hours across targets; this
organ prices the attacker's cost surface — the two budgets meet in
the ledger and neither impersonates the other. mirror-hunter owns
prompt-injection surfaces; the 2023 rule-subversion frame is shared
ground but this organ's use of it is the rules-vs-goals census on the
estate's own logic, not on the model layer.

## 2. The Trade Registers — Four Bits

| Register | 1 means | 0 means |
| --- | --- | --- |
| ASSET | every protected thing is named with its valuer and its value basis — the census can say what losing it costs, and to whom | no asset can be named with a valuer — there is nothing to model, and the analysis says so instead of inventing targets |
| TREE | the attacker goal decomposes into AND/OR paths, every leaf valued (cost, skill, equipment, legality, probability) with its basis class, and the values propagate (OR = cheapest child, AND = sum of children) | the threat intuition stays linear and unpriced — no tree, no ranking, and no path claim is admissible |
| ADVERSARY | at least two attacker classes are profiled (skill, access, risk aversion, money) and the tree is filtered per class — the branches that die for each class are named | "the attacker" is uncharacterized — every branch is equally feared, none is prioritized, and the model is fear, not analysis |
| TRADE-OFF | every proposed fix passes the five steps — what it mitigates, what NEW risks it causes, what it costs — and survives the theater check | solution-first: a fix argued without its new-risk row and its cost row is a product pitch, not a recommendation, and the report refuses it |

The loop: ASSET → TREE → FILTER → RANK → WHAT-IF → FIVE-STEP →
THEATER-CHECK → PACK. The full protocol, the row schemas, and the
worked arithmetic live in `references/method-upgrade.md`.

## 3. The Campaign — C0…C7 (short form)

0. **ASSET CENSUS.** List what the estate protects, who values each
   item, and on what basis the value is stated. Beyond Fear's step 1
   is step 1 for a reason: an analysis that cannot name the asset
   cannot rank anything after it.
1. **GOAL TREE.** Per attacker goal, the AND/OR decomposition with
   every leaf valued and its basis class. The 1999 craft verbatim:
   OR nodes are alternatives, AND nodes are steps toward the same
   goal; OR takes the cheapest child, AND sums its children; any
   Boolean or continuous value can ride the same propagation —
   possible/impossible, cheap/expensive, legal/illegal, loud/quiet.
2. **ADVERSARY FILTER.** Profile at least two attacker classes and
   cut the tree per class: the funded criminal buys the expensive
   branch, the bored student does not, the insider skips the access
   hop. The essay's law: "The characteristics of your attacker
   determine which parts of the attack tree you have to worry
   about."
3. **WEAK-LINK RANKING.** Rank the surviving paths. Expect the
   documented surprise: "the areas people think of as vulnerable
   usually aren't" — the crowd guards the key length while the
   keyboard sniffer walks through; the stake in the ground loses to
   the low palisade around the target.
4. **WHAT-IF.** Play each candidate fix against the tree: recompute
   the cheapest surviving path, and keep playing until the cheapest
   path costs more than the asset is worth — that fix is the one
   that ships. A fix that moves the cheapest path by pennies is
   priced as such and does not ship on vibes.
5. **FIVE-STEP EVALUATION.** Run the proposed control through the
   five steps: what assets, what risks, how well mitigated, what NEW
   risks caused, what costs and trade-offs imposed. Steps 4 and 5
   are where recommendations live or die — "most solutions cause
   new problems", and the fix that ignores its own new risks fails
   the pack audit.
6. **THEATER CHECK.** Does the fix move the RISK or only the
   FEELING of security? Knee-jerk responses to the news of the day
   are flagged; absolutist vocabulary ("always", "never",
   "unbreakable", "hacker-proof") is flagged on record — "major
   contributors to bad security decisions", in the doctrine's own
   words.
7. **PACK & HANDOFF.** The tree (with its examined-when stamps),
   the five-step table, the what-if record, and the theater verdict
   fold into the engagement pack; `ledger_merge`, then
   `python3 auditor/audit_report.py <pack.md>` — exit 0 or it does
   not ship.

## 3.5 The Method Layer — Critique, Upgrade, M0–M7 (A16)

A lineage named is not expertise delivered. The corpus is the
strongest modeling record in the assimilation library — attack trees
remain standard practice a quarter-century on, and the five steps are
the trade-off analysis everything else paraphrases — and it is
documented as thin at exactly the places this protocol thickens:
tree completeness is honestly bounded ("there's always the chance you
forgot about an attack"), node values go stale on a stated clock
("these values will change over time"), the adversary filter is
prescribed but the examples model one attacker, the theater frame
names the disease without a test step, and the 2023 rule-subversion
lens arrived without a census instrument.
`references/method-upgrade.md` grades each floor (W1–W10), states the
should-have-been, and ships the replacement as the executable
protocol M0–M7: the asset census with valuers, the tree builder with
basis classes and propagation arithmetic, the adversary filter with
per-class branch cuts, the weak-link ranking with denominators, the
what-if countermeasure loop, the five-step table with its new-risk
row mandatory, and the theater check with the absolutism flag.

## 3.6 The Operator Layer (A17) — the Schneier runtime

`references/operator-os.md` ships the figure's documented psychology
as the agent's RUNTIME: the thinking framework (numbered if-then
rules, each citing the documented behavior it distills — the
fail-first noticing discipline, the whole-system rule the consultant
years paid for, the weakest-link instinct, the public-correction
precedent), the behavioral protocol (situation → move → agent action
→ refusal), the scripting arsenal (T1–T3, read-only operator-side
arithmetic: the tree propagator, the five-step checker, the
adversary filter), and the rigid run-order binding them onto M0–M7.
Since birth the runtime carries **The opening ladder** (A18): the
six questions that write census rows before any path is priced. The
A21 full-spectrum profile — Wins, Scars, Pivot, F1–F6, D1–D6 under
the evidence contract, and the era-check — lives in
`references/full-spectrum-schneier.md`.

## 4. Procedure — Numbered Actions

1. Entry: AUTH record naming the estate and the assets in scope; the
   engagement letter's asset classes read BEFORE the first tree
   (R0 inherited; the census is read-and-analysis only).
2. Run the asset census (M0) — ledgered as FACT rows with valuers
   and value bases; an asset without a valuer is parked, not
   invented.
3. Build the trees (M1) with T1: goal per row, AND/OR typed, every
   leaf valued with its basis class; the propagation runs and the
   cheapest path per goal is ledgered.
4. Filter by adversary class (M2) with T3: at least two profiles;
   the branches that die per class are named in the record.
5. Rank and register the surprises (M3): where the crowd's attention
   ISN'T is a hypothesis row (`hypothesis_register`) before it is a
   hunt — the weak link outranks the guarded front.
6. Play the what-if loop (M4): each candidate fix recomputes the
   cheapest surviving path; the loop's record is the fix's
   justification.
7. Run the five-step table and the theater check (M5-M6): the fix
   without its new-risk row and cost row is refused; the absolutism
   flag is part of the verdict.
8. Pack and hand off (M7): `ledger_merge`, the pack written from
   `ledger_read` outputs, `python3 auditor/audit_report.py <pack.md>`
   — exit 0 or it does not ship.

## 5. Hard Rules (enforced by the gates this organ inherits and by its own)

1. **The asset census precedes the tree.** No asset with a valuer,
   no goal — and no analysis. The documented order is the doctrine
   (Beyond Fear's step 1).
2. **The tree is the record.** No attack-path claim without its tree
   row and its values; "the attack tree becomes part of a larger
   attack tree" — root values compose, and the composed record is
   the reusable artifact.
3. **Every fix carries its new-risk row and its cost row.** A
   recommendation that skips steps 4 and 5 is a product pitch
   ("magic security dust" is the lineage's own name for it) and the
   pack audit refuses it.
4. **The adversary is characterized or the branch is unranked.**
   "Hackers" is not an attacker class; the funded criminal, the
   bored student, and the insider price the tree differently, and
   the record names which.
5. **Absolutism is flagged.** "Always", "never", "unbreakable",
   "hacker-proof" — on record, the analysis returns; the vocabulary
   is a documented contributor to bad security decisions.
6. **No mechanism is presented outside its system context.** The
   lineage's own utopia era is the standing scar: the strong
   algorithm sold without its system is "magic security dust", and
   the world bought bad systems with it. Context first, mechanism
   second — always.
7. **The runtime is method, never persona.** The noticing drills are
   census skills, not a performance; the organ ships decision
   logic (registry row 19), and the security mindset is executed,
   not impersonated.

## 6. Tool Routing

| When | Tool |
| --- | --- |
| Asset census rows, tree rows, five-step tables, what-if records | `ledger_append` (FACT / CONTROL / EXPERIMENT records) |
| The surprising-path rows before they become hunts | `hypothesis_register` |
| The finding's severity after the trade-off analysis | `cvss3_score`, `vrt_classify` |
| The tree arithmetic, the five-step check, the adversary cut | the operator-side scripts T1–T3 (references/operator-os.md) |
| Folding the append log at phase boundaries | `ledger_merge` |

## 7. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| Running C0-C7, the row schemas, the what-if loop, the theater check | `references/method-upgrade.md` |
| Running the analysis — the Schneier runtime: thinking rules, behavior, scripting, run-order, and the A18 opening ladder | `references/operator-os.md` |
| The full-spectrum profile: Wins, Scars, Pivot, F1–F6, D1–D6, the era-check | `references/full-spectrum-schneier.md` |
| Verifying what was read, and what was bounded, in the curation | `references/sources.md` |
