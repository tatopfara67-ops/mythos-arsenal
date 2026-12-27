# TECH-STACK FINGERPRINTING & FRAMEWORK SUITES (references/tech-stack.md)

Operationalizes Core §1.10 (freshness) and §10 (priority). "Understanding the underlying
technology stack often gives a direct path to known vulnerabilities or misconfigurations,
since each technology comes with its own security history" (YesWeHack recon series, 2025).

---

## 1. FINGERPRINT PIPELINE (cheap first; ~6 steps, mostly passive)

1. **Passive lookups first**: Wappalyzer / Shodan history (ports, services, historical HTTP
   responses) — zero requests to target.
2. **Response headers**: `Server`, `X-Powered-By`, `X-Powered-CMS`, `Via`, and custom
   `X-<tech>` patterns (X-Drupal-Cache, X-Shopify-Stage, X-Varnish, X-Amz-Cf-Id).
   Record the ORDER of headers too — even with `Server` stripped, Apache commonly emits
   `Date → Server → Content-Type → Content-Length` vs nginx `Date → Content-Type →
   Content-Length` (order is config-dependent: treat as a hint, combine with other signals).
3. **Cookie names** (reliable even behind proxies): PHPSESSID (PHP), JSESSIONID (Java),
   ASP.NET_SessionId (ASP.NET), CFTOKEN/CFID (ColdFusion).
4. **Error pages + malformed requests**: default 404/500/403 pages of Tomcat/Spring/IIS;
   malformed requests force tech-specific errors — `GET / HTTP/4.4`, fake method `XGET`.
5. **Default files**: /favicon.ico (hash), /package.json, /CHANGELOG.md, /README.txt,
   /LICENSE.txt — often disclose exact versions.
6. **JS mining** (highest yield for modern apps): enumerate script assets; extract
   endpoints/params/secrets with LinkFinder / GAP / JSpector (or the bookmarklet regex for
   `/.../` strings); reconstruct an API map; use it to seed targeted fuzzing (ffuf + SecLists;
   filter by status + response size, concurrency ~10).

Record the fingerprint (with evidence paths) in state.md `target-map`. Fingerprint is an
OBSERVATION — version claims must pass §4 freshness check before use.

## 2. DEPLOYMENT-MODE AWARENESS (level-2 fingerprint)

Impact of known CVEs often depends on HOW the app is deployed, not just version:
- Next.js: static export vs `next start`/standalone vs platform adapter (Vercel/Netlify/
  Cloudflare) — CVE-2025-29927 (middleware bypass via internal `x-middleware-subrequest`
  header) affected self-hosted/standalone deployments; platform hosts were not affected.
- Channels differ: canary builds have separate vulnerabilities from stable (14.3.0-canary
  was affected by React2Shell while 14.x stable was not). Fingerprint precisely.
- Server framework vs edge runtime changes the entire bug class surface (Edge Runtime was
  NOT affected by the RSC RCE).
Record: host, deployment mode (best evidence: response headers, JS bundle paths, error pages).

## 3. FRAMEWORK -> TEST-SUITE MAPPING (verified suites, 2024–2026)

| Signal | Priority suite |
|---|---|
| JSESSIONID / Spring error page / actuator | Spring Actuator battery (§3.1) |
| PHPSESSID / PHP error pages | PHP suite (§3.2) incl. PHP2Shell fingerprint rule |
| Laravel artisan patterns / `laravel_session` | Laravel suite (§3.3) |
| Next.js / react-server-dom-* in JS | RSC/Server-Function battery (§3.4) |
| GraphQL endpoint (§ discovery in http-modern.md) | GraphQL 5-layer (http-modern §5) |
| `Server: Apache` + static-file heavy | cache/discrepancy battery (http-modern §2–3) |
| .NET / ASP.NET_SessionId | web.config upload, trailing-semicolon parser tricks (shell-rce §2) |

### 3.1 Spring Boot Actuator battery (evidence: 92k Shodan-exposed endpoints; 24% of
exposed instances misconfigured — Wiz, Dec 2024)
- Enumerate: /actuator (list), /actuator/health (fingerprint), /actuator/env (4% exposed —
  config + credentials), /actuator/heapdump (2.3% exposed), /actuator/gateway/routes,
  /actuator/threaddump, /actuator/metrics, /actuator/scheduledtasks.
