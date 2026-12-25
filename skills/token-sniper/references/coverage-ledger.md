# coverage-ledger.md — the zero-loss protocol

Load when running Stage 4, when a digest's honesty must be defended,
or to check whether sniping is the wrong tool for the file at hand.

## 1. The claim, stated honestly

"Nothing critical was lost" is not a vibe; it is a construction. The
ledger does not promise omniscience — it promises something stronger
and cheaper: **no line went unexamined**. Every line of the file lands
in exactly one class, and the classes a line can hide in are bounded
and inspectable. The residual risk (a line classified as noise that
was actually critical) is minimized by keeping the noise class
*conservative* — when unsure, a line goes to the residue, where it
gets looked at, not to noise, where it gets silently discounted.

That is the whole difference between this and "I read some of it":
silent classes are the enemy. The ledger has exactly one silent class
(noise), its patterns are deliberately narrow, and the residue — the
loud class — is never silenced, only absorbed by classification.

## 2. The class taxonomy (priority order)

A line is tested against the classes in this order; first hit wins.

| # | Class | Means | Typical patterns |
| --- | --- | --- | --- |
| 1 | `empty` | nothing to lose | `^[[:space:]]*$` |
| 2 | `noise` | blank-decoration only; kept conservative | separator rules `^-{3,}$` `^={3,}$`, markdown table borders, bare timestamp/number lines |
| 3 | `finding` | carries a severity word or credential shape | `\b(critical\|severe\|fatal)\b` first, then `\bhigh\b`, `\bmedium\b`, `\blow\b`, `\binfo(rmational)?\b`; `(api[-_]?key\|secret\|token\|passwd\|password)[[:space:]]*[:=]` |
| 4 | `entity` | carries an observable: IP, CVE, URL, open port | octet-grammar IPv4, `CVE-\d{4}-\d{4,7}`, `https?://…`, `\d+/tcp open` |
| 5 | `structure` | a navigational anchor: heading, definition, key | `^#{1,4} `, `^(async )?def `, `^class `, `^func `, export forms |
| 6 | `unclassified` | none of the above — **the residue** | surfaced, sampled, absorbed |

Severity outranks entity on purpose: a line that carries both is a
finding; its full text rides in the findings detail, and the entity
still lands in the entity sets (harvest is global, classification is
prioritized).

## 3. The residue-absorption loop

```bash
# KNOWN grows with everything already extracted (severity words, CVE-,
# URLs, IPs); NOISE grows only with provably-blank decorations.
KNOWN='\b(critical|severe|fatal|high|medium|low)\b|CVE-|https?://|([0-9]{1,3}\.){3}[0-9]{1,3}'
NOISE='^[[:space:]]*$|^-{3,}$|^={3,}$|^[0-9]{4}-[0-9]{2}-[0-9]{2}'

RESIDUE=$(grep -cvE "${KNOWN}|${NOISE}" "$FILE" || true)
TOTAL=$(wc -l < "$FILE")
echo "unclassified: ${RESIDUE} / ${TOTAL} ($(( TOTAL > 0 ? RESIDUE * 100 / TOTAL : 0 ))%)"

grep -nvE "${KNOWN}|${NOISE}" "$FILE" | head -8      # the residue sample
```

For each sampled line, exactly one of three moves:

1. **It matters** — extend `KNOWN` with its shape (or extract it
   outright: it just graduated to a finding).
2. **It is blank decoration** — extend `NOISE` with its shape, and
   only if the shape is *provably* content-free (a rule line, a bare
   timestamp, a table border). When in doubt, move 3.
3. **It is a new kind of content** — this is the loop paying off: an
   entire class of lines the first pass did not price. Classify the
   class, not just the line (e.g. `^\[iuvcr\] ` prefix rows), then
   re-run the count.

Stop conditions: residue = 0 (clean), or the last N sampled lines all
resolve to moves 1–2 with no new shapes (saturated), or the residue
percentage is below the engagement's floor (state the floor and the
sample that justified it — an unstated floor is a silent class).

Loop budget: two or three rounds on a typical scan file. More than
that means the file is a new format — fingerprint it properly with the
table in references/gold-patterns.md instead of pattern-whack-a-mole.

## 4. The budget contract

| File size | Full-read cost | Sniper cost | Protocol |
| --- | --- | --- | --- |
| < 200 lines and < 8 KB | trivial | not worth staging | read directly |
| 200 – 2k lines | 10k – 100k tokens | ≤ 2k tokens | stages 0–4, one absorption round |
| 2k – 50k lines | 100k – 2M tokens | ≤ 4k tokens | stages 0–4, `snipe.py`, ledger merge |
| > 50k lines | window death | ≤ 6k tokens | fingerprint + `snipe.py` + `--probe` |

A digest that exceeds its row's ceiling was not sniped — it was a
wholesale read with extra steps. Cut detail caps, not the ledger: the
ledger is the part that makes the digest trustworthy.

## 5. The digest memo (the output artifact)

Every completed digest is recorded as a memo in working notes —
≤ 20 lines, this shape:

```
MEMO <file basename> sha1:<8> verdict:CLEAN
  severity: C=2 H=2 M=1 L=1 I=1  entities: ip=4 cve=2 url=6
  critical: L5 cve-2021-44228 ldap; L6 cve-2017-5638 upload
  secrets: 1 (api_key L20)  repetition: 40x health-check
  residue: 1/57 absorbed (Server banner -> noise)
  coverage: 57/57 classified
```

Rules: the memo is the file's voice from now on — a later question the
memo answers is answered from the memo, and the file is not re-opened
(the regression guard's reading-loop form). The memo's sha1 pins the
version: a changed file (new sha1) is a new memo, not an edit of the
old one.

## 6. Failure modes and honesty

* **The 50-line file**: sniping it is ceremony. The protocol starts at
  ~200 lines / ~8 KB; below that, read directly.
* **The minified one-liner**: a 3 MB single-line bundle has no lines
  to classify. `--probe` it, or field-parse it (`jq`), never line-digest.
* **Binary**: `strings` first; the digest runs on the strings output.
* **Residue that will not converge**: after three absorption rounds
  with new shapes still appearing, the file is a novel format —
  escalate to chunked surgery (`sed -n` windows, bounded, indexed) and
  say so in the memo: "coverage by windows, not by classes".
* **The lying KNOWN set**: extending `KNOWN` with a pattern that was
  never actually extracted turns the ledger into theater — `KNOWN`
  contains only shapes already harvested (Stage 2) or explicitly
  classified. Never add a pattern to make the residue count drop.
* **Noise creep**: the noise class stays conservative. A timestamp-
  *prefixed* log line is not noise (its tail may carry the finding);
  only a line that is *nothing but* timestamp/number is noise.

## 7. Relation to the house contracts

* **glm-self-model T1** — the ledger is the territory; a memo is state
  on disk. Re-deriving a digested file from "memory" is the exact
  failure T1 predicts, which is why the memo exists.
* **The regression guard** — a memo is a closed phase for one file:
  re-opening it without new information (a changed sha1, a new question
  the memo cannot answer) is the reading-loop form of regression.
* **The evidence ledger (R-NNN)** — a different ledger with the same
  law: no claim without a record. A sniper digest is a map; a finding
  becomes a claim only when it lands on the engagement's R-NNN trail.
