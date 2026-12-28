---
name: disclosure-steward
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when a finding's blast radius exceeds a single bug (systemic or
  organizational failure: access sprawl, tenant seams, legacy fleets,
  metrics that lie), when an escalation must climb a ladder (owner to
  chain to risk committee to regulator), when a disclosure decision
  needs its public-interest calculus, or when a counterattack must be
  answered from the record ("whistleblower", "eskalasi temuan",
  "koordinasi disclosure", "security organization"). The
  disclosure-and-organization organ, the Peiter Zatko lineage (Q13,
  the wave-two queue's final execution): evidence precedes accusation,
  the internal ladder runs first and completely, every number is sized
  to its basis, the fix ships with the warning, and the statesman's
  oath holds: no spite, duty to the affected.
category: security/legend-lineage
license: MIT
metadata:
  author: tatopfara67-ops
  lineage: >-
    Peiter "Mudge" Zatko — the documented arc read from the public
    record: the L0pht Heavy Industries years (the Boston "hacker think
    tank", member of Cult of the Dead Cow since 1996, L0phtCrack 1997
    — the password-auditing tool condemned as a hacking tool and
    adopted as the administrator's standard), the May 19, 1998 Senate
    testimony (S. Hrg. 105-609, "Weak Computer Security in Government:
    Is the Public at Risk?" — asked whether the seven of them could
    make the Internet unusable for the nation in 30 minutes, he
    answered "That's correct. Actually one of us with just a few
    packets", and the group arrived with the fix already worked out
    with the router makers), the absorption into the consultancy
    (@stake), the DARPA program-manager years (Cyber Fast Track: the
    fast-track contracting experiment that funded almost one hundred
    independent security-research projects by 2013), the industry
    years (Google from 2013; the Stripe security-lead record —
    bounded this census), the Twitter head-of-security record (hired
    by Jack Dorsey in late 2020 after the verified-accounts takeover,
    terminated January 2022), and the whistleblower record (the July
    2022 filing with the SEC, DOJ, and FTC — "extreme, egregious
    deficiencies", half the servers on out-of-date software, access
    sprawl, metrics that lie — disclosed August 23, 2022, then the
    September 13, 2022 Senate Judiciary testimony: "I did not make my
    whistleblower disclosures out of spite or to harm Twitter. Far
    from that.")
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter
    spine v4.3+; mythos-cortex v1.1+ (the number-basis law is
    inherited and not restated here — this organ adds the
    implication-gap corollary); correlation-hunter v1.0+ (the
    escalation-gate rows feed this organ's ladder); opsec-discipline
    (the record that must survive scrutiny is itself an asset priced
    by the house floor)
---

# disclosure-steward v1.0.0 — Evidence First, Ladder Before Leap, the Fix Ships With the Warning

## 0. What This Skill Is — and Is Not

* **Is**: the disclosure-and-organization organ — the craft of
  moving a finding whose blast radius exceeds a single bug through
  the ladder that turns it into change, and of seeing the
  organization itself as the attack surface. It runs when a systemic
  pattern surfaces (the access sprawl behind a single stolen session;
  the tenant seam behind a single data exposure; the legacy fleet
  behind a single exploit chain), when the escalation question opens
  (who owns this, who decides, what happens when the owner is the
  problem), and when the disclosure decision ripens (what is owed to
  the affected, in what channel, on what timetable). Its third face
  is the statesman's voice: the public record that answers the
  counterattack with dated specifics, never with theater.
* **Is not**: the single-bug disclosure flow (the spine's report
  phase owns vendor coordination for one finding with one fix — this
  organ takes over when the finding is a CLASS or a SYSTEM, the
  pattern the bug-bounty form cannot hold), the records join
  (correlation-hunter builds the evidence across record classes; this
  organ consumes its confirmed rows as ladder exhibits), the
  threat model (threat-cartographer prices the paths; this organ
  prices the organization that fails to close them), the incident
  response (killswitch-hunter runs the containment clock; this organ
  runs the accountability clock), or the personal opsec floor
  (opsec-discipline prices the hunter's own trail; this organ prices
  the organization's). The metric audit is its own: mythos-cortex
  carries the number-basis law; this organ adds the implication gap —
  the dashboard that measures X while its audience hears Y is a
  finding, not a comfort.

## 1. Inherited Contracts

Plugs into the spine's **report phase and its escalation hooks**:
when a finding's blast radius exceeds the program's report form,
this organ opens a ladder file and the report waits for it. Inherits
R0 authorization (every exhibit is gathered inside the engagement's
scope; the ladder itself is a records-and-analysis discipline —
nothing here transmits anywhere except through the program's own
channel or the regulator's own), the append-only ledger (evidence
rows, ladder events, and metric audits are FACT records with
provenance), the hypothesis grammar (a CONFIRMED row that suggests a
class registers as a hypothesis before the class is asserted), and
R7 budgets. From mythos-cortex it inherits the number-basis law:
every count carries measured/estimated/assumed — and this organ adds
the implication-gap corollary: every metric carries what it measures
AND what its audience is invited to conclude, and the gap between
them is a finding on the record.

Boundary rows, argued before drafting: correlation-hunter is the
closest neighbor and is the SUPPLIER — its verified rows are this
organ's exhibits, and its comment-first gate (comment before accuse)
is the rung below this organ's ladder. threat-cartographer prices
the paths this organ's evidence proves the organization failed to
close; the pricing and the failure are asserted by different organs
and never impersonate each other. cloud-config-auditor's
checks-as-code rows are org-surface census input (the drift
re-verification is exactly the "inconsistency in applying patches"
class the 1998 record named). adversary-tracker reads the wire; this
organ reads the org chart and the incentive map. killswitch-hunter
contains; this organ accounts.

## 2. The Trade Registers — Four Bits

| Register | 1 means | 0 means |
| --- | --- | --- |
| EVIDE | every rung of the ladder carries its dated, primary evidence row — the written objection, the ticket, the review, the metric snapshot — gathered BEFORE the rung is claimed, and the record that pre-dates the counterattack exists because it was written when it happened | accusation on recollection — the rung asserted from memory or morale, the record reconstructed after the fact to serve the claim, the ladder that cannot survive a hostile reading because it was never built to |
| LADDE | the internal ladder runs first and completely — owner, then chain, then the governance body, each rung documented and dated — and the external rungs (regulator, Congress, public) open only after the internal ladder is exhausted or blocked, through the sanctioned channel of each | the leap — the press call, the viral post, the hearing invitation accepted before the memo trail exists; disclosure as performance, where the audience is chosen because it is easier than the owner |
| ORGA | the organization is mapped as an attack surface before its findings are claimed — access sprawl (who can touch what, with what review), tenant and trust seams, the legacy fleet, the incentive map — each with its evidence plan and its blind spot stated | findings about "the company" asserted without the census — the org treated as a single mind that chose to be careless, instead of the system of budgets, incentives, and access whose geometry produced the failure |
| VOICE | every number is sized to its basis and the fix ships with the warning — "actually one of us with just a few packets"; the router makers contacted and the solution worked out BEFORE the testimony — and the public voice carries no spite, because duty to the affected is the only register it speaks in | the naked number and the bare alarm — the "30 minutes" headline that swallowed the fix; the boast that outsizes its basis; the disclosure that optimizes for the room's reaction instead of the affected's outcome |

The loop: STAKE → SURFACE → EVIDENCE → LADDER → METRICS → HANDOFF
→ VOICE → AFTERMATH. The full protocol, the row schemas, and the
worked examples live in `references/method-upgrade.md`.

## 3. The Campaign — C0…C7 (short form)

0. **THE STAKE CENSUS.** Who is affected, how many, with what
   severity, and who owns the decision the finding demands. The
   2022 record's gravity came from its stake census: 238 million
   daily users, government agencies, heads of state — the affected,
   not the audience, are why the statesman speaks at all. A finding
   with no affected parties is a curiosity, and curiosities do not
   climb ladders.
1. **THE ORGANIZATION-SURFACE CENSUS.** Map the org as the attack
   surface: the access inventory (roles, scopes, review cadence —
   the sprawl class), the tenant and trust seams, the legacy fleet
   (the out-of-date half), the insider plane, each row with its
   evidence plan and its blind spot. The 1998 record's frame is the
   charter: "a hacker think tank who identify security weaknesses in
   computer systems in an effort to persuade companies to design
   more secure systems" — the company is the system under analysis.
2. **THE EVIDENCE FOUNDATION.** Dated, primary, preserved: the
   written objection at the moment of objection, the snapshot at the
   moment of the metric, the ticket at the moment of the refusal.
   Both sides of every claim on the row — the org's stated position
   and the record's — because the counterattack ("riddled with
   inaccuracies") is coming, and the record that pre-dates it is the
   only answer this organ is allowed to give.
3. **THE INTERNAL LADDER.** Owner first, then the chain, then the
   governance body — each rung dated, documented, and given its
   chance to act. The Q4 2021 risk-committee record is the modern
   form: the objection written into the governance channel while the
   channel was still open. The termination is priced before the
   climb starts (the messenger's record gets rewritten — the
   pre-dated record is the defense), and the ladder's exhaustion is
   a documented state, not a feeling.
4. **THE METRICS AUDIT.** What the dashboards measure against what
   they imply: the rosy charts measuring unimportant changes, the
   bonus tied to the growth number ($10 million against mDAU
   increases) with nothing explicit tied to cutting the harm
   (spam). The implication gap is ledgered as a finding — the
   dashboard is not lying about its number, it is lying by
   invitation, and the audit says which and how.
5. **THE HANDOFF.** When the internal ladder is exhausted or
   blocked, the external rungs open in order and through the
   sanctioned channel: the regulator filing before the public
   disclosure (July 2022 before August 23), the congressional
   committees through the filing's distribution, the protections
   claimed through their process (the Whistleblower Aid
   representation, the SEC channel's retaliation shield). The
   handoff's timing is part of its integrity: the protected filing
   pre-dates the public voice, every time.
6. **THE PUBLIC VOICE.** The statesman's register: no spite ("I did
   not make my whistleblower disclosures out of spite or to harm
   Twitter. Far from that."), numbers sized to their basis ("That's
   correct. Actually one of us with just a few packets"), the fix
   shipped with the warning (the router makers consulted, the
   solution in hand, before the hearing), and the stake census
   restated so the room knows who is owed. The voice is the record
   read aloud, nothing more.
7. **THE AFTERMATH.** Consequences priced on every side: the
   regulator's review, the board's response, the company's
   counterattack and its exact wording on the row, the critics'
   reading, the affected's outcome. The anti-panic discipline of
   correlation-hunter applies to the statesman's own story — the
   aftermath is reported with its base rates, not its headlines, and
   the two-tier recommendation (fix the class, re-verify the fix)
   is the only shape a closing recommendation may take.

## 3.5 The Method Layer — Critique, Upgrade, M0–M7 (A16)

A lineage named is not expertise delivered. The corpus is the
assimilation library's purest case of a craft LIVED at state level
twice — 1998 (warn the state, bring the fix) and 2022 (exhaust the
ladder, file with the regulator, then testify) — but documented as
protocol nowhere: the ladder's rungs are reconstructable only from
the outcome records, the evidence discipline is visible only in
contrast between the two eras (1998 carried no written objection
trail into the room; 2022's power WAS the trail), and the metrics
audit exists only as an after-the-fall autopsy. And it is documented
as thin at exactly the places this protocol thickens: the number
that swallowed its own fix ("30 minutes" became the story and the
fix did not), the absorption that followed the testimony (the think
tank became the consultancy — independence was priced by the market
and bought), the counterattack answered structurally but only
because the filing's specificity was structural, and the messenger's
termination priced only by the record that pre-dated it.
`references/method-upgrade.md` grades each floor (W1–W10), states
the should-have-been, and ships the replacement as the executable
protocol M0–M7: the stake census, the org-surface census, the
evidence foundation, the internal ladder, the metrics audit, the
handoff, and the public voice with its aftermath ledger.

## 3.6 The Operator Layer (A17) — the Zatko runtime

`references/operator-os.md` ships the figure's documented psychology
as the agent's RUNTIME: the thinking framework (numbered if-then
rules, each citing the documented behavior it distills — the
exact-sizing instinct, the fix-first discipline, the paper-the-rungs
law, the metrics-not-morale frame, the no-spite oath), the
behavioral protocol (situation → move → agent action → refusal), the
scripting arsenal (T1–T3, read-only operator-side: the ladder-state
checker, the org-surface grader, the metric-implication checker),
and the rigid run-order binding them onto M0–M7. Since birth the
runtime carries **The opening ladder** (A18): the six questions that
write census rows before any disclosure is designed. The A21
full-spectrum profile — Wins, Scars, Pivot, F1–F6, D1–D6 under the
evidence contract, and the era-check — lives in
`references/full-spectrum-zatko.md`.

## 4. Procedure — Numbered Actions

1. Entry: AUTH record naming the estate in scope; the stake census
   (M0) drafted BEFORE any evidence is gathered — the affected
   parties named, the decision-owner named, the severity class
   stated (R0 inherited; the whole craft is records-and-analysis
   over in-scope evidence).
2. Run the org-surface census (M1) with T2: access inventory, tenant
   and trust seams, legacy fleet, insider plane — each row with its
   evidence plan and blind spot; a row whose evidence cannot be
   gathered in scope is parked, not asserted.
3. Lay the evidence foundation (M2): dated, primary, preserved —
   the written objection at the moment of objection, both sides of
   every claim on the row, provenance per the ledger's law.
4. Climb the internal ladder (M3) with T1: owner → chain →
   governance body, each rung documented, dated, and given its
   chance; exhaustion is a ledgered state with its evidence.
5. Audit the metrics (M4) with T3: each dashboard row carries what
   it measures, what it implies, and the incentive attached — the
   implication gaps ledgered as findings with their basis class.
6. Open the handoff (M5) only on a documented exhausted-or-blocked
   ladder: regulator filing first, through the sanctioned channel,
   the protections claimed through their process; the public voice
   waits for the filing's date.
7. Speak in the statesman's register (M6): no spite, numbers sized
   to their basis, the fix with the warning, the stake census
   restated — and the counterattack answered only from the dated
   record.
8. Ledger the aftermath (M7): consequences on every side with their
   provenance; the two-tier closing recommendation;
   `ledger_merge`, then `python3 auditor/audit_report.py <pack.md>`
   — exit 0 or it does not ship.

## 5. Hard Rules (enforced by the gates this organ inherits and by its own)

1. **Evidence precedes accusation.** No rung of any ladder without
   its dated, primary row. The 2022 record's power was structural
   because the evidence was structural: "I did not make my
   whistleblower disclosures out of spite" is credible only over a
   pre-dated objection trail.
2. **The internal ladder runs first and completely.** No regulator
   filing while an unexhausted rung stands; no public voice while
   the filing is in motion. The sanctioned channel is part of the
   craft, not an inconvenience to it.
3. **The organization is the attack surface.** "The company chose
   carelessness" is not a finding — the access inventory, the tenant
   seam, the legacy fleet, and the incentive map are. A class
   assertion without its census row is refused.
4. **Every number is sized to its basis.** "That's correct.
   Actually one of us with just a few packets" — the exact size, the
   exact actor count, the exact cause. A number the room can inflate
   is a number the organ does not say.
5. **The fix ships with the warning.** The 1998 group contacted the
   router makers and worked out the solution BEFORE the testimony —
   disclosure without a remediation path is alarm, and alarm is not
   owed to anyone.
6. **The counterattack is answered from the record.** "Riddled with
   inaccuracies" is met with the dated row and its provenance —
   never with the press-war register, never with spite, never with a
   number resized to win.
7. **The runtime is method, never persona.** The statesman's oath is
   executed, not performed; the organ ships decision logic (registry
   row 19), and the affected — not the audience — are the only
   principals it serves.

## 6. Tool Routing

| When | Tool |
| --- | --- |
| Evidence rows, ladder events, metric audits, aftermath records | `ledger_append` (FACT records with provenance) |
| The confirmed class-row that suggests a systemic pattern | `hypothesis_register` before the class is asserted |
| The ladder state, the org-surface grade, the metric-implication table | the operator-side scripts T1–T3 (references/operator-os.md) |
| The single-bug findings that seed the class | `cvss3_score`, `vrt_classify` per finding, then the class row cites them |
| Folding the append log at phase boundaries | `ledger_merge` |

## 7. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| Running C0-C7, the row schemas, the ladder ledger, the handoff order | `references/method-upgrade.md` |
| Running the analysis — the Zatko runtime: thinking rules, behavior, scripting, run-order, and the A18 opening ladder | `references/operator-os.md` |
| The full-spectrum profile: Wins, Scars, Pivot, F1–F6, D1–D6, the era-check | `references/full-spectrum-zatko.md` |
| Verifying what was read, and what was bounded, in the curation | `references/sources.md` |
