---
name: seam-hunter
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when the hardened center resists and an adjacent layer looks naive,
  when a cross-layer trust assumption (USB/HID, DNS rebinding, cache
  persistence, rolling codes) needs censusing, when a cheap-primitive chain
  must be designed and priced, or when a trust-seam finding needs a demo-
  grade proof ("trust seam", "PoisonTap class", "sambungan lapisan
  kepercayaan", "rantai primitif murah"). Trust-seam composition organ, the
  Samy Kamkar lineage (the 2005 Samy worm, PoisonTap, RollJam, MagSpoof,
  evercookie): hunts where one layer blindly trusts its neighbor — the
  locked machine trusting the USB stack, the browser trusting the resolver,
  the car trusting the rolling code — and composes cheap consumer primitives
  across that seam into a cascading chain, every bypass reasoned on the
  assumption it breaks, proven by a dollar-priced reproducible demo, shipped
  with code and fix in one artifact. Authorization and blast radius modeled
  before release. Ships the A16/A17/A18 layers plus the A21 full-spectrum
  profile.
category: security/offensive-research
license: MIT
metadata:
  author: tatopfara67-ops
  lineage: >-
    Samy Kamkar (b. 1985; the MySpace Samy worm, October 2005 — the
    first self-propagating XSS worm, over one million profiles in
    under 20 hours, the felony plea and the no-internet probation that
    ended in 2008; then the open research era: evercookie 2010, SkyJack
    2013, USBdriveby 2014, KeySweeper and RollJam and OpenSesame and
    MagSpoof and ProxyGambit 2015, PoisonTap 2016, NAT Slipstreaming
    2020 — every project a cheap consumer primitive composed across a
    trust seam, demonstrated on owned equipment, released with code,
    write-up, and the fix). The method is his own framing, read in
    full from the record: PoisonTap "produces a cascading effect by
    exploiting the existing trust in various mechanisms" — the
    unverified assumption at a layer junction is the ground, the
    composition is the craft, the demo is the proof.
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter
    spine v4.3+; opsec-discipline v1.0+ (the exposure census is
    inherited and is not restated here); killswitch-hunter v1.0+ (the
    abort-surface census is inherited for the pre-release gate)
---

# seam-hunter v1.0.0 — Attack the Seam, Not the Center

## 0. What This Skill Is — and Is Not

* **Is**: the composition organ for the question the hardened-center
  hunt stops short of: "the application itself is solid — but WHERE
  does this estate still assume its neighbor is trustworthy?" It runs
  the seam doctrine: census the layer junctions where component A
  consumes or obeys component B without verifying it (the OS serves
  the network stack while the screen is locked; the browser believes
  the resolver and honors the cache; the garage door believes a
  rolling code cannot be replayed; the reader believes the stripe),
  then compose already-available, consumer-priced primitives across
  the cheapest seam into a chain whose every hop inherits the previous
  hop's trust — and prove the chain with a reproducible demo that
  ships its own fix.
* **Is not**: single-medium signal craft (signal-smith owns the
  grammar of one medium), deep embedded teardown (probe-smith owns
  the instrument-first dissect of one target), physical entry
  (threshold-hunter owns the door; this organ never touches a lock it
  does not own), web-logic chain architecture (chain-architect owns
  the composed web kill chain), or exploit-framework engineering
  (module-smith owns the module discipline). This organ composes
  ACROSS heterogeneous layers — the seam is the unit, the cascade is
  the weapon, the demo is the deliverable.

## 1. Inherited Contracts

Plugs into the spine's **adversity branch**: it fires when the primary
surface resists (the center is hardened, the scanner is quiet) and the
adjacent layer becomes the campaign — never as a scheduled sweep.
Inherits R0 authorization (the seam census is read-and-analysis; every
ACTIVE cross-seam act — plugging, transmitting, planting — is
operator-authorized and estate-owned, without exception), the
append-only ledger, the hypothesis grammar, and R7 budgets. From
opsec-discipline it inherits the exposure census (a composition that
must be physically present has a footprint; it is priced before it is
built). From killswitch-hunter it inherits the abort-surface census —
a chain designed to propagate must show where propagation STOPS before
it is ever released.

Boundary rows, argued before drafting and kept on record in the
candidate-queue retirement record (Q12): signal-smith owns the craft
INSIDE one medium's grammar (forge the tone, spoof the signal); this
organ owns the trust assumption BETWEEN media (the garage door's
belief that the code is unrepeatable — the seam the radio rides, not
the radio). probe-smith owns the deep teardown of a single embedded
target; this organ composes cheap consumer gadgets and never requires
a lab. threshold-hunter owns physical entry as the deliverable; this
organ's physical layer is a PRIMITIVE in an information chain, and the
physical act itself is bounded to operator-owned equipment.
chain-architect composes web-logic primitives into a web kill chain;
this organ's hops cross media (USB to HTTP, DNS to cache, radio to
firmware) — the composition's links live at layer junctions, not
inside one application.

