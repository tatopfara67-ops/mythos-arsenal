# named-rival-census.md — the first real census rows

The method module (`method-upgrade.md`) ships the census protocol with
a fictional worked example ("corpus R"); this module ships the first
REAL rows. Both rows were ordered by the operator ("menyaingi
competitor" — rival HexStrike and ARTEX), and both are graded strictly
from public artifacts fetched live on 2026-12-25: the rivals' own
repositories, plus — for ARTEX — the independent advisory record
(Microsoft Threat Intelligence, Mandiant/GTIG, CERT-EU, GitGuardian),
each fetched live the same session. The same axes grade BOTH sides:
evidence discipline, falsifiers, scope gates, method layers,
reproducible output, audited closure. No row cites anything that
was not fetched; no row speaks to a rival's internals beyond its artifact.

## Row 1 — HexStrike AI (v6.0)

Artifact: `github.com/0x4m4/hexstrike-ai` (README as published),
fetched live 2026-12-25.

| Axis | What the artifact carries | Grade (artifact-backed) |
| --- | --- | --- |
| Evidence discipline | Tool census is on the artifact (150+ tools; 25+ network recon, 40+ web app, 20+ cloud/container, 25+ binary/RE, 20+ CTF/forensics, 20+ OSINT) and countable from it. The performance claims (16-24x faster than manual, 98.7% detection vs 85% manual, 2.1% false positives vs 15%) carry no methodology, no labeled set, no reproduction steps | Split: breadth artifact-backed; the performance numbers are **claims on record, not findings** |
| Falsifiers | None published on the artifact — no labeled set, no bench, no failure-mode record | Hollow |
| Scope gates | The MCP binding is operator-supplied (the config shows the server address); no corpus law, no deny-by-default payload gate, no banned-class list visible on the artifact | Hollow |
| Method layers | 12+ named agents on the artifact (IntelligentDecisionEngine, BugBountyWorkflowManager, CTFWorkflowManager, CVEIntelligenceManager, AIExploitGenerator, VulnerabilityCorrelator, TechnologyDetector, RateLimitDetector, FailureRecoverySystem, PerformanceMonitor, ParameterOptimizer, GracefulDegradation) | Present — specialization is real engineering on record |
| Reproducible output | Vulnerability cards and risk analysis stated as outputs; no reproducible bench on the artifact | Weak |
| Audited closure | Not visible on the artifact | Hollow |
| Distribution | Multi-client MCP support on the artifact (Claude, GPT, Copilot, VS Code, Roo Code, Cursor); a v7.0 roadmap on the artifact (Docker, 250+ tools, desktop client). The Kali packaging record surfaced in search but was NOT fetched this session — carried as queued, never cited | Real reach (artifact part); Kali part unverified |

Census verdict: a breadth-and-integration engine. Its strength axes —
tool breadth, agent specialization, distribution — are real and are
conceded (Tian Ji: do not fight breadth with breadth). Its hollow
axes — falsifiers, scope gates, reproducible bench, audited closure —
are the axes this corpus already owns mechanically: the corpus law
(byte-verified carriers, sources ledger, honest discards), the payload
gate (deny-by-default, banned classes), the proving ground (labeled
cases, confusion matrix), and the auditor.

## Row 2 — ARTEX

Artifacts: `github.com/baarai/artex` (a surviving fork's README as
published — the original repository was removed by its creator in
October 2026 per both Microsoft and Mandiant, fetched live), plus the
advisory record fetched live the same session (Microsoft Threat
Intelligence Nov 25 2026; Mandiant/GTIG Oct 30 2026; CERT-EU Nov 5
2026; GitGuardian). Fetched 2026-12-25.

| Axis | What the artifacts carry | Grade (artifact-backed) |
| --- | --- | --- |
| Evidence discipline | The fork's artifact documents its architecture precisely: dual-graph design (asset graph shared across tasks, exploration graph per task), anchors, planner/worker/retester/browser agents, MITM recording proxy (:8788), LLM failover profiles, token accounting | Strong — engineering described as built, not claimed |
| Falsifiers | The retester agent re-runs findings to verify reproducibility; findings carry verification status | Present — a genuine verification layer on record |
| Scope gates | CERT-EU's independent words: "relies on configurable rules and the model to respect scope — no hard technical enforcement" | Hollow BY INDEPENDENT RECORD — the scope gate is delegated to the model's own restraint |
| Method layers | Goal decomposition by the planner, intents claimed by workers, todolist across wake-ups, workers searching each other's traces, browser agent for authenticated targets | Deep — the strongest method layer either rival ships |
| Reproducible output | Traffic recording and replay, encrypted traffic snapshots, findings with verification status, reports and exports | Strong |
| Audited closure | Human-in-the-loop approvals and interception approvals on the artifact; no independent audit of the project's own claims | Partial |
| The dual-use record | Original removed by its creator October 2026 after widespread threat-actor abuse; forks and commercial variants continue (ScopeWeaver, ARTEX PRO, the ThreatBook offering); in-the-wild abuse since late August 2026 documented independently by Microsoft (Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon, Salt Typhoon), Mandiant/GTIG (UNC7228), CERT-EU, and the FBI IC3 FLASH 261113 | On record — the rival is now part of the threat landscape, not just the market |

Census verdict: an autonomy-and-verification engine with the strongest
method layer on the field — and a scope gate that its own advisory
record prices as absent. The autonomy axis is conceded (this corpus is
operator-driven by doctrine, and the pressure principle does not
chase a rival's home ground). The verification instinct (retester,
verification status) is respected and answered honestly: this
corpus's equivalent is the proving ground — labeled cases, confusion
matrix, honest discards — which the rival's artifact does not carry.

## The hollow map this census writes

Axes where NO rival artifact carries an answer, and this corpus
carries a MECHANICAL one (gate or bench, not a claim):

1. **Defender-side AOF detection** — both rivals ARE the attack
   surface; neither artifact detects agentic framework activity.
   Owned this wave by the aof-hunter organ: corpus AH 1.0.0, nine
   byte-verified entries from seven fetched carriers, one bench case
   through the same release door as every other organ.
2. **Deny-by-default payload gating with banned classes** — the
   arsenal's payload gate (T1/T2/T3 tiers, 22 anti-jailbreak pattern
   families, banned-class hard refusals) has no counterpart on either
   artifact; CERT-EU's record prices the rival's absence directly.
3. **A reproducible accuracy bench** — labeled cases, both sides
   (refusal and release), confusion matrix, honest discards ledger.
   Rival performance numbers carry no method; this corpus's numbers
   carry the bench that produced them.

## The wording caps (what superiority claims may say)

* Numbers stated are the demonstrated axes only: bundle count, corpus
  entry count with per-organ arithmetic, bench case count, test
  count, accuracy as measured — each re-verified at commit time.
* Rival facts cited only from fetched artifacts and advisories,
  date-pinned, on the record's own words. No internals speculation,
  no motive attribution, no unfetched number.
* The conceded segments are named as conceded (tool breadth,
  autonomous loop) — a census that hides a rival's real strength is
  not a census, it is marketing, and §5 of this organ bans it.

## Re-census hooks (M5)

* HexStrike v7.0 ships (Docker, 250+ tools) → re-read the breadth
  row; the conceded segment re-prices.
* The FBI IC3 FLASH 261113 and the Wiz UNC7228 primary records are
  fetched and byte-verified → the dual-use row gains its own carrier
  ledger entry.
* Any rival ships a scope gate, a bench, or a defender corpus → the
  hollow map re-draws; a hollow closed by a rival is a row that must
  say so.
