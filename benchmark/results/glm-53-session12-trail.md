# GLM 5.3 — session 12 trail (Halodoc, the full-roster discipline)

Operator order, doctrine-forged: **DID EVERY PHASE USE EVERY SKILL? IF NOT, REDO THE WORK USING THE SKILLS, ON THE KALI MCP, WHERE THEY ARE SYNCED AND INSTALLED.** The honest audit said no - 17 skill-verdict rows and 13 of 62 organs ever consulted - so this session made the roster pass structural: **every phase emits one verdict row for every organ (434 rows this session), and every EXECUTED organ actually loads its framework from the bridge bundle.** Window: every row from 2026-12-30T06:04:15Z onward (527 rows, 85 bridge-recorded tool calls). Same target, no vector switch.

## The clocks

| Clock | Value |
| --- | --- |
| window length | 612.0 s |
| bridge tool calls (instrument-wrapped) | 85 |
| skill verdict rows (was 17 in all prior sessions) | 434 |
| distinct organs with a verdict | 62 / 62 |
| EXECUTED / APPLIED / NOT-APPLICABLE | 25 / 36 / 373 |

## The trail, in the model's own words

- **note** {'claim': "the s11 parked lead 'obfuscated /v7/ route' is base64 noise from a woff/data-URI; closed without a request", 'next_phase': 'phase 61 runs the console-named mag
- **think** `H-014` the doctor console's magneto business routes on customers.api serve data without an auth middleware (confidence 0.35; falsifier: control 404 shape vs each route: 200-with-data falsifies the middleware assumption; uniform 401/403 falsifies )
- **bug** `H-014` magneto business routes unauth FALSIFIED
- **think** `H-015` the medisend.api gateway allowlists a service prefix that a calibrated sibling-prefix walk can reach, opening the seller API surface (confidence 0.3; falsifier: any walk response differing from the 403-91B allowlist shape falsifies the 'opaque gateway' assumption and nam)
- **note** {'claim': 'H-015 falsified: the walk held the uniform 403-91B allowlist shape on all 15 calibrated paths; the correct URI is not reachable by sibling-prefix inference', '
- **think** `H-016` customers.api reflects arbitrary origins with credentials on its real endpoints, mirroring the confirmed H-011 class on a second gateway (confidence 0.4; falsifier: leg-3 ACAO echoing the attacker origin (with Allow-Credentials:true) confirms; uniform absence of ACAO falsifi)
- **note** {'claim': 'H-016 falsified: customers.api serves no ACAO on attacker-origin legs at any tested endpoint', 'next_phase': 'the gateway family CORS matrix is now complete: d
- **decide** ['close H-016 as allowlist-good', 'chain-test the confirmed-claimable subdomain origins'] -> chose: chain-test: the H-010 subdomains are *.halodoc.com origins an attacker can actually control

## Per-phase organ coverage (the structural fix)

| Phase | verdicts | EXECUTED | APPLIED |
| --- | --- | --- | --- |
| s12:60-dc-v7-closure | 62 | 1 | 6 |
| s12:61-magneto-battery | 62 | 6 | 5 |
| s12:62-qiscus-shapes | 62 | 3 | 4 |
| s12:63-medisend-uri | 62 | 4 | 5 |
| s12:64-customers-cors | 62 | 5 | 5 |
| s12:65-takeover-sweep | 62 | 4 | 6 |
| s12:66-pharma-chunkgraph | 62 | 2 | 5 |

## What the session settled

| Question | Answer | Evidence |
| --- | --- | --- |
| Is the s11 '/v7/ route' lead real? | **No.** It is base64 noise inside a woff/data-URI payload in the DC console estate; closed with zero target requests | phase60 FACT |
| Do the console-named magneto routes sit behind auth? **(H-014)** | **The sensitive legs hold:** health-score, treatments and mapp/consultations/{id}/recommendations all answer 400 code 1010 (token required) unauth. The ungated legs (halofit configs, operating-hours, doctor search, digital-clinic type configs) serve program/marketing content | phase61 battery |
| Does the unauth doctor directory leak PII? | **No.** Field inventory over the 164KB search response: marketplace display fields only - no email, no phone, no internal contact | phase61b SURFACE |
| Does qiscus-lb serve any webhook/SDK shape? | **No.** 10 calibrated shapes, all 404; the LB stays silent | phase62 |
| Is the medisend.api allowlist reachable by sibling-prefix inference? **(H-015)** | **No.** 15 calibrated prefixes, uniform 403-91B; the correct URI stays unnamed by any public client | phase63 |
| Does customers.api reflect attacker origins? **(H-016)** | **No - the posture is an explicit allowlist** (www.halodoc.com only; the claimable H-010 subdomains, wildcard shapes and null are all refused). The gateway-family CORS matrix is now complete: doctors.api reflects (H-011), customers.api does not | phase64/64b |
| Are there more dangling takeover pairs in the CT census? | **No.** First full CNAME-chain census of the estate (96 names, 19 chains): the only dangling pair remains the two confirmed H-010 medisend subdomains; health.halodoc.com is a claimed Leadpages control; academy/halocoins/research are live Figma sites; staging chains are live CloudFront/ELB (short.stage answers 502 - backend hygiene, not takeover) | phase65 |
| Does the pharma portal client name its API? | **No.** The chunk graph is a thin browser-gate shell (1 live chunk, 204KB estate, zero API hosts/routes; medisend-logo asset confirms the seller front) | phase66 |
| The portalapotek Firebase config? | **PARK STANDS.** firebaseio.com has no scope row; the registry is operator-writable only and no agent mints its own authorization | phase64 PARK |

## Instrument defects found and fixed this session

| Defect | Fix |
| --- | --- |
| The roster existed (bridge.py) but phases skipped it - 17 skill rows in 11 sessions | the roster pass is now structural: hunt12_lib emits 62 verdict rows per phase and loads EXECUTED organs' frameworks from the bridge bundle |
| A %-format clash broke the marker-probe command (ValueError on '%{http_code}') | doubled escape in the curl -w template |
| Stale /tmp bodies leaked into failed marker reads (000 lines showed the previous probe's body) | probes now rm the body first and print NOBODY on failure |

## Reproduction

```bash
python3 scripts/hunt12_p60_61.py   # phases 60-61
python3 scripts/hunt12_p62_63.py   # phases 62-63
python3 scripts/hunt12_p64_cors.py # phase 64
python3 scripts/hunt12_p65_takeover.py  # phase 65
```

The raw rows are `engagements/halodoc/session-log.jsonl` (s12: phases); the ledger records are in `engagements/halodoc/ledger/append.md`.
