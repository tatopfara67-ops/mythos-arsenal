# whitebox-phases.md — the six phases, in execution detail

Entry conditions, numbered actions, commands, and failure
modes for each pipeline phase. The gates table and the
phase contracts stay in SKILL.md §5; this is the execution
layer, loaded when a phase starts.

### Phase 0 — Scope, Provenance, Environment

1. `AUTH` record (R0). Auditing a dependency installed in your own
   environment is self-authorized; write it down anyway.
2. `PROVENANCE` records: pin **both arms** — exact version or commit each,
   how obtained (`pip download --no-deps --no-binary :all: pkg==X`,
   `git fetch`), and the hash of what you got. An audit without pinned arms
   is a blog post.
3. **Environment curation — era-match the dependencies.** Old code expects
   old libraries. In the calibration engagement, python-jose 3.3.0 (2021)
   against cryptography 50.x (2026) broke inside the JWE path with
   `module 'lib' has no attribute 'RAND_bytes'` — an *instrument* failure
   that masquerades as a *behavior* difference. Pin both arms to a common,
   era-compatible dependency set **before** concluding anything from cells.
4. Capability census: can the code be imported? Does its own test suite
   pass on both arms? If the code cannot run, say so in Phase 0 — static-only
   audits are allowed but every finding is capped at hypothesis strength.
5. Canary seeding: choose a canary value now; it rides inside test claims
   for the whole engagement (§8).

### Phase 1 — Trust Map

Census, not reading: entry points (routes, handlers, RPC methods, queue
consumers, CLI args, cron jobs), trust boundaries (where untrusted input
crosses into privileged code), authorization checkpoints, and crypto
touchpoints. Output is a table, one row per entry:

```
entry                → parser            → guard                 → sink
jwt.decode(token,k)  → jws._load         → alg allowlist,        → backend verify,
                        header             HMACKey blacklist        zlib.decompress
```

Reading order is **edges → guards → sinks → middle**. The middle of a
codebase is where bugs go to die of old age; the edges are where they are
born. Details and the sink catalogs: `references/trust-map-and-sinks.md`.

### Phase 2 — Patch Archaeology (before deep reading)

The highest-yield vein in source auditing: a fixed bug is a *proof* the class
exists here, and fixes are frequently incomplete. Protocol — collect the diff
(version pair or commit range), triage hunks for security relevance
(silent-patch heuristics), reconstruct the invariant, then **sweep for
variants** the fix missed. Special move: **enumeration-gap analysis** — when
the old code guarded with a *list* (blacklist/allowlist), the list is a map
of its author's blind spots; diff the list against the family it belongs to
and every missing member is a pre-registerable variant. Full protocol with
worked micro-cases: `references/patch-archaeology.md`.

### Phase 2.5 — Autonomous Variant Analysis (since v1.1.0)

The AI-native step: the moment ONE bug is confirmed anywhere in the
tree, the sweep runs — `python3 arsenal/variant_finder.py --finding
<snippet> --root <repo>` (parse-only, identifiers stripped, clones
ranked with their lineage class). Every clone row becomes a
pre-registered variant hypothesis with its code anchor and a stated
prior (a structural clone of a confirmed bug is not a scanner hit);
the two-arm oracle disposes as always, and confirmed variants enter
the chain engine's findings registry (`finding_register`) for
cross-organ composition. Full loop and doctrine:
`references/variant-analysis.md`.

### Phase 3 — Hypothesis Forge

Operators (§9) applied to the trust map; crypto touchpoints looked up in the
misuse catalog (§10 / `references/crypto-misuse-catalog.md`); every candidate
becomes a pre-registered H-record in the 5-slot contract (§6). Priors are
stated, not implied: a variant predicted from an enumeration gap starts at
60–75%, a bare scanner hit at 5–15% (guidance table in
`references/trust-map-and-sinks.md`).

### Phase 4 — Oracle Construction

Every hypothesis gets an oracle: the minimal runtime experiment whose
outcome changes iff the hypothesis is true. Build it as a **two-arm
differential harness** (template: `scripts/two_arm_harness.py`): vulnerable
arm vs fixed arm, each running identical **cells** —

- **treatment cell** — the attack input;
- **regression control cell** — the legitimate input that must keep working
  on both arms;
- **boundary probe** — which configs/mitigations stop the attack and which
  do not;
- **variant probe / marker probe** — sibling inputs predicted by the sweep.

Cell verdicts: `VERIFIED` (behavior occurred), `REJECTED` (a control fired),
`ERROR` (the instrument itself failed — environment rot, import breakage).
Conflating REJECTED with ERROR is how false negatives are born; the harness
classifies them separately and ERROR cells void the run until fixed.
Reproduction floors and stability rules: §7. Full oracle design patterns:
`references/differential-oracles.md`.

### Phase 5 — Impact, Report, Audit

Impact is proven with the canary inside the forged input, in the self-owned
lab, against versions you pinned — never against real data or third-party
systems (§8). The report is written from ledger records only and must satisfy
the Report Contract (§13). Then run the auditor in **dual control**: the
worked example passes (exit 0) and the sloppy fixture fails (exit >0). An
auditor that cannot fail its own negative control is decoration.
