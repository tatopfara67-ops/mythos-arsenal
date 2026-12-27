# STATUS CODES & TRANSPORT FAILURES (references/status-transport.md)

Operationalizes Core §1.2 (status = observation) and §1.5 (transport failure). Replaces the
v2 12-step ritual per non-2xx with a bounded triage tree — most non-2xx need 1–2 steps.

---

## 1. STATUS SEMANTICS (read with the response, never alone)

| Code | It means | It does NOT mean |
|---|---|---|
| 200 | Server processed the request | The action was safe/allowed; body may still be an error page (some apps 200 everything) |
| 301/302/307 | Redirect | The redirect target is safe; Location may be attacker-influenceable (open redirect class) |
| 401 | Authentication required | Authz is enforced (try 403-bypass classes only when in-scope and justified) |
| 403 | Access denied | Protection is layered; middleware-only or header-gated authz is a known bypass class |
| 404 | Not found (at this layer) | The endpoint doesn't exist behind proxies/load-balancers; 404s are fingerprintable |
| 405 | Method not allowed | The endpoint is absent; it confirms the route exists — inventory signal |
| 429 | Rate limited | Your behavior is throttled: BACK OFF; do not interpret the response body as target logic |
| 5xx (gateway) | Edge/infra trouble | A target observation — could be YOUR payload's volume; re-run once, alone |
| 5xx (origin) | Server-side error | A signal (unhandled exception = A10-class area), verify reproducibility before verdicts |

Body + headers overrule codes: read the body (error pages, JSON errors, WAF interstitials)
and headers (X-Cache, Server, Set-Cookie) before classifying anything.

## 2. NON-2XX TRIAGE TREE (bounded)

```
non-2xx observed
├─ Is it a transport/environment artifact?
│   (gateway 5xx, 429, challenge/WAF page, TLS/DNS anomalies, timeouts)
│   -> mark UNTESTED (transport); retry policy §3; NEVER verdict on it
├─ Is it a cached/CDN response? (X-Cache, stale headers, timing)
│   -> retry with cache-buster (random param); compare
├─ Does a trivial variation change it? (one retry with corrected auth/param)
│   -> if yes: proceed as normal probe (it was your request's fault)
└─ Else: record as observation (status + body excerpt in evidence folder)
    -> if 5xx origin + reproducible: candidate (exceptional-condition class, OWASP A10)
    -> if 403 on in-scope protected route: note as authz-lead (auth-modern §2)
```
Max 2 variation probes before recording. Deep diagnosis only for candidates that matter.

## 3. TRANSPORT FAILURE PROTOCOL (Core §1.5 expansion)

Classify BEFORE interpreting: DNS resolution failure, TLS handshake error, connection
timeout/refused, HTTP 429, WAF/challenge interstitial (JS challenge, CAPTCHA), gateway
5xx without origin marker, HTTP/2 stream resets.
Procedure:
1. Mark the probe `UNTESTED (transport)` in evidence meta.md with the symptom.
2. Retry policy: 1 retry after backoff (30–60s); for 429: exponential backoff, max 2
   further probes this session on that endpoint; for WAF challenges: STOP probing that
   surface — you have been noticed; switch surface or pause (notification risk).
3. Persistent failure (2+ attempts) => treat as a blocker: state.md `blockers:` + notify
   operator with the exact error signatures. Blocked means blocked; no bypass attempts
   against platform protections (that is circumvention, a violation class).
4. Tool-side failures (browser crash, CLI error) are transport too — restart the tool,
   verify your last capture's integrity, continue. Tool crashes during a burst can
   indicate target degradation — apply Core §7 stop rule when in doubt.

## 4. DEGRADATION WATCH (mandatory during automation)

Signals: rising latency across unrelated endpoints, 5xx spikes correlated with your volume,
connection resets, new challenge pages, monitoring/alerting responses (emails, banners).
Any signal: STOP all automation immediately (platform rule — verbatim anchor in Core §7),
record timestamped evidence of what was sent last, notify operator, resume only per
program policy. This rule outranks any finding in progress.

## 5. RECORDING FORMAT

```
[<timestamp>] <endpoint> -> <status> <classification: observation | transport>
<1-line reason> | evidence: E<NN>/response.txt | action: <continue | retry | stop>
```
