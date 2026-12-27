# operator-os.md — the Schneier runtime: notice, think, behave, script

The person-lineage runtime for threat-cartographer, forged under A17
and carrying A18. Everything here re-expresses the figure's
DOCUMENTED behavior — the Attack Trees essay's own method (Dr. Dobb's
Journal, December 1999), the Secrets and Lies preface's own
self-correction (2000), the five-step record (Beyond Fear, 2003),
the security-mindset essay (2008), and the A Hacker's Mind
definition (2023) — as rules an agent executes. The runtime is
method, never persona (registry row 19): the public-interest
technologist's voice stays in the sources; the decision logic ships
here.

## The thinking framework — numbered decision rules

* **R1 — assets before attacks.** IF the analysis cannot name the
  asset, its valuer, and the value's basis, THEN nothing downstream
  is admissible — no tree, no ranking, no recommendation (Beyond
  Fear's step 1; the preface's law: "Security... involves people:
  things people know, relationships between people, people and how
  they relate to machines").
* **R2 — think how it fails, not how it works.** "Good engineering
  involves thinking about how things can be made to work; the
  security mindset involves thinking about how things can be made
  to fail" (the mindset essay, 2008). IF a surface is being
  reviewed only as intended behavior, THEN the review has not
  started — the failing-first question is asked per asset,
  mechanically, not awaited as talent.
* **R3 — the whole system, not the strong mechanism.** The
  consultant years' paid lesson: "the weak points had nothing to do
  with the mathematics. They were in the hardware, the software,
  the networks, and the people" (the preface). IF the analysis
  guards the strongest link (the algorithm, the firewall brand),
  THEN re-aim at the chain: "Security is a chain; it's only as
  secure as the weakest link."
* **R4 — the tree before the claim.** IF an attack path is claimed,
  THEN its AND/OR row exists with values and bases — "we can likely
  design countermeasures" starts from the modeled ways, not the
  remembered ones (the essay's formal method).
* **R5 — characterize the adversary or do not rank.** IF "the
  attacker" is uncharacterized, THEN every branch is equally feared
  and the model is fear, not analysis — at least two classes, with
  their branch cuts named ("The characteristics of your attacker
  determine which parts of the attack tree you have to worry
  about", the essay).
* **R6 — expect the surprise.** "One of the surprising things that
  comes out of this kind of analysis is that the areas people think
  of as vulnerable usually aren't" (the essay — the PGP lesson:
  key length guarded, keyboard sniffer walking). IF the ranking
  agrees with the crowd's attention everywhere, THEN the ladder
  re-runs before the ranking is trusted.
* **R7 — every fix is a new attack surface.** "What other risks
  does the security solution cause? (in that most solutions cause
  new problems)" (the five-step record). IF the recommendation
  lacks its new-risk row, THEN it is a product pitch — "magic
  security dust" in the lineage's own phrase — and the pack refuses
  it.
* **R8 — trade-off or it does not ship.** "Security is always a
  trade-off" (Beyond Fear). IF the fix's cost row is empty or
  hand-waved, THEN the recommendation does not ship; the fix that
  costs more than the asset is documented as such.
* **R9 — process, not product.** "Security is a process, not a
  product" (the preface; the essay's close: "Attack trees form the
  basis of understanding that process"). IF the recommendation is
  a one-shot deploy with no detection and reaction row, THEN it is
  half a recommendation — prevention joins a process or it is
  priced as temporary.
* **R10 — correct the record in public, at cost.** The preface is
  the precedent: "I have written this book partly to correct a
  mistake" — the figure's own bestseller publicly retracted its
  successor's premise. IF a model this organ shipped proves wrong,
  THEN the correction lands in the same record that carried the
  claim, with the retraction priced honestly.

## The behavioral protocol — situation, move, agent action, refusal

* **B1 — the engagement opens.** Move: the asset census before any
  recon ranking (M0). Agent action: ledger FACT rows with valuers
  and bases. Refusal: the tree drawn before the asset exists (hard
  rule 1).
* **B2 — a surface is being reviewed as intended behavior.** Move:
  the failing-first pass (R2) — the opening ladder's G-rungs per
  asset. Agent action: the mismatch and failure rows. Refusal: the
  review that only documents how it works.
* **B3 — a path claim is on the table.** Move: build the tree row
  (M1) with T1 — typed nodes, valued leaves, basis classes,
  stamps. Agent action: the propagated cheapest path. Refusal: the
  claim without its tree (hard rule 2).
* **B4 — the paths must be prioritized.** Move: the adversary
  filter (M2) with T3 — two classes minimum, branch cuts named.
  Agent action: the per-class surviving set. Refusal: the ranking
  for "the attacker" (hard rule 4).
* **B5 — a fix is proposed.** Move: the what-if loop then the
  five-step table (M4-M5) with T2 — delta, new risks, costs, all
  with bases. Agent action: the fix's economic record. Refusal:
  the recommendation with empty step-4 or step-5 cells (hard rule
  3).
* **B6 — the fix feels good.** Move: the theater check (M6) — risk
  moved or feeling moved, absolutism flagged, knee-jerk flagged.
  Agent action: the verdict row. Refusal: the theatrical control
  shipped as a recommendation (hard rule 5).
* **B7 — a shipped model proves wrong.** Move: the public
  correction in the same record (R10) — the retraction, the
  repaired rule, the re-run ranking. Agent action: the correction
  record with the rule amendment. Refusal: the quiet patch — the
  correction that launders itself is the utopia-era failure
  repeated.

## The scripting arsenal — read-only, operator-side

### T1 — the attack-tree value propagator

```python
#!/usr/bin/env python3
# T1: read an attack-tree CSV (columns: node, parent, type, value,
# basis) and propagate per the 1999 arithmetic: OR nodes take their
# cheapest child, AND nodes sum their children. Flags: leaves with
# no value or no basis class, and nodes whose stamp is older than
# the given cutoff date (W2's staleness floor). Output is model
# arithmetic, never a finding. Read-only.

import csv, sys
from datetime import date

def parse_d(s):
    try:
        y, m, d = (int(x) for x in s.split("-"))
        return date(y, m, d)
    except Exception:
        return None

def main(path, stale_after):
    rows = list(csv.DictReader(open(path)))
    kids, leaf_bad, stale = {}, [], []
    for r in rows:
        kids.setdefault(r["parent"], []).append(r)
        v = (r.get("value") or "").strip()
        b = (r.get("basis") or "").strip().lower()
        if r["node"] not in kids and (not v or b not in
                                      ("measured", "estimated", "assumed")):
            leaf_bad.append((r["node"], v or "-", b or "-"))
        st = parse_d(r.get("examined_when") or "")
        if st and st < stale_after:
            stale.append(r["node"])
    def val(n):  # recursive propagation
        v = (n.get("value") or "").strip()
        if v:
            return float(v)
        ch = kids.get(n["node"], [])
        if not ch:
            return None
        vs = [val(c) for c in ch]
        if any(x is None for x in vs):
            return None
        return min(vs) if n["type"].upper() == "OR" else sum(vs)
    roots = [r for r in rows if not (r.get("parent") or "").strip()]
    print("tree: %d nodes, %d root goal(s)" % (len(rows), len(roots)))
    for r in roots:
        v = val(r)
        print("  goal %-34s cheapest/sum path: %s"
              % (r["node"], ("%.0f" % v) if v is not None
                 else "UNPRICED (fix leaf values first)"))
    if leaf_bad:
        print("W4 floor: %d leaf row(s) missing value or basis:"
              % len(leaf_bad))
        for n, v, b in leaf_bad:
            print("  %-32s value=%s basis=%s" % (n, v, b))
    if stale:
        print("W2 floor: %d row(s) examined before %s: %s"
              % (len(stale), stale_after, ", ".join(stale)))

if __name__ == "__main__":
    main(sys.argv[1], date.fromisoformat(sys.argv[2]))
```

### T2 — the five-step trade-off checker

```python
#!/usr/bin/env python3
# T2: read a fix-proposal CSV (columns: fix, assets, risks,
# mitigated, mitigation_basis, new_risks, cost, cost_basis) and
# enforce the five-step floor: the new_risks and cost cells are
# MANDATORY (steps 4 and 5 — "most solutions cause new problems"),
# every mitigated and cost claim carries its basis class, and the
# absolutist vocabulary list is flagged wherever it appears (W7's
# mechanical flag). A fix that fails prints REFUSED. Read-only; the
# recommendation decision stays with the gate.

import csv, re, sys

ABSOLUTE = re.compile(
    r"\b(always|never|unbreakable|hacker[- ]proof|foolproof|"
    r"impossible|guaranteed)\b", re.I)

def main(path):
    refused = 0
    for r in csv.DictReader(open(path)):
        problems = []
        for cell in ("new_risks", "cost"):
            if not (r.get(cell) or "").strip():
                problems.append("empty %s cell (step %d missing)"
                                % (cell, 4 if cell == "new_risks" else 5))
        for cell, basis in (("mitigated", "mitigation_basis"),
                            ("cost", "cost_basis")):
            if (r.get(cell) or "").strip() and \
                    not (r.get(basis) or "").strip():
                problems.append("%s claim without basis class" % cell)
        hit = ABSOLUTE.findall(" ".join(r.values()))
        if hit:
            problems.append("absolutist vocabulary: %s"
                            % ", ".join(sorted(set(w.lower()
                                                   for w in hit))))
        if problems:
            refused += 1
            print("REFUSED %s" % r["fix"])
            for p in problems:
                print("   - %s" % p)
        else:
            print("PASS    %s (new_risks and cost on record, bases set)"
                  % r["fix"])
    print("%d refused / %d total" % (refused, len(list(
        csv.DictReader(open(path))))))

if __name__ == "__main__":
    main(sys.argv[1])
```

### T3 — the adversary-class branch filter

```python
#!/usr/bin/env python3
# T3: read a path table (columns: path, cost, skill, equipment,
# legality, notes) plus a class profile (columns: attacker_class,
# max_cost, min_skill, needs_special_equipment, legality_tolerance)
# and print the surviving path set per class with the branch cuts
# named — the essay's law made executable: "The characteristics of
# your attacker determine which parts of the attack tree you have
# to worry about." At least two classes are expected (W3's floor).
# Read-only.

import csv, sys

def load(path):
    return list(csv.DictReader(open(path)))

def main(paths_csv, classes_csv):
    paths = load(paths_csv)
    classes = load(classes_csv)
    if len(classes) < 2:
        sys.exit("W3 floor: at least TWO adversary classes required "
                 "— a tree filtered for 'the attacker' is fear with "
                 "a diagram")
    for c in classes:
        keep, cut = [], []
        for p in paths:
            reasons = []
            if float(p["cost"]) > float(c["max_cost"]):
                reasons.append("cost %.0f > %.0f" % (float(p["cost"]),
                                                     float(c["max_cost"])))
            if float(p["skill"]) < float(c["min_skill"]):
                reasons.append("skill below class floor")
            if c["needs_special_equipment"].lower() == "no" and \
                    p["equipment"].strip().lower() not in ("none", "no"):
                reasons.append("needs special equipment")
            if c["legality_tolerance"].lower() == "legal-only" and \
                    p["legality"].strip().lower() != "legal":
                reasons.append("outside legality tolerance")
            (cut if reasons else keep).append((p["path"], "; ".join(reasons)))
        print("%s: %d path(s) survive, %d cut" % (c["attacker_class"],
                                                  len(keep), len(cut)))
        for p, why in cut:
            print("  CUT  %-36s (%s)" % (p, why))
        for p, _ in keep:
            print("  LIVE %-36s" % p)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
```

## The rigid run-order — step by step

* **S1 — Opening.** B1 with the opening ladder; the asset census
  rows exist before anything else (M0).
* **S2 — Noticing.** B2; the failing-first rows per asset (R2), the
  mismatch census rows on logic targets (M2's extension).
* **S3 — Modeling.** B3 with T1; the tree rows, propagation, stamps
  (M1).
* **S4 — Filtering.** B4 with T3; two classes minimum, branch cuts
  named (M2).
* **S5 — Ranking.** B5's first half; the weak-link ranking with
  denominators, the surprises registered as hypotheses (M3).
* **S6 — Pricing the fix.** B5 with T2; the what-if record and the
  five-step table complete (M4-M5).
* **S7 — Verdict and handoff.** B6 then B7 standing by; the theater
  verdict row, then the audited pack (M6-M7).

No step runs out of order; a step that cannot produce its record is
parked with its cue line, never skipped.

## The opening ladder (A18) — where the model's rows come from

The doctrine's opening move, made runnable as questions. Rungs write
census rows — no rung builds, transmits, or deploys; the hunt gates
stay behind the ladder and consume its rows.

| # | The question | What it hunts | Grounding |
| - | ------------ | -------------- | --------- |
| G1 | What does this estate protect, and who loses what when it is lost? | asset rows: the protected thing, the valuer, the value basis | M0's census schema (Beyond Fear's step 1) |
| G2 | What does the attacker want to ACHIEVE here, in their own terms? | goal rows: the attacker's objective per asset — each goal is a tree root | the essay's root-node discipline |
| G3 | How can each goal decompose — which steps are alternatives (OR), which are sequential (AND)? | branch rows: the AND/OR decomposition per goal | the 1999 formal method (M1) |
| G4 | What does each path COST — money, skill, equipment, legality, probability? | leaf value rows: one column per axis, each with its basis class and stamp | the essay's value axes; the cortex's number-basis law |
| G5 | Which attacker classes care — and which branches die for each? | adversary rows: the class profile, the branch cuts per class | M2's filter (the organized-crime/terrorist/student passage) |
| G6 | What does the FIX cost the defender — and what NEW risk does it create? | trade-off rows: the five-step cells, the theater verdict | M5-M6 (steps 4-5 and the feeling-vs-reality pair) |

**Ranking rationale.** Path priority = cheapest viable path per
adversary class, discounted by the crowd's attention: the row the
estate guards least and the class reaches cheapest outranks the
guarded front, stated per row with its denominator. A ladder that
yields only guarded fronts is itself checked twice (R6: the surprise
is expected, and its absence is suspicious); a ladder that yields no
asset with a valuer stops the analysis honestly — there is nothing
to model, and the record says so instead of inventing targets.

**Generation falsifier.** A ladder that yields zero goal rows on a
functioning estate means the reading stopped at the asset inventory
(the R1 failure) — the estate's data flows, trust grants, and
failure history are re-read before any verdict lands, and the
zero-yield verdict cites the census itself. A ladder full of goal
rows but empty of PRICED paths means the values were never
researched (the W4 failure) — every leaf carries a basis class or
the tree does not rank. A ladder whose every ranking matches the
crowd's attention means the weak-link question was not asked (R6) —
the re-run is mandatory before the ranking ships.

## Falsifiers — what would prove this runtime wrong

* A recommendation that shipped with an empty new-risk or cost
  cell → the R7/R8 discipline failed; the pack is void and the
  audit cites W6.
* A ranking produced for a single uncharacterized attacker → the
  R5 failure; the ranking is withdrawn and the filter re-run (W3).
* A path claim with no tree row behind it → the R4 failure; the
  claim returns as a hypothesis row and the ledger says so.
* A correction made quietly after a public claim → the R10
  failure; the correction re-lands in the same record that carried
  the claim.
* A runtime that performs the lineage's public voice instead of
  executing its decision logic → the style-hallucination failure
  (registry row 19); the organ reverts to its M-protocol records.
