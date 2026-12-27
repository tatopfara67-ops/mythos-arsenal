---
name: threshold-hunter
version: 1.1.1
type: ai-skill
architecture: package
description: >-
  Use when the engagement scope contains access-control-adjacent surfaces —
  door controllers, badge enrollment portals, IP cameras, VMS platforms,
  elevator/OT controllers, smart locks, kiosks — and the physical layer must
  be enumerated; when a boundary decision composes multiple OR conditions
  and privilege may leak through the composition; when exit-only surfaces
  (pre-auth, status, health, unsubscribe, webhook, error paths) need a
  census before the guarded front is attacked; when a credential or token
  structure needs its signed/replayable/fixed-field audit; or when the
  report must measure detection and response, not only entry ("akses fisik",
  "lapisan fisik", "pintu", "kunci", "badge", "kartu akses", "Wiegand",
  "OSDP", "sensor REX", "batas kepercayaan fisik", "tangga masuk", "entry
  ladder", "jalan keluar", "egress", "OR-logic", "pemisahan komponen",
  "kunci pabrik", "keyed alike", "deteksi dan respons", "fix pair"). The
  Deviant Ollam lineage — the physical trust boundary translated to the
  information layer.
category: security/legend-lineage
license: MIT
metadata:
  author: tatopfara67-ops
  lineage: >-
    Deviant Ollam (physical penetration specialist with The CORE
    Group; Director of Education, Red Team Alliance; TOOOL US board
    14 years, longest-serving; SAVTA Professional Safe Technician;
    GSA Safe and Vault Inspector; NFPA Fire Door Inspector; founder
    of the DEF CON Lockpick Village and the Gringo Warrior and
    Escalator Action contests) — "Practical Lock Picking" (Syngress,
    2nd ed. 2012) and "Keys to the Kingdom — Impressioning,
    Privilege Escalation, Bumping" (Syngress 2012); DEF CON 13
    "Introduction to Lockpicking and Physical Security" (2005);
    "The Search for the Perfect Handcuff Key" (DEF CON 18, 2010);
    "Safe to Armed in Seconds" (DEF CON 19, 2011); "Hacking Hotel
    Locks" (The Next HOPE, 2010, carrying Barry Wels and Han Fey
    material with credit); "Mastering Master-Keyed Systems" (HOPE
    9, 2012 — Matt Blaze's rights-amplification attack taught
    publicly); "Elevator Hacking — From the Pit to the Penthouse"
    (HOPE X and DEF CON 22, 2014, with Howard Payne); "This Key is
    Your Key, This Key is My Key" (HOPE 11, 2016 — factory
    keyed-alike locks); "The Search for the Perfect Door" (ShakaCon
    2016, growing into "I'll Let Myself In" BSides Orlando and Wild
    West Hackin' Fest 2017); "You're Probably Not Red Teaming" (SANS
    ICS 2018); "Penetration Testing and Emotional Intelligence"
    (AwarenessCon 2019, after the Iowa custody incident); "Through
    the Eyes of a Thief" (LMG 2019, DakotaCon 2023); "Implantable
    RFID" (BSidesRDU 2024); "Shit's on Fire, Yo" (CackalackyCon
    2024); the Darknet Diaries episode 134 record (2022); eighth
    and final candidate-queue execution of the lineage-smith forge
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter
    spine v4.3+; skill-mythos charter v1.19+; an authorized
    engagement whose scope includes the access-control-adjacent
    surfaces being enumerated — no covert-entry execution, no human
    pretexting, and no actuation against life-safety systems is
    performed by this organ (read-only boundary analysis; the
    hands-on physical craft stays bounded in the lineage record)
---

# threshold-hunter v1.1.0 — The Deviant Ollam Lineage

## 0. What This Skill Is — and Is Not

* **Is**: the physical trust boundary as a hunting method — the
  organ that treats the outermost edge every network inherits (the
  door, the badge, the reader, the controller, the credential
  format, the exit path) as an enumerable, priceable, probeable
  attack surface at the information layer. Its unit of work is the
  boundary decision: what mechanism enforces passage, who installed
  it, what assumptions it makes, what opens it without credentials,
  and what happens when the operator's probe arrives. The method —
  the surface census, the cost-ordered entry ladder, the egress
  reversal, the OR-composition probe, the credential assumption
  audit, the detection ledger, the fix-pair close — is §2 and §5.
