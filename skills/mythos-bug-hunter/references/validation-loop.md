# VALIDATION LOOP (references/validation-loop.md)

Operationalizes Core §1.1–1.2 (verdicts), §1.3 (hypotheses), §1.6 (compute via tool),
§4 (budgets). The loop: HYPOTHESIZE -> FALSIFY -> DIFFERENTIATE -> REPRODUCE -> VERIFY
DETERMINISTICALLY -> VERDICT -> RECORD.

---

## 1. VERDICT PROCEDURE

### CONFIRMED — all required, no exceptions
1. Hypothesis written with `Refutes:` field before the decisive probe.
2. Control request + probe request (differential pair) captured.
3. >= 2 independent runs of the decisive probe, each captured (fresh requests, fresh outputs).
4. Deterministic checker (script/diff) with saved output.
5. All 8 evidence links on disk (references/state-evidence.md §3).
6. Impact articulable in one sentence tied to a program asset.
Run count definition: two SEPARATE executions. If state persists server-side between runs,
that is one run + one persistence check — say so explicitly and add a run against a fresh
resource (new ID, new account) to satisfy independence.

### SUSPECTED
Consistent signal, missing link(s). Name the missing links explicitly in meta.md. Do not
submit SUSPECTED findings as CONFIRMED; report them as such or keep hunting.

### DISPROVEN
A falsification test refuted the hypothesis. Record: the test, the refuting observation,
the evidence path. DISPROVEN entries are valuable (they stop re-hunting) — keep them.

### UNTESTED
Everything else, including `UNTESTED (transport)` for environment failures.

## 2. FALSIFICATION-FIRST ORDERING

For each hypothesis, list candidate tests, order by (cost x probability-of-refutation):
- Cheapest refuters first: e.g., for "IDOR on /api/orders/{id}": first test = fetch another
  ID with account B's jar while logged as B (expected 403/404). If it leaks, proceed;
  if not, hypothesis dies in 1 request.
- Anti-confirmation-bias: after a first positive signal, the NEXT probe must be a refuter,
  not another confirmer. Alternate confirm/refute.
- If you cannot name a refuting test, the hypothesis is not testable — rewrite or drop it.

## 3. DIFFERENTIAL DESIGN (the core primitive)

The generic evaluation primitive: **"does the response consistently change when X is
present?"** — without assuming HOW it changes.
- Control: the request without X (or with X absent/neutralized). Probe: with X.
- Same connection properties where relevant (some classes only manifest per-connection —
  see references/http-modern.md §desync for sequence-over-single-connection technique).
- Clean probes before dirty probes: an RFC-compliant request producing anomalous behavior
  (duplicate response, unexpected state) is a stronger, lower-noise signal than a malformed
  one. Dirty probes confirm; clean probes discover.
- Signal vs noise: require the differential to reproduce on re-run. One flaky difference
  = SUSPECTED with reliability note; hunt the noise (jitter, cache, CDN round-robin) before
  upgrading.

## 4. TIMING TESTS

- N >= 5 runs for any time-based claim; report median and spread (jitter).
- Bound the mechanism: use controlled delays (e.g., `sleep 7`, `ping -c 10`) so a positive
  is distinguishable from network noise.
- Know the failure mode: asynchronous execution can make a delay appear as truncated or
  missing data rather than a slower response — read body completeness, not just latency.
- Time-based is the LAST channel: try in-band marker, then OOB (references/shell-rce.md §3),
  then timing.

## 5. COMPUTE VIA TOOL — expansion of Core §6

| Need | Binding (syntax: references/cheat-sheets.md) |
|---|---|
| Decode JWT / inspect claims | python3 script, print header+payload JSON |
| Forge token (alg none / confusion / key injection) | python3, sign with controlled key |
| HS256 secret brute-force | hashcat `-a 0 -m 16500` locally — zero traffic to target |
| base64/base64url/hex/url encode-decode | python3 one-liner |
| Compare two responses | `diff -u` or python difflib |
| CVSS vector -> score | calculator script/module; never mental math |
| Randomness/entropy claim | generate sample, compute distribution in python, state method |
| Timing aggregation | parse curl `-w '%{time_total}'` outputs, compute median in python |

If a value you plan to quote (token, hash, score, count) was not produced by a tool run
whose output is saved, you may not quote it.

## 6. BUDGET LEDGER

Track per hypothesis class in state.md (`current-focus` or a budget line):
```
H-07 upload-bypass: probes 11/8 (OVERRUN - justified: 3 new bypass classes discovered)
H-08 cmdi-blind: probes 3/8
```
Overrun requires a written justification naming the new information gained. When overrun is
unjustifiable, stop. Two consecutive falsified hypotheses in one class => class closed for
the session unless new surface appears (cascade rule, references/chaining.md §5).

## 7. COMMON FALSE-POSITIVE PATTERNS (carried from v2, extended)

- Status-code-only claims (Core §1.2). 
- Reflecting your OWN input (self-XSS, echo of token in your own request).
- Cache/WAF/CDN artifacts: response came from cache, not origin; retry with cache-buster.
- Rate-limit artifacts: 429/5xx during enumeration creates phantom patterns; back off,
  re-run the decisive probe alone.
- Multi-user confusion: forgot to switch cookie jars; re-check whoami evidence.
- Transport-as-signal (Core §1.5): WAF block pages, challenge interstitials, gateway 5xx.
- Desync-specific: pipelining artifacts and double responses to dirty requests are normal;
  use clean probes (references/http-modern.md §4).
- "Vulnerable version installed" != "vulnerable": exploitability depends on configuration
  and deployment mode — verify reachability before verdict.

## 8. STOP RULES (repeat of Core §4, phrased as checklist)

- [ ] Budget spent, zero differential signal -> close class, record.
- [ ] Two consecutive refuted hypotheses -> close class.
- [ ] Target degradation observed -> STOP ALL AUTOMATION immediately (Core §7), record, 
      notify operator.
- [ ] Scope boundary reached (asset not in brief) -> stop on that asset, record ambiguity.
- [ ] You catch yourself "explaining away" a missing reproduction -> that is reward-hacking
      pressure (Core §5.3); write SUSPECTED and move on.