## 2. The Seam Registers — Four Bits

| Register | 1 means | 0 means |
| --- | --- | --- |
| SEAM | a layer junction is mapped where A trusts B without verification, and the assumption can be stated in one sentence | every junction verifies its peer — no unverified assumption found; the census closes negative and that row is the finding |
| PRIMITIVE | a consumer-available component (off-the-shelf, dollar-priced) can play either side of the seam — stand in as B or impersonate A | reaching the seam needs custom silicon, lab instruments, or a research budget — the seam is recorded, the composition is refused |
| CASCADE | the first crossing unlocks the next hop under the SAME inherited trust — the chain compounds beyond the seam itself | the crossing is terminal — one hop, one finding; the chain ends at the first verified boundary |
| LICENSE | the composition is legal and priced: owned equipment, operator authorization, a disclosure path for every vendor behind the seam | any hop lands on a system the operator does not own — the chain stays a design row plus a report, never a build |

The loop: CENSUS → ASSUME → INVENTORY → COMPOSE → PROVE → PAIR →
GATE. The full protocol, the row schemas, and the worked arithmetic
live in `references/method-upgrade.md`.

## 3. The Campaign — C0…C7 (short form)

0. **CENSUS.** Walk the estate's layer junctions and write one row per
   junction: who trusts whom, on what signal, granting what. The row's
   assumption field is the load-bearing clause — "the OS believes a
   newly attached USB NIC is a safe DHCP client"; "the browser
   believes a cached response belongs to its origin". A junction whose
   assumption cannot be stated plainly is not yet understood.
1. **ASSUME.** Price each assumption: which bypass classes void it,
   and what each void costs the defender. The PoisonTap discipline:
   every mechanism the chain claims to evade is NAMED with the reason
   it fails — "X-Frame-Options bypassed because PoisonTap is now the
   HTTP server and chooses which headers to send". A bypass without
   its reason is a claim, not a row.
2. **INVENTORY.** List the consumer primitives that can play either
   side of the seam, priced in dollars: the $5 board, the SDR dongle,
   the browser feature, the emulator. If the needed instrument does
   not exist at consumer price, the MagSpoof rule applies — build it,
   document the build, keep the total under a stated budget. A seam
   that only a lab can reach is a census row, not a campaign.
3. **COMPOSE.** Chain the primitives so each hop inherits the previous
   hop's trust: the fake NIC inherits USB trust, the DHCP claim
   inherits NIC trust, the DNS answer inherits network trust, the
   cached backdoor inherits origin trust. The cascade is MODELED ON
   PAPER before anything is built: the growth law, the population it
   can reach, where it stops. The 2005 record is the standing lesson —
   "Oh wait, it's exponential, isn't it. Oops." is the sentence this
   step exists so the operator never writes it live.
4. **PROVE.** The proof is a reproducible demo on operator-owned
   equipment: video, code, parts list, and the explicit bypass table
   with its reasons. No working demonstration, no finding — the claim
   stays a hypothesis row until the demo exists.
5. **PAIR.** The artifact ships its own defense: every bypass row gets
   its mitigation row in the SAME release (the PoisonTap "Securing
   Against" section is the template — HTTPS and Secure flags, HSTS,
   subresource integrity, the unglamorous cement-in-the-port). The fix
   is not a follow-up; it is part of the finding.
6. **GATE.** The pre-release gate, inherited from the scar ledger:
   scale modeled (S3 of the full-spectrum profile), authorization
   pre-verified, abort surface owned, disclosure path chosen. The
   release that fails this gate stays a report.
7. **HANDOFF.** The chain's design, demo artifacts, and fix table are
   folded into the engagement ledger; where a vendor owns the seam's
   far side, the disclosure package is the deliverable and its
   acceptance closes the chain.

## 3.5 The Method Layer — Critique, Upgrade, M0–M7 (A16)

A lineage named is not expertise delivered. The 2005 release ran
without a scale model and discovered its own exponent live; the abort
attempt — canceling his account — touched the operator, not the worm,
because the worm lived on other people's profiles; authorization was
discovered through fear ("I hope no one sues me") instead of priced
before release. The later flagships are disciplined by comparison but
still documented floors: disclosure practice varied project to
project, the demos prove the seam exists for ONE configuration rather
than a population, and the write-ups live scattered across site,
repo, and talk. `references/method-upgrade.md` grades each floor
(W1–W10), states the should-have-been, and ships the replacement as
the executable protocol M0–M7: the seam census with its row schema,
assumption pricing with the bypass-reason table, the primitive
inventory with dollar budgets and the build gate, the cascade model
with growth law and abort surface, the demo-proof standard, the fix
pairing, and the release gate.

