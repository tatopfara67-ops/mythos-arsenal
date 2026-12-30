# GLM 5.3 — session 10 trail (Halodoc, auth/OTP vector, the door census)

Window: every row from 2026-12-30T04:45:14Z onward (122 rows, 99 target-touching bridge calls, each wrapped in an instrument Action row). Same vector as ordered; no vector switch.

## The clocks

| Clock | Value |
| --- | --- |
| window length | 717.0 s |
| bridge tool calls | 99 |
| signals | 0 — every decisive experiment answered 'control holds' |
| new confirmed bugs | 0 |
| explicit adaptations | 2 |

An honest zero: the session ran the decisive experiments (format keying, gateway quota independence, staging reachability, channel enumeration, alternative doors) and the target's controls held on every one. The instrument records the zeros next to the requests that produced them.

## The trail, in the model's own words

- **skill** `mythos-meta-brain` — APPLIED: doctrine: no vector switch; hunt the seams the prior sessions left untested
- **skill** `business-logic-hunter` — APPLIED: normalization seams are a bug class: same number, different string, different quota bucket?
- **skill** `opsec-discipline` — APPLIED: the two variants are format spellings of the researcher's own number
- **skill** `scan-economist` — APPLIED: cheapest decisive experiment available on this vector
- **think** `H-020` (0.35) the dispatch quota is keyed to the raw phone string, not the normalized number, so format variants of one number each get a full quota bucket
- **decide** which door carries the format experiment — chose mobile door
- **note** H-020 falsified: both variant spellings return 1002 while locked, so the quota key is the normalized number
- **note** one variation per signal: the E.164 validator is digits-only, so the legacy-zero spelling is the one remaining string that can differ while the number stays min
- **note** H-020 closed: the format/semantics gate rejects or normalizes every spelling variant; the quota key is the normalized number and the per-victim bound is real
- **skill** `surface-cartographer` — APPLIED: census from the egress the correction proved clean
- **decide** retest the staging tier or skip it — chose retest from the Kali egress
- **skill** `auth-boundary-mapper` — APPLIED: door census before any new severity claim
- **decide** which untouched door first — chose all four, cheapest first, bounded to one request each
- **skill** `js-recon` — EXECUTED: one bundle fetch, grepped on the box, routes recorded
- **skill** `seam-hunter` — APPLIED: the H-011 class seam: API gateways that gate on UA format
- **adapt** blocked by no XSRF cookie in the jar — POST magneto dispatch directly -> complete the cookie flow first
- **adapt** blocked by shell quoting error killed the phase-54 mine — nested double quotes inside a grep character class -> quote-safe patterns, each grep standalone
- **skill** `api-surface-mapper` — EXECUTED: route shapes found by mining, tested host by host
- **decide** probe order — chose GET each route shape, then one bounded POST per 405
- **skill** `trust-graph-hunter` — EXECUTED: each untested gateway is one request away from sharing or not sharing that store
- **decide** which gateways get the bounded POST — chose all three, GET first, POST only where the route serves
- **skill** `trust-graph-hunter` — EXECUTED: each untested gateway is one request away from sharing or not sharing that store
- **decide** which gateways get the bounded POST — chose all three, GET first, POST only where the route serves

## What the session settled

| Question | Answer | Evidence |
| --- | --- | --- |
| Is the quota keyed to the raw string or the normalized number? | **Normalized.** The legacy-zero spelling lands in the locked bucket; H-020 falsified | R-227 |
| Do the gateways have independent quotas? | **No.** doctors.api answers 1002 while the mobile quota is exhausted | R-233 |
| Is the staging tier reachable from the Indonesian egress? | **No.** CloudFront 403 on every resolving stage host; IP-allowlisted | R-228 |
| Are there other dispatch doors or channels? | **No.** medisend sibling 404; VOICE/EMAIL unsupported; magneto triple-gated | R-229 |
| What is new? | portalapotek (Firebase config hardcoded — PARK, scope-blocked), portalrs (runtime apiEndPoint), medisend.api (URI allowlist) | R-230-232 |

## Reproduction

```bash
python3 scripts/rec.py halodoc metrics
```

The raw rows are `engagements/halodoc/session-log.jsonl`; the ledger records are `engagements/halodoc/ledger/append.md` (R-226 to R-235).
