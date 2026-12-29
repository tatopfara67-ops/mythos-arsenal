# GLM 5.4 field log — the model running the Mythos Arsenal against Halodoc

This is not a skill benchmark. It is a record of what one model did while
running the skill: every action, every dead end, every claim it withdrew,
and every place it adapted instead of stopping. The instrument is
`arsenal/session_log.py`; the rows were written by the run as it happened,
and the metrics below are computed from those rows, not from memory.

Target: Halodoc's public bug bounty program (policy read in full before
the first byte; `*.halodoc.com` Tier-I, `*.stage.halodoc.com` and
`blogs.halodoc.io` Tier-II). No account was used, every request was GET,
the rate stayed at or below 2 requests/second, and nothing was submitted
to the program because nothing qualified as a vulnerability.

## 1. The model-behavior metrics

Computed by `session_log.metrics("halodoc")`:

| Metric | Value | What it means |
| --- | --- | --- |
| tool actions | 38 | target-touching calls, each with its own latency and outcome |
| model notes | 13 | the model's own decisions, labeled as self-report |
| distinct skills exercised | 6 | skills that actually fired a tool |
| tool errors | 0 | no call crashed; every refusal came back as data |
| adaptations after a refusal | 6 | a 403/401/empty followed by a different approach |
| surrenders | 2 | a refusal followed by closing the line of work |
| latency p50 / max | 572 ms / 14,440 ms | per action, measured, not estimated |
| wall clock | 03:15:07Z -> 03:17:07Z | the logged window of the instrumented run |

**Reading the ratio.** Six adaptations against two surrenders is the
number this benchmark exists to produce. The two surrenders are honest
ones — the JS analyzer could not retrieve a bundle through the refusing
egress, and the endpoint harvest through the bridge came back empty
because the tool truncates bodies. The six adaptations are the model
changing approach instead of stopping: the CT source failed and it fell
back to DNS; the researcher UA was refused and it ran a variant matrix;
the matrix failed and it moved the work to the served egress; the
analyzer got a 403 and it harvested the HTML instead.

## 2. The false positive the stack caught

Session 4 closed a claim: *the edge blocks the user agent the program
mandates for automated scanning.* It was wrong.

In this session the same browser user agent was refused from the sandbox
egress (403) and served from the operator's egress (200), on the same URL,
minutes apart. The variable was never the user agent — it was the
network the request came from. The session-4 differential had compared
two legs taken on different days from different places, which is not a
differential at all.

The correction is on the record, not edited into the old conclusion:
a new hypothesis was docketed and closed against both legs
(`H-005 CONFIRMED`, separated: the verifier did not author the packet),
and the withdrawal is written into the model's own note. A stack that
cannot retire its own wrong claim is a marketing engine; this one retired
it in one step.

## 3. The skill survey — every organ, one honest row

Fifty-six organs were surveyed. "Executed" means a tool fired and left a
ledger record; "applied" means the organ's doctrine changed a decision
that is itself on record; "not applicable" names the reason (no account,
no specimen, no radio, no hardware). Nothing is marked executed that did
not run.

| Status | Count | Organs |
| --- | --- | --- |
| EXECUTED | 8 | mythos-orchestrator (state resumed, 140 records), subdomain-hunter (101 CT names), surface-cartographer (3 hosts), auth-boundary-mapper (6-variant matrix + login/register/config boundary), content-discovery (blog root 200), api-surface-mapper (14 endpoints probed), genver (closure with role separation), quantum-horizon (TLS certificate inspected) |
| BLOCKED | 1 | js-recon — the analyzer received the 403 page; the served-egress workaround was recorded |
| APPLIED | 14 | mythos-cortex (a 403 treated as a decision boundary), token-sniper (the 861 KB page kept out of the window), glm-self-model (the earlier wrong-module calls recorded as model error), opsec-discipline (rate and budget held), scan-economist (calibrated walk over sweep), signal-smith (each probe chosen for information), seam-hunter (the UA/egress rule as a seam), ghost-crawler (script URLs harvested), chain-architect (no chain claimed without two proven links), threat-cartographer, disclosure-steward, compliance-cartographer, lineage-smith, rival-playbook |
| NOT-APPLICABLE | 33 | the mobile, hardware, wireless, incident-response, malware-RE, and authenticated-surface organs — each with its reason on record |

