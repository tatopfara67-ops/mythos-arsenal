# gold-patterns.md — scanner fingerprints and extraction recipes

Load when a specific tool's output is in hand. Fingerprint first, then
use that tool's gold pattern; the generic severity regex is the
fallback, the tool-specific pattern is the scalpel. All recipes are
`rg`-first with `grep -nE` equivalents viable everywhere.

## 1. The fingerprint table

| Signature (in the first ~50 lines) | Tool | Gold pattern (Stage 2) |
| --- | --- | --- |
| `[template] [severity] url` lines, bracketed severity tags | nuclei (cli) | `rg -n '\[(critical\|high)\]' "$FILE" \| head -20` |
| `"template-id"` / `"templateID"` on JSON lines | nuclei (jsonl) | jq recipe below |
| `Nmap scan report for` | nmap | `rg -n '/tcp\s+open\|/udp\s+open' "$FILE" \| head -20` plus `tail -25 "$FILE"` (the summary block) |
| lines starting `+ ` with `OSVDB` | nikto | `rg -n '^\+' "$FILE" \| head -40` |
| `"check_id"` or `"results"` with `"path"` keys | semgrep (json) | jq recipe below |
| `"VulnerabilityID"` | trivy (json) | jq recipe below |
| `Status: 200` / `Matched` / `ffuf` banner | gobuster / ffuf / dirsearch | `rg -n 'Status: [23][0-9]{2}' "$FILE" \| head -20`; counts: `grep -c 'Status: 200' "$FILE"` |
| `<issues` / `<issue` XML envelopes | ZAP / Burp exports | `rg -c '<issue>' "$FILE"`; names: `rg -o '<name>[^<]+' "$FILE" \| sort -u \| head -20`; XML is structured — prefer converting once (`python3 -c` with ElementTree, print only issue names + severities) over regex on the whole body |
| ISO timestamps at line start, mixed prose | generic log | severity + error patterns: `rg -n -w 'CRITICAL\|ERROR\|FATAL\|WARNING' "$FILE" \| head -20` |
| none of the above, `#` headings | markdown / report | `rg -n '^#{1,4} ' "$FILE" \| head -30`, then severity words inside sections |

Fingerprint in one command:

```bash
head -50 "$FILE" | grep -m1 -E 'Nmap scan report|template-id|OSVDB|check_id|VulnerabilityID|Status: 200|<issues' || echo generic-text
```

## 2. jq recipes for the structured formats

Structured beats regex when the format is JSON — the field, not the
line, is the unit. `jq` streams; a 500 MB JSONL file costs the same
few hundred tokens as a 5 MB one.

**nuclei jsonl** — severity-filtered one-liners:

```bash
jq -c 'select(.info.severity == "critical" or .info.severity == "high")
       | {t: .["template-id"], s: .info.severity, u: .host}' "$FILE" | head -20
```

Severity census in one pass:

```bash
jq -r '.info.severity' "$FILE" | sort | uniq -c | sort -rn
```

**semgrep json** — check, path, line:

```bash
jq -r '.results[] | [.check_id, .path, (.start.line|tostring)] | @tsv' "$FILE" | head -25
```

**trivy json** — CVE, severity, package:

```bash
jq -r '.Results[]?.Vulnerabilities[]? | [.VulnerabilityID, .Severity, .PkgName] | @tsv' "$FILE" | head -25
```

Single-document JSON (not JSONL): same recipes, but guard the size —
`jq` parses the whole document; on a 100 MB single-doc JSON prefer
`--stream` or fall back to line patterns.

## 3. Entity recipes (any format)

```bash
rg -o '\b(25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])(\.(25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])){3}\b' "$FILE" | sort -u | head -15
```

The full octet grammar keeps `300.1.1.1` and version strings like
`2.4.49` out of the IP set (three dot-groups never match; four-group
version numbers are rare — eyeball the result).

```bash
rg -o 'CVE-[0-9]{4}-[0-9]{4,7}' "$FILE" | sort -u
rg -o 'https?://[^[:space:]"<>]+' "$FILE" | sort -u | head -15
rg -n -iE '(api[-_]?key|secret|token|passwd|password|authorization|bearer)[[:space:]]*[:=][[:space:]]*[^[:space:]]{6,}' "$FILE" | head -10
rg -n -i 'AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----' "$FILE" | head -5
```

Port tables (nmap class):

```bash
rg -n '[0-9]{1,5}/(tcp|udp)[[:space:]]+open' "$FILE" | head -25
```

## 4. Code comprehension recipes

```bash
rg -n '^(export )?(default )?(async )?(function[[:space:]]+[A-Za-z_$]|class[[:space:]]+[A-Za-z_$]|const [A-Za-z_$]+ = )' app.js | head -30
rg -n '^(public|private|protected)[[:space:]].*\(' Main.java | head -30
rg -n '^(func|type )' main.go | head -30
rg -n '^(async )?def |^class ' app.py | head -30
rg -n '^import |^from |require\(|use ' . --no-heading | head -20
rg -n 'if __name__|def main\(|func main\(' . --no-heading | head -5
rg -n '\bparse_config\(' . --no-heading          # callers of a target symbol
rg -n 'FIXME|HACK\b' . --no-heading | head -10   # engineering-debt census in target code
```

The debt-marker recipe reads markers *inside the audited target*; it
is a pattern example for code audits, not a house instruction.

Drift sampling for files whose format may change mid-file (concatenated
exports, mixed runs) — every 500th line with its number:

```bash
awk 'NR % 500 == 1 {print NR": "substr($0,1,100)}' "$FILE" | head -20
```

Column slicing (CSV-class scan output):

```bash
head -1 "$FILE" | tr ',' '\n' | head -20              # the column index
cut -d',' -f3,7 "$FILE" | sort | uniq -c | sort -rn | head -10
awk -F',' '$5 == "high" || $5 == "critical"' "$FILE" | head -15
```

## 5. Directory triage

```bash
rg -l -i 'critical|cve-' scans/ | head -10            # files carrying signal
rg -c -i 'critical' scans/ | sort -t: -k2 -rn | head -10   # ranked by hit count
for f in $(rg -l -i 'critical' scans/ | head -5); do echo "== $f"; python3 scripts/snipe.py "$f" | tail -12; done
```

The `tail -12` keeps each per-file digest to its ledger block — the
verdict and coverage line are the last lines of a digest by design.

## 6. What not to regex

Binary blobs (`file -b` says data): `strings` first, then these recipes
on the strings output. Minified single-line JS/JSON: `--probe` or field
tools (`jq`), never line classifiers. Gzip'd scan archives: `zcat` into
the pipe — `zcat dump.txt.gz | rg -i 'critical' | head` — the pipeline
never materializes the bytes in the window.
