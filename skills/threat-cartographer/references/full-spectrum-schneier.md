# full-spectrum-schneier.md — the third A21 full-spectrum profile: Wins, Scars, Pivot, the two lens families, the era-check

Load when a threat-modeling campaign opens (the asset census or the
tree build is being run), when a proposed fix's trade-off or theater
status needs an outside check, when the operator's own
solution-first instinct needs a guard, or when the Schneier
lineage's craft is invoked and the price of its original practice
matters to the decision. Charter article A21 is the binding text;
this profile is the full-spectrum execution on the wave-two queue's
threat-model candidate (Q10, scored 9/10 at screening) — the corpus
chosen because the record carries all three pillars in the figure's
own words: the essay and book-preface corpus for the Wins, the
Secrets and Lies preface as a first-person public mea culpa for the
Scars, and a documented three-decade arc of self-correction for the
Pivot.

## 1. The pillar census (the corpus basis, on the record)

| Pillar | Primary artifacts (public, consulted) |
| --- | --- |
| Wins | the Attack Trees essay (Dr. Dobb's Journal, December 1999 — read in full: the AND/OR formalism, the value axes, the propagation arithmetic, the adversary classes, the what-if game, the PGP lesson, the reusability argument); the five-step evaluation record (Beyond Fear, October 2003, the book's own summary page: the five questions, the trade-off law, the subjective-vs-objective security frame); the security-mindset essay ("Inside the Twisted Mind of the Security Professional", March 2008 — read in full); the A Hacker's Mind record (2023: the definition, the subtitle, the generalization frame) |
| Scars | the Secrets and Lies preface (read in full, on the figure's own site): the mathematical utopia described in his own words ("It is insufficient to protect ourselves with laws; we need to protect ourselves with mathematics"), the retraction ("It's just not true. Cryptography can't do any of that."), the naive admission ("I was pretty naive"), the colleague's verdict ("the world was full of bad security systems designed by people who read Applied Cryptography"); the Beyond Fear era's documented warnings (the knee-jerk path, the Band-Aids, the always/never rule) |
| Pivot | the documented arc: Applied Cryptography (1993/96) → the consulting years ("To my initial surprise, I found that the weak points had nothing to do with the mathematics") → the public correction (Secrets and Lies, 2000) → the public-literacy doctrine (Beyond Fear, 2003: "the goal of this book is to demystify security, to help you move beyond fear") → the public-interest technologist era (the About record: "I am a public-interest technologist, working at the intersection of security, technology, and people... my blog since 2004, and in my monthly newsletter since 1998... a fellow and lecturer at Harvard's Kennedy School, a board member of EFF") → the generalized rule-subversion frame (A Hacker's Mind, 2023) |

## 2. The Wins (positive heuristics — the organ's founding craft, restated as pillar rows)

1. **The attack tree, in his own words.** "Attack trees provide a
   formal, methodical way of describing the security of systems,
   based on varying attacks... you represent attacks against a
   system in a tree structure, with the goal as the root node and
   different ways of achieving that goal as leaf nodes" (the essay,
   1999). AND nodes are sequential steps, OR nodes are alternatives;
   values propagate — "OR nodes have the value of their cheapest
   child; AND nodes have the value of the sum of their children."
   The organ's tree builder (M1) is this method,
   machine-translated.
2. **Every value axis that matters, on the same tree.** "Any
   Boolean value can be assigned to the leaf nodes... easy versus
   difficult, expensive versus inexpensive, intrusive versus
   nonintrusive, legal versus illegal, special equipment required
   versus no special equipment" — and continuous values beside
   them: cost, probability, likelihood (the essay). The organ's
   translation: one column per axis, one basis class per value.
3. **The adversary classes.** "If you're worried about organized
   crime, you have to worry about expensive attacks and attackers
   who are willing to go to jail... If you are worried about
   terrorists... willing to die... bored graduate students...
   usually don't have to worry about illegal attacks such as
   bribery and blackmail. The characteristics of your attacker
   determine which parts of the attack tree you have to worry
   about" (the essay). The organ's translation: the adversary
   filter (M2) with named branch cuts per class.
4. **The what-if game.** Countermeasures are played against the
   tree and the tree is recomputed — "paying that person more so
   that he is less susceptible to bribes... then the cost
   increases" (the essay). The organ's translation: the what-if
   loop (M4) — the fix is justified by the repriced path, never by
   the pitch.
5. **The five-step evaluation.** "1) What assets are you trying to
   protect? 2) What are the risks to these assets? 3) How well does
   the security solution mitigate those risks? 4) What other risks
   does the security solution cause (in that most solutions cause
   new problems)? 5) What costs and trade-offs does the security
   solution impose?" (Beyond Fear, 2003). The organ's translation:
   M5's mandatory cells — steps 4 and 5 are where recommendations
   live or die.
