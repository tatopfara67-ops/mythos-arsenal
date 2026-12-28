---
name: correlation-hunter
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when a hunting question needs two or more public record classes
  joined (registry files, court dockets, certificate logs, DNS and
  WHOIS archives, breach corpora, filings), when a discovered asset
  must be corroborated before it is believed, when a count must ship
  with its denominator and examined fraction, when shadow
  infrastructure must be surfaced from what the record trail says
  rather than what resolves today, or when a platform's panic number
  needs its provenance priced
  ("korelasi data", "catatan publik", "gabung dataset", "OSINT").
  Records-and-correlation organ, the Kevin Poulsen lineage (Q11, the
  wave-two queue's records-correlation execution): design the join
  before the sweep, normalize through the gateway record source,
  label every candidate with its confidence class, hand-verify on a
  primary field plus corroborating fields before anything becomes a
  claim, ship every number with its denominator and coverage state,
  and gate every escalation on comment-first and the record-holder's
  law.
category: security/legend-lineage
license: MIT
metadata:
  author: tatopfara67-ops
  lineage: >-
    Kevin Poulsen (b. 1965) — the documented arc read from the record
    in his own words: the phone-hack era (Dark Dante — "I was a phone
    hacker... At one point I used that access to cheat a radio
    phone-in contest. There was a Porsche and trips to Hawaii and
    lots of cash"), the 18 months underground and the April 1991
    arrest, the 51-month sentence — the longest U.S. hacking sentence
    at the time — with the post-release computer ban, the
    redirection ("When I got out of jail, I was restricted from
    using computers for a time and I'd always had an interest in
    writing"), the SecurityFocus years (2000-2005), and the
    journalism record (Wired News/Threat Level senior editor: the
    2006 MySpace records join, the 2007 CIPAV court-filing reveal,
    the 2010 first Manning report, Kingpin 2012, SecureDrop with
    Aaron Swartz). The method surfaces: the October 2006 story's own
    how-record and the CJR interview are the organ's
    join-and-verification craft; the kingpin.cc author record is the
    arc's own account; the sentencing record carries the price of
    the unauthorized form.
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter
    spine v4.3+; mythos-cortex v1.1+ (the number-basis law is
    inherited and is not restated here — this organ adds its
    denominator corollary); ghost-crawler v1.2+ consumes this
    organ's confirmed candidates
---

# correlation-hunter v1.0.0 — Join the Records, Verify the Match, Count the Denominator

## 0. What This Skill Is — and Is Not

* **Is**: the records-and-correlation organ — the craft of answering
  a hunting question NO single record class can answer, by joining
  two or more public record classes into one candidate table and
  then verifying the matches by hand before any of them becomes a
  claim. It runs at engagement start (the join that surfaces the
  shadow estate — the acquired company's forgotten zone, the
  orphaned certificate, the still-live breach credential — before
  any scanner is aimed), at corroboration time (the discovered
  artifact that needs a second independent record class before
  "live" or "theirs" is claimed), and at report time (the honest
  count: what was examined, what was confirmed, what the coverage
  state was when the number shipped). Its third face is the
  provenance check: a platform's claimed count, a vendor's
  affected-everyone number, a political multiplier — each is priced
  against its provenance class before the report cites it.
* **Is not**: subdomain enumeration (subdomain-hunter owns the
  DNS/CT ladder for one in-scope domain; this organ joins ACROSS
  record classes — when the question needs only DNS, subdomain-hunter
  runs and this organ stands down), the passive crawl (ghost-crawler
  validates forgotten-asset candidates; this organ PRODUCES them),
  the dossier builder (surface-cartographer organizes discovered
  surfaces; this organ produces the record-trail claims the dossier
  cites), incident telemetry reading (adversary-tracker reads the
  wire; this organ reads records — its CIPAV play surfaces the
  adversary's tools from court filings and hands them over as
  census rows, never as telemetry), the directory interior
  (trust-graph-hunter audits the authenticated plane; this organ
  stays in the public-record plane), or the cognitive kernel
  (mythos-cortex carries the number-basis law; this organ carries
  its denominator corollary — the count that does not state what it
  was a fraction of is a panic number).

## 1. Inherited Contracts

Plugs into the spine's **opening phase**: the records join is drafted
before any enumeration is ranked, and re-drafted whenever a
discovery changes what the estate's record trail means. Inherits R0
authorization (the whole craft is read-and-analysis over public
records; nothing here deploys, transmits, or touches a target
system, and the record-holder's terms and law are part of the
record-class census), the append-only ledger (record rows, join
specs, and coverage states are FACT records with provenance), the
hypothesis grammar (a CONFIRMED row that suggests a hunt registers
as a hypothesis before anything is aimed at it), and R7 budgets.
From mythos-cortex it inherits the number-basis law: every count
carries measured/estimated/assumed — and this organ adds the
denominator corollary: every count also carries what it was a
fraction of, and the coverage state under which it was taken.

Boundary rows, argued before drafting: subdomain-hunter and
ghost-crawler are the two closest neighbors and both are FED by this
organ, not replaced — the join's confirmed candidates become
subdomain-hunter's enumeration seeds and ghost-crawler's bounded
probes. surface-cartographer consumes the output as dossier rows
with citations the auditor can check. adversary-tracker receives
the CIPAV-class rows (the adversary's tooling surfaced from
filings) as census input. threat-cartographer prices the paths this
organ's rows prove exist; the pricing and the existence never
impersonate each other.

## 2. The Trade Registers — Four Bits

| Register | 1 means | 0 means |
| --- | --- | --- |
| KEYS | the join is designed before it runs — record classes named, join keys named, radii and match tolerances stated, confidence classes defined, pruning rules pre-registered with their discard cost, and the expected false-positive rate stated up front | the sweep runs first and "see what comes back" — an unpriced join whose noise floor is discovered by accident, after it has already misled someone |
| DENO | every count ships with its denominator and examined fraction (confirmed of examined of pruned of raw), and the coverage state — including what access changes blocked — is part of the number | a naked count — the confirmed figure without the examined fraction, without the blocked remainder — is a panic number wearing a precise costume |
| VERIFY | every CONFIRMED row was hand-verified on a primary field plus at least two corroborating fields, and the verification method is on the row | automated matches shipped as findings — the lineage's own record calls this "getting bad results", and the disclaimer exists precisely because the automated layer carries "a huge false positive rate" |
| PROV | every record row carries its provenance — which source, which snapshot or filing, retrieved when, and its basis class — and corrections land in the same record that carried the claim | unprovenanced rows — "someone said", "a post claimed" — are not record rows, and the ledger refuses them |

The loop: QUESTION → CLASSES → JOIN → SWEEP → VERIFY → COUNT →
ESCALATE → REPORT. The full protocol, the row schemas, and the
worked numbers live in `references/method-upgrade.md`.

## 3. The Campaign — C0…C7 (short form)

0. **QUESTION CENSUS.** State the question the record trail is being
   asked, in the question's own terms — the lineage's own frame:
   "if you were to do something more thorough and systematic how
   many could you find? And more importantly what would they wind up
   being up to, if anything?" A join without a question is a fishing
   sweep, and fishing sweeps manufacture their own conclusions.
1. **RECORD-CLASS CENSUS.** Enumerate the record classes that bear
   on the question — per class: format, coverage, update cadence,
   access status, blind spot (what it structurally cannot see), and
   the legality/basis row for using it. Find the GATEWAY first: the
   lineage's move was to normalize fifty state registries through
   the one federal interface that "knows how to talk to all of them"
   — the record-class census looks for the normalizer before it
   hand-rolls joins against forty raw formats.
2. **JOIN DESIGN.** Name the join keys (identifier, name, geography
   and radius, age band, photo class, corroborating fields), the
   confidence classes (CANDIDATE / VERIFIED / CONFIRMED), the
   pruning rules WITH their stated discard cost — the lineage's
   documented example: halving the candidate pool by excluding
   profiles without a default photo, on a stated theory, with the
   theory on record — and the expected false-positive rate stated
   before the first run.
3. **THE SWEEP.** Run the automated join operator-side against
   public records only: raw counts ledgered as FACT rows, candidates
   tabled with their confidence class, every source row carrying
   provenance. The code is a candidate generator — "The code swept
   in a vast number of false or unverifiable matches" is the
   lineage's own description of what automation alone produces.
4. **VERIFICATION LADDER.** The manual pass: primary field first
   (the lineage matched photographs against registry mugshots —
   "MySpace is very photo-heavy... so it was fairly easy to make a
   positive match"), corroborators beside it (name, radius, age,
   exact birth date, employer from public posts against the
   registry's employment field). Tough cases escalate the
   corroboration depth, and the row that cannot reach CONFIRMED
   stays a CANDIDATE on the record — it is never quietly dropped and
   never quietly promoted.
5. **THE HONEST COUNT.** Every number ships as a fraction: the
   confirmed count, of the examined count, of the pruned count, of
   the raw count — "744 sex offenders with MySpace profiles, after
   an examination of about a third of the data" — plus the sub-count
   that answers the question ("497 are registered for sex crimes
   against children") and the coverage state ("until enhanced
   privacy features... began frustrating the analysis" — an access
   change is a coverage event, ledgered, priced, routed around).
6. **ESCALATION AND ETHICS GATES.** Comment before accuse — the
   lineage's first move on a disturbing find was the interview
   request, not the emergency call; authority handoff when harm is
   active ("I thought this is a call I'm going to make sooner or
   later in course of reporting... I'll make that call now"), with
   the story held when an investigation needs it held. The
   record-holder's law binds — the lineage cited Megan's Law's
   anti-harassment provisions as the reason the released code
   carries an all-caps warning — and the release itself is part of
   the craft: the method ships reproducible, with its false-positive
   rate stated in the tool's own voice.
7. **REPORT AND ANTI-PANIC CHECK.** The finding is priced against
   the base rate before it ships: "Novelty is news... when the same
   thing started happening with MySpace involved that made it fresh
   again" — the anti-panic discipline that first deflated the hype
   story and then priced the panic numbers against the verified
   count. Recommendations carry the two-tier shape the lineage
   modeled: automated screening "backed up by a manual inspection" —
   never automation alone, never a naked count.

## 3.5 The Method Layer — Critique, Upgrade, M0–M7 (A16)

A lineage named is not expertise delivered. The corpus is the
assimilation library's clearest case of a craft DEMONSTRATED at
master level but never systematized as doctrine — the queue scored
its method explicitness 1 at screening for exactly this reason: the
join, the pruning, the verification ladder, and the honest count all
exist as execution records (the story's how-account, the interview's
own words), not as a written protocol. And it is documented as thin
at exactly the places this protocol thickens: the pruning rule was
stated after the fact with no accounting of what it discarded, the
verification ladder was artisanal (photo-matching "fairly easy" for
one trained eye, no confidence schema, no second verifier), the run
died at one-third coverage with no route-around protocol, the ethics
gates were correct on the record but were judgment calls rather than
gates, and the base-rate analysis came one story at a time rather
than as a standing instrument. `references/method-upgrade.md` grades
each floor (W1–W10), states the should-have-been, and ships the
replacement as the executable protocol M0–M7: the question census,
the record-class census with gateway and legality rows, the join
design with pre-registered pruning, the sweep with its confidence
classes, the verification ladder with the primary-plus-two rule, the
honest count with its coverage ledger, and the escalation-and-report
gates with the anti-panic check.

## 3.6 The Operator Layer (A17) — the Poulsen runtime

`references/operator-os.md` ships the figure's documented psychology
as the agent's RUNTIME: the thinking framework (numbered if-then
rules, each citing the documented behavior it distills — the
curiosity-as-prime-mover frame, the no-assumptions-in discipline,
the gateway instinct, the false-positive expectation, the
comment-first ladder), the behavioral protocol (situation → move →
agent action → refusal), the scripting arsenal (T1–T3, read-only
operator-side: the candidate-classifying join runner, the
verification-ledger checker, the honest-count formatter), and the
rigid run-order binding them onto M0–M7. Since birth the runtime
carries **The opening ladder** (A18): the six questions that write
census rows before any join is designed. The A21 full-spectrum
profile — Wins, Scars, Pivot, F1–F6, D1–D6 under the evidence
contract, and the era-check — lives in
`references/full-spectrum-poulsen.md`.

## 4. Procedure — Numbered Actions

1. Entry: AUTH record naming the estate in scope; the question
   census (M0) drafted BEFORE any record class is touched — the
   question names what the join is for (R0 inherited; the whole
   craft is read-and-analysis over public records).
2. Run the record-class census (M1): classes, formats, cadences,
   blind spots, the gateway/normalizer, and the legality/basis row
   per class — a class whose legal basis is unstated is parked, not
   used.
3. Design the join (M2) with T1: keys, radii, confidence classes,
   pre-registered pruning with discard cost, expected false-positive
   rate on record before the first run.
4. Run the sweep (M3): candidates ledgered with provenance and
   confidence class; raw counts as FACT rows; rate-and-respect
   discipline inherited from the house opsec floor.
5. Climb the verification ladder (M4) with T2: primary field plus
   two corroborators for CONFIRMED; tough cases escalate
   corroboration depth; the unconfirmed stay CANDIDATE rows on the
   record.
6. Count honestly (M5) with T3: the fraction, the sub-counts, the
   coverage state; an access change is ledgered as a coverage event
   and routed around (other classes, formal requests) — never
   silently dropped.
7. Gate the escalation (M6): comment-first; authority handoff on
   active harm; the story can wait for an investigation; the release
   carries its false-positive disclaimer.
8. Report with the anti-panic check (M7): the number priced against
   its provenance class; the recommendation in the two-tier shape;
   `ledger_merge`, then `python3 auditor/audit_report.py <pack.md>`
   — exit 0 or it does not ship.

## 5. Hard Rules (enforced by the gates this organ inherits and by its own)

1. **The question precedes the join.** No target-fishing sweeps: a
   join designed around a wanted answer manufactures it. "I didn't
   go in with any assumptions. I went in to see what I would find."
2. **The match is not the finding.** No CONFIRMED row without hand
   verification on a primary field plus corroborating fields —
   "Anyone who tries to draw any conclusions just by running the
   code without doing the footwork is getting bad results."
3. **Every count carries its denominator and its coverage state.**
   The confirmed count, of the examined count, of the pruned count,
   of the raw count — plus what access blocked. A naked number is a
   panic number and the pack refuses it.
4. **Pruning rules are pre-registered with their discard cost.**
   The default-photo rule halved the lineage's candidate pool on a
   stated theory — the modern form states the theory AND the
   discard cost before the run, and the ledger can audit both.
5. **The record-holder's law binds.** The legality/basis row is
   mandatory per record class; the lineage cited Megan's Law's
   anti-harassment provisions as the boundary of its own released
   tool, and this organ does not cross a record class's stated
   terms — it routes around or does without.
6. **Comment before accuse; harm hands off.** The first move on a
   disturbing find is the interview request; the authority call
   comes when harm is active, and the story waits for the
   investigation when the investigation needs it to.
7. **The runtime is method, never persona.** The curiosity is
   executed, not performed; the organ ships decision logic
   (registry row 19), and the release that makes the method
   reproducible carries its false-positive rate in the tool's own
   voice — all caps where all caps are owed.

## 6. Tool Routing

| When | Tool |
| --- | --- |
| Record rows, join specs, coverage states, verified matches | `ledger_append` (FACT records with provenance) |
| The confirmed candidate that suggests a hunt | `hypothesis_register` before anything is aimed |
| The candidate table, the verification ledger, the honest count | the operator-side scripts T1–T3 (references/operator-os.md) |
| The confirmed finding's severity at report time | `cvss3_score`, `vrt_classify` |
| Folding the append log at phase boundaries | `ledger_merge` |

## 7. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| Running C0-C7, the row schemas, the coverage ledger, the escalation gates | `references/method-upgrade.md` |
| Running the analysis — the Poulsen runtime: thinking rules, behavior, scripting, run-order, and the A18 opening ladder | `references/operator-os.md` |
| The full-spectrum profile: Wins, Scars, Pivot, F1–F6, D1–D6, the era-check | `references/full-spectrum-poulsen.md` |
| Verifying what was read, and what was bounded, in the curation | `references/sources.md` |
