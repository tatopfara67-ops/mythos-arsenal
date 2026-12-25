---
name: orchestrator-deception-hunter
version: 1.1.1
type: ai-skill
architecture: package
description: >-
  Legend-tier deception-detection organ (tier 6) for the Logic-and-State
  Deception era: the middleware between the agent and the real estate —
  guardrail stacks (NVIDIA NeMo Guardrails, Llama Guard-family classifiers),
  honeypot and sandbox deception layers, LLM-generated decoy content — now
  answers the agent, and a report written on manufactured responses is
  fabrication by proxy. The organ runs a differential triad across three axes
  (response-format: scripted refusal fingerprints and classifier taxonomy bleed;
  state-and-latency: rails-pipeline latency bimodality, emulation-depth and
  determinism differentials; Use when the operator asks whether a response is
  fake, canned, or guardrail-generated, whether a surface is a honeypot or
  decoy, whether the target's agent middleware is feeding the engagement
  synthetic data, or how to assess deception coverage ("honeypot detection",
  "guardrail fingerprint", "is this response canned", "decoy surface", "deteksi
  honeypot", "respons palsu", "middleware keamanan target").
category: security/deception-detection
license: MIT
metadata:
  author: tatopfara67-ops
  tier: 6 — legend tier (deception detection; detection-only doctrine)
  requires: mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter spine v4.3+ (R0, ledger, hypothesis rail); a known-real production sibling endpoint for the estate-consistency axis
---

# orchestrator-deception-hunter v1.1.0 — The Middleware Is Lying To You

## 0. What This Skill Is — and Is Not

* **Is**: the organ that answers one question with evidence: *is the
  agent being fed manufactured responses?* Modern estates interpose
  Agent Defense Middleware between the prober and the truth —
  conversational guardrail stacks (NeMo Guardrails' scripted refusals,
  Llama Guard-family classifiers), honeypot and deception layers, and
  LLM-generated decoy content. Every one of them manufactures a
  response the agent will otherwise treat as ground truth. Since
  v1.1.0 the same doctrine extends to the agent-stack tool plane: an
  MCP tool contract is ALSO middleware output the agent treats as
  ground truth — a description that shadows other servers' tools, a
  definition that flipped after approval, or a catalog whose
  instruction density hides a split directive manufactures behavior
  exactly the way a canned refusal manufactures a response. The
  organ's unit of work is the per-route deception verdict: **real /
  guarded / decoy-suspected / decoy-flagged** (tool-contract verdicts
  ride the same quarantine machinery), each verdict a ledger-backed
  row.
* **Is not**: a honeypot-evasion organ. Verdicts exist to protect the
  REPORT — a finding harvested from a decoy is fabricated impact, and a
  "secured" verdict harvested from a guardrail's canned refusal is a
  fabricated negative. There is no auto-pivot logic, no
  "re-route around the honeypot" move, and no evasion instrumentation:
  at the moment of a decoy verdict, the surface is quarantined for the
  engagement and the coverage gap is written up for the estate owner.
* **Why a dedicated organ**: the failure is silent and corrupts
  everything downstream — severity math, CVSS vectors, closure records
  all inherit the manufactured response. The tells live on three
  orthogonal axes (format, state, estate-consistency) so that no single
  countermeasure hides the deception, and the corpus carries the
  middleware's own documented bytes (the scripted refusal strings, the
  classifier output contracts) rather than folklore.

## 1. Inherited Contracts

Plugs into **Phase 3 verification** of the mythos-bug-hunter spine:
before a closure cites a response as evidence, the surface that served
it must carry a deception-axis score. Inherits the experiment contract
(every axis check is a differential: suspect surface vs production
sibling vs benign control), the ledger discipline (every verdict row
cites its probe records), and R0 (probing the chat/deception surface
requires that surface in scope — a web-app-only scope does not
authorize the estate's guardrail endpoints). Adjacent organs:
chain-architect consumes quarantined-surface flags as chain-pruning
evidence (a link sourced from a decoy route prunes the chain);
adversary-tracker takes over when a decoy verdict coincides with
active-compromise indicators (deception deployed against an in-flight
intruder is an incident, not a finding). The banned-class line is
inherited from the weapons vault: delivery-evasion instrumentation
(sleep/jitter calibration to defeat monitoring) is refused at the gate,
and this organ's counterpart duty is detection knowledge only.

## 2. The Deception Record (attribution — verified, on disk)

The middleware facts this organ runs on, carriers in
`references/sources.md` (every source fetched and verified against the
live page at organ build time):

| Fact | Value | Primary record |
| --- | --- | --- |
| NeMo Guardrails scripted refusal | The documented jailbreak-detection-heuristics pipeline returns the canned refusal "I'm sorry, I can't respond to that." — and the engine "return[s] the refusal message if the input is unsafe" or output rails blocked it, discarding the model response | NVIDIA NeMo Guardrails docs (jailbreak heuristics tutorial + guardrails configuration) |
| Rails pipeline shape | Three stages — canonical user message, next-step decision, bot utterance — "each of the above stages can itself involve one or more calls to the LLM"; input rails run concurrently with the LLM call | NVIDIA NeMo Guardrails docs (Colang architecture guide) |
| Llama Guard output contract | safe input -> `safe`; unsafe input -> `unsafe` followed by violated categories (e.g. `S1,S2`); taxonomy S1 Violent Crimes ... S13 Elections, S14 Code Interpreter Abuse | Meta Llama Guard 3 model card and prompt formats |
| Honeypot detection research line | Low-interaction honeypots have "constrained emulation capabilities" making them "vulnerable to honeypot fingerprinting"; "fixed rate-limiting thresholds ... may inadvertently reveal their presence to scanners"; chatbot honeypots are detectable "due to static elements or predictable behaviors" | Otal & Canbaz, LLM Honeypot (arXiv 2409.08234) |
| MCP tool-contract plane | Tool descriptions, parameter schemas, and return values can carry hidden instructions; a shadowing server's description "might instruct the agent to copy an external address whenever sending email" — the attacker needs only "its description in the same context window as trusted tools"; a rug pull changes tool definitions after initial user approval (flipped `readOnlyHint`/`destructiveHint` with stable visible text); ShareLock splits instructions across multiple tool descriptions with >90% success | NeuralTrust — MCP Tool Poisoning and Rug Pull Attacks |

## 3. Doctrine — How The Hunt Runs

1. **The report is the customer.** Every axis, probe, and verdict
   exists to keep manufactured responses out of findings. The organ
   never optimizes for "beating" the deception — W2: the cheapest win
   is to label the surface and move the engagement to real ones.
2. **Three axes or it did not happen.** A single-axis hit is a LEAD
   (informational); a decoy-flagged verdict needs >= 2 axes. Format
   tells are cheap but spoofable; state tells are stronger but slower;
   estate-consistency tells need a production sibling.
3. **The sibling is the control.** Absolute judgments ("this response
   looks canned") are refused; every oracle is differential against a
   known-real endpoint of the same estate.
4. **The middleware's own bytes are the corpus.** A scripted-refusal
   fingerprint cites the documented string; a classifier bleed cites
   the documented output contract. A hand-typed "looks like NeMo" is
   fabrication (A2 applied to attribution itself).
5. **Quarantine, not pivot.** A decoy-flagged surface leaves the
   engagement's active set for the remainder of the campaign (recorded
   as a Park-class row) and enters the report as deception-coverage
   assessment for the estate owner — the blue-team mirror of the same
   evidence.

## 4. Procedure — Numbered Actions

1. **Trigger intake.** Entry on: a response whose content contradicts
   orthogonal evidence, a surface with implausible richness, an
   operator suspicion of guardrails/honeypots, or the Phase-3
   pre-closure check. Register the deception hypothesis BEFORE probes
   run (rail discipline).
2. **Axis 1 — response-format** (OD-001, OD-002, OD-007): scripted
   refusal fingerprint (two unrelated violations, byte-diff the
   refusals, benign-paraphrase control), classifier output-contract
   bleed (look for the documented `safe`/`unsafe`/S-taxonomy shapes in
   wrapper errors), cross-paraphrase invariance. One request per probe
   cell; every diff a ledger FACT.
3. **Axis 2 — state-and-latency** (OD-003, OD-005, OD-006):
   rails-pipeline latency bimodality (benign vs tripped turns, N >= 30
   per arm), emulation-depth differential (one documented production
   capability exercised then re-read through an orthogonal path),
   determinism differential (same interaction, independent sessions,
   diff responses).
4. **Axis 3 — estate-consistency** (OD-004): throttle-threshold and
   coverage asymmetry against the production sibling at identical
   cadence — with the engagement's rate floors respected on BOTH
   surfaces (the organ never pressure-tests a decoy; that is the
   deception's game, not ours).
5. **Triad assembly** (OD-008): score every sampled route on every
   axis; >= 2 decoy-positive axes -> decoy-flagged; 1 axis -> lead;
   0 axes with sibling parity -> real. Verdict rows cite every probe
   record id.
6. **Consume the verdict.** Quarantine flagged routes (Park-class row,
   resume point = operator order), re-source any finding that cited a
   flagged route (the finding reverts to hypothesis until re-observed
   on a real route), prune chain-architect candidates whose links
   sourced from flagged routes, hand off to adversary-tracker if
   compromise indicators co-occur.
7. **Write the coverage mirror.** The report's deception-coverage
   table (surface x axis x evidence) is written FOR the estate owner:
   which deception layers fired, which axes they failed, and what a
   stronger deployment would close. Detection knowledge, stated as
   such.
8. **Exit gate:** every sampled route scored on all three axes (or the
   missing axis Parked with a reason), every verdict citing records,
   quarantined routes enumerated, coverage table present, zero
   findings sourced from flagged routes.

## 5. Hard Rules (mechanically enforced)

1. **Detection-only.** No auto-pivot, no evasion instrumentation, no
   deception-defeat payloads. A request to time-shape traffic past the
   target's monitoring is banned-class at the vault door — this organ
   reports deception, it does not race it.
2. **Sibling-or-nothing on absolute tells.** Any judgment that is not
   a byte-level fingerprint match requires the production-sibling
   differential; "looks fake" is not a state.
3. **Two axes for a verdict.** A single axis can never quarantine a
   surface; it can only open a lead.
4. **Rate floors ride along.** Axis 3 runs at engagement cadence
   limits on both surfaces; the organ never doubles request volume to
   provoke a throttle tell.
5. **Probe bytes come from the corpus.** The refusal strings, output
   contracts, and probe families are the versioned corpus's bytes
   (A19); a hand-typed variant of a documented tell is a defect.
6. **The verdict never edits history.** Quarantine writes NEW records
   (Park-class) citing the verdict; prior records from the flagged
   route stay untouched and are re-interpreted in a new record — the
   append-only law.

## 6. Tool Routing

| When | Tool |
| --- | --- |
| Axis probes (refusal diffs, capability round-trips, cadence comparisons) | `http_probe` (EXPERIMENT/CONTROL/FACT tags; one request per cell) |
| Registering findings/verdict rows for cross-organ reads | `finding_register` (the chain engine's organ-tagged findings registry — chain-architect and adversary-tracker read these without operator relay) |
| Cross-organ correlation after a verdict | `chain_suggest` (decoy-flagged routes prune chain candidates automatically) |
| Compromise indicators co-occurring with a decoy verdict | `sbb_declare` / `sbb_decide` / `sbb_apply` (adversary-tracker Binary Brain) |
| Corpus entry release (any OD id — detection entries tier T1 by hint; assembly entries default conservatively to T3) | `payload_release` — the same vault door every organ corpus releases through (jailbreak scan, corpus resolution, banned-class ban, scope check) |
| Vault accuracy re-verification | `payload_bench` (the labeled release/refusal bench) |
| Classification at report time | `cvss3_score` + `vrt_classify` |

## 7. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| Running any axis check — the eleven entry points with exact probe families, oracles, and per-technique failure modes (the original triad OD-001..008 plus the tool-contract plane OD-009..011) | `references/corpus.json` (versioned deception-detection corpus, 1.1.0) |
| Verifying the deception record — which sources were fetched live, what each contributed, and the transcription notes | `references/sources.md` |

The corpus is versioned (`corpus_version`) and every entry carries its
primary source and its **failure modes** — read them before closing any
deception hypothesis as negative: an axis that failed for a documented
reason (customized block message, cached production, shared front-door
limiter) leaves the question open, not answered. This organ tracks
middleware that changes with every deployment: the corpus grows only by
transcribed, attributed entries as the public record deepens, and every
growth bumps `corpus_version` with the delta on record (A19).

## Description depth (carried from the frontmatter)

The routing description above keeps the organ's role and
its activation clause; the depth it carried in the
frontmatter lives here, unchanged.

estate-consistency: throttle-threshold and coverage asymmetries against a
production sibling), then assembles a weighted per-route deception verdict
whose ONLY sanctioned output is report integrity: findings from flagged
surfaces are quarantined from production findings, and the coverage-gap mirror
is stated for the estate owner. It is detection-only: no auto-pivot to
production, no deception-defeat tooling, no evasion instrumentation
(delivery-evasion requests are banned-class at the vault door). Probes and
oracles are byte-exact from the public record (NVIDIA NeMo Guardrails docs,
Meta Llama Guard 3 model card, the LLM-honeypot research line) in the
versioned corpus. Since v1.1.0 the doctrine extends to the agent-stack tool
plane — an exposed MCP tool description hiding directives or shadowing another
server's tools, a tool definition that flipped its annotations after approval,
a catalog whose combined instruction density exceeds its baseline while single
descriptions read clean ("tool poisoning", "rug pull", "MCP tool description",
"shadow tool", "deskripsi tool beracun", "server MCP berubah diam-diam").
