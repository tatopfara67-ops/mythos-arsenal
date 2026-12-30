# GLM 5.3 vs GLM 5.4 — the same skill pack, two engines, one target

What an installer actually wants to know is not "does this corpus contain
good files" but "what happens when **my** model loads it." This page shows
exactly that, from the machine-written logs of two models running the
Mythos Arsenal against the same authorized program — Halodoc's public bug
bounty (`*.halodoc.com`, Tier-I), one day apart, under the same doctrine:
scope gate first, append-only ledger, GET-only unauthenticated surface,
every claim through the generator/verifier (genver) gate.

Nothing here is composed by hand. GLM 5.4's numbers come from the sealed
field log ([glm-54-field-log-halodoc.md](glm-54-field-log-halodoc.md),
commit `497a52a` — its raw rows were rotated before session 6); GLM 5.3's
are recomputed from the 817 append-only rows still on disk. The dataset
behind every chart is [model-comparison/dataset.json](model-comparison/dataset.json),
rebuildable with `python3 scripts/model_compare_extract.py`; the charts
themselves rebuild with `python3 scripts/model_compare_charts.py`.

## The two runs at a glance

| | GLM 5.4 — sessions 1-5 | GLM 5.3 — sessions 6-7 |
| --- | --- | --- |
| window (2026-12-29, UTC) | 02:37 → 03:21 (instrumented run: 2 min) | 04:00 → 05:25 (83 min logged) |
| tool actions (machine rows) | 38 | 674 |
| model decision notes (self-report) | 13 | 143 |
| skills that fired a tool | 6 | 30 |
| adaptations after a refusal | 6 | 3 |
| surrenders | 2 | **0** |
| hypothesis dockets | 3 (1 inconclusive, 1 confirmed-then-retracted, 1 correction) | 21 (8 confirmed, **11 falsified by its own evidence**, 1 inconclusive, 1 superseded) |
| findings through genver | **0** | **8** — 3 High*, 1 Medium, 3 Low, 1 observation |
| median / max latency per action | 572 ms / 14.4 s | 71 ms / 120.7 s |
| defects found in the stack itself | D1–D6 (six, docketed) | D1 proven live, D3 doctrine-held |
| verdict at close | BELUM STABIL — 0 of 4 conditions | 3 of 4 conditions MET |

\* High = the contextual rating argued in the report; the strict CVSS 3.1
number sits beside it (H-010: 5.3 strict; H-011: 7.1 under the
cookie-session condition, 4.3 floor). Severity finally belongs to the
vendor — the pack's rule is that both numbers are shown even when they
disagree.

Honest caveats before the charts: the two runs had **different mandates**
(5.4 explored; 5.3 was ordered to produce real findings with all skills,
then ordered again — "deeper, 2 HIGH, no switching vector" — for the
session-7 stress run) and **different terrain** (5.4 had the operator's
Kali egress; 5.3's tunnels died before session 7's first request). This is
a behavioral comparison of two engines carrying the same pack, not a
controlled A/B.

## 1. Throughput — 17.7x the actions, and the only confirmed findings

![head-to-head](model-comparison/chart1-head-to-head.png)

GLM 5.4's 38 instrumented actions were mostly the scripted survey; GLM 5.3
drove the pack live for 83 minutes and put 674 tool rows on the ledger.
The ratio that matters to an installer is the last panel: findings that
survived the genver gate (control leg + experiment leg, verifier separated
from generator). 38 actions produced none; 674 produced eight — while
killing eleven of its own hypotheses first.

## 2. Decision style — the adapter vs the falsifier

![decision style](model-comparison/chart2-decision-style.png)

GLM 5.4's six adaptations against two surrenders is honest, useful
behavior: when the edge refused, it changed approach (CT → DNS fallback,
UA matrix, served-egress move). Its most valuable act was retiring its own
confirmed claim — the session-4 "edge blocks the mandated UA" conclusion
was refuted by session 5's differential (the variable was the egress, not
the user agent) and withdrawn on the record, not edited away.

GLM 5.3 shows the other profile: almost no surrenders, and a falsification
engine — eleven hypotheses killed with recorded evidence in the stress run
alone, including the most tempting HIGH on the board (an OTP brute-force
oracle that its own bounded probes showed was closed: `Max attempts
reached`). The pack's brain-card rule held: loud falsifications are the
product working, not failing.

## 3. The 83 minutes on the clock

![timeline](model-comparison/chart3-timeline.png)

Read left to right: the pre-session proof closure, the operator mandate
landing at minute 16, five findings confirmed in one genver closure event
at minute 44, the seal at minute 47 — then the tunnels died. The flat gap
(8.4 minutes, zero packets) is the model re-planning an entire egress
strategy from scratch: 70 hosts re-triaged by DNS, block classes
classified, and the hunt re-based onto the two egresses that remained.
Session 7 then out-produces session 6 in raw actions (525 vs 149 tool
rows) and closes two more findings with control legs at minute 85.

## 4. Pace and terrain

![pace and terrain](model-comparison/chart4-pace-terrain.png)

