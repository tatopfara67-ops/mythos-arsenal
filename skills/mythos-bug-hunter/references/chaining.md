# CHAINING — ATTACK-CHAIN THINK-THROUGH (references/chaining.md)

Operationalizes Core §3 (lifecycle) and §3-Chain Map. This is the discipline that separates
a pile of low-severity findings from one high-impact report. Work BACKWARDS from impact.

---

## 1. WHY CHAINS (evidence, 2024–2026)

- One desync -> poisoned cached JS -> site takeover affecting 24,000,000+ websites
  behind one CDN ($7,000) — Kettle, "HTTP/1.1 must die" (Aug 2025).
- Response queue poisoning -> responses of OTHER users -> another user's JWT/API key
  (GitLab $7,000; a bank's long-lived API key via NetScaler misconfiguration) — same corpus.
- Client-side desync -> JS resource poisoning -> XSS in target origin (Cisco ASA, CVE-2022-20713).
- Middleware-bypass (Next.js CVE-2025-29927) alone = auth-flow bypass; chained with weak
  route-level authz = full protected-area access.
- Pwn2Own Berlin 2025: TOCTOU VM escape + array-index privesc = $70,000; two-bug ESXi =
  $112,500 — chains are scored by final impact, not bug count.

## 2. PER-NODE STATE (the think-through unit)

Every chain node is described by five fields — unknown fields mean the node is untested:

| Field | Question it answers |
|---|---|
| Precondition | What must already be true (deployment mode, version, config flag, cloud setting, traffic level, header behavior FE vs BE)? |
| Trigger | What request/event activates the bug? |
| Pivot/Gadget | What mechanism turns the bug into the next capability (redirect, cached JS, reflected response, credential exposure)? |
| Verdict | CONFIRMED / SUSPECTED / DISPROVEN (per-node verdicts; a chain of SUSPECTED nodes is not a chain) |
| Reliability | Attempts, success rate, timing, volume needed (RQP took 27,000 requests in one documented case) |

Maintain this in `chain.md` (template in Core §3). Verify PRECONDITIONS as aggressively as
bugs — most chains die on an unverified precondition, not on the bug.

## 3. THE FOUR-PHASE FRAME (adapted from Kettle's autonomous-research framework)

**Ideation -> Evaluation -> Weaponization -> Cascade.** Rules per phase (Core §3); the ones
specific to chaining:
- Ideation: micro-inspiration — read spec/framework/RFC fragments (1–3 sentences) and ask
  "what does the implementation likely get wrong here?" Do NOT seed with attack vocabulary;
  that anchors you to known techniques and kills novelty.
- Evaluation: build the differential primitive FIRST. "Evaluation is the first concrete
  step; any issues there will derail the entire project."
- Weaponization: choose the HIGHEST-IMPACT gadget available, not the first that works
  (a desync that only redirects is triage-weak; the same desync reaching cached JS or RQP
  is reportable).
- Cascade: two questions after EVERY finding — "How can I detect similar behavior
  elsewhere?" and "Does the origin of that behavior enable other attacks?" Log the answers
  in chain.md; one finding commonly yields a family.

## 4. PATTERN LIBRARY (productive chain patterns, 2024–2026 verified)

Start here, then deviate with evidence. For each: the chain, the gates to check first.

### P1 — SSRF -> cloud metadata -> credentials -> lateral movement
- Gates FIRST: IMDSv1 or IMDSv2? (v2 needs attacker control of HTTP method + headers —
  a stateless GET via iframe/URL-fetch CANNOT fetch the session token; that chain dies
  there). Role privilege level (least-privilege killed a real-world GCP chain).
- Safe proof: read a NON-credential metadata path (ami-id / instance-id / project-id);
  STOP before credential endpoints. Describe the rest as impact narrative.
- Fallback value: SSRF that cannot reach metadata still maps internal services — pivot
  internally, report internal-service exposure.
- Fertile surfaces: document converters (HTML->PDF), URL import/fetch features, webhooks,
  SQL `FROM url()`-style functions, PDF/image processors.

### P2 — Request desync -> (cache poisoning | response queue poisoning) -> XSS / credential theft -> ATO
- Gate: parser discrepancy between front-end and back-end (detect with discrepancy scan
  BEFORE building exploits; see references/http-modern.md).
- Gadget menu: cached JS/redirect (persistent), RQP (steal live user responses — needs
  traffic + reliability engineering), HEAD-splice XSS, prefix injection.
- Reliability is part of the finding: record timing tricks (cache-buster delay ~500ms,
  retry loops, dangling-byte technique), not a single lucky success.

### P3 — Framework protocol deserialization -> RCE -> secrets -> pivot
- Gate: framework fingerprint INCLUDING package-level detail (e.g., react-server-dom-*
  versions, App vs Pages Router, deployment mode — CVE-2025-29927 affected self-hosted/
  standalone only; platform hosts were "incidentally invulnerable").
- Post-RCE discipline (even hypothetical): the documented impact path is env/secret
  exposure and rotation burden — state it; do not actually exfiltrate secrets.

### P4 — Auth-flow bypass -> IDOR/BOLA -> ATO
- Gates: is the protection single-layer (middleware-only? client-side-only?) — "We do not
  recommend Middleware to be the sole method of protecting routes" (Vercel). Undocumented
  internal headers (x-middleware-subrequest-style) are a bug class: harvest them from
  framework source, not from responses.
- Then references/auth-modern.md for the authz battery with two accounts.

### P5 — Rate-limit connector -> brute-force -> ATO
- Gate: does the limiter count HTTP requests or logical operations? GraphQL aliases run
  N operations per request and beat HTTP-level limiters (OTP/discount-code brute).
- Treat as a CONNECTOR node: it rarely reports alone; it supercharges other nodes.

### P6 — Low-sev combo -> reportable impact (the general case)
- Method: list all SUSPECTED/low findings on one asset in chain.md; for each PAIR ask
  "does A's output satisfy B's precondition?" (e.g., open redirect + CSP gap = exfil
  channel; self-XSS + login CSRF = ATO; username enumeration + weak reset = takeover).
- If any pair connects, you have a chain; verify both nodes independently (per-node verdicts).

## 5. CASCADE DISCIPLINE

- Keep a "cascade log" in chain.md: finding -> answers to the two cascade questions ->
  new hypotheses generated. Findings that generate zero follow-up questions are usually
  under-analyzed — interrogate the ROOT CAUSE (what code/config produced this behavior?).
- Example (documented): a research-harness bug -> noticed status-line oddity -> anomaly
  layer -> "Response Forking" concept -> RFC Content-Location fragment -> Apache Traffic
  Server zero-day (CVE-2026-63078). The cascade started from treating an anomaly as data.

## 6. AI-SPECIFIC FAILURE MODES IN CHAINING (documented; counter them explicitly)

| Documented failure | Counter-rule |
|---|---|
| Fixating on one mechanism (e.g., connection reuse), giving up when disabled | When a mechanism is disabled, that is data — log it, switch to the next gadget, do not re-try variants |
| Misreading environment signals (e.g., `Connection: close`) as fatal | Signals describe transport state, not exploitability; verify with a fresh sequence |
| Claiming success because the response matched a self-generated fingerprint | Deterministic validation must compare against INDEPENDENT expected values (references/validation-loop.md §5) |
| Pipelining artifacts counted as desync | Clean-probe rule (references/http-modern.md §4) |
| false positives from assuming response shape | Differential primitive without shape assumptions (validation-loop §3) |
| Reporting "it worked once" | Reliability metrics are part of the finding (§2) |

## 7. CHAIN BUDGET (extends Core §4)

Chain weaponization budget: 30 requests per chain, then mandatory reassessment against the
Chain Map: which node is the bottleneck? Is there a cheaper gadget? If the MINIMUM PATH TO
IMPACT requires > 2 unverified preconditions, park the chain and verify preconditions first
(cheap), before more weaponization (expensive).