* **Is not**: the hardware teardown organ — chip-level firmware
  extraction over UART/SPI/JTAG buses is probe-smith's ground; this organ works
  the access-control system's logic and interfaces, not its silicon.
  Not the web authz organ — mapping identity and session logic,
  token lifecycles, and OAuth flows is auth-boundary-mapper's
  ground; this organ owns the MECHANISM class of
  passage control, not the identity model behind it. Not the scan budget organ — the cost of probing the target's
  network surface is scan-economist's ground; this organ's ladder prices ENTRY
  TECHNIQUES against each other — a different currency. Not the
  operator footprint organ — the operator's own trail is
  opsec-discipline's ground; this organ's detection ledger measures
  the TARGET's detection and response, not the operator's hygiene. Not the oracle-probing organ — halving
  tests by expected information against a binary oracle is
  adversary-tracker's ground; this organ probes a DIFFERENT oracle
  structure — an OR of credential conditions where isolation, not
  halving, is the revealing move. Not a covert-entry trainer: the lineage's
  hands-on craft (picks, shims, under-door tools) is real knowledge
  but a human operator's runtime, not an AI agent's; the house
  translation keeps its DECISION LOGIC and bounds the execution
  (§7 hard rule 3).
* **Engagement-frame note (the translation, on record)**: the
  lineage's corpus was written for physical penetration testers who
  walk up to buildings with a field bag. The authorized engagement
  of this house is remote and text-protocol-bound. What carries
  over unchanged is everything that is INFORMATION about the
  boundary: the cost ordering of entries, the egress reversal, the
  OR-composition weakness, the installation-over-design audit, the
  credential format assumptions, the detection measurement frame,
  the fix-pair discipline. What does not carry over is the body in
  the hallway — and the organ says so at every layer rather than
  pretending otherwise.

## 1. The Lineage (attribution)

**Deviant Ollam** — physical penetration specialist; TOOOL US board
for 14 years (its longest-serving member); The CORE Group; Director
of Education at Red Team Alliance; author of "Practical Lock
Picking" and "Keys to the Kingdom"; SAVTA-certified safe technician;
300-400+ conference talks on record, from DEF CON 13's lockpicking
introduction through the "Perfect Door" to "I'll Let Myself In"
methodology chain; the Darknet Diaries record where the checklist
was narrated. The full career, corpus census, and reading ledger:
`references/lineage-ollam.md`; the sources on record:
`references/sources.md`.

## 2. The Five Laws of Threshold Hunting

