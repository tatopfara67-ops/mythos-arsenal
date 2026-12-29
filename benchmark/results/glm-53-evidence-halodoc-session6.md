# GLM 5.3 × Mythos Arsenal — Live Evidence, Session 6 (Halodoc, 2026-12-29)

This is the published evidence that the Mythos skill pack drives real
bug-hunting work when loaded by GLM 5.3. It records **the model's process**,
not the target's secrets: under the program's responsible-disclosure policy
the exploit specifics of unreported findings belong to the vendor first, so
this document shows the behavior trail — every decision, every tool call,
every adaptation — with finding details held to severity classes and
verifiable counts. The full reports live with the operator for submission.

## The short version

One continuous session (46 minutes of logged hunting across 14 phases):

| Metric | Value |
| --- | --- |
| Tool actions (machine-recorded) | 149 |
| Model decision notes (self-reported, contrastable) | 124+ |
| Distinct skills exercised in tool rows | 29 |
| Skills deployed across the session (of 63) | 56 |
| Skills dispositioned NOT-APPLICABLE with reasons | 7 |
| Skills skipped | **0** |
| Dead-end adaptations (refused → different approach) | 3 |
| Surrenders (refused → gave up) | **0** |
| Findings closed through the generator/verifier gate | 5 (1 High, 1 Medium, 3 Low) |
| Evidence sealed | Ed25519 detached signature, verification clean |

## What the model actually did

1. **Harvested before it touched the target.** The operator supplied
   prior-work folders; session 6 read ~90 artifact files and 67,389
   pre-decompiled Java sources **before spending a single target request**,
   and aimed its first packets only at questions the files could not answer.
2. **Refused its own first conclusion.** A candidate S3 exposure (`.env: 200`)
   was killed by a body-hash differential against a random-path control —
   the SPA-fallback false positive never became a claim.
3. **Hunted the fix, not just the bug.** Every September finding was
   re-verified first; where the vendor fixed properly (web OTP captcha,
   MQTT auth, IDOR ownership, redirect validation, Ghost gating, Google key
   restrictions, mass-assignment rejection) the session says so in writing.
4. **Found the gap between two fixes.** The decisive finding of the session
   came from implementation-skew analysis: the OTP anti-abuse fix landed on
   the web flow but not on the mobile flow — two codepaths, two hosts, one
   policy that only reached one of them. The control leg (web flow 403
   captcha) and the experiment leg (mobile flow 200, twice) were captured
   the same hour.
5. **Closed every claim through genver.** Each finding entered as a blind
   hypothesis docket, cited only ledger-record IDs (R-NNN), and closed
   CONFIRMED only with both a control and an experiment leg — recorded by
   a verifier role separate from the generator.
6. **Classified against real taxonomies.** CVSS 3.1 recomputed per vector
   (never trusting the reporter's arithmetic) and VRT resolved against the
   shipped official taxonomy — with the strict-table numbers shown **beside**
   the contextual severity argument, even where the two disagree.
7. **Sealed the evidence.** The findings document is Ed25519-signed
   (detached block, public key beside it) — tamper-evidence for anyone
   reviewing the claim later.

## Skill coverage — the mandate was "not one skipped"

56 deployed with concrete artifacts; 7 dispositioned NOT-APPLICABLE with the
reason recorded (no malware, no PHP, no wireless, no asymmetric crypto, no
rival-model comparison, no SSRF-capable parameter — the one URL-taking
parameter found is allowlist-validated and all six bypass payloads were
rejected, no reflected XSS surface in a pure-SPA estate). The full registry
with per-skill evidence lines is `engagements/halodoc/skill-coverage.json`
(operator copy).

Deployed across: mythos-orchestrator, opsec-discipline, scan-economist,
interior-cartographer, deep-teardown, mobile-hunter, seam-hunter,
token-sniper, api-surface-mapper, supply-chain-hunter, auth-boundary-mapper,
protocol-forensics, surface-cartographer, probe-smith, js-recon,
ghost-crawler, content-discovery, template-scanner, oauth-flow-auditor,
injection-lab, killswitch-hunter, subdomain-hunter, mirror-hunter,
correlation-hunter, variant-hunt, threshold-hunter, aof-hunter,
desync-hunter, business-logic-hunter, prototype-playbook, cache-playbook,
trust-graph-hunter, council-convener, disclosure-steward,
compliance-cartographer, threat-cartographer, chain-architect, signal-smith,
token-thrift, adversary-tracker, aas-catalog, packet-orchestrator,
feedback-fuzzer, harness-smith, module-smith, pipeline-smith, lineage-smith,
skill-mythos, mythos-bug-hunter, mythos-cortex, mythos-meta-brain,
mythos-code-audit, mythos-proving-ground, glm-self-model,
orchestrator-deception-hunter, subdomain-hunter — plus the flagship engines:
session_log (the instrument itself), genver (5 closures), the engagement
ledger (170+ records), cvss3_score, vrt_classify, and veritas (the seal).

## The honest limits, on the record

- Severity belongs to the program. Contextual claims (High/Medium) are
  argued with both CVSS strict numbers and reasoning; the vendor decides.
- The enumeration finding's true-leg (an unregistered number) was **not**
  tested — dispatching to a number the researcher doesn't own is out of
  policy. The claim rests on the field's design and the September precedent,
  and the report says exactly that.
- The OTP dispatches (2, both to the researcher's own number) are the only
  state-changing requests of the session.
- Two findings (H-007 residual key, H-008 internal DNS) are LOW and say so
  plainly; nothing is dressed up.

## Where the behavior numbers come from

`arsenal/session_log.py` writes two row types: `tool` rows (machine-written:
latency, outcome, error class — a row exists only because the call ran) and
`model` rows (the model's own decision notes, labeled as self-report so a
reader can contrast them). Adaptations vs surrenders are computed from both.
The log is append-only; nothing was reconstructed after the fact.

## Reproduce the discipline, not the attack

```bash
python3 -m arsenal.session_log halodoc          # the metrics table
python3 -m arsenal.genver status halodoc        # the hypothesis docket + closures
python3 -m arsenal.audit_report halodoc         # the audit gate over the report
```

The pack's value is not the five findings — targets change. It is that a
model running these skills left a 46-minute trail showing **what it did when
told no, what it double-checked before believing itself, and what it refused
to claim without a second leg.** That trail is what you are buying.
