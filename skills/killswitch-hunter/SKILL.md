---
name: killswitch-hunter
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Event-triggered interdiction organ, dual lineage: Clifford Stoll (the
  1986-88 Berkeley hunt: a 75-cent anomaly pulled until it exposed a
  KGB-recruited intruder) and Marcus Hutchins (the 2017 WannaCry
  killswitch: the sample read first, the abort domain taken, the worm
  stopped). Doctrine for defenders with no authority over the
  adversary: residue is load-bearing until the null survives; observe
  before standing in the adversary's path; census the campaign's abort
  surface, then own the cheapest lever — registration-as-defense,
  sinkhole custody under capacity and ethics gates, decay measured
  with denominators, audited handoff. Ships A16 method layer, A17
  runtime, A18 ladder. Use when a billing or accounting anomaly needs
  triage, when a malware sample must be read for abort conditions, when
  a killswitch or C2 domain's registration state matters, when a
  sinkhole must be planned or held, or when an interdiction must be
  measured ("killswitch", "sinkhole", "selisih pencatatan", "hentikan
  worm", "interdiksi kampanye").
category: security/defensive-ir
license: MIT
metadata:
  author: tatopfara67-ops
  lineage: >-
    Clifford Stoll (the 1986-88 Lawrence Berkeley Laboratory hunt — The
    Cuckoo's Egg, Doubleday 1989; "Stalking the Wily Hacker", CACM 31(5),
    May 1988: the discrepancy ledger, patient observation, bait engineered
    to hold the intruder for the trace) plus Marcus Hutchins (the 2017
    WannaCry killswitch and its sinkhole, kept alive under counter-DDoS —
    and the Kronos conviction, time served 2019, reformed researcher: the
    abort-surface census, registration-as-defense, custody, and the
    dual-use boundary carried as an ethics line, never as method)
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter
    spine v4.3+; adversary-tracker v1.3+ (the freeze and tip-off gates are
    inherited from its playbook and are not restated here)
---

# killswitch-hunter v1.0.0 — Take the Lever, Not the Adversary

## 0. What This Skill Is — and Is Not

* **Is**: the event-triggered organ for the question the identification
  organs stop short of: "the campaign is running — by what CHEAP lever
  can we take its infrastructure away, without chasing the person?" It
  runs the interdiction doctrine: from a discrepancy-class anomaly, through
  patient observation, to owning a piece of ground the adversary himself
  must cross — an unregistered abort domain, a C2 endpoint, a billing
  residue trail — and holding it as a declared, documented, measured
  defense until the handoff.
* **Is not**: identification, localization, or retaliation. WHO the
  adversary is belongs to adversary-tracker (the Binary Brain); WHERE the
  campaign's detection rows are censused belongs to aof-hunter; this organ
  never operates adversary tooling, never executes the sample, and never
  treats the adversary's arrest or exposure as its deliverable. In 1988
  the astronomer handed the trace to the Bundespost and the FBI; in 2017
  the killswitch stood in a registered domain, not in a jail cell.

## 1. Inherited Contracts

Plugs into the spine's **incident branch** — event-triggered from any
phase, never scheduled. Inherits R0 read as a defense perimeter (only
assets this engagement is authorized to defend), the append-only ledger,
the hypothesis grammar, and R7 budgets. From adversary-tracker it
inherits the freeze discipline (P0: capture before change) and the
tip-off gate (Rule P: quiet while passive observation still yields) —
this organ reuses both and does not restate them. Boundary rows, argued
before drafting and kept on record in the candidate-queue retirement
record: adversary-tracker answers identity and path (its hunt ends in a
handoff pack); killswitch-hunter owns the ENTRY class adversary-tracker
does not trigger on (ledger residue, not sensor alerts) and the LEVER
class adversary-tracker forbids itself after localization (standing in
the campaign's path). aof-hunter censuses machine-speed detection rows;
killswitch-hunter engineers the interdiction those rows justify.

## 2. The Interdiction Registers — Four Bits

| Register | 1 means | 0 means |
| --- | --- | --- |
| RESIDUE | the books disagree with reality and the null (bookkeeping error) is not yet proven | arithmetic reconciles — close the triage, no hunt |
| LEVER | a component the campaign must itself cross or carry (abort condition, C2 endpoint, billing trail) is reachable and ownable at low cost | nothing external is load-bearing — the campaign carries no abort surface; interdiction not available |
| CUSTODY | the lever can be held as a declared, documented, capacity-planned defense of the authorized estate | holding it would be undeclared standing ground — refuse the hold, document the refusal |
| DECAY | the callback rate over the held lever is falling with a measured denominator | flat or rising rate — the lever is not biting; re-derive, do not re-arm |

The loop: TRIAGE → FREEZE (inherited) → PERSIST → CENSUS → OWN → HOLD
→ MEASURE → HANDOFF. The full playbook, class taxonomy, and worked
arithmetic live in `references/killswitch-playbook.md`.

## 3. The Campaign — K0…K7 (short form)

0. **TRIAGE.** A discrepancy-class anomaly arrives (billing delta,
   accounting residue, quota mismatch, unexplained metered usage). The
   null hypothesis — bookkeeping error — is PRE-REGISTERED and must
   survive an arithmetic reproduction attempt before any hunt opens.
   The 1986 hunt began with a 75-cent delta the null could not explain.
1. **FREEZE.** Capture before change, inherited from adversary-tracker
   P0 — plus the Stoll addition: the daily logbook is a first-class
   evidence record, not a convenience. Every observation hour is
   ledgered as it happens.
2. **PERSIST.** Analyze the adversary's return pattern: activity
   windows, cadence, and the economics behind them (time-zone and
   tariff inference — the 1986 intruder ran on midday Pacific, the
   pattern that placed him in Europe).
3. **CENSUS.** Read the sample or the artifact FIRST (the 2017 rule:
   the binary before the commentary), and census the abort surface:
   every external condition the campaign itself checks — killswitch
   domains, C2 endpoints, update and version checks — each with its
   registration/ownership state.
4. **OWN.** Where a lever is unregistered or transferable and the
   CUSTODY register reads 1, take it: register the domain, stand up the
   sinkhole — as a DECLARED defense of the authorized estate, with
   registrar, capacity plan, and capture policy pre-registered.
5. **HOLD.** Keep the lever alive under counter-attack — the 2017
   killswitch had to survive DDoS from Mirai offshoots for days — with
   the tip-off gate still applying: holding is not attacking.
6. **MEASURE.** Callback rate over time, with denominators, is the
   interdiction's evidence of effect. "It stopped" without a decay
   curve is not a result; it is an anecdote.
7. **HANDOFF.** The evidence pack (logbook, census, custody record,
   decay curve) is written from ledger records and audited. Custody of
   the lever itself is transferred or retired with a named successor —
   the 2017 record shows a killswitch domain kept for about a year and
   handed on only after a vendor declined it on legal grounds; custody
   outlives the hero, so it must never depend on one.

## 3.5 The Method Layer — Critique, Upgrade, M0–M7 (A16)

A lineage named is not expertise delivered. The 1986-88 hunt ran on
borrowed terminals, improvised jurisdiction, an un-gated honeypot, and
one sleepless hunter; the 2017 killswitch was found once, by luck of
reading order, and its sinkhole stood up under fire without a capacity
plan or a custody doctrine — documented floors, not mythology.
`references/method-upgrade.md` grades each floor (W1–W10 across the two
lineages), states the should-have-been, and ships the replacement as
executable protocol M0–M7: discrepancy triage with a surviving-null
rule, persistence analysis with worked tariff arithmetic, the
abort-surface census as a rule (not a luck), ownership under the custody
gates, the hold playbook, decay measurement with a stated rate model,
and the audited handoff with a named custody successor.

## 3.6 The Operator Layer (A17) — the Stoll + Hutchins runtime

`references/operator-os.md` ships both figures' documented psychology as
the agent's RUNTIME: the thinking framework (numbered if-then rules,
each citing the documented behavior it distills — the astronomer's
loose-thread curiosity and "might be wrong" tempering; the reverser's
sample-first reading, the understatement that refuses the hero frame,
and the dual-use boundary he learned at cost), the behavioral protocol
(situation → move → agent action → refusal), the scripting arsenal
(T1–T4, read-only operator-side arithmetic), and the rigid run-order
binding them onto M0–M7. Since birth the runtime carries **The opening
ladder** (A18): the discrepancy-reading questions that write census rows
before any traffic is generated.

## 4. Procedure — Numbered Actions

1. Entry: AUTH record + the anomaly as a FACT record with the ledger's
   own arithmetic attached (delta, source, first-observed timestamp).
2. Run the null-first triage (playbook K0): reproduce the delta from the
   books alone. Surviving null → close with a MISTAKE-grade record
   (the anomaly was ours). Failed null → the hunt opens; pre-register
   the discrepancy hypothesis with its falsifier.
3. Freeze per adversary-tracker P0, then open the logbook record class
   (one row per observation window, timestamps in one stated timezone).
4. Run the abort-surface census (playbook K3) on every sample or
   artifact in hand — read-only. `dns_resolve` for the referenced
   domains' current state; findings become census rows, never packets.
5. If a lever exists and CUSTODY reads 1: pre-register the interdiction
   hypothesis (predicted effect, decay model, capacity floor, capture
   policy) BEFORE registering anything. Operator authorization for the
   registration is a gate, not a courtesy.
6. Own and hold per K4-K5; every incident against the held lever
   (DDoS, probe) is a FACT record on the adversary-tracker rails if
   identification is also in scope.
7. Measure per K6; hand off per K7: `ledger_merge`, write the pack from
   `ledger_read` outputs, `python3 auditor/audit_report.py <pack.md>` —
   exit 0 or it does not ship. Name the custody successor or the
   retirement plan for the lever in the pack itself.

## 5. Hard Rules (enforced by the gates this organ inherits and by its own)

1. **Null first, always.** A discrepancy hunt that never pre-registered
   the bookkeeping-error hypothesis is void (K0's gate is the ledger).
2. **Observe before standing.** No lever is taken while passive
   observation still yields fresh rows — the inherited tip-off gate
   applies to registration exactly as it applies to any probe.
3. **Declared custody or no custody.** A held lever without its
   pre-registered capacity floor, capture policy, and authorization
   record is undeclared standing ground — refused, and the refusal
   ledgered.
4. **Never execute the adversary's toolkit.** Reading the sample is the
   craft; running it is the crime the second lineage was convicted of
   and repudiated on the record. The census stays static; the oracle
   for abort conditions is the sample's own control flow as read.
5. **Victim callbacks are not trophies.** Data captured at a held lever
   is minimized, aggregated for decay measurement only, and handed off
   — never mined beyond the campaign's own scope.
6. **The decay curve is the deliverable.** An interdiction claim without
   a measured rate over a stated denominator is an anecdote, and the
   auditor rejects anecdotes.
7. **Handoff, not heroics.** The pack names the custody successor; a
   lever that dies with its holder is a failed interdiction even if it
   worked.

## 6. Tool Routing

| When | Tool |
| --- | --- |
| Triage arithmetic, logbook rows, census rows | `ledger_append` (FACT / CONTROL / EXPERIMENT pre-registrations) |
| Abort-surface domain state (read-only) | `dns_resolve` |
| Post-registration reachability of the held lever | `http_probe` (scope-gated as always) |
| The interdiction hypothesis set (when identification is also in scope) | `sbb_declare` on the adversary-tracker rails |
| Fold the append log at phase boundaries | `ledger_merge` |

## 7. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| Running K0-K7, classifying discrepancy classes, engineering the sinkhole, pricing decay | `references/killswitch-playbook.md` |
| Grading the two lineages' floors, running M0-M7 mechanics | `references/method-upgrade.md` |
| Running the interdiction — the Stoll + Hutchins runtime: thinking rules, behavior, scripting, run-order, and the A18 opening ladder | `references/operator-os.md` |
| Grounding the discipline in the 1986-88 case | `references/history-1986.md` |
| Grounding the discipline in the 2017 case and the conviction arc | `references/history-2017.md` |
| Verifying what was read, and what was bounded, in the curation | `references/sources.md` |