1. **The entry ladder is cost-ordered — cheap before clever, every
   time.** The lineage's door checklist is not a menu of tricks,
   it is a price list: tug the handle (free) before the hinges
   (screwdriver) before the latch gap (shim) before the lock
   mechanism (picks) before the electronic layer (protocol
   attacks) — and the lineage's documented preference is to keep
   looking for the even cheaper way in even when a workable
   technique is already in hand ("a simpler technique that lets
   just anyone walk right in with maybe no tools at all"). The
   doctrine under it: "good enough, consistently" beats
   brilliant-once — a finding a client can act on at rung two
   outranks a wizard demo at rung six. The organ's translation:
   never spend an expensive probe on a boundary while a cheap
   rung is still untested, and when the cheap rung works, that —
   not the deep technique — is the headline finding.

2. **Reverse the direction — every door is also an egress.** The
   checklist's terminal move, narrated in the Darknet Diaries
   record: "he starts looking at the whole thing backwards.
   Instead of getting into this door, how do people get out?" The
   egress side is designed to open WITHOUT credentials and WITHOUT
   suspicion — crash bars, request-to-exit sensors, fire code's
   non-negotiable exit rights — and the REX sensor story is the
   canonical lesson: a trust mechanism whose whole job is to fire
   on ambiguous stimulus (a temperature change, a motion) can be
   triggered from the OUTSIDE through the door crack. The organ's
   translation: before attacking the guarded front of any system,
   census the exit-only surfaces — pre-auth endpoints, health and
   status pages, unsubscribe and notification-suppression links,
   webhook receivers, error paths — and test, read-only, whether
   the system's own convenience sensors open them from outside.

3. **OR-logic leaks privilege — isolate the components.** Matt
   Blaze's rights-amplification attack (2003), taught publicly by
   this lineage at HOPE 9: a master-keyed lock opens if EITHER the
   change key's pins OR the master key's pins align, so an
   attacker holding the low-privilege key can recover the master
   combination pin-by-pin — the OR is the vulnerability, and the
   oracle is the lock's own open/no-open bit. The general law the
   attack states: wherever a check passes if ANY of several
   conditions is true, component-isolation probing reconstructs
   the privileged combination. The organ's translation: every
   authorization decision observed to OR together multiple
   conditions (user-tier OR feature-flag OR partner-grant OR
   legacy-allowlist) is a master-keyed system wearing a web
   costume — set exactly one component per request, log the
   oracle's answer, and the privileged set reveals itself.

4. **Installation beats design — audit the integrator before the
   engineer.** The law-firm door in the lineage record fell to a
   torn report cover because the ELECTRONIC STRIKE was
   misinstalled — not because the lock was weak, not because the
   cipher was broken. The lineage's recurring finding across its
   whole corpus (hotel locks, gun safes, elevators, doors) is that
   trust boundaries fail at deployment: backwards hinges, missing
   strike plates, factory keyed-alike defaults, code-violation
   shortcuts, controllers left on defaults. The organ's
   translation: before attacking a mechanism's design, audit its
   installation surface — configuration, defaults, deployment
   artifacts, integrator shortcuts — because that is where the
   population of real failures lives.

5. **Detection is the deliverable — and every finding ships with
   its fix.** The lineage's own reframing of the 100% entry rate:
   "You're always gonna get in ... The question is are we
   detected? Is there a response? How competent is that
   response?" — entry is the given; detection latency, response
   presence, and response competence are the MEASUREMENTS. And
   because "the value isn't in the success of the tester. It's in
   the deliverable", every flaw the ladder finds is reported WITH
   its mitigation — the lineage's talk descriptions make the
   pairing explicit ("solutions to every single one of these
   problems"), and the organ's canonical pair is the industry's
   own: Wiegand's plaintext 26-bit credential (no mutual
   authentication, cloneable, replayable) to OSDP's Secure Channel
   (AES-128, supervised, the federal-required upgrade). A finding
   without a fix row is a trophy; the lineage ships reports.

## 3. The Method Layer — Critique, Upgrade (A16)

The organ is born with the A16 layer (the 36th method-upgrade
module on record). The full critique of the published Ollam art
(the six weaknesses W1-W6: the hands-on execution layer with no
remote-executable protocol; the drifting unversioned methodology
talk; the taxonomy that never became a selection rule; the 100%
entry claim as interview speech; the human-only cover-identity
doctrine; the paywalled books under a free chain) and the
replacement protocol M1-M6 (the entry-ladder enumeration with
verdict rows; the egress reversal census; the OR-oracle privilege
probe; the credential-format assumption audit; the
detection-as-finding ledger; the fix-pair closure audit) live in
references/method-upgrade.md — each method stated as inputs,
environment, execution logic, and validation gates, per the house
authoring contract.

## 4. The Operator Layer (A17) — the Ollam runtime

The organ is born with the A17 layer (the 31st operator-os module
on record): the thinking framework (the Eyes-of-a-Thief perception
loop — "here's what you see; now here's what I see"; the Antwerp
wall lesson — investment concentrates on the named interface, the
adjacent component is the path; the 100%-entry reframing into a
measurement frame; Resist/Recognize/React), the behavioral
protocol R1-R6 with refusals (read-only against life-safety
surfaces; no human pretexting; every rung verdict recorded,
negatives included), the scripting arsenal T1-T5 (the Wiegand
26-bit decoder, the entry-ladder ledger, the egress-surface
enumerator, the OR-probe matrix planner, the detection-ledger
formatter — all read-only operator-side tooling), and the rigid
run-order S1-S6 — all shipped in `references/operator-os.md`.
Since v1.1.0 it also ships **The opening ladder** (A18): where
Ollam's candidates come from — the perception layer that PRODUCES
ranked Antwerp-wall, egress-reversal, and OR-composition candidates
from the second reading before any rung is climbed (rungs write
annotation rows, never probes; ranking rationale stated; generation
falsifier on record; the second-reading kit is the pinned annotation
row set).

## 5. Procedure — Numbered Actions

1. **Scope the physical layer (the inventory)**. Enumerate every
   access-control-adjacent surface the engagement letter actually
   covers — door controllers, badge enrollment portals, IP
   cameras, VMS platforms, elevator or OT controllers, smart
   locks, kiosks, badge printers. For each: vendor, model,
   version, exposed interfaces, documentation trail. Out-of-scope
   devices are recorded as BOUNDED, not attacked (hard rule 5).
2. **Run the entry ladder (M1)**. For each inventoried boundary,
   execute the cost-ordered rungs, cheapest first: open/unguarded
   state; installation and configuration error; default or
   factory credential (the keyed-alike rung — public default
   keys, demo tokens, shared SDK secrets); credential-format
   assumption failure (M4 overlap — decode the token structure
   before attacking its crypto); protocol logic attack; and only
   then cryptographic or design-level analysis. Every rung gets a
   ledger row: technique, cost class, verdict, evidence artifact.
   A skipped rung needs a reason on the same row.
3. **Reverse the direction (M2)**. Census the exit-only surfaces:
   pre-auth endpoints, health and status pages, unsubscribe and
   notification-suppression flows, webhook receivers, error and
   recovery paths. Test external triggerability read-only — an
   unauthenticated stimulus that opens a protected state is the
   REX sensor finding.
4. **Probe the OR-oracles (M3)**. For every decision point that
   OR-composes authorization conditions, run the
   component-isolation matrix: exactly one condition set per
   request, oracle answer logged, rate-paced. Reconstruct the
   privileged combination; record non-decomposable systems as
   negatives (also knowledge).
5. **Audit the credential formats (M4)**. For each token or
   credential structure observed: build the structure table
   (fields, widths, tenant or facility markers, parity or
   checksum, signature coverage, replay protection), then price
   the assumptions — what is merely FORMATTED (cloneable) versus
   what is AUTHENTICATED (challenge-bound). State the upgrade row
   where the standard provides one.
6. **Instrument detection (M5)**. Every probe above writes a
   detection-ledger row: timestamp, request class, response
   signature (WAF block, rate limit, captcha challenge, alert
   signal, no response). The engagement cannot close with an
   empty detection ledger on an in-scope boundary unless the
   boundary is declared detection-free on record.
7. **Close with fix-pairs (M6)**. Every finding gets its
   mitigation row, sourced from the vendor or the standard layer
   (misinstalled strike to integrator remediation; keyed-alike
   default to rekeying at procurement; Wiegand to OSDP Secure
   Channel; missing rate limit to the proxy layer). The report
   fails its own audit if any finding ships without one.
8. **Report**. Through report-templates.md and the VRT/CVSS
   routing of the spine; the ladder's cheapest successful rung is
   the headline, the detection ledger is the measurement section,
   and the fix-pairs close every row.

## 6. Tool Routing

| Need | Route |
| --- | --- |
| Enumerate access-control surfaces in scope | arsenal_route + js-recon and api-surface-mapper organs for the web-adjacent interfaces; this organ's T3 for the exit-only census |
| Decode or sanity-check a 26-bit Wiegand-style credential | this organ's T1 (offline bit math, no RF hardware) |
| Plan and pace the OR-probe matrix | this organ's T4; scope_check before the first request; http_probe with canary discipline for the oracle reads |
| Ledger the ladder | this organ's T2 + the engagement's R-NNN ledger (ledger_append) |
| Detection ledger | this organ's T5; ledger_summary at close |
| Classify and score findings | vrt_classify + cvss3_score (spine routing) |
| Report | report-templates.md; auditor audit_report as the grounding gate |

## 7. Hard Rules

1. **Cheap first, always.** No expensive technique is executed on
   a boundary while a cheaper rung is untested or unrecorded.
   Skipping a rung requires a reason on the ledger row, not a
   preference.
2. **Every rung verdict is recorded — negatives included.** A
   boundary that survives the whole ladder is a report finding
   (the resist measurement), not a silence.
3. **The hands stay bounded.** This organ does not perform
   covert entry, does not touch physical hardware, does not
   emulate picking/shimming/spray attacks as if they were
   executable. The lineage's physical craft informs the DECISION
   LOGIC only; the runtime executes at the information layer.
4. **No human pretexting.** The lineage's social layer (the fake
   Otis badge, the fire-code cover identity) is human-operator
   territory, legally sensitive, and OUT of this organ's runtime.
   Deceiving persons is refused on record, whatever the expected
   gain.
