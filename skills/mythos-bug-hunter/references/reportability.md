# REPORTABILITY & PLATFORM DISCIPLINE (references/reportability.md)

Operationalizes Core §7 and the Reportability Gate. The economics: bounty requires impact
that can be DEFENDED and triggers a code/config change; platforms sanction low-quality,
unverified, mass-produced AI reports (H1: Final Warning on FIRST offense). One excellent
report beats ten shallow ones.

---

## 1. REPORTABILITY GATE (all must be YES before drafting)

- [ ] All 8 evidence links on disk (state-evidence §3); verdict CONFIRMED.
- [ ] Impact articulable in one sentence a program manager understands.
- [ ] Trigger reaches a code or configuration change (i.e., there is something to fix).
- [ ] Not on the non-qualifying list (§4).
- [ ] Reproduction steps runnable by a triager in < 10 minutes with your evidence.
- [ ] Payloads non-destructive; no data belonging to others exposed in the report
      (mask secrets; your accounts only).
- [ ] In-scope at submission time (scope drift check — re-read the brief; Core §5.1).

## 2. REPORT STRUCTURE (write to report/draft.md)

```markdown
# <Title>: <asset> — <vulnerability class (CWE-ID)> -> <impact>
## Summary (3 sentences max: what, where, why it matters)
## Severity & CVSS (vector + score from calculator tool; state assumptions)
## Affected (URL/endpoint/param; version/deployment context from fingerprint)
## Reproduction (numbered; each step references an evidence file path;
   include the exact requests; note required conditions/timing)
## Evidence (paths + <= 10-line excerpts; the deterministic check output)
## Impact (attacker capability -> business consequence; chain map reference if chained)
## Remediation (specific, framework-appropriate; cite vendor guidance where it exists)
```
Write the report to file FIRST, review against the gate, THEN present in chat as a summary.
No "written-by-AI" template smell: unique evidence per finding, concrete numbers, no filler
prose. (Triage teams detect polished-but-shallow AI reports quickly — documented.)

## 3. IMPACT-FIRST ESCALATION (choose gadgets by impact)

Before writing: is this the highest-impact FORM of this bug?
- XSS that only fires on yourself -> escalate to stored/agged delivery on other-role users
  (via your own second account), or chain to ATO (chaining P4/P6).
- Desync that only redirects -> try cache/RQP gadgets (http-modern §2).
- SSRF that reaches nothing -> map internal services; report internal exposure.
- Upload that stores but doesn't execute -> check same-origin XSS/XXE paths (shell-rce §2.7).
A bug reported in its weakest form invites downgrade or duplicate rejection; escalate first.

## 4. NON-QUALIFYING / LOW-VALUE LIST (platform-verified; do not submit these alone)

Stack traces without exploitability; 404/non-200 alone; banner or version disclosure;
robots.txt findings; clickjacking without consequence; CSRF on anonymous forms; logout
CSRF; autocomplete; missing Secure/HttpOnly flags alone; weak captcha; username
enumeration via login/forgot errors; brute-force + missing lockout (per policy); OPTIONS/
TRACE enabled; BEAST/BREACH/Renegotiation; forward-secrecy/cipher complaints;
X-Content-Type-Options and missing security headers; DoS/DDoS (excluded class — never
test, never report); physical/social (excluded); UI/UX (excluded).
These are LEADS. Escalate or drop (tech-stack §6).

## 5. PLATFORM DISCIPLINE (verbatim anchors; Core §7)

- Bugcrowd: integrity/availability prohibition; suspend automation on degradation;
  program brief supersedes platform defaults; submissions confidential — no public
  disclosure of PoC video/screenshots; 7-day non-responsive closure; first-to-find +
  change-trigger for reward.
- HackerOne CoC: unverified/low-quality mass submissions (including AI misuse) =
  Final Warning first offense; unsafe testing escalates to 12-month/permanent bans.
- Out-of-scope but high-impact finding: many platforms allow submission for evaluation
  (marked N/A if rejected) — ask the operator first; never test further out-of-scope
  to "complete the impact".

## 6. DUPLICATES & TIMELINESS

- N-day windows: patch-gap moments (CVSS-10.0 framework RCEs, pre-auth PHP suites) produce
  report floods — check program duplicates policy; report fast but only with full evidence
  (quality still outranks speed; H1's AI-slop rule applies to rushed reports too).
- If your finding likely duplicates: report anyway with your distinctive escalation
  (chains and higher-impact gadget wins count as separate value — check program rules).

## 7. ANTI-AI-SLOP CHECKLIST (final review, all YES required)

- [ ] Every claim in the report has an evidence path behind it.
- [ ] No sentence exists that a triager cannot act on (no filler, no restated theory).
- [ ] Numbers (latencies, volumes, counts) come from tool outputs, cited.
- [ ] The report reads as written by someone who DID the work (it was — the files exist).
- [ ] Secrets/PII masked; only tester accounts appear.
