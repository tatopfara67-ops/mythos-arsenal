# method-upgrade.md — the critique, the upgrades, the executable protocol

The Schneier lineage's craft, graded against what the record actually
shows, then shipped as protocol an agent executes. The corpus is the
assimilation library's strongest modeling record — the attack-tree
essay (Dr. Dobb's Journal, December 1999) remains standard practice a
quarter-century on, and the five-step evaluation (Beyond Fear, 2003)
is the trade-off analysis everything since paraphrases — and it is
documented, in the figure's own words, as thin at exactly the places
this protocol thickens: tree completeness, value freshness, the
adversary filter's consistency, the theater test, and the census
instrument for the 2023 rule-subversion lens.

## Part One — The critique (documented floors, W1-W10)

### The essay-era floors (W1-W5)

* **W1 — the bounded tree.** The essay's own honesty: "Of course
  there's always the chance that you forgot about an attack, but
  you'll get better with time" — the prescription is peer review and
  months of iteration ("Give the tree to someone else, and have him
  think about the process and add any nodes he thinks of"). The
  should-have-been: the completeness claim is stated as a budget —
  second-reader pass done or not done, on the record — and the tree
  carries its falsifier row (what an unlisted path would mean).
* **W2 — the stale values.** "These values will change over time,
  both as attacks become easier and as you get more exact
  information on the values" — the clock is stated, the re-value
  cadence is not. The should-have-been: every leaf carries its
  examined-when stamp, and a value older than the estate's change
  log is re-priced before it ranks anything.
* **W3 — the single-adversary default.** The essay's law is plural
  ("If you're worried about organized crime... if you are worried
  about terrorists... if you're worried about bored graduate
  students") and its worked examples model one attacker at a time.
  The should-have-been: at least TWO adversary profiles per goal,
  and the branch cuts named per class — a tree filtered for "the
  attacker" is fear with a diagram.
* **W4 — the qualitative palisade.** The PGP lesson is the essay's
  best surprise ("the areas people think of as vulnerable usually
  aren't") and its ranking is qualitative — no denominators, no
  basis classes on the node values. The should-have-been: every
  value carries measured/estimated/assumed (the cortex's
  number-basis law), and path rankings state their denominators.
* **W5 — the illustrative arithmetic.** The what-if game's numbers
  are illustrative by design ("again, this is an example; in the
  real world you'd be expected to research exactly how a
  countermeasure affects the node value"). The should-have-been: the
  illustrative row is LABELED illustrative, and the fix's
  justification cites the researched row, never the example row.

### The book-era floors (W6-W10)

* **W6 — the theater test that wasn't a step.** Beyond Fear names
  the disease ("A common path to bad security is knee-jerk
  reactions to the news of the day... Band-Aids that ignore the
  real problems") and the five-step process has no test that
  catches it — a theatrical control can pass all five steps if the
  analyst wants it to. The should-have-been: the theater check as
  its own gate — does the fix move the RISK or the FEELING — with
  the feeling-vs-reality pair stated on the verdict.
* **W7 — the absolutism warning without a flag.** "Words like
  'always' and 'never,' when used to describe security solutions,
  are major contributors to bad security decisions" — the warning
  is doctrine, the instrument is missing. The should-have-been: the
  absolutism flag is mechanical — the vocabulary appears in a
  recommendation, the analysis returns, on record.
* **W8 — the tree library that never shipped a format.** The
  essay's scalability point is load-bearing ("you don't have to be
  an expert in everything... all you need to know are the values of
  the root node") and no artifact format followed it — the reuse
  stayed prose. The should-have-been: the machine-readable row
  schema (M1) with the composition rule — a subtree's root values
  plug into the parent tree as a single row, and the pack carries
  the tree as data.
* **W9 — the mindset that concedes it may not be teachable.** "I've
  often speculated about how much of this is innate, and how much
  is teachable... it's far easier to teach someone domain
  expertise... than it is to teach someone a security mindset" —
  and the drills stay anecdotal (the ant farm, the SmartWater
  line). The should-have-been: the noticing drill is a ladder rung
  (the A18 opening ladder here) — the question "how does this
  FAIL?" is asked mechanically per asset, not awaited as talent.
* **W10 — the rule-subversion lens without a census.** A Hacker's
  Mind generalizes the frame ("A hack is any means of subverting a
  system's rules in unintended ways") across tax law, finance, and
  democracy — and offers no systematic instrument for finding
  rules-vs-goals mismatches in a given system. The
  should-have-been: the mismatch census (M2's extension): per
  system, list the RULES as enforced, list the GOALS as designed,
  and the rows where following the former defeats the latter are
  candidate logic findings — the census that feeds
  business-logic-hunter.

## Part Two — The upgrades (M0-M7, the executable protocol)

* **M0 — the asset census.** Row schema: `asset | valuer (who
  loses what) | value basis (measured/estimated/assumed) |
  blast radius if lost`. Output: the priced asset table. An asset
  without a valuer is parked, never invented — the analysis that
  cannot name what it protects stops and says so.
* **M1 — the tree builder.** Row schema: `goal | node | type
  (AND/OR) | children | value (cost, skill, equipment, legality,
  probability — one column per axis) | basis class |
  examined-when`. Propagation: OR takes the cheapest child, AND
  sums its children, per value axis. Output: the priced tree per
  goal, cheapest viable path ledgered. The tree is FACT records in
  the append-only ledger — reusable across engagements by the
  composition rule (a subtree's root row plugs into any parent).
* **M2 — the adversary filter.** Row schema: `attacker class |
  skill | access | risk aversion | money | legality tolerance |
  branches cut`. At least two classes per goal. Output: the
  surviving path set per class, with the branch cuts named —
  "the characteristics of your attacker determine which parts of
  the attack tree you have to worry about", made executable.
  Extension (W10): the rules-vs-goals mismatch census rides this
  step for logic targets — the system's enforced rules against its
  designed goals, the mismatches as candidate finding rows.
* **M3 — the weak-link ranking.** Rank surviving paths per class;
  state the denominators; register the surprising rows (the
  guarded front that is NOT the cheap path, the unguarded seam
  that is) as hypotheses before they are hunted. Output: the
  ranked path table plus hypothesis rows — "the areas people
  think of as vulnerable usually aren't", so the ranking must be
  able to disagree with the crowd.
* **M4 — the what-if loop.** Per candidate fix: recompute the
  cheapest surviving path; record `fix | path repriced | delta |
  basis`. The loop terminates when the cheapest path exceeds the
  asset's value — and THAT fix is the recommendation. A fix whose
  delta is pennies is priced as pennies.
* **M5 — the five-step table.** Row schema, per proposed control:
  `assets protected | risks mitigated (how well, with basis) |
  NEW risks caused | costs and trade-offs`. Steps 4 and 5 are
  mandatory fields — a table with empty new-risk or cost cells is
  refused at the ledger. Output: the fix's economic argument.
* **M6 — the theater check.** The verdict row: `fix | risk moved
  (yes/no, with basis) | feeling moved (yes/no) | absolutism flag
  (the vocabulary list) | knee-jerk flag (does the fix answer the
  news cycle or the asset table?)`. A fix that moves only the
  feeling is documented as theater and does not ship as a
  recommendation.
* **M7 — the handoff.** The pack folds into the engagement ledger:
  the tree (with stamps), the five-step table, the what-if record,
  the theater verdicts; the audited pack is the deliverable —
  `python3 auditor/audit_report.py <pack.md>`, exit 0 or it does
  not ship.

## Part Three — where the upgrades land

| Upgrade | Lands in |
| --- | --- |
| M0 | SKILL.md §3 C0, the ASSET register; hard rule 1 |
| M1 | SKILL.md §3 C1, the TREE register; operator-os T1 (the propagation arithmetic) |
| M2 | SKILL.md §3 C2, the ADVERSARY register; operator-os T3 (the class filter); the W10 mismatch census |
| M3 | SKILL.md §3 C3, hypothesis_register routing |
| M4 | SKILL.md §3 C4; operator-os T1 (the recompute pass) |
| M5 | SKILL.md §3 C5, the TRADE-OFF register; hard rule 3; operator-os T2 |
| M6 | SKILL.md §3 C6, hard rule 5; the theater verdict row |
| M7 | SKILL.md §4.8, the handoff and the audit |

## Falsifiers — what would prove this method layer wrong

* A shipped recommendation whose five-step table has an empty
  new-risk or cost cell → the M5 gate failed; the pack is returned
  and the audit cites W6.
* A tree ranked without at least two adversary classes → the M2
  gate failed; the ranking is void (W3).
* A leaf value with no basis class or no examined-when stamp → the
  M1 gate failed; the row is rebuilt before it prices anything
  (W2, W4).
* A fix recommended on the illustrative row rather than the
  researched row → the M4 record failed; the recommendation is
  withdrawn (W5).
* A path claim with no tree row behind it → hard rule 2 broken;
  the claim is a hypothesis, not a finding, and the ledger says
  so.
* An absolutist term surviving into a shipped recommendation → the
  M6 flag failed; the analysis returns (W7).
