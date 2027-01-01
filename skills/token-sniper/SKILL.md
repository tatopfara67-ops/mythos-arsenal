---
name: token-sniper
version: 1.0.1
type: ai-skill
architecture: package
description: >-
  Use when a file to read exceeds about 200 lines or 8 KB, when scan or log
  volume threatens the context window, or when a digest of nuclei, nmap,
  nikto, semgrep, trivy, or gobuster output must prove it missed nothing.
  Extreme context economy for the engine that runs every skill: large files,
  complex code, and huge scan outputs digested without wholesale reading and
  without losing the critical findings — the sniper protocol (profile,
  index, extract, collapse, coverage ledger, surgical line-range reads where
  the ledger points). Ships scripts/snipe.py, a pure-stdlib digest engine:
  one bounded call for a file of any size.
category: security/agent-cognition
license: MIT
metadata:
  author: tatopfara67-ops
---

# token-sniper v1.0.0 — The Engine's Context Economy

## 0. What This Skill Is — and What It Refuses to Be

* **Is**: the reading discipline for the engine that executes every
  other skill. glm-self-model names the geometry — T1 (simulation, not
  recall: the window is all the memory there is) and T2 (the spotlight,
  not the warehouse: what fills the window crowds out what matters).
  This organ supplies the protocol that survives that geometry: files
  are digested into bounded, verifiable ledgers instead of streamed
  wholesale through the window.
* **Is not**: a summarizer. Summarization reads everything first and
  compresses after the damage; sniping compresses *before* the window
  ever pays. And it is not a sampling gamble — random sampling of a
  large file is how the one CRITICAL line gets silently missed. The
  difference between a digest and a guess is the coverage ledger
  (Stage 4): every line is classified, and the unclassified residue is
  surfaced and absorbed until it is zero or provably benign.

## 1. The Theorem — Filter at the Shell, Not in the Model

A command may stream the entire file — that costs compute, not
context. The only thing that costs tokens is what is printed back.
`wc`, `rg`, `grep`, `jq`, `awk`, `sed`, `sort`, `uniq` are
context-window-immune: they can walk gigabytes and return forty
characters.

The failure modes this kills, both observed on every host agent:

1. **Wholesale read** — opening a 100k-line scan dump (roughly four
   million tokens) or a 2 MB source file: instant window death, the
   engagement now runs on a truncated, salience-distorted memory.
2. **Hopeful sampling** — reading "a few chunks" and answering as if
   the file were known: silent loss of exactly the critical lines,
   which is worse than reading nothing because it feels like diligence.

The budget asymmetry is the whole argument: a full read of a 50k-line
nuclei output is beyond any window; a sniper digest of the same file
is 2–4k tokens with a receipt for every line.

## 2. The Two Laws

1. **No wholesale reads.** Never `cat` or Read a file over ~200 lines
   or ~8 KB into context. Below that line, read it directly — sniping
   a 50-line file is ceremony, not economy.
2. **No digest without a ledger.** An extraction that cannot say what
   it did *not* capture is a guess wearing a summary's clothes. Every
   digest ends with the coverage ledger: total lines, lines classified
   as findings / entities / noise / empty / structure, and the
   unclassified residue — sampled, inspected, and absorbed before the
   digest is trusted.

## 3. The Sniper Protocol

Six stages. Stages 0–4 always run; Stage 5 runs only where the ledger
points. The engine (scripts/snipe.py) runs 0–4 in one call.

### Stage 0 — Profile (~30 tokens out)

```bash
FILE=<path>
wc -lc "$FILE"            # lines and bytes — decides everything downstream
file -b "$FILE"           # type
head -c 400 "$FILE"       # format sniff (first bytes)
tail -c 400 "$FILE"       # end state: summaries live at the tail
```

Decision: under ~200 lines and ~8 KB — stop, read it directly. Over —
Stage 1. Binary — `strings`/`xxd` territory, not a text digest.

### Stage 1 — Index (~200 tokens out)

Structure first, body never. The index tells Stage 5 where to cut.