6. **The security mindset.** "Good engineering involves thinking
   about how things can be made to work; the security mindset
   involves thinking about how things can be made to fail. It
   involves thinking like an attacker, an adversary or a criminal"
   (the mindset essay, 2008) — with the noticing drills on record:
   the ant farm ("these people will send a tube of live ants to
   anyone you tell them to"), the SmartWater reversal ("paint it
   on your valuables... a better idea would be for me to paint it
   on your valuables, and then call the police"). The organ's
   translation: the failing-first rung (G2) — the drill is asked
   mechanically, not awaited as talent.
7. **The reusability law.** "This scalability means that you don't
   have to be an expert in everything... all you need to know are
   the values of the root node... The attack tree against PGP
   becomes part of a larger attack tree" (the essay). The organ's
   translation: the composition rule — a subtree's root row plugs
   into any parent tree, and the pack carries the tree as data.

## 3. The Scars (the negative-heuristics ledger — what the record paid for)

Every row: what failed, the documented cause, the negative
heuristic handed to the operator. Rows S1-S4 carry their
contrastive pairs per the catalog's contrastive rule.

| # | The Scar (documented) | The cause on the record | The negative heuristic |
| --- | --- | --- | --- |
| S1 | the utopia oversold — Applied Cryptography sold mathematics as The Answer: "algorithms that would keep your deepest secrets safe for millennia", "It is insufficient to protect ourselves with laws; we need to protect ourselves with mathematics" (the preface, quoting his own 1996 text) | the mechanism was presented without its system context — "I talked about cryptography as if it were The Answer™. I was pretty naive." | no mechanism is ever presented outside its system context (hard rule 6); the contrastive pair: the preface itself — "I have written this book partly to correct a mistake" — the public correction as the documented repair |
| S2 | the magic-dust fallout — "Readers believed that cryptography was a kind of magic security dust that they could sprinkle over their software and make it secure"; "A colleague once told me that the world was full of bad security systems designed by people who read Applied Cryptography" (the preface) | the audience bought the strong-mechanism story because the storyteller sold it that way | the operator's own claims are priced for how they will be MISUSED, not only how they are meant; the fix-without-trade-off row is refused at the ledger (hard rule 3) |
| S3 | the technology-will-solve-it belief — "If you think technology can solve your security problems, then you don't understand the problems and you don't understand the technology" (the preface, quoting and endorsing a borrowed line) | the consultant years proved the weak points "were in the hardware, the software, the networks, and the people" — never the mathematics | solution-first analysis is refused: the problem is mapped (the tree) before any control is argued; the contrastive pair: "No system is perfect; no technology is The Answer™" — the corrected doctrine in the same preface |
| S4 | the knee-jerk era's documented warning — "A common path to bad security is knee-jerk reactions to the news of the day. Too much of the US government's response post-9/11 is exactly that... They're Band-Aids that ignore the real problems" (Beyond Fear's record) | security bought under alarm moves the feeling, not the risk | the theater check (M6): does the fix move the RISK or the FEELING — and the analysis never rides the news cycle; the contrastive pair: the five-step process itself, built as the deliberation replacement |
| S5 | the absolutist vocabulary scar — "Words like 'always' and 'never,' when used to describe security solutions, are major contributors to bad security decisions" (Beyond Fear's record) | absolutist claims close the trade-off conversation exactly where it should open | the absolutism flag is mechanical (hard rule 5): always, never, unbreakable, hacker-proof, foolproof — on record, the analysis returns |

The Scars do not disqualify the craft — they PRICE it. The organ
keeps the tree, the five steps, the adversary classes, and the
mindset; it refuses the practice that produced the scars: no
mechanism without its context, no fix without its trade-off, no
claim priced for its intended reading only — ever.

## 4. The Pivot (the documented turning points, as trigger-to-re-route pairs)

| # | Trigger (documented) | The move made | The operator's rule |
| --- | --- | --- | --- |
| T1 | the consulting years, late 1990s — "To my initial surprise, I found that the weak points had nothing to do with the mathematics" (the preface) | the lens widened from the algorithm to the entire system: "I learned to look beyond the cryptography, at the entire system, to find weaknesses" | when the modeled layer keeps passing, the SYSTEM boundary is what was wrong — re-aim at the chain, not the strong link |
| T2 | the public correction, 2000 — the preface retracting his own bestseller's premise in print | the mea culpa shipped AS a book, at commercial cost, in the same channel as the original claim: "I have written this book partly to correct a mistake" | the correction lands in the same record that carried the claim, priced honestly — the quiet patch is the failure mode (R10) |
| T3 | the generalization sequence — cryptography (1993) → system security (2000) → public literacy (2003: "the goal of this book is to demystify security, to help you move beyond fear") → society's rules (2023: "A hack is any means of subverting a system's rules in unintended ways") | each time the frame saturated, the system boundary widened — the same craft re-aimed at the next-larger system | when the corpus's frame saturates, widen the boundary; the craft travels, the target re-scopes |
| T4 | the longevity record — the monthly newsletter since 1998, the blog since 2004 (the About record) | a public, dated, append-only output cadence sustained across three decades and every career pivot | the public cadence IS the evidence base — the dated record is what makes a later correction possible; the operator's ledger habit is this discipline, internalized |

## 5. The framework profile (F1–F6, documented behavior only)

* **F1 first-principles.** The corpus decomposes systems into
  GOALS AND PATHS, not features and products: the tree's root is
  the attacker's objective, the branches are the ways, the values
  are the prices (the essay). The organ's census is this
  decomposition, machine-translated.
* **F2 attention allocation.** The documented instinct hunts where
  attention ISN'T: "the areas people think of as vulnerable
  usually aren't" — the PGP tree showed the guarded key length
  mattered least while the unguarded keyboard sniffer walked
  through; "Increasing the key length... is like putting an
  enormous stake into the ground and hoping the enemy runs right
  into it, as opposed to building a lower palisade around the
  target" (the essay). The translation: the weak-link ranking
  (M3) must be able to disagree with the crowd.
* **F3 epistemic calibration.** The values carry their limits on
  their face: "these values will change over time" (the essay),
  the completeness is honestly bounded ("there's always the chance
  that you forgot about an attack"), and the what-if arithmetic is
  labeled illustrative when it is. The translation: basis classes
  and stamps on every value; the surprise expectation (R6) keeps
  the calibration honest.
* **F4 tempo and tool-crafting.** The what-if game is the fast
  iteration instrument — play the countermeasure, recompute the
  tree, play again (the essay); the tree library compounds the
  tempo ("The attack tree against PGP becomes part of a larger
  attack tree"). The translation: the recompute pass (T1) and the
  composition rule keep every engagement's model building on the
  last one's.
* **F5 constraint navigation.** The constraint stack is explicit:
  trade-offs first — "Security is always a trade-off, and to
  ignore or deny those trade-offs is to risk losing basic freedoms
  and ways of life we now take for granted"; "It's a tax on the
  honest" (Beyond Fear's record); perfect security priced out
  ("Perfect security is impractical because the costs are too
  high"). The translation: the cost row is a mandatory cell, and
  the fix that outcosts the asset is documented as such.
* **F6 ecosystem reading.** The artifacts are aimed at their
  audiences by design: the essay for engineers, Beyond Fear "in
  words that a business audience will understand" (the author's
  message record), the blog for the public square. The
  translation: the pack's five-step table is written for the
  defender who must buy the fix, the tree for the engineer who
  must reprice it, the theater verdict for the decision-maker who
  must live with it.

## 6. The deep-psychology profile (D1–D6, under the A21 evidence contract)

Every line below is anchored in the figure's own on-record
self-disclosure (the Secrets and Lies preface — a first-person
public self-correction — the mindset essay's first-person
noticing account, the About page's self-description) or the
documented behavioral arc of the public record — the contract's
two admissible sources. Third-party psychoanalysis is not cited
because it is not admissible.

* **D1 core drive.** Self-disclosed, in the preface's own words:
  "I have written this book partly to correct a mistake" — and the
  About page's self-description: "I am a public-interest
  technologist, working at the intersection of security,
  technology, and people." The drive is the correction of the
  record at scale, in public, at cost. For the operator: expect
  the same engine — the debunk instinct, the
  theater-exposure pull — and that is exactly why the correction
  lands through the gates (R10) and the theater verdict carries
  its basis, never its venom.
* **D2 blind spots.** The documented misjudgment is
  context-blindness: the strongest mechanism mistaken for the
  system it lives in (S1-S2), self-corrected in public. The
  operator's guard: the blind spot is the context you did not
  model; the asset census (M0) and the boundary re-aim (T1's
  rule) exist to force the boundary question before the claim.
* **D3 affective regulation.** The documented register is
  deliberation over alarm: "the goal of this book is to
  demystify security, to help you move beyond fear" (Beyond
  Fear's record) — analysis that refuses to ride the news cycle
  even when the news cycle is terrorism. The operator's rule: the
  theater check (M6) is this discipline, mechanized — the fix is
  argued against the asset table, never against the headline.
* **D4 identity and archetype.** The self-mythology is on the
  record and it is the PUBLIC-INTEREST TECHNOLOGIST (his own
  self-description) carried by the SECURITY PROFESSIONAL archetype
  of the mindset essay: "Security professionals—at least the good
  ones—see the world differently. They can't walk into a store
  without noticing how they might shoplift... They just can't
  help it." The noticing compulsion, self-described, is the
  documented identity trait. The operator's rule: the archetype
  serves the census (registry row 19 — the runtime is method,
  never persona); the noticing drill is executed, not performed.
* **D5 symbolic thinking.** The recurring symbols, in the figure's
  own artifacts: the CHAIN and the PROCESS as the paired sentiments
  the preface says he "started repeating" throughout the book —
  "Security is a chain; it's only as secure as the weakest link."
  and "Security is a process, not a product." — the chain as the
  image of the system's true strength, the TREE ("the basis of
  understanding that process" — the essay's close) as the image of
  knowledge made reusable, and the PALISADE VERSUS THE STAKE (the
  essay's PGP image) as the standing rebuke to guarding the wrong
  thing hard. The translation: the priced tree with its weakest
  link marked IS the operator's mental model, made executable.
* **D6 theory of mind.** The corpus models three minds, each
  documented: the ADVERSARY's rationality (the attack tree prices
  what an attacker class will pay — "organized crime... willing
  to go to jail; terrorists... willing to die"; the essay), the
  DESIGNER's psychology ("The designers are so busy making these
  systems work that they don't stop to notice how they might
  fail"; the mindset essay), and the DECISION-MAKER's fear (the
  five steps exist to discipline what the buyer feels versus
  what is real). The organ keeps all three aimed: the tree models
  the attacker, the census reads the designer, the five-step
  table speaks to the buyer.

## 7. The era-check table (the overfit guard, row by row)

| The corpus's technique | Status today | Where the principle lives now |
| --- | --- | --- |
| attack trees (1999) | alive — standard threat-modeling practice across the industry | the organ's M1 builder and T1 propagator carry the craft directly; the row schema modernizes it with basis classes and stamps |
| the five-step evaluation (2003) | alive — the trade-off frame underlies modern risk analysis and control review | M5's mandatory cells; steps 4-5 (new risks, costs) remain the discipline most recommendations still skip |
| the security theater frame (2003) | alive — the post-9/11 debate's most-cited analytical lens | the M6 theater check: risk moved versus feeling moved, with the knee-jerk flag |
| the mathematical-utopia crypto era (1993-96) | historical — the algorithms (Blowfish, Twofish, Solitaire, Fortuna) live on in third-party implementations; the pure-mechanism premise is dead | the S1-S2 scar rows: context before mechanism, priced claims; the craft-as-code census is recorded in sources.md as bounded |
| "128-bit key" marketing-security (the 1990s) | dead as persuasion — the strong-link fallacy is now a taught lesson | the weak-link ranking (M3) and the R3 rule: the chain, never the strongest link |
| the rule-subversion frame (2023) | current — generalizes to logic-class hunting, LLM-era rule gaming, and policy analysis | the M2 extension: the rules-vs-goals mismatch census feeding business-logic-hunter; the 2026 line ("A hack follows the rules of a system but subverts its goals") is the lens's current edge |

The check keeps the craft honest: nothing in this organ's runtime
recommends a 1990s crypto argument or a 2003 policy stance against a
modern surface, and the principles that survive — the tree, the
five steps, the adversary classes, the weakest link, the theater
check — are carried in their modern homes.

## 8. What this profile changes in the organ — and what it refuses to change

* ADDED: the Scars ledger rows join the organ's refusals and its
  pack audit (hard rules 3, 5, 6); the Pivot table is seated at the
  council's adversity jurisdiction for modeling campaigns (re-aim
  the boundary, correct in public, widen the frame, keep the
  cadence); the era-check keeps the corpus's history labeled; the
  D-profile installs the correction discipline (R10) and the
  deliberation-over-alarm register (M6's basis).
* NOT CHANGED: the warzone is not wider by one row. The whole
  craft is read-and-analysis; nothing in this organ deploys,
  transmits, or touches a system (R0 inherited); the charter floor
  keeps absolute jurisdiction (the-council.md) — the profile
  deepens the operator, it does not expand the license.

## Falsifiers — what would prove this profile wrong

* A claim in the Scars or Pivot tables contradicted by the preface
  or the book record as documented → the row is corrected on the
  sources ledger and the correction rides the lineage registry
  (A3's correction field).
* A D-line that cannot cite the preface, the mindset essay, the
  About record, or a three-artifact behavioral arc → quarantined
  as OPINION (psychology-catalog Part 2); the distillation line
  that cited it is withdrawn.
* A recommendation that shipped with an empty new-risk or cost
  cell → the gate failed upstream; the pack is void and the S2
  scar row is re-cited in the audit.
