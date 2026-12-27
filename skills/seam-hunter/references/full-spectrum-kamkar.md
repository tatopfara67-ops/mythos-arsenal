# full-spectrum-kamkar.md — the second A21 full-spectrum profile: Wins, Scars, Pivot, the two lens families, the era-check

Load when a composition campaign opens (the seam census is being
run), when a chain's scale or release timing needs an outside check,
when the operator's own recognition-seeking or demo-first instinct
needs a guard, or when the Kamkar lineage's craft is invoked and the
price of its original practice matters to the decision. Charter
article A21 is the binding text; this profile is the full-spectrum
execution on the second-wave directive's first solo figure — the
corpus chosen because the record carries all three pillars in the
figure's own words: the sa.my worm write-up as a first-person
hour-by-hour account of a self-propagating release gone exponential,
the public case record for the Scars, and a documented two-decade
research arc for the Pivot.

## 1. The pillar census (the corpus basis, on the record)

| Pillar | Primary artifacts (public, consulted) |
| --- | --- |
| Wins | the samyk GitHub corpus (43 public repos censused via the platform; the flagship method surfaces read: the PoisonTap README in full — the cascading-trust framing, the named-bypass-with-reason table, the Securing-Against section; the evercookie, magspoof, pwnat, slipstream, skyjack, usbdriveby, keysweeper, opensesame, proxygambit, combobreaker, dingdong, quickjack, rflasermic descriptions and release metadata); the samy.pl project pages as the write-up corpus |
| Scars | the 2005-07 case record: the sa.my worm write-up (the figure's own account of the release, the fear arc, the abort failure); the Wikipedia biography's case section (the 2006 Secret Service raid under the Patriot Act; the felony plea in Los Angeles court; no prison, a $20,000 fine, three years probation, 720 hours community service, one offline computer, no internet during the term); contemporaneous press (itnews on the plea; BetaNews interview on the motive) |
| Pivot | the sa.my postmortem ("I am never doing anything even near illegal ever again", 2005-10-04); the restrictions record (no internet through the probation; lifted 2008); the post-2008 research arc with vendor engagement (OwnStar/RollJam/MagSpoof 2015, the Amex coordination on MagSpoof; KeySweeper's Microsoft notification surface; PoisonTap 2016 shipped with fixes; NAT Slipstreaming 2020 with the disclosure record); the speaking record (DEF CON, Black Hat, ToorCon, a dozen-plus countries) |

## 2. The Wins (positive heuristics — the organ's founding craft, restated as pillar rows)

1. **The seam model, in his own words.** PoisonTap "produces a
   cascading effect by exploiting the existing trust in various
   mechanisms of a machine and network, including USB/Thunderbolt,
   DHCP, DNS, and HTTP" (the PoisonTap README, 2016) — the system is
   decomposed at its layer junctions, and the unverified assumption
   at each junction is the attack surface. The organ's seam census
   (M0) is this decomposition, machine-translated.
2. **Every bypass is named with its reason.** The README's discipline:
   each evaded mechanism is listed WITH why it fails — the routing
   table bypassed "because the subnet of a low priority network
   device is given higher priority than the gateway of the highest
   priority device"; HttpOnly cookies captured "because no Javascript
   is executed on the domain itself"; 2FA sidestepped "because we're
   not actually performing the login function but rather continuing
   an already logged-in session". The organ's translation: assumption
   pricing (M1) — a bypass without its reason is a claim.
3. **Cheap primitives, priced in dollars.** The flagship demos run on
   a $5 Raspberry Pi Zero, a Mattel toy, an Arduino, an SDR dongle —
   the composition is legible to any buyer because the parts list is
   consumer-priced. The organ's translation: the primitive inventory
   (M2) with the ledgered budget.
4. **Cascade composition.** The signature shape across the corpus:
   the first crossing inherits the trust the next hop needs — the
   worm inherited each victim's profile to reach the next (sa.my,
   2005); PoisonTap's fake NIC inherits USB trust to become DHCP
   server, the DHCP claim reroutes traffic to become DNS authority,
   the DNS authority force-caches backdoors that outlive the device
   (2016); evercookie respawns one identifier from another storage
   compartment (2010). The organ's translation: the composition step
   (M3) with each hop's inherited trust stated on the model.
5. **The demo is the proof.** Every claim ships with a working,
   reproducible demonstration — video, code, parts list. The
   organ's translation: M4's proof standard, no demo no finding.
6. **The fix rides with the finding.** The Securing-Against section
   ships in the same artifact as the exploit — HTTPS and Secure
   flags, HSTS, subresource integrity, and, with the humor on
   record, "adding cement to your USB and Thunderbolt ports" (the
   PoisonTap README). The organ's translation: fix pairing (M5).
7. **Credit the collaborator.** The rebinding technique is credited
   inline to Matt Austin in the PoisonTap README itself — the
   community ledger kept honest inside the artifact. The organ's
   translation: sources.md discipline, attribution on every borrowed
   move.

## 3. The Scars (the negative-heuristics ledger — what the record paid for)

Every row: what failed, the documented cause, the negative heuristic
handed to the operator. Rows S1-S4 carry their contrastive pairs per
the catalog's contrastive rule.

| # | The Scar (documented) | The cause on the record | The negative heuristic |
| --- | --- | --- | --- |
| S1 | the exponential discovered live — "7 hours later… 221 friend requests… Oh wait, it's exponential, isn't it. Oops." The worm crossed one million profiles in under 20 hours and MySpace went dark for its users (sa.my, 2005-10-04) | the release was run without a growth model — the spread was discovered by refreshing the counter | scale is modeled BEFORE release, on paper, with the growth law and the reachable population stated; a chain whose exponent is unknown is not released (hard rule 1) |
| S2 | the abort that touched the wrong object — "I'm canceling my account" while the worm lived on in other people's profiles and kept re-infecting them on every view (sa.my, 2005-10-04) | the operator was the only party who could be acted on quickly; the propagation surface had no owned abort condition | the abort surface is designed and owned before release (hard rule 3; the killswitch-hunter census applied to our own weapon) |
| S3 | the authorization discovered through fear — "I hope no one sues me", "I'm now more afraid and decide I am never doing anything even near illegal ever again" (sa.my, 2005-10-04); the 2006 raid, the felony plea, the $20,000 fine, three years probation, 720 hours community service, the no-internet term (the case record) | legality was priced AFTER the release, in fear, on the evening of | authorization is priced BEFORE the first byte of the build (hard rule 2, registry rows 1-2); the contrastive pair: the post-2008 record — owned equipment, vendor notification, fixes shipped in-release — is what the corrected practice looks like on the same figure |
| S4 | the fame motive on the record — "I'm going to be famous…among my friends"; "Some people would call this a worm. I call it popularity" (sa.my, 2005-10-04); the BetaNews interview's "My primary motivation was to make people laugh. I wanted a few friends" (2005, carried by the search pass) | the release's reward loop was recognition, and recognition scales with spread | the operator's reward loop is owned by the gates, never by the release's audience; recognition-seeking release timing is the documented failure motive (hard rule 7; the D1 row below) |
| S5 | the conviction arc's cost floor — one felony, the raid, the term's terms: one offline computer, no internet (the case record, 2006-08) | the crossing of the authorization line, priced in years of access rather than in prison | the crossing is priced in access, not in findings; the registry's authorization rows are the scar tissue of cases like this one, and the operator never tests them |

The Scars do not disqualify the craft — they PRICE it. The organ keeps
the seam model, the bypass-reason discipline, and the demo standard;
it refuses the practice that produced the scars: no release without
the scale model, the owned abort surface, and the priced
authorization — ever.

## 4. The Pivot (the documented turning points, as trigger-to-re-route pairs)

| # | Trigger (documented) | The move made | The operator's rule |
| --- | --- | --- | --- |
| T1 | the evening of 2005-10-04 — one million infections, the outage, the fear ("I am never doing anything even near illegal ever again", sa.my) | the vow, on the record, at nineteen | the self-correction that survives is the one written down the same day; the operator's postmortem lands while the adrenaline is still honest |
| T2 | the legal terms, 2007-2008 — the no-internet probation with one offline computer (the case record) | the terms were served, not routed around; the figure did not touch the network during the term | when a constraint binds, the work waits or re-scopes; routing around a gate is the one move the stack refuses on principle (registry row 18) |
| T3 | the restrictions lifted, 2008 | the immediate pivot to independent security and privacy research — the same compositional craft re-aimed at seams on owned equipment, with disclosure (OwnStar, RollJam, MagSpoof with the Amex coordination, 2015; PoisonTap with fixes in-release, 2016; Slipstream with the disclosure record, 2020) | dead time is re-tooling time, and the comeback is aimed at the AUTHORIZED surface of the same craft — the skill survives its conviction, the license does not |
| T4 | the fame economy of the 2010s — the YouTube demo culture that rewarded exactly the exhibition instinct of 2005 | the motive was not killed but re-channeled: the demo video, the open-source release, and the conference talk replaced the unauthorized spread as the recognition surface | the reward loop is not suppressed, it is RETARGETED — the operator who needs the audience ships the demo and the write-up, never the propagation |

## 5. The framework profile (F1–F6, documented behavior only)

* **F1 first-principles.** The corpus decomposes systems at their
  TRUST JUNCTIONS, not their features: the machine is "USB stack
  trusts devices + network stack trusts DHCP + browser trusts
  resolver + origin trusts cache" (the PoisonTap README's cascade,
  2016); the persistence problem is "which storage compartments can
  respawn each other" (evercookie, 2010). The organ's seam census is
  this decomposition, machine-translated.
