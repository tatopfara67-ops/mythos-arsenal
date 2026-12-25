# LEARNING PIPELINE — Curate → Extract → Distill → Execute

How the brain absorbs any new source without noise, and how other skills adopt the brain.

Efficiency contract: never full-text exhaust a source. Curate fast, extract rules, discard
the rest. The brain grows by rules, not by prose.

## 1. CURATE — source selection rubric

Accept (rule-bearing):

- exploit write-ups that expose root cause
- methodology talks or threads with repeatable decision rules
- changelogs and release notes (new-surface windows)
- CVE root-cause analyses (pattern, not fame)
- post-mortems and incident reports with causal chains

Reject (noise-bearing):

- biographies, controversies, history, personalities
- tool listicles without decision rules
- fear-driven commentary and hype cycles
- rules already present in the graph (dedupe before ingest)

Budget: skim structure (headings, conclusion, rules sections) and extract only from
sections that carry rules. If a source yields no rule in one pass, drop it and move on.
No rate-limit burn, no token waste on prose.

## 2. EXTRACT — templates

From each accepted source, pull ONLY items shaped like one of these:

- WIN:  `WHEN <trigger/condition> → DO <action> → BECAUSE <mechanism in one clause>`
- SCAR: `WHEN <trigger> → NEVER <prohibition> → INSTEAD <counter>`
- PIVOT: `WHEN <dead-end condition> → PIVOT TO <lens / class / target>`

Cap per source: 5 items. If more exist, take the 5 not already in the graph.

## 3. DISTILL — de-noise checklist

Rewrite every extracted item until it passes ALL gates:

1. No person named, no story, no history.
2. No reference to who said or did it.
3. Rule-shaped: trigger + action, or trigger + prohibition.
4. Testable: an agent could verify the rule against captured evidence.
5. One line per rule; no adjective inflation.

Example transformation (generic, illustrative):

RAW (story-shaped, as a write-up tells it):

> After months of grinding the same dashboard, the tester noticed the release notes hinted
> at a migration, attacked the new API first, and found the old auth checks were still
> enforced on the legacy endpoints — triple severity.

DISTILLED (rule-shaped):

- WIN:  `WHEN release notes mention a migration → DO fingerprint both the new and legacy
  paths and test legacy checks against the new auth model → BECAUSE migrations fork
  enforcement temporarily.`
- PIVOT: `WHEN primary surface hardened → PIVOT TO migration/legacy twins of current endpoints.`
- SCAR: `WHEN a target resists → NEVER keep grinding the same surface → INSTEAD read its
  changelog and test what just changed.`

## 4. EXECUTE — graph + sync

- `graph_ingest(<rules, one per line>, source="META-BRAIN:<topic>")` — batch ≤5 rules per
  call to respect the bridge budget.
- After ingest: `skill_sync_now` so all active skills see the new edges.
- Rule node convention: prefix `WIN:` / `SCAR:` / `PIVOT:` / `MODEL:`; tags after `| tag:`
  covering tech class, surface class, auth class.

## 5. INJECTION BLOCK — upgrading other skills

Append verbatim to the end of each skill's main file. No other edits. Idempotent: skip any
file already containing `META-BRAIN-BOUND`.

```
<!-- META-BRAIN-BOUND v1 -->
BINDING OTAK KOGNITIF — skill ini berjalan di bawah governance mythos-meta-brain:
1. BOOT: muat kartu otak (mythos-meta-brain.md) sebelum bertindak. Model target = mesin status: states, transitions, trust boundaries, invariants.
2. Bug = transisi yang dapat dijangkau dan melanggar invariant. Tidak bisa menyebut invariantnya = bukan finding.
3. Satu hipotesis per siklus; falsifikasi dulu sebelum konfirmasi. Setiap hipotesis wajib punya baris Refutes.
4. Setiap klaim wajib membawa tag verdict: CONFIRMED / SUSPECTED / DISPROVEN + bukti tersimpan.
5. Bukti yang tidak di-capture = tidak ada. Jangan pernah merekonstruksi bukti dari ingatan.
6. Fingerprint sebelum payload; parser target yang menentukan validitas, bukan playbook.
7. Berpikir rantai: setiap finding wajib menjawab: ini membuka apa selanjutnya?
8. Surface jenuh = pivot lensa (JS/source, mobile backend, API docs, edge infra), bukan menaikkan volume.
9. Frustrasi/tekanan = switch ke probe termurah yang decisif. JANGAN pernah eskalasi payload.
10. Katakan DISPROVEN sekeras CONFIRMED. Jangan menyanjung, jangan menggembungkan severity untuk menyenangkan siapa pun.
11. Scope = gerbang mutlak. Ambigu = berhenti. Verdict tanpa tag = noise; hapus.
<!-- /META-BRAIN-BOUND v1 -->
```

Bulk upgrade on the host (idempotent, one command):

```bash
cd /home/qori/bugbounty-skill-bundle/skills
for f in *.md; do
  [ "$f" = "mythos-meta-brain.md" ] && continue
  grep -q "META-BRAIN-BOUND" "$f" || printf '\n%s\n' "$(cat /tmp/meta_brain_binding.txt)" >> "$f"
done
```

Then reload the bridge skill registry (`skill_sync_now`) so all skills run under the brain
on their next execution.
