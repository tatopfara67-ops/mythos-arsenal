# method-upgrade.md — the critique, the upgrades, the executable protocol

The Kamkar lineage's craft, graded against what the record actually
shows, then shipped as protocol an agent executes. The corpus is
exceptional at three things — the seam decomposition, the
bypass-with-reason table, and the demo-proof standard — and documented
as thin at exactly the places this protocol thickens: scale modeling,
abort ownership, disclosure consistency, and population denominators.

## Part One — The critique (documented floors, W1-W10)

### The 2005 floors (W1-W5)

* **W1 — the unmodeled exponent.** The worm's growth was discovered
  by refreshing the friend counter ("Oh wait, it's exponential, isn't
  it. Oops.", sa.my, 2005-10-04). The should-have-been: a growth law
  on paper before release — branching factor, susceptible
  population, time-to-saturation — with the release decision made
  against the model, not the counter.
* **W2 — the unowned abort surface.** The only lever the operator
  held was his own account; the worm's propagation surface had no
  killswitch, so the abort attempt ("I'm canceling my account")
  touched nothing that mattered. The should-have-been: the abort
  condition designed, tested, and owned before release — the same
  census killswitch-hunter runs on adversary campaigns, run on our
  own weapon first.
* **W3 — the late-priced authorization.** Legality entered the
  decision loop as fear, on the evening of, after one million
  infections ("I hope no one sues me", sa.my). The should-have-been:
  authorization priced before the first byte of the build — the
  registry's row-1 floor, paid for by this exact case.
* **W4 — the fame-timed release.** The release's reward loop was
  recognition ("I'm going to be famous…among my friends", sa.my),
  and recognition scales with spread — the motive and the blast
  radius were coupled. The should-have-been: the release timed by
  the gate, never by the audience; the demo and the write-up are the
  recognition surface.
* **W5 — the postmortem's reach.** The same-day write-up is honest
  and complete on WHAT happened and WHAT it felt like — and stops
  short of the method lesson (no growth model, no abort design, no
  authorization protocol restated). The should-have-been: the
  postmortem that converts the scar into the rule, not only into the
  story.

### The research-era floors (W6-W10)

* **W6 — disclosure variance.** The post-2008 record shows vendor
  engagement on some projects (MagSpoof's Amex coordination; the
  Slipstream disclosure record) and release-first patterns on others
  — the practice is real but not CONSISTENT, and the record does not
  show a stated disclosure policy. The should-have-been: a
  disclosure path chosen per seam BEFORE the demo ships, with the
  choice and its timing ledgered.
* **W7 — the sample-of-one demo.** Each flagship demo proves the seam
  exists for one configuration (one OS, one browser, one vehicle
  model, one reader) — the population claim is left implicit. The
  should-have-been: the demo states its scope explicitly and the
  population question (how many configurations share the assumption)
  is a census row with a denominator, per the house's
  measured-with-denominators law.
* **W8 — the scattered write-up.** The method surface lives split
  across samy.pl pages, repo READMEs, talk videos, and press — the
  craft is documented but not bundled. The should-have-been: one
  artifact per finding carrying the chain, the bypass table, the fix
  table, and the sources — this organ's own pack format.
* **W9 — the price as style, not rule.** The $5-parts discipline is
  demonstrated across two decades and never stated as a method rule
  with a reason. The reason exists and is load-bearing: a
  consumer-priced composition is reproducible by the estate that
  must defend against it — the demo proves the seam to the defender,
  not only to the audience. The should-have-been: the budget is a
  ledgered constraint with the reproducibility rationale attached.
* **W10 — the undocumented build gate.** When the instrument did not
  exist (MagSpoof's emulator, the RollJam two-radio rig), it was
  built — brilliantly — but the make-vs-buy decision was never shown
  as a rule. The should-have-been: the build fires only after the
  inventory proves the market gap, and the build itself ships in the
  artifact (parts, firmware, assembly notes) so the demo stays
  reproducible.

## Part Two — The upgrades (M0-M7, the executable protocol)

* **M0 — the seam census.** Row schema: `junction | who-trusts-whom
  | on-what-signal | granting-what | the assumption (one sentence) |
  examined-when (last date this assumption was tested on this
  estate)`. Output: ranked census rows. Negative output is a
  finding: "every junction verifies its peer" closes the campaign
  and strengthens the report.
* **M1 — assumption pricing.** Per seam: the bypass classes that
  void the assumption, each with its REASON (the mechanism it evades
  and why the mechanism fails), each with the defender's cost to
  close it. Row schema: `seam | bypass class | reason | defender
  cost | confidence`. A bypass row without its reason is rejected at
  the ledger.
* **M2 — the primitive inventory.** Per viable seam: the
  consumer-available components that can play either side, priced in
  dollars, with availability stated. The BUILD GATE: a custom build
  is authorized only when the inventory proves the gap, and the
  build ships its parts list and assembly notes in the artifact.
  Row schema: `component | plays-which-side | price | availability |
  build-gate (n/a | proven-gap)`.
* **M3 — the cascade model.** Before any build: the chain diagram
  with each hop's INHERITED TRUST stated, the growth law (branching
  factor, reachable population, time-to-N), the abort surface (where
  it stops, who can stop it, how), and the LICENSE register (owned
  equipment, authorization, disclosure path). Pre-registered as an
  EXPERIMENT record. A chain whose growth law is unstated does not
  proceed to M4 — the W1 floor as a gate.
* **M4 — the demo proof.** The standard: reproducible demo on
  operator-owned equipment; the evidence pack = video (or
  step-by-step reproduction log), code, parts list, the bypass table
  with reasons, and the SCOPE statement (which configurations the
  demo covers — the W7 floor answered). No demo, no finding.
* **M5 — fix pairing.** Every bypass row gets its mitigation row in
  the same artifact, written for the defender who must close it:
  `bypass | mitigation | cost to deploy | residual risk`. The
  release without its defense section is half a finding and fails
  the pack audit.
* **M6 — the release gate.** Five green lights or the chain ships as
  a report: scale modeled (M3), license verified (owned + authorized
  + disclosure path chosen), abort surface owned, fix table
  complete, scope stated. The gate's decision is ledgered with its
  five bits.
* **M7 — the handoff.** The pack folds into the engagement ledger;
  the disclosure package (where a vendor owns the far side) is
  tracked to acceptance; the closed seam's row is updated (junction
  now verified — the census regression).

## Part Three — where the upgrades land

| Upgrade | Lands in |
| --- | --- |
| M0-M1 | SKILL.md §3 C0-C1, the SEAM register; operator-os T1 |
| M2 | SKILL.md §3 C2, the PRIMITIVE register; operator-os T3 |
| M3 | SKILL.md §3 C3, the CASCADE register; operator-os T2 (the growth arithmetic) |
| M4-M5 | SKILL.md §3 C4-C5, hard rules 4-5 |
| M6 | SKILL.md §3 C6, the LICENSE register, hard rules 1-3 |
| M7 | SKILL.md §4.7, the handoff and the audit |

## Falsifiers — what would prove this method layer wrong

* A shipped chain whose growth law was modeled after the demo → the
  M3 gate failed; the release is void and the audit cites W1.
* A bypass row that names a mechanism without a reason → M1
  rejected it and the ledger let it through; the row is withdrawn.
* A demo on equipment the operator does not own → hard rule 2
  broken; the campaign is void regardless of the finding's merit.
* A fix table absent from a released artifact → M5 failed; the pack
  is returned and the release is not a finding until it returns.
* A build that skipped the inventory's market-gap proof → the W10
  floor re-opened; the build is re-justified or the composition is
  re-scoped to the available primitive.
