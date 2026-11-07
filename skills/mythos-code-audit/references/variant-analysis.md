# Autonomous Variant Analysis — the AI-native loop

Since v1.1.0, a confirmed bug is not a report line — it is a SEARCH
SEED. Developers copy-paste; the defect that produced one bug has
siblings, and the fix that closed the reported path rarely closes them.
This module is the mechanical loop that finds them: the sweep engine
(`arsenal/variant_finder.py`, stdlib-only, parse-only), the hypothesis
discipline that consumes its output, and the hand-offs that close the
loop.

## 1. The loop

```
one bug CONFIRMED (differential, anchored)
        |
        v
[signature]  the finding's code -> normalized syntax-tree skeleton
             (identifiers stripped; operators, comparators, call and
              control-flow shapes kept)
        |
        v
[sweep]      python3 arsenal/variant_finder.py \
                 --finding <snippet.py> --root <repo> [--threshold 0.72]
             parse-only, repo-wide, every function-sized block compared
             by token-multiset similarity (Dice), clones ranked
        |
        v
[lineage]    each clone labeled: exact-copy / renamed-clone /
             modified-clone — the copy-paste lineage tree of the defect
        |
        v
[register]   every clone -> a pre-registered variant H-record
             (anchor file.py:LINE@version, invariant restated, stated
              prior with its reason — a structural clone of a confirmed
              bug, not a scanner hit)
        |
        v
[dispose]    the two-arm harness decides each hypothesis:
             CONFIRMED / FALSIFIED / INCONCLUSIVE+Park
        |
        v
[compose]    confirmed variants -> finding_register (organ
             mythos-code-audit) in the chain engine's registry, where
             the cross-organ rule graph can compose them
```

## 2. The signature — what matches and what does not

The structural signature is the code's skeleton with the flesh removed:

* **stripped**: identifier names (variables, function names, attribute
  names), constant values (only their Python type survives),
* **kept**: node kinds with arity (an `if` with 2 branches is a
  different joint than one with 1), operator and comparator symbols
  (`==` vs `is`, `and` vs `or` — the semantics copy-paste preserves),
  loop and call shapes, `def` boundaries.

Consequences, stated as doctrine:

* A renamed function with identical logic scores 1.0 — the exact
  copy-paste-with-rename that fixes never track.
* A clone with one extra guard clause scores high but below the
  renamed band — labeled `modified-clone`, prior stated separately.
* Two functions that do the same THING with different structure score
  low — correct behavior: this is a shape sweep, not a semantic one;
  semantic siblings stay the enumeration-gap analysis of
  patch-archaeology.md.

## 3. The sweep — mechanical honesty rules

* **Parse-only.** Scanned code is never executed (`ast.parse`, never
  `import`, never `exec`). Unparsable files are counted and skipped —
  environment rot is not vulnerability, and a sweep that crashes on one
  broken file is an instrument failure, not a finding.
* **Threshold stated, default 0.72.** The threshold rides into the
  report; a sweep run at an unstated threshold is an uncalibrated
  instrument.
* **Determinism.** Same tree, same threshold, same output — the sweep
  is a pure function of (finding, root, threshold); rerunning it is a
  consistency check, not a re-roll.
* **The finding itself is excluded** (same file, same line); everything
  else that matches is a candidate, including near-misses just under
  threshold when the operator asks for the sensitivity run.

## 4. The priors — where clones sit in the hypothesis economy

| Clone class | Prior band | Reason |
|---|---|---|
| exact-copy / renamed-clone (>= 0.90) | 60–75% | the same bytes shipped in two places; the confirmed bug is direct evidence about its sibling |
| modified-clone (0.72–0.90) | 25–50% | the same skeleton with local edits; the edit may be the fix, may be the deepening |
| below threshold, operator-ordered sensitivity run | 5–15% | scanner-hit band: shape resemblance only |

The prior is STATED with its reason in the H-record (§6 of SKILL.md) —
an unstated prior is the HARKing the rail exists to prevent.

## 5. The hand-offs

* **to the hypothesis rail** — every clone row registers before any
  treatment cell runs (no HARKing: the sweep output is timestamped
  before the harness starts).
* **to the two-arm harness** — each variant gets its own oracle; the
  confirmed bug's cells are the template, the variant's cells are the
  test.
* **to the chain engine** — a CONFIRMED variant is a capability like
  any other finding: `finding_register(program, organ="mythos-code-audit",
  kind="confirmed-variant", asset=<repo path>, evidence=[R-NNN...],
  confidence=<1 - priors' complement, stated>, props={"clone_of":
  <original anchor>, "lineage_class": <class>})` — after which
  `chain_suggest` can compose it with the other organs' findings.
* **to the report** — the variant section: sweep parameters (files,
  functions, threshold), the lineage histogram, each confirmed variant
  with its anchor and oracle result, each FALSIFIED variant with the
  reason (a guard that holds is a mitigation-boundary row, the most
  valuable part for a defender).

## 6. Limits, stated up front

* Python only (the AST is the instrument); other languages fall back
  to the token-heuristic layer of patch archaeology until a carrier
  parser ships.
* Shape, not semantics: a semantic re-implementation with identical
  behavior and different structure is invisible to this sweep — the
  enumeration-gap analysis owns that half.
* Minified/generated code produces degenerate skeletons (repeated
  identical shapes); generated directories belong on the skip list,
  and a sweep of generated code says so in its report.
