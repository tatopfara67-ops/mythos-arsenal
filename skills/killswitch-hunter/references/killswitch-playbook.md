# killswitch-playbook.md — the interdiction mechanics, K0-K7 in depth

The doctrine's decision logic is SKILL.md §2-§3; this module is the
mechanics: discrepancy classes, persistence arithmetic, the abort-surface
census, sinkhole engineering, the decay model, and the coordination
matrix, each with oracles and falsifiers. The case records
(references/history-1986.md, references/history-2017.md) ground every
class in the documented record; nothing here is invention.

## K0 — Discrepancy triage (the entry)

| Discrepancy class | The signature | The null to kill | Oracle |
| --- | --- | --- | --- |
| metered-usage residue | usage meters disagree with billing: a small unpaid/unassigned delta (the 75-cent class) | rounding rule, batch delay, retro-credit | recompute the window from the raw usage stream and the published rounding rule; the null survives if the recomputed books produce the same delta with no unexplained remainder |
| accounting asymmetry | an account exists that no charter describes; charges flow to an account with no owner | legacy account, migration residue | reconcile the account against the last asset inventory; surviving null = a charter row exists that the triage had not read |
| quota mismatch | quota consumed beyond what the operator's sessions can account for | failed cleanup job | sum per-session consumption from logs vs the quota system's own totals per identity |
| sensor-gap residue | traffic occurred in a window no sensor recorded (clock skew, dropped flow) | known maintenance window | the maintenance calendar row vs the window's timestamps |

Gate: the hunt opens only on a FAILED null, pre-registered with its
reproduction attempt as a ledger EXPERIMENT. Falsifier: a discrepancy
that closes when one more ledger source is consulted (the books were
never wrong — the triage was incomplete) — that close is a MISTAKE-grade
record and the triage rule gains the missing source row.

## K1-K2 — Logbook and persistence (the observation)

The logbook record class: one row per observation window — window start
and end in ONE stated timezone, channel observed, rows produced, any
behavioral note. Two rules from the 1986 record: observation is total
(every window ledgered, including empty ones — absence is data), and
the instrument runs BEFORE the analysis (the teleprinter was attached
before anyone theorized).

Persistence arithmetic (worked from the 1986 reasoning, as documented):

1. Collect activity timestamps (first and last event per session) over
   at least N=7 sessions before inferring anything.
2. Compute the activity window per session in UTC; the intruder's
   window should be narrow and repeat (a duty cycle, not a spray).
3. Price the window with the tariff constraint: metered-time services
   priced calls by time of day; a window that sits at an EXPENSIVE
   local time but a CHEAP remote time points away from the local
   timezone. (Modern form: activity that tracks one business-hours
   pattern while the estate's own users produce a different one is
   one timezone-shift of evidence.)
4. State the inference as a hypothesis with a falsifier: "the operator
   sits in a timezone east of UTC-5" — falsified if a subsequent
   session's window contradicts the predicted overlap. The 1986
   inference (midday Pacific → far-east origin → Europe) was exactly
   this arithmetic.