```bash
rg -n '^#{1,4} ' "$FILE" | head -30                     # markdown headings
rg -n '^(def |class |async def )' "$FILE" | head -30     # python anchors
rg -n '^(export )?(async )?function|^export const' "$FILE" | head -30  # js/ts
rg -n '^func ' "$FILE" | head -30                        # go
head -1 "$FILE" | tr ',' '\n' | head -20                 # csv: header = column index
head -1 "$FILE" | jq -r 'keys[]?' 2>/dev/null            # jsonl: first record's keys
```

### Stage 2 — Extract (gold patterns; ~500 tokens out)

Severity ceiling first, entities second — a scanner's 30 INFO lines
are noise next to one CRITICAL:

```bash
rg -n -i '\b(critical|severe|fatal)\b' "$FILE" | head -15
rg -n -i '\bhigh\b' "$FILE" | head -15
rg -o '\b([0-9]{1,3}\.){3}[0-9]{1,3}\b' "$FILE" | sort -u | head -12   # unique IPs
rg -o 'CVE-[0-9]{4}-[0-9]{4,7}' "$FILE" | sort -u                        # CVEs
rg -o 'https?://[^[:space:]"<>]+' "$FILE" | sort -u | head -12           # URLs
rg -n -iE '(api[-_]?key|secret|token|passwd|password|authorization)[[:space:]]*[:=]' "$FILE" | head -10
```

Per-scanner signatures and the jq recipes for the JSON output
formats live in references/gold-patterns.md (the scalpel set).

### Stage 3 — Collapse (repetition into counts; ~100 tokens out)

Ten thousand identical lines are one line and a counter:

```bash
sort "$FILE" | uniq -c | sort -rn | head -8
```

### Stage 4 — The Coverage Ledger (the zero-loss proof; ~300 tokens out)

Everything extracted so far is the KNOWN set; everything recognized as
blank or decoration is NOISE. What is left is the residue — the only
place a missed critical finding can hide:

```bash
TOTAL=$(wc -l < "$FILE")
KNOWN='\b(critical|severe|fatal|high|medium|low)\b|CVE-|https?://|([0-9]{1,3}\.){3}[0-9]{1,3}'
NOISE='^[[:space:]]*$|^-{3,}$|^={3,}$|^[0-9]{4}-[0-9]{2}-[0-9]{2}'
echo "unclassified: $(grep -cvE "${KNOWN}|${NOISE}" "$FILE" || true) / ${TOTAL}"
grep -nvE "${KNOWN}|${NOISE}" "$FILE" | head -8        # the residue sample
```

Read the sample, classify what it shows, extend KNOWN or NOISE,
re-run — until the residue is zero or provably benign. This loop is
the difference between *checked* coverage and *hoped* coverage. The
full protocol, class taxonomy, and budget tables are carried in
references/coverage-ledger.md — the ledger's own manual.

### Stage 5 — Surgery (only where the ledger points)

```bash
sed -n '120,160p' "$FILE"              # the exact window the index cited
rg -n -C 3 'CVE-2021-44228' "$FILE"    # a match with context, not the file
awk 'NR>=100 && NR<=140 && /pattern/' "$FILE"
```

## 4. Engine Mode — scripts/snipe.py

One invocation, one bounded digest of any file — streamed, classified
line by line, emitted under hard caps (≤ 200 lines, ≤ 12 KB, ~3k
tokens) no matter the input size:

```bash
python3 scripts/snipe.py scan-output.txt              # full digest
python3 scripts/snipe.py huge.jsonl --probe 'CVE-[0-9]{4}-[0-9]{4,7}'
python3 scripts/snipe.py report.md --json             # machine-readable
```

The digest carries: profile (format fingerprint, size, sha1), the
structure index, severity counts with CRITICAL/HIGH detail lines,
credential-shaped hits, unique entities (IPs, CVEs, URLs, open ports),
repetition collapse, the tail, the coverage ledger with a residue
sample, and a verdict — `CLEAN` (every line classified) or `RESIDUE`
(classify the sample, extend patterns, or `--probe` it). Exit 0 on
success, 2 on a missing file. Pure stdlib; runs on any Python 3.
Minified single-line assets (a 3 MB one-line JS bundle) are `--probe`
territory — the digest's anchors and classifiers are line-shaped.

## 5. Manual Mode — any host with a POSIX shell