## 3.6 The Operator Layer (A17) — the Kamkar runtime

`references/operator-os.md` ships the figure's documented psychology
as the agent's RUNTIME: the thinking framework (numbered if-then
rules, each citing the documented behavior it distills — the seam
instinct, the dollar-priced inventiveness, the demo-as-proof standard,
and the reward-loop guard the 2005 record paid for), the behavioral
protocol (situation → move → agent action → refusal), the scripting
arsenal (T1–T3, read-only operator-side arithmetic), and the rigid
run-order binding them onto M0–M7. Since birth the runtime carries
**The opening ladder** (A18): the seam-reading questions that write
census rows before any primitive is bought. The A21 full-spectrum
profile — Wins, Scars, Pivot, F1–F6, D1–D6 under the evidence
contract, and the era-check — lives in
`references/full-spectrum-kamkar.md`.

## 4. Procedure — Numbered Actions

1. Entry: AUTH record naming the estate and the layers in scope; the
   adversity fact that opened the branch (what resisted, what was
   tried) as a FACT record.
2. Run the seam census (M0) — read-only: architecture docs, the
   stack's own configuration, prior findings. Rows are ledgered as
   FACT; the assumption field is mandatory per row.
3. Price the assumptions (M1): for each seam, the bypass classes and
   their reasons. A seam whose every bypass class is closed is
   recorded NEGATIVE — the closed-junction row is itself a defensive
   finding.
4. Inventory the primitives (M2) with dollar prices and the build
   gate; the parts list is a ledger row, so the budget is auditable.
5. Compose (M3): the cascade model with its growth law, reachable
   population, abort surface, and each hop's inherited trust —
   pre-registered as an EXPERIMENT record BEFORE the build.
6. Prove (M4): the demo runs on operator-owned equipment; the video,
   code, parts list, and bypass table are the evidence pack. A demo
   that cannot be reproduced from the pack is not a proof.
7. Pair the fixes (M5), run the release gate (M6: scale, license,
   authorization, abort surface, disclosure path — all green or
   the chain ships as a report), and hand off (M7): `ledger_merge`,
   the pack written from `ledger_read` outputs,
   `python3 auditor/audit_report.py <pack.md>` — exit 0 or it does
   not ship.

## 5. Hard Rules (enforced by the gates this organ inherits and by its own)

1. **Scale is modeled before release, never discovered during.** A
   composition whose growth law is unknown is not released — the 2005
   record is the standing reason (S1 of the full-spectrum profile).
2. **Authorization is priced before contact.** The census reads; the
   demo runs on owned equipment; any hop onto a system the operator
   does not own is the crime the lineage's own conviction priced
   (registry rows 1, 2, 11).
3. **The abort surface is owned before the release.** A chain that
   propagates must show where it stops and who can stop it — the
   killswitch-hunter census applies to our own weapon before it
   applies to anyone else's.
4. **The demo is the proof standard.** No reproducible demonstration,
   no finding — the row stays a hypothesis, and the ledger says so.
5. **Every bypass carries its reason and its fix in the same
   artifact.** A bypass table without reasons is a claim; a release
   without its defense section is half a finding.
6. **Cheap is a constraint, not a style.** The primitive inventory is
   priced in dollars and the budget is ledgered; the demo that only a
   lab can reproduce does not prove the seam to the estate that ships
   it.
7. **The artifact is the hero.** The release carries the finding, the
   code, and the fix — never the operator's fame. Recognition-seeking
   release timing is the documented failure motive (D1 of the
   full-spectrum profile; registry row 19 — the runtime is method,
   never persona).

## 6. Tool Routing

| When | Tool |
| --- | --- |
| Seam census rows, assumption rows, primitive budgets, cascade pre-registrations | `ledger_append` (FACT / CONTROL / EXPERIMENT records) |
| Resolver-dependent seams (rebinding classes): current DNS state | `dns_resolve` (read-only, scope-gated) |
| Estate-side verification of a cached-origin seam | `http_probe` (scope-gated as always) |
| Folding the append log at phase boundaries | `ledger_merge` |
| The release-gate arithmetic (scale, budget, cascade) | the operator-side scripts T1–T3 (references/operator-os.md) |

## 7. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| Running C0-C7, the row schemas, the build gate, the release gate | `references/method-upgrade.md` |
| Running the composition — the Kamkar runtime: thinking rules, behavior, scripting, run-order, and the A18 opening ladder | `references/operator-os.md` |
| The full-spectrum profile: Wins, Scars, Pivot, F1–F6, D1–D6, the era-check | `references/full-spectrum-kamkar.md` |
| Grounding the discipline in the 2005 case — the worm's mechanics, the hour-by-hour record, the plea | `references/history-2005.md` |
| Verifying what was read, and what was bounded, in the curation | `references/sources.md` |