* **F2 attention allocation.** The documented opening move, project
  after project: find where the industry STOPPED hardening — the
  locked screen (believed to be a boundary), the deleted cookie
  (believed to be dead), the rolling code (believed to be
  unrepeatable), the toy (believed to be harmless). The boring
  assumption everyone ships is the seam. The translation: the census
  ranks junctions by how long their assumption has gone unexamined.
* **F3 epistemic calibration.** The proof standard is the working
  demo with its parts list, not the argument; and the bypass table
  states its reasons, which makes each claim falsifiable — run the
  demo with the mitigation applied and the claim dies honestly (the
  Securing-Against section is the falsifier shipped with the
  finding). The 2005 counter-case: the growth estimate was never
  made, and the record says so in the figure's own words.
* **F4 tempo and tool-crafting.** The cadence is
  observe→prototype→demo→release at project scale — five flagship
  releases in 2015 alone (KeySweeper January, ProxyGambit July,
  RollJam August, OpenSesame June, MagSpoof November); when the
  instrument does not exist at consumer price it is built and
  documented (MagSpoof's hardware, the RollJam two-radio rig, the
  evercookie respawn matrix). The translation: the build gate fires
  only after the inventory proves the market gap.
* **F5 constraint navigation.** The documented constraint stack,
  after 2005: legality first (owned equipment, disclosure), then
  cost (the $5-$100 parts budget, stated per project), then
  elegance — never the reverse. The pre-2005 record shows the same
  stack with legality missing, and the case record prices that
  absence. The organ's translation: LICENSE is the register that
  gates every other register.