Oracle: the predicted window must hold for the NEXT three sessions
before any bait or trace coordination is scheduled against it (a trace
scheduled on a one-off window wastes the carrier's one look).

## K3 — The abort-surface census (read the adversary's own escape plan)

The census runs over every sample or artifact in hand, STATIC only
(hard rule 4: the sample is read, never run). What to enumerate:

| Abort-surface class | Where it lives in the artifact | Ownership state to record |
| --- | --- | --- |
| killswitch-style checks | a fixed external resource queried EARLY in execution, with the branch that halts on success/liveness (the 2017 pattern: a long unregistered domain queried before the encryption stage) | registrar WHOIS state: registered? by whom? when? does it resolve? |
| C2 endpoints | the callback channels the campaign depends on (domains, fixed IPs, URL patterns) | same, plus routing/ASN of any resolved address — the callback path is the sinkhole's future |
| version/update gates | the campaign's own update or re-arm checks | endpoint ownership and content served today |
| credential/material fetches | staged resources the campaign pulls before acting | same |

Census rules, from the documented record:

1. Sample-first: read the artifact before any commentary; the 2017
   killswitch was found in the binary, not in the press.
2. Every external reference gets a row with ownership state, even the
   absurd ones (a 40-character gibberish domain was exactly the row
   that mattered).
3. Rank levers by LEVER register arithmetic: ownable (unregistered or
   transferable) × load-bearing (the campaign checks it before acting)
   × reach (the campaign's whole population crosses it, not a
   splinter variant). A lever crossed only by one variant ranks below
   one crossed by every infection.
4. Falsifier: a census that finds NO abort surface on a
   self-propagating campaign is re-derived once with a second reader's
   eye on the early-exit branches; a second empty census closes the
   census with the finding recorded — interdiction is not available
   for this campaign, and that negative is evidence for the patch and
   detection lanes (aof-hunter's rows).

## K4-K5 — Ownership and hold (registration-as-defense)

Registration is a defensive act on the authorized estate's behalf and
is gated like every active step:

* Pre-register the interdiction hypothesis BEFORE registering the
  domain: predicted effect class, decay model, capacity floor, capture
  policy, authorization row. A registration without its pre-registered
  hypothesis is undeclared standing ground (hard rule 3).
* Capacity floor: expected callback rate × the campaign's observed
  infection velocity. The 2017 record: millions of hits came to one
  held domain over its life. Work the floor in writing: peak
  callbacks/second from the campaign's own spread numbers, DNS answer
  TTL, anycast or single-host decision, and the DDoS endurance plan
  (the record: the killswitch had to survive Mirai-offshoot DDoS for
  days — the hold is a defended position, not a parked domain).
* Capture policy: what is recorded at the lever (source address, first
  timestamp, rate), what is never recorded (post-bounce payload
  enrichment), retention window, handoff destination. Victim
  callbacks are minimized and aggregated for the decay curve only
  (hard rule 5).
* Coordination matrix, built at pre-registration: the estate's
  CERT-analog (the 2017 record: the UK NCSC), the vendor's patch
  pipeline, the registrar's abuse contact, and the carrier channels
  for any trace the observation phase licensed. The matrix states WHO
  gets told, at WHICH threshold, with WHICH record — the 1986 lesson:
  build it before the hunt needs it, because four agencies' threshold
  questions can stall a live trace.

## K6 — The decay model (the interdiction's evidence)

Rate model: callback count at the lever, bucketed hourly, normalized by
the census population (infections observed before the lever went live).
State the model in the hypothesis BEFORE the lever activates: expected
shape (a sharp fall in NEW-infection callbacks, a slow fall in residual
callback rate as patched hosts disappear — the 2017 variant war shows
why the model must distinguish re-armed variants: a SECOND domain in
new samples is a new census row and a new interdiction cycle, not
"decay failure").

Deliverable rows: pre-activation rate (baseline), post-activation rate
with denominator, variant-strike marks, and the plateau when the
campaign's population is exhausted. A flat curve with a live lever
means the lever is not load-bearing for the current population —
re-derive the census; never re-arm on a hunch.

## K7 — Handoff and custody succession

The pack: the triage EXPERIMENT (failed null), the logbook record
class, the census rows, the custody record (registration, capacity
floor, capture policy, incidents sustained), the decay curve, and the
boundary rows naming which findings belong to other organs
(adversary-tracker's identification rows, aof-hunter's detection rows).
Custody succession: a named successor (the 2019 record: a held
killswitch was offered to a vendor whose legal desk declined it and
passed to a security firm's custody team — custody is a transferable
obligation with an owner at every moment, or it is abandoned ground,
and the pack says which).

Worked micro-example (numbers synthetic, structure from the record):
billing residue 0.75 on a metered service → recomputed books leave
0.75 unexplained (null fails) → logbook 7 sessions, window 13:00-15:00
UTC narrow, local-price contradiction → census of one sample's
early-exit branches → one unregistered abort domain, crossed before
the payload stage, ranked load-bearing by the pre-stage position →
registration pre-registered with capacity floor 40 callbacks/s (from
observed 4,000 infections/day × 20% daily re-check) → post-activation
new-infection callbacks -94% against the census baseline in 48h,
variant strike at day 4 (new domain row, cycle re-run) → pack with
named custody successor, auditor exit 0.

## Falsifiers — what would prove this playbook wrong

* A hunt that opened on a discrepancy whose null was never
  pre-registered → the entry gate failed; the hunt is void and the
  triage re-runs.
* A lever taken while observation still yielded fresh rows → the
  tip-off gate was bypassed; the interdiction hypothesis is void.
* A decay claim with no pre-activation baseline → anecdote; the
  auditor rejects the pack.
* A custody record without a successor after the pack ships → the
  lever is abandoned ground; the handoff is incomplete and the K7 row
  stays open.
