# Live functional coverage — the Halodoc run (2026-12-29)

A skill corpus can pass every unit test and still fail in the field. This
record grades the stack against a real authorized target that owes the
hunter nothing: Halodoc's bug bounty program, policy read in full before
the first byte, every request inside the published scope rows and the
published user-agent rule.

**What was measured.** Functional coverage — did each tool fire, refuse,
or degrade — plus the ledger numbers the run produced. Not coverage of
the target, and not a bug count: the run's purpose was to learn whether
the instruments work, and a zero-finding run is a valid answer.

## 1. The run

| Facet | Value |
| --- | --- |
| Authorization | Halodoc bug bounty (https://www.halodoc.com/security), read in full; scope rows for `*.halodoc.com` (Tier-I), `*.stage.halodoc.com` and `blogs.halodoc.io` (Tier-II) |
| User agent | `qori/security_researcher` — the program's stated requirement for automated scanning |
| Budget | ceiling 60 requests; 15 used (9 arsenal, 6 bridge), <= 2 req/s, GET only |
| Ledger | 138 records: FACT 81, SURFACE 24, CONTROL 23, HYPOTHESIS 2, EXPERIMENT 3, CLOSURE 3, AUTH 1, PARK 1 |
| Wall clock | 16 minutes 55 seconds, first record to last |
| Findings | zero vulnerabilities; one environmental observation closed CONFIRMED with no severity rating |

## 2. The coverage matrix

Two surfaces were exercised: the arsenal's own MCP tool surface and the
operator's Kali bridge (122 tools over the tunnel).

| Surface | Tool | Result | Detail |
| --- | --- | --- | --- |
| arsenal | scope_check | OK | in-scope allowed, out-of-scope refused by default |
| arsenal | ct_subdomains | OK, degraded | 101 names on the first run, 0 on the second — the CT source rate-limits; the failure is ledgered, not hidden |
| arsenal | dns_resolve | OK | A records returned |
| arsenal | http_probe | OK | 403 on `www.halodoc.com` under the researcher UA; 200 on `blogs.halodoc.io` |
| arsenal | content_discover | OK | calibrated walk, 6 probes, no hits |
| arsenal | api_introspect | OK | 14 endpoints probed, 0 found |
| arsenal | js_analyze | OK, degraded | 403 at the edge, recorded as `ok: false` with its record id instead of a crash |
| arsenal | hypothesis_docket / verify | OK | 2 packets, 2 verdicts, 0 self-verifications |
| arsenal | orchestrator resume | OK | state re-read, divergence verdict returned |
| arsenal | pressure_drill | OK | profile computed from the ledger |
| bridge | http_request | OK | browser UA -> 200, 861,156 B (the second leg of the differential) |
| bridge | dns_lookup | OK | 4 A records |
| bridge | whois_lookup | OK | registrar record returned |
| bridge | ssl_check | OK | certificate chain returned |
| bridge | subdomain_enum | OK | names returned, including `stage` hosts (the count is on the bridge record, not asserted here) |
| bridge | wayback_hunt | FAIL | read timeout after three attempts — recorded, not retried forever |

**15 of 16 tool calls returned a usable result.** The one failure is a
third-party source timing out, and it is in the matrix because a
coverage table that hides its failures is a brochure.

## 3. What the run proved about the stack

1. **The scope gate holds on a real program.** Three scope rows written
   from the published policy, an out-of-scope host refused by default, and
   every request inside the rows.
2. **The differential triad works end to end on live infrastructure.** The
   same path returned 403 with a 919-byte body under the researcher UA and
   200 with an 861,156-byte body under a browser UA; the hypothesis was
   registered before the second leg ran and closed by a verifier that did
   not author its packet.
3. **The stack refuses to call a non-finding a finding.** The observation
   above is an environmental fact — the edge refusing the agent the
   program mandates for automated scanning — and it was closed CONFIRMED
   with no severity rating and no submission. A prompt pack would have
   called it a WAF bypass.
4. **Degradation is recorded, not hidden.** The CT source returned 101
   names and then 0; the edge returned 403 to the JS analyzer. Both are
   ledger rows with their failure class, which is the difference between a
   tool that degrades and a tool that lies.

## 4. What the run did not test

The mobile applications (three Android, two iOS, all Tier-I) were not
touched. No staging host was probed. No authenticated surface was opened,
no account created, no credential guessed, no other user's data accessed
— the program forbids each, and the budget did not reach them. The
bridged tools that were not exercised (sqlmap, nuclei, hydra, metasploit,
the wireless family) stay untested here: they are the wrong instruments
for a 15-request, GET-only, no-DoS engagement, and saying so is part of
the result.

## 5. Reproduction

```bash
python3 scripts/halodoc_engagement.py      # the arsenal leg
python3 scripts/halodoc_bridge_legs.py     # the bridge leg + this matrix
python3 auditor/audit_report.py engagements/halodoc/report.md --program halodoc
```

The engagement tree (`engagements/halodoc/`) holds the ledger, the state
file, the coverage matrix and the audited report; it stays local by
design, because the program prohibits disclosure of submissions and a
ledger is a submission's raw material.