Every stage above is plain shell. `rg` is preferred (speed, sane
flags); every recipe has a `grep -nE` / `grep -nwE` equivalent — use
`-w` for word-bounded severity words so "highway" never counts as
HIGH. `jq` covers the structured formats; when a host lacks it, the
`rg` line-patterns carry the JSONL formats too.

## 6. Scan Output — the severity-first doctrine

Extract by severity descending: CRITICAL and HIGH get detail lines;
everything else gets counts. Fingerprint the tool first (its signature
is in references/gold-patterns.md), then use its gold pattern — the
generic severity regex is the fallback, the tool-specific pattern is
the scalpel. Findings from a digest are leads until confirmed against
the ledger-bearing evidence trail of the engagement.

**The severity context rule (v1.0.1).** A bare severity word is prose
until the line proves otherwise: `severity: high`, `[high]`,
`high severity`, and `CVSS … high` always classify, but a bare `high`,
`medium`, `low`, or `info` needs a severity/security anchor on the same
line (vuln, CVE, exploit, finding, XSS, …) and never matches CSS/layout
prose. The rule was earned in the field: `high z-index` in a page's
inline CSS produced two false HIGH findings in an otherwise clean
digest. CRITICAL words stay unconditional.

## 7. Code Comprehension without Wholesale Reads

Never read a codebase to "understand it" — index it, then read windows:

```bash
rg -n '^(def |class |async def )' src/ | head -40     # the map of definitions
rg -n 'if __name__|def main\(' src/ | head -5         # entry points
rg -n '^import |^from ' src/ | head -20               # dependency surface
rg -n '\bparse_config\(' src/                          # callers of a target
sed -n '120,150p' src/app.py                          # ±15 lines around the target
```

Order: index → entry points → the target's callers → one surgical
window. A function body rarely needs more than 30 lines of context,
and the index says which 30.

## 8. Directory-Scale Sniping

Many files: triage at file level first, digest only the hits:

```bash
rg -l 'CVE-|critical' scans/ | head -10     # which files carry signal at all
for f in $(rg -l 'critical' scans/); do python3 scripts/snipe.py "$f" | tail -12; done
```

The per-file ledgers merge into one memo; a directory of 500 scan
files becomes ten digest lines plus the file-level triage counts.

## 9. The Memo Discipline — never re-read

Every digest ends as a memo in working notes (≤ 20 lines): file,
sha1, verdict, severity counts, top entities, the residue resolution.
A file with a memo is closed — re-opening it for a question the memo
already answers is the reading-loop form of re-deriving a closed
phase: the regression guard applies, cite the memo and continue. This
is the anti-overthinking half of the organ: the window pays once per
file, not once per doubt.

## 10. Where It Sits

* **glm-self-model** — T1/T2 name why the window betrays the agent;
  token-sniper is the protocol that keeps the window small and
  truthful. The engine manual diagnoses, the sniper operates.
* **scan-economist** — prices the *probe* budget (network, packets,
  time); token-sniper prices the *context* budget (window, tokens).
  Both are economies: cheap questions before expensive ones, priors
  over exhaustiveness.
* **pipeline-smith** — "small tools, stdout" is the same Unix spine;
  token-sniper is that doctrine pointed at the agent's own window.

## 11. Hard Rules

1. No wholesale reads past ~200 lines / ~8 KB — the shell streams, the
   window pays only for what is printed.
2. No digest without a coverage ledger — an unverifiable summary is a
   guess, and guesses about scan output are how critical findings die.
3. Severity-first on scan output: CRITICAL and HIGH get detail, the
   rest get counts.
4. Repetition is collapsed, never re-read.
5. One digest, one memo; a digested file is never re-read for the same
   question — cite the memo.
6. A digest is a map, not the territory: findings it surfaces are
   leads until they land on the engagement's evidence ledger.

## 12. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| A specific scanner's output needs its signature and gold pattern (nuclei cli/jsonl, nmap, nikto, semgrep, trivy, gobuster/ffuf, ZAP/Burp exports, generic logs) or the jq recipes for structured output | references/gold-patterns.md |
| Running the ledger math, the residue-absorption loop, the budget tables, or the digest memo format — or checking when sniping is the wrong tool | references/coverage-ledger.md |
| A bounded one-call digest is wanted and Python 3 exists | scripts/snipe.py |
