# method-upgrade.md — the critique, the upgrades, the executable protocol

A lineage named is not expertise delivered (A16). This module grades the
two lineages' documented floors, states the should-have-been, and ships
the replacement as the executable protocol M0–M7 that
references/killswitch-playbook.md details and SKILL.md §3 routes. The
critique is a license granted by attribution, never a ceiling.

## Part One — The critique (documented floors, W1-W10)

### The Stoll floors (W1-W5)

| # | The documented floor | The should-have-been (shipped in M0-M7) |
| - | -------------------- | --------------------------------------- |
| W1 | The hunt's instrumentation was improvised on a long weekend: fifty terminals borrowed from empty desks, physically wired to fifty lines to find the intrusion channel (read-full: the book record) | an instrument plan pre-registered at hunt-open: channels to capture, records per window, the logbook class — M1 (observation is a record class, not a scramble) |
| W2 | The bait ran ungated: the SDInet honeypot was brilliant and completely un-gated — nothing disciplined the decision of when feeding the adversary was worth exposure, and the modern doctrine (tip-off gating) had to be invented elsewhere | bait inherits adversary-tracker's Rule P wholesale: no feed while passive observation still eliminates — M4 (ownership under the inherited gates) |
| W3 | Jurisdiction was improvised: four federal agencies contacted before one engaged; the FBI's threshold (money, classified hosts) was discovered by trial | a coordination matrix pre-registered before the hunt needs it — who accepts which evidence class at which threshold — M5/K7's matrix |
| W4 | The hunt depended on one sleepless astronomer: observation hours bought with personal health, the under-desk sleeping worn as a badge in the retelling | budgets on the observation phase: windows are scheduled, staffed (in an agent's terms: budgeted in tool calls and context), and the logbook persists the observation so no hour depends on a hero — R7 inheritance, stated |
| W5 | The record shipped as narrative: a brilliant book and one paper, but no replayable procedure — practitioners have extracted lessons from the story for 30 years (Bejtlich's "cooking the Cuckoo's Egg" talks exist because the method had to be re-derived from prose) | the method as numbered protocol with oracles and falsifiers — this organ's own M0-M7 is the replayable form the book never was |

### The Hutchins floors (W6-W10)

| # | The documented floor | The should-have-been (shipped in M0-M7) |
| - | -------------------- | --------------------------------------- |
| W6 | The killswitch was found by reading order, once — luck of who opened the binary first and where their eye went; the discovery was never stated as a census rule | the abort-surface census as a mandatory static pass over every sample: early-exit branches enumerated, every external reference owned/stated — M3 |
| W7 | The sinkhole stood up under fire: capacity, DDoS endurance, and capture policy were improvised while the killswitch was already saving the world | a capacity floor, DDoS endurance plan, and capture policy pre-registered BEFORE any registration — M4's custody gates |
| W8 | Custody was improvised: the lever lived on one researcher's account for about a year; a vendor's legal desk declined the hand-off; the final transfer went to a security firm ad hoc | custody as a named-successor obligation from day one: the pack names the next holder or the retirement plan — M7 |
| W9 | The interdiction's effect was told in anecdotes ("millions of hits") — the campaign's decay was never published as a measured curve with denominators | the decay model pre-registered with its baseline and denominator; the curve is the deliverable — M6 |
| W10 | The personal OPSEC of the response: within days the anonymous researcher was outed by press, name and address published — and the morning of the arrest, a real FBI stakeout was dismissed with "The FBI would never be so obvious" (read-full: the Wired confession) | threat signals are rows, not vibes: a dismissed signal is recorded WITH the dismissal, so the record can overrule the mood later — M0's triage extends to our own blind spots, and the operator runtime ships the tempering rule |

## Part Two — The upgrades (M0-M7, the executable protocol)

Each step names its ledger record class and its falsifier; the playbook
carries the mechanics.

* **M0 — discrepancy triage with a surviving-null rule.** The null
  (bookkeeping error) is pre-registered with an arithmetic reproduction
  attempt; the hunt opens only on a failed null. Record: EXPERIMENT
  (pre-registration) + the reproduction arithmetic. Falsifier: a hunt
  opened without a registered null is void at audit.
* **M1 — the observation plan and the logbook class.** Channels,
  window schedule, one stated timezone, absence-as-data rows. Record:
  FACT rows per window (including empty windows). Falsifier: a bait or
  trace scheduled on a window set without N>=7 sessions of logbook.
* **M2 — persistence arithmetic.** Duty-cycle windows, tariff and
  behavior constraints, stated as a hypothesis with a three-session
  hold rule. Record: EXPERIMENT with the predicted window. Falsifier:
  a window prediction contradicted by the next sessions re-opens the
  persistence row instead of silently re-fitting.
* **M3 — the abort-surface census.** Static, sample-first, all
  early-exit branches, every external reference with ownership state,
  levers ranked by ownable × load-bearing × reach. Record: census
  rows. Falsifier: a zero-yield census is re-derived once; a second
  empty census closes interdiction availability ON THE RECORD.
* **M4 — ownership under the custody gates.** Interdiction hypothesis
  (predicted effect, decay model, capacity floor, capture policy,
  authorization) pre-registered BEFORE any registration; the inherited
  tip-off gate applies. Record: EXPERIMENT + the custody record.
  Falsifier: a registration whose hypothesis post-dates the act is
  undeclared standing ground — refused at audit.
* **M5 — the coordination matrix.** Who accepts which evidence class
  at which threshold: CERT-analog, vendor pipeline, registrar, carrier
  channels — built at pre-registration, not at the crisis. Record:
  matrix rows in the custody record. Falsifier: a trace or escalation
  attempted through a channel absent from the matrix.
* **M6 — the decay model with denominators.** Baseline, activation
  mark, hourly buckets over census population, variant-strike marks,
  plateau. Record: the decay curve as ledger FACT rows + the
  measurement summary. Falsifier: a decay claim with no pre-activation
  baseline is an anecdote; the auditor rejects it.
* **M7 — handoff with custody succession.** The audited pack names the
  next holder of the lever or its retirement plan; the boundary rows
  route identification findings to adversary-tracker and detection rows
  to aof-hunter. Record: the pack, auditor exit 0. Falsifier: a pack
  that ships without a successor named leaves the K7 row open — the
  interdiction is not done, however well it worked.

## Part Three — where the upgrades land

| Floor fixed | M-step | Playbook section |
| ---------- | ------ | ---------------- |
| W1, W4 | M1 | K1 — logbook and observation |
| W2 | M4 (with the inherited Rule P) | K4 — ownership |
| W3 | M5 | K4-K5 — coordination matrix |
| W5 | M0-M7 (the whole protocol) | all sections |
| W6 | M3 | K3 — the abort-surface census |
| W7 | M4 | K4 — capacity, capture policy |
| W8 | M7 | K7 — custody succession |
| W9 | M6 | K6 — the decay model |
| W10 | M0's tempering extension + the runtime rules | operator-os.md — the thinking framework |

## Falsifiers — what would prove this method layer wrong

* An organ runtime that romanticizes the floors (sleeping under desks
  as virtue, improvisation as instinct, the hero frame as motivation) → the
  A16 layer failed; the runtime is mythology, not behavior.
* A census step that detonates or executes a sample to "check" an abort
  condition → hard rule 4 violated; the census is void and the
  offending artifact quarantined.
* A critique line that cannot cite its documented artifact → the
  critique is itself an unevidenced claim; delete or re-source it
  (the catalog's quarantine gate applies to critiques too).