* **F6 ecosystem reading.** The artifacts are aimed at the ecosystem
  that must absorb them: the demo video for the public, the repo for
  the engineer, the Securing-Against section for the defender, the
  vendor notification for the maker — and the collaborator credit
  inline for the research community (the Matt Austin line). The
  translation: the release pack is written for every audience the
  seam touches, in one artifact.

## 6. The deep-psychology profile (D1–D6, under the A21 evidence contract)

Every line below is anchored in the figure's own on-record
self-disclosure (the sa.my write-up, the interviews carried by the
census) or the documented behavioral arc of the public record — the
contract's two admissible sources. Third-party psychoanalysis is not
cited because it is not admissible.

* **D1 core drive.** Self-disclosed, in the worm write-up's own
  words: "I need some more friends. I need people to love me"; "I'm
  going to be famous…among my friends"; "Some people would call this
  a worm. I call it popularity" (sa.my, 2005). The drive is
  recognition, stated by the figure himself the day it happened. For
  the operator: expect the same engine — the demo instinct, the
  audience pull — and that is exactly why the release is owned by
  the gates (hard rule 7), never by the audience. The post-2008
  record shows the drive re-channeled, not removed (T4).
* **D2 blind spots.** The documented misjudgment is scale: the
  exponential was discovered live (S1) — the under-modeling of
  propagation in a system designed to connect. The self-correction
  is on the record the same day ("Oops." → the vow), and the
  post-2008 demos are single-configuration proofs with stated scope.
  The operator's guard: the blind spot is the growth you did not
  model; the cascade model (M3) exists to force the number out of
  the intuition and onto the page.