- heapdump: download -> `strings heapdump | grep -E 'AKIA|eyJ'` (AWS keys / JWTs), session
  tokens, internal URLs. Non-destructive: this is reading an exposed artifact.
- gateway/routes: SSRF by design; if IMDSv1 is on, metadata is reachable (chain gate —
  chaining.md P1). Vulnerable Spring Cloud Gateway versions -> CVE-2022-22947 RCE pattern
  (verify version against advisory first, §4).
- Verdict rule: exposed /env or /heapdump with real secrets = CONFIRMED misconfiguration;
  exposed /health alone = non-qualifying on most programs (reportability.md §4).

### 3.2 PHP suite
- Fingerprint version (X-Powered-By, error pages); compare against CURRENT fixed-version
  lists (§4) — a pre-auth PHP RCE pair (PHP2Shell, CVSS 9.2, in-the-wild) was disclosed
  2026-10-21 with fixes 8.2.35/8.3.36/8.4.27/8.5.12; detection is fingerprint-and-report,
  NEVER weaponized testing (crashes workers = availability violation, Core §7).
- Classic checks: /.env, backup archives (/backup.zip, .sql dumps), debug bars
  (_debugbar), /vendor/ exposure, phpinfo remnants.
- Upload/execution behavior: references/shell-rce.md §2.

### 3.3 Laravel suite
- CVE-2024-52301 (env manipulation via crafted query string when `register_argc_argv=on`;
  EPSS ~99th percentile — prioritized): verify framework version against fixed list
  (< 6.20.45 / 7.30.7 / 8.83.28 / 9.52.17 / 10.48.23 / 11.31.0 vulnerable), test benign
  env-switch probe only if version matches and behavior is observable via error/debug
  differential.
- Env-switch chain: env manipulation -> debug mode disclosure -> detailed errors -> config
  leakage. Capture as differential, never modify persistent state.

### 3.4 Next.js / React Server Components battery
- Fingerprint: react-server-dom-* versions from JS bundles; App Router vs Pages Router;
  canary vs stable; deployment mode (§2).
- Known class (verify version vs advisory before any probe): RSC Flight payload
  deserialization -> pre-auth RCE (CVSS 10.0, Dec 2025; fixed 15.0.5/15.1.9/15.2.6/15.3.6/
  15.4.8/15.5.7/16.0.7). For vulnerable versions: do NOT execute payloads that mutate
  state; consult operator + program brief; typically report version exposure + advisory.
- Middleware-only authz (§2): test the internal-header bypass pattern on in-scope assets
  with two accounts (auth-modern.md).

## 4. FRESHNESS CHECK (mandatory before acting on any version/CVE claim)

1. State the claim precisely (product, version range, fixed versions).
2. Retrieve the vendor advisory / NVD / GitHub Advisory LIVE (browser or HTTP).
3. Save the advisory text to evidence (E-folder) with retrieval date.
4. Only then plan any probe. If live verification is impossible (transport), downgrade any
   version-based claim to UNTESTED (freshness) — never hunt against remembered facts.
5. Prefer advisory dates < 12 months as "current threats" inputs for prioritization; check
   whether the program brief already excludes recently-published CVEs (some do).

## 5. JS-RECON PIPELINE (from fingerprint to test targets)

1. List JS assets (homepage + key pages; include lazy chunks).
2. Extract: absolute/relative URLs, API paths, params, feature flags, `api_key`-style
   identifiers (report only if they grant real access — verify, do not assume).
3. Reconstruct API map (host + path + method + params) into state.md target-map.
4. Seed fuzzing: ffuf with framework-specific wordlists; filter false positives by status
   AND response size AND content hash.
5. Manual review of interesting finds (admin/debug/internal endpoints) — automated hits
   are leads, not findings.

## 6. NON-QUALIFYING TRAP

Fingerprint findings (banner, version disclosure, header removal suggestions, verbose
Server tokens) are NON-QUALIFYING on major platforms (reportability.md §4). Their value is
internal: they route the test suite. Never burn a submission on them.
