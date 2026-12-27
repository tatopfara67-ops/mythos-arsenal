# HTTP-LEVEL ATTACKS: DESYNC / CACHE / GRAPHQL (references/http-modern.md)

Operationalizes Core §1.11 (discrepancy-first) and chaining.md P2/P5. HTTP-level classes
are chain ENABLERS — their value is the gadget they provide. Always weaponize to the
highest-impact gadget before reporting (chaining §3).

---

## 1. PARSER-DISCREPANCY MINDSET (evaluate before exploit)

Two parsers touching one message = one discrepancy. Map the two parsers FIRST:
- front-end vs back-end (proxy/CDN -> origin)
- cache vs origin
- browser vs front-end (client-side)
- request-processing vs response-processing features sharing code (Shared-Parser Confusion:
  "a parser that shares code between requests and responses will misapply it to requests")
Detection BEFORE weaponization: a discrepancy scan (tooling: HTTP Request Smuggler-class
extensions / turbo scripts) classifies CL/TE behavior. "Toy mitigations" that break classic
detection DO NOT mean the bug is gone (desync endgame lesson) — switch to the fundamental
differential, not to conclusions.

## 2. REQUEST DESYNC — methodology

**Detect**: scan for parser discrepancies (V-H/H-V classification using hidden headers;
"Xost"-style markers reveal back-end parsing). Watch for: CL.TE/TE.CL, CL.0, TE.0,
0.CL (needs an early-response gadget: IIS `/con`, static file, server-level redirect),
Expect-based desync (`Expect: 100-continue`, including obfuscated variants), H2 downgrade
issues (H2.CL, H2.TE, H2.0).
**Confirm**: over a SINGLE connection — two requests; if request 1's body alters request 2's
response, the connection state is contaminated. Browser confirm (client-side desync):
fetch() `mode:'no-cors'`, `credentials:'include'` (pool behavior matters), then `location=`
to use the poisoned connection. Confirm with clean (RFC-compliant) probes where possible —
a clean request yielding an anomalous second response is the strongest signal; double
responses to dirty requests alone are NOT evidence (pipelining artifacts).
**Explore (gadget menu — prefer impact)**:
- Cache poisoning of JS/CSS -> persistent XSS / site takeover (highest)
- Response Queue Poisoning -> live-user response theft (JWT/API keys) — needs traffic +
  reliability engineering (dangling-byte technique; record volume/timing)
- Prefix injection -> reflected redirect/XSS
- Connection-state attacks: first-request-only Host validation/routing -> intranet probes,
  password-reset poisoning (chain to auth-modern §4)
**Reliability as data**: cache-buster delay (~500ms), retry loops, connection padding,
timing (e.g., 120ms scheduling), timeout windows (60s vs 15s), request volume. All recorded
in the report; "worked once" is not a finding.

## 3. WEB CACHE DECEPTION (3 rule classes x 3 discrepancies)

Conditions: (1) a dynamic endpoint carrying sensitive data answers GET/HEAD/OPTIONS;
(2) a cache-vs-origin URL discrepancy. Rule classes targeted: static extensions (.css/.js),
static directories (/static, /assets), file names (robots.txt, favicon.ico).
Discrepancy matrix to probe (append a harmless suffix to the sensitive path):
- Path mapping: /user/123/profile/wcd.css (REST ignores the tail; cache sees .css)
- Delimiters: `;` (Spring matrix var), `.` (Rails format), `%00`, encoded `%23`/`%3f`
- Normalization: /static/..%2fprofile (origin resolves; cache doesn't) and the inverse
  /profile%2f%2e%2e%2fstatic (+ delimiter), dot-segments fully URL-encoded
Method: cache-buster per request; verify cache via X-Cache miss->hit (twice) + response
time; dump via HTTP client, NOT the browser ("some applications redirect users without a
session... which could hide a vulnerability"). Choose delimiters that survive browser
encoding if the delivery vector is a link (browser encodes `{ } < >`, `#` truncates).
Impact chain: victim visits crafted link -> their profile/token cached -> attacker GETs it.
(WCD = exfil gadget; pairs with WCP = write gadget.)

## 4. CLEAN-PROBE RULE (anti-false-positive, hard rule)

For ALL desync/connection classes: discovery inference uses RFC-compliant "clean" probes.
Dirty requests (malformed) producing double responses = expected noise, not signal.
A clean probe that produces two responses / cross-request contamination = investigate.
Validation is a deterministic script comparing captured responses (validation-loop §5).

## 5. GRAPHQL — 5-layer checklist

1. **Discovery**: universal probe `query{__typename}`; path list (/graphql, /api,
   /api/graphql, /graphql/api, +/v1); method matrix: POST json, GET, POST form-urlencoded
   (unlocked GET/form = CSRF + probing surface).
2. **Schema recon**: introspection probe; if blocked: newline/space/comma after `__schema`
   (regex-defense bypass), GET/form-urlencoded variants; field suggestions ("Did you
   mean...") -> reconstruct schema (Clairvoyance-class tooling).
3. **Authorization (per-argument IDOR)**: for every object query, request IDs outside your
   account's visible set with account B's jar (auth-modern §1). Mutations: check
   function-level authz (BFLA-style) with least-privileged account.
4. **Rate-limit model**: aliases (`q1: field`, `q2: field`, ...) run N operations per HTTP
   request; if the limiter counts requests, aliases bypass it (OTP/discount brute =
   connector node; chaining.md P5). Operation-level limits are the fix — test whether
   they exist via alias batches.
5. **CSRF surface**: content-type validation + token enforcement on state-changing
   mutations via GET/form endpoints.

## 6. REPORT ALIGNMENT

Desync/cache classes score on the REACHABLE impact (takeover, credential theft), not the
desync itself — always carry the chain to the gadget (chaining §3 Weaponization).
Non-2xx/timeout anomalies during this work: status-transport.md first.