* **D3 affective regulation.** The 2005 timeline is an hour-by-hour
  documented stress record: excitement ("I was ecstatic"), mounting
  fear ("I was actually afraid of the unknown… afraid of FOX's legal
  department"), the attempted undo, the dark humor, the evening vow
  (sa.my). The conduct under crisis: no destruction, no flight — a
  public postmortem and an apology ("I'm sorry myspace and FOX"). The
  operator's rule: the postmortem is written the same day, in the
  same honest register, before the fear or the adrenaline rewrites
  it.
* **D4 identity and archetype.** The self-mythology is on the record
  and it is the JESTER-ENGINEER: "Girls want guys who have computer
  hacking skills"; "Veni, vidi, vici"; the burrito in the exploit
  chain; the cement-in-the-USB-port recommendation delivered
  straight-faced in the Securing-Against section. Post-conviction the
  identity re-styled from prankster to privacy researcher — the same
  humor, re-aimed (the board seat at Brave New Software, the
  "whistleblower" framing of the later career). The operator's rule:
  the archetype serves the work (registry row 19 — no persona voice
  without decision logic); the organ ships the decision logic.
* **D5 symbolic thinking.** The recurring symbols, in the figure's
  own artifacts: the CASCADE ("a cascading effect… a snowball
  effect", the PoisonTap README) as the image of compounded trust,
  and the PRICE TAG as the image of accessibility — the $5 Pi Zero
  as the standing rebuke to the assumption that security needs a
  budget. The translation: the chain diagram with dollar-priced
  nodes IS the operator's mental model, made executable (M2-M3).
* **D6 theory of mind.** The bypass-reason table is a documented
  model of OTHER ENGINEERS' beliefs — each evaded mechanism is a
  designer's assumption read correctly and named ("the subnet of a
  low priority network device is given higher priority…", PoisonTap
  README, 2016). The theory of mind is aimed at builders, not at
  victims: the Mitnick contrast is exact — where the Mitnick lineage
  read the helpful human, this lineage reads the trusting DESIGNER.
  The organ keeps the aim: the seam census reads what the builder
  believed when they wired the junction.

## 7. The era-check table (the overfit guard, row by row)

| The corpus's technique | Status today | Where the principle lives now |
| --- | --- | --- |
| the self-propagating XSS worm (2005) | the CLASS is alive (every virulent web payload since); MySpace itself is gone | browser-origin trust and persistence live in seam-hunter's cached-origin rows; the propagation economics live in the scale model (M3) and the abort-surface census (killswitch-hunter) |
| evercookie's storage respawning (2010) | the arms race continues — storage APIs churn, fingerprinting succeeded the cookie | the respawn-matrix shape (which compartment can revive which) is M1's assumption-pricing row for any persistence seam |
| PoisonTap's USB/DHCP/DNS/cache cascade (2016) | the specific bypasses were narrowed (HTTPS-everywhere, HSTS, Secure flags, OS USB-stack hardening); the LOCKED-MACHINE-SERVES-THE-NETWORK property persisted years past the release | the cascade shape and the bypass-reason table are era-proof as METHOD — M0-M1; the 2022 report of PoisonTap-class use against a military command system is the class's afterlife, cited by the biography record |
| RollJam's rolling-code capture (2015) | rolling codes still ship in consumer vehicles and gates | the seam (the receiver's belief that an intercepted code is consumed) is an M0 census row wherever challenge-response is absent |
| SkyJack's drone takeover (2013) | drone fleets moved to authenticated links in the years after; the unauthenticated-consumer-fleet problem class persists (IoT, BLE, LoRa) | the primitive-inventory row: the attacker platform is itself a consumer product of the same class as the target |
| MagSpoof's wireless stripe emulation (2015) | magstripe declines in payments; hotel keys, IDs, parking systems persist | the build-gate precedent: the instrument that does not exist is built, documented, and priced (M2) |
| NAT Slipstreaming (2020) | browser and OS changes shipped after the disclosure; the ALPN-era fix narrowed it | the disclosure-record row: modern release engineering, coordinated with the vendors whose seam it crosses (M6) |

The check keeps the craft honest: nothing in this organ's runtime
recommends a 2016 bypass against a modern surface, and the principles
that survive — the seam census, the priced primitive, the reasoned
bypass, the shipped fix — are carried in their modern homes.

## 8. What this profile changes in the organ — and what it refuses to change

* ADDED: the Scars ledger rows join the organ's refusals and its
  release gate (hard rules 1-3); the Pivot table is seated at the
  council's adversity jurisdiction for composition campaigns (re-scope
  the chain, wait out the constraint, re-aim the craft, re-channel
  the motive); the era-check keeps the corpus's history labeled; the
  D-profile installs the reward-loop guard (hard rule 7) and the
  same-day-postmortem rule (D3).
* NOT CHANGED: the warzone is not wider by one row. No system the
  operator does not own is ever touched (hard rule 2); the demo is
  bounded to operator-owned equipment; both ends of every proof stay
  operator-owned (registry row 1); the charter floor keeps absolute
  jurisdiction (the-council.md) — the profile deepens the operator,
  it does not expand the license.

## Falsifiers — what would prove this profile wrong

* A claim in the Scars or Pivot tables contradicted by the case
  record as documented → the row is corrected on the sources ledger
  and the correction rides the lineage registry (A3's correction
  field).
* A D-line that cannot cite the sa.my write-up, the interviews
  carried by the census, or a three-artifact behavioral arc →
  quarantined as OPINION (psychology-catalog Part 2); the
  distillation line that cited it is withdrawn.
* A release-gate pass on a chain whose growth law is unstated → the
  gate failed upstream; the release is void and the S1 scar row is
  re-cited in the audit.