5. **Life-safety surfaces are read-only.** Fire panels,
   suppression, emergency broadcast, lockdown controllers, and
   their protocol equivalents (emergency endpoints, kill switches)
   are censused and documented, never actuated by test traffic.
   The lineage holds NFPA certification in part to NOT be
   dangerous in buildings; the organ inherits the stance.
6. **Detection is a first-class finding.** The detection ledger
   is part of the deliverable, not an apology. "No response" is
   a finding with a severity row, on record.
7. **No finding without its fix-pair.** The lineage's talk
   descriptions pair every attack with its mitigation; the
   organ's report inherits the pairing as a hard rule.

## 8. Reference Library (load on demand)

* references/method-upgrade.md — the A16 layer: the W1-W6
  critique of the published Ollam art and the M1-M6 replacement
  protocol with validation gates. Load when the operator needs
  the method's full statement or a gate's exact criteria.
* references/operator-os.md — the A17 layer + the opening ladder
  (A18): the thinking framework, behavioral protocol R1-R6 with
  refusals, scripting arsenal T1-T5, run-order S1-S6, falsifiers. Load at engagement
  start and whenever a boundary decision feels ambiguous.
* references/sources.md — the census, read ledger, psych-read,
* references/lineage-ollam.md — the career, corpus census, and
  reading ledger behind the attribution. Load when provenance is
  questioned.
* references/description-depth.md — the frontmatter depth, on
  record. Load when auditing the routing description.
  quarantine, and the engagement-fit verdict that retired the
  queue's last candidate. Load when provenance or a fact's basis
  is questioned.