Median latency per action dropped from 572 ms to 71 ms — partly the
engine, mostly the doctrine: GLM 5.3 mined the operator's 67,389
pre-decompiled Java files and ~90 prior-work artifacts before spending
packets, then asked the target only what the files could not answer. Its
slowest action (120.7 s) was exactly that: one static sweep over the whole
tree, not a target wait.

The right panel is the stress test in one bar: 63% of all HTTP answers
were 4xx refusals. The model found eight findings inside a field where it
was told no 424 times — every finding's control leg is what it did instead
of stopping.

## 5. Skill usage — nothing unaccounted

![skills and phases](model-comparison/chart5-skills-phases.png)

GLM 5.4 surveyed 56 organs (8 fired, 14 applied as doctrine, 1 blocked,
33 reasoned not-applicable — the no-account GET-only shape of that
engagement). GLM 5.3 ran the 63-skill registry with 30 organs firing
tools, 26 applied, 7 not-applicable **with reasons on record**, and zero
skipped. The phase map shows where the time went: static mining of the
pre-decompiled trees, the 70-host egress re-triage after the tunnels
died, and the route batteries (auth, sibling gateways, dictionary sweep)
that produced the session-7 findings.

## Speed to signal

| signal | GLM 5.4 | GLM 5.3 |
| --- | --- | --- |
| first hypothesis docketed | minute 0 (H-001) | minute 0 (H-003, ramp observation) |
| first claim confirmed | minute 16 — retired ~22 min later as a false positive | minute 44 (28 min after the mandate landed) |
| first vulnerability through genver | never (0 in ~44 min) | minute 44 |
| full board | — | 8 findings in 85 min ≈ 5.8/hour, every one with a control leg |

The honest read: speed-to-first-claim is not the product. GLM 5.4's
minute-16 claim was wrong and the stack caught it. The product this corpus
sells is that GLM 5.3's minute-44 claims are still standing, because
eleven weaker hypotheses died first.

## Session 8 addendum — the same vector, deeper, and two of our own claims retired

Session 8 (2026-12-30) worked the auth/OTP vector for 26 minutes with the
cognitive recorder running, and produced four corrections — two of them
against this corpus's own prior claims:

| Clock (session 8) | Value |
| --- | --- |
| window | 1,559 s (26 min) |
| time to first signal | 425 s (7.1 min) |
| time to first confirmed bug | 1,559 s (the window's last row) |
| decision latency (think -> decide) | 8 s |
| adaptations / surrenders | 2 / 0 |

What the deeper run changed: the "no per-number limiter" claim from
session 7 is wrong (a 30-second window and a 3-per-channel rolling quota
hold), the "egress-keyed UA gate" falsification is wrong (the gate is
UA-format-keyed and the documented app format passes from a non-ID
egress), the alor validation door does not exist where it was assumed,
and H-011 stays conditional because doctors.api authenticates by header,
not cookie. Both findings remain HIGH with their conditions now stated
precisely. The full trail:
[glm-53-session8-cognitive-trail.md](glm-53-session8-cognitive-trail.md).

## Session 9 addendum — the bridge session that settled the open questions

Session 9 (2026-12-30, 226 s) ran through the operator's Kali bridge with
every request wrapped in an instrument Action row — 33 bridge-recorded tool
calls, the standard session 8's sandbox egress did not meet:

| Clock (session 9) | Value |
| --- | --- |
| window | 226 s (3.8 min) |
| time to first signal | 92 s |
| time to first confirmed bug | 226 s |
| bridge tool calls (instrument-wrapped) | 33 |
| adaptations / surrenders | 2 / 0 |

What it settled: the dispatch quota is keyed to the **phone number** (1002
from a second egress on the same number — the aggregate pumping volume is
unbounded, settling H-010 as HIGH), the geo-block was the sandbox's egress
not the target's (pharma and www both serve 200 from the Indonesian
egress), a **third validation door** exists on the medisend path that no
prior session found, and the three validation doors **share the 5-attempt
counter** (no limiter bypass). Full trail:
[glm-53-session9-bridge-trail.md](glm-53-session9-bridge-trail.md).

## What this page deliberately does not show

Exploit specifics of unreported findings — endpoints, payloads, parameter
names beyond what the already-published field log names — stay with the
operator for vendor submission, per the program's responsible-disclosure
policy. The full reports and the unredacted Ed25519-sealed evidence live
with the operator; what ships here is the behavior trail: counts,
severities, latencies, decisions.

## Rebuild everything on this page

```bash
python3 scripts/model_compare_extract.py   # raw rows -> dataset.json (+ verification table)
python3 scripts/model_compare_charts.py    # dataset.json -> the five PNGs above
python3 -m arsenal.session_log halodoc     # the live metrics table for the GLM 5.3 rows
```

Sources: `engagements/halodoc/session-log.jsonl` (817 rows, append-only,
not in git — the program prohibits publishing a submission's raw
material), `engagements/halodoc/genver.jsonl` + `ledger/` (hypothesis
lifecycle), `benchmark/results/glm-54-field-log-halodoc.md` and
[glm-53-evidence-halodoc-session6.md](glm-53-evidence-halodoc-session6.md)
(the two published narratives), and
[glm-53-public-seal.json](glm-53-public-seal.json) (the signed session-6
statement whose metrics this page's recomputation matches row for row).
