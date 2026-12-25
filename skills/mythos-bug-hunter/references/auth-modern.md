# MODERN AUTH: OAUTH / OIDC / JWT / SESSIONS (references/auth-modern.md)

Operationalizes Core §1.9 (tester accounts only) and state-evidence §8 (multi-account).
All tests below run against YOUR accounts and YOUR dev tenants/apps. Never interact with
real users' accounts or tokens — accessing any account without the holder's explicit
permission is a top-tier platform violation (Bugcrowd behavior standards).

---

## 1. MULTI-ACCOUNT OPERATIONS (prerequisites)

- Two jars (A/B), verified via whoami endpoints BEFORE tests (state-evidence §8).
- For OAuth tests you additionally need: a client/app you control (or a dev-mode registration)
  and a redirect endpoint you control (can be the OOB host). Record all in state.md.

## 2. OAUTH / OIDC CHECKLIST (normative basis: RFC 9700 BCP, Jan 2025 + documented classes)

Run in order; each item = one differential or state check with evidence:

1. **redirect_uri handling** — the server "MUST utilize exact string matching" against
   pre-registered URIs. Probes (your own domain): subdomain swap, subpath append, wildcard
   interpretation (`https://attacker.example/.somesite.example` pattern), port variance
   (only localhost-native exception), encoded variants. Any leniency = finding with the
   exact accepted URI as evidence.
2. **PKCE downgrade** — AS must reject token requests containing `code_verifier` unless the
   authorization request had `code_challenge`. Probe YOUR OWN flow: run authorization
   WITHOUT code_challenge; if a code is still issued and redeemable, the AS is downgrade-
   vulnerable (login-CSRF/code-injection enabler per RFC 9700 §4.8).
3. **state / nonce binding** — replay your own callback with: missing state, stale state,
   another-session state. With OIDC: validate nonce checks (client MUST validate nonce in
   the ID token from the token endpoint). Note: nonce alone does NOT protect authorization
   codes of public clients.
4. **Mutable claims (identity by email)** — if the app identifies users by `email` rather
   than `sub`/immutable id: register your own tenant/org with the victim-style email shape
   (your own variants) and show identity confusion on your own accounts. The documented
   attack: attacker-controlled email + client trusting email = account takeover. Prove the
   TRUST pattern on your accounts; do not touch real victims.
5. **Client confusion / token acceptance** — does the app accept access tokens from URL
   fragments/parameters (implicit-style) or tokens issued to a different client_id (no
   aud check)? Documented: clients with secure flows get downgraded when they accept
   attacker-supplied tokens.
6. **Scope upgrade at token exchange** — send a modified scope in the token request; if the
   AS honors it beyond the authorized grant, finding.
7. **Mix-up (only when >= 2 IdPs)** — check issuer identification (`iss` parameter, RFC 9207)
   or distinct redirect URIs; craft cross-AS callbacks between YOUR registered clients.
8. **Flow hygiene** — implicit grant (`response_type=token`) or ROPC in use = design finding
   ("clients SHOULD NOT use the implicit grant"); access tokens in URI query = MUST violation.
9. **Referer leakage on authorization endpoints** — third-party content on auth pages;
   state values in Referrer (kill CSRF protection).

Evidence shape per item: your authorization/token requests + responses + the differential
(expected rejection vs observed acceptance). Impact statements: login CSRF, code injection,
ATO-pattern — proven on your accounts only.

## 3. JWT PLAYBOOK (ordered cheapest -> most involved; all via tools, Core §6)

1. **Decode-vs-verify confusion**: tamper payload, keep signature; if accepted -> the app
   decodes, not verifies. (Highest-frequency JWT bug.)
2. **alg: none** (+ capitalization/encoding variants of "none"); trailing-dot format rules.
3. **HS256 secret brute-force — LOCALLY ONLY** (hashcat `-a 0 -m 16500`, wordlist; zero
   requests to the target). Causes: default/placeholder secrets. Finding: forged token with
   recovered secret, demonstrated against your own account.
4. **JOSE header injection** (server trusts header material):
   - `jwk`: embed YOUR public key in the header; sign; if accepted -> finding.
   - `jku`: point to YOUR JWK Set URL; watch for domain-whitelist bypass via URL-parsing
     discrepancies (differential across parsing edge cases).
   - `kid`: path-traversal to a known file (classic: `/dev/null` -> empty-key signing) or
     SQL-injection-shaped kid values (differential in error behavior).
   - `cty` manipulation -> XXE/deserialization vectors (only relevant once signature is
     bypassed).
5. **Algorithm confusion** (RS256-signed app accepts HS256 with the public key as secret):
   fetch the public key, sign HS256 locally with key-as-secret, replay against your account.
   NOTE: do this locally; the only target traffic is the replay.
Non-destructive by design: every technique impersonates YOUR OWN account. Impact statement:
"attacker forges arbitrary claims" — demonstrated via your account's privilege fields
(role/admin claim on your own token where the app honors them).

## 4. SESSION CHECKS (quick battery)

- Cookie flags vs function: Secure/HttpOnly/SameSite missing IS usually non-qualifying alone
  (reportability §4) — only report when combined with an exploitable consequence.
- Session fixation: set-your-own session pre/post login (your accounts).
- Logout invalidation: does the old session still work after logout (server-side revocation)?
- Password-reset flow: host-header poisoning potential (reset links built from Host) —
  try with your own account; check link construction; a reset link to your controlled host
  = ATO chain against others (P4 chain gate; chaining.md).

## 5. REPORT ALIGNMENT

Auth findings map to OWASP 2025 A07 (Authentication Failures) / A01 (Broken Access
Control). Severity anchors: full ATO via redirect/PKCE/claims confusion = high; weak
hygiene alone = non-qualifying. CVSS via tool (validation-loop §5). Template:
reportability.md.