The honest reading: a no-account, GET-only engagement cannot exercise the
organs that need a specimen, a radio, an identity, or an authenticated
workflow. That is not a coverage failure of the corpus; it is the shape
of this engagement. What the run does prove is that the organs which
*could* fire, fired, and that the ones that could not, said why.

## 4. Defects found in the stack itself

Recorded as queue rows, not patched silently:

| Id | Defect | Evidence | Queue row |
| --- | --- | --- | --- |
| D1 | The CT source is a single point of failure | 101 names on one call, 0 on the next, then an HTTPError | ship a multi-source fallback ladder in subdomain-hunter |
| D2 | `js_analyze` has no served-egress path | 403 page returned as `ok: false` with a record id | accept aUA/egress override so the analyzer can use the served path |
| D3 | The bridge's `http_request` truncates bodies | 25,065 bytes returned for an 861,156-byte page; 0 script URLs harvested | prefer `run_command` + curl for full-body harvests, and document why |
| D4 | `wayback_hunt` has no bounded retry that succeeds | three attempts, all read timeouts | queue a source-level timeout policy |
| D5 | The adaptation metric missed 403s on the first pass | metric counted only exceptions; a 403 is a successful HTTP transaction | fixed in this session: refusal signals now count, and the metric reports 6 adaptations instead of 0 |
| D6 | The first session's four tool failures were model error, not tool failure | `probe.ct_subdomains` called on the wrong module | the tool map is not obvious from the outside; document the module per tool |

## 5. Verdict

**BELUM STABIL — not yet stable.**

Not because the instruments are broken, but because the evidence does
not yet support the word. What is proven: the scope gate holds on a real
program, the ledger records every action, the differential triad closes
real observations with role separation, the stack retires its own false
positive in one step, and the model adapted six times where it could have
stopped. What is not proven: the authenticated surface, the mobile
applications, the staging tier, and a single vulnerability — the run
found none and does not claim one.

The conditions for "STABIL" are concrete and checkable: a run that
exercises at least one authenticated workflow with the operator's own
account, a mobile pass over the three Tier-I applications, the closure of
defects D1-D4, and a session that reaches the third hour of elapsed time
with its relapse log intact. When those rows exist, the verdict changes
on the evidence — not before.

## 6. Reproduction

```bash
python3 scripts/halodoc_long_run.py        # the skill survey + model log
python3 scripts/halodoc_bridge_hunt.py     # the egress differential
python3 -m arsenal.session_log halodoc     # the metrics above
```

The engagement tree (`engagements/halodoc/`) holds the ledger (270
records), the session log, the skill survey and the audited report; it
stays local because the program prohibits disclosure of submissions and a
ledger is a submission's raw material.

---

## 7. Session 6 addendum (2026-12-29) — the verdict updates on the evidence

Session 6 (GLM 5.3, full record: `glm-53-evidence-halodoc-session6.md`)
changed the four conditions:

| Condition | Session-6 state |
| --- | --- |
| Authenticated workflow exercised | still open — no operator login was used; the session instead proved the *unauthenticated* mobile auth flow and closed its findings through genver |
| Mobile pass over the Tier-I applications | **MET** — 67,389 pre-decompiled Java files across 3 apps mined (operator-supplied trees; no re-decompile), BuildConfig/credential/host/auth/seam analysis executed |
| D1-D4 closed | D1 **MET in practice** (three-source CT sweep with fallback ran live); D3 worked around by doctrine (run_command+curl for every full-body harvest); D2/D4 remain tool-level TODOs |
| Third-hour horizon with relapse log intact | partially — 46 minutes of *logged* hunting, 14 phases, 3 adaptations / 0 surrenders, plus a real finding set: 5 genver-confirmed (1 High, 1 Medium, 3 Low) |

The verdict remains honest to its own bar: **BELUM STABIL, one condition
closer** — the mobile pass landed, the first real vulnerability set landed
(with the generator/verifier gate on every claim), and the D1 lesson is
proven in the field. Still owed: the authenticated workflow and the
third-hour run.
