---
name: quantum-horizon
version: 1.0.1
type: ai-skill
architecture: package
description: >-
  Deep-technical organ (tier 3) for the quantum-sunset era: the public record
  now carries hard dates — NIST IR 8547 (final, October 2026) deprecates
  quantum-vulnerable public-key algorithms at 112 bits of security and above
  (RSA-2048, ECC P-224, P-256 and RSA-3072 included) after 2030 and disallows
  them after 2035, Executive Order 14412 treats the 2030 date as the compliance
  deadline for federal high-value assets, and OMB M-26-15 sets 2035 as the
  full-migration date Use when the operator asks whether the estate is
  quantum-ready, whether the TLS surface still offers only classical key
  exchange, what must migrate before 2030 or 2035, how to price
  harvest-now-decrypt-later risk, or how to plan the post-quantum migration
  ladder ("quantum readiness", "post-quantum audit", "ML-KEM", "X25519MLKEM768",
  "harvest now decrypt later", "crypto inventory sunset", "kesiapan kuantum",
  "audit kripto pasca-kuantum", "migrasi kripto").
category: security/crypto-readiness
license: MIT
metadata:
  author: tatopfara67-ops
  tier: 3 — deep technical (quantum-readiness audit; census-and-report doctrine)
  requires: mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter spine v4.3+ (R0, ledger, hypothesis rail); an in-scope estate whose transport endpoints can be censused at engagement cadence
---

# quantum-horizon v1.0.0 — The Sunset Is On The Calendar

## 0. What This Skill Is — and Is Not

* **Is**: the readiness-audit organ for one question with evidence:
  *which rows of the estate's cryptographic inventory expire on the
  public record's clock, and what does their harvest exposure cost?*
  The record now carries real dates (deprecate after 2030, disallow
  after 2035 for quantum-vulnerable public-key algorithms at 112 bits
  of security and above, including P-256 and RSA-3072), a real federal
  compliance frame (EO 14412, OMB M-26-15), and a real transport exit
  (the RFC 10024 hybrid groups, X25519MLKEM768 among them, Recommended
  Y in the IANA registry). The organ's unit of work is the priced
  readiness row: an inventory item (a TLS surface, a key class, a data
  class), its sunset date, its harvest-window exposure, and its
  migration rung.
* **Is not**: a quantum-computer organ. No factorization claims, no
  Shor-algorithm demonstrations, no "quantum breaks RSA" speculation —
  the organ prices what the PUBLIC RECORD prices: dates, registry
  entries, and guidance. It is also not an interception organ: the
  harvest-now-decrypt-later risk is stated as an exposure row for the
  estate owner, never as capture instrumentation.

## 1. Inherited Contracts

Plugs into **Phase 1/2** of the mythos-bug-hunter spine as an
audit-class organ: the readiness census is a hypothesis-generating
pass (every classical-only surface is a pre-registered migration
hypothesis), and the report ladder is a Phase-4 deliverable for the
estate owner. Inherits the experiment contract (every census row cites
its probe records), the ledger discipline, and R0 (the census reads
the estate's published handshake surface; active probing rides
engagement cadence and scope). Adjacent organs: ssrf-playbook's
container plane shares the in-cluster census ground; protocol-
forensics owns spec-ambiguity hunts across the implementation
population; this organ owns the date-table and the migration ladder.
The defender-side doctrine is inherited from php2shell-forensics: the
advisory-and-date table is the organ, and the output serves the estate
owner.

## 2. The Sunset Record (attribution — verified, on disk)

The dated facts this organ runs on, carriers in
`references/sources.md` (every source fetched and verified against the
live page at organ build time):

| Fact | Value | Primary record |
| --- | --- | --- |
| Deprecation clock | Algorithms providing ~112 bits of security (RSA-2048, ECC P-224) deprecated after 2030; the final IR deprecates quantum-vulnerable public-key algorithms at 112 bits and above — P-256 and RSA-3072 included — and disallows them after 2035 | NIST IR 8547 (final, October 2026), as carried by the postquantum.com IR 8547 page |
| Harvest-now-decrypt-later | The IR "explicitly notes that for encryption and key exchange, we must account for the harvest-now-decrypt-later scenario when setting migration timelines"; organizations are urged to start deploying PQC or hybrid for confidentiality as soon as practical | NIST IR 8547 (final), same carrier |
| Hybrid acceptance rule | Hybrid solutions are acceptable if at least one component algorithm is NIST-approved; NIST will accommodate hybrid modes in FIPS 140-3 validations when the composite is assembled properly with approved algorithms | NIST IR 8547 (final), same carrier |
| Federal compliance frame | EO 14412 treats the IR's proposed 2030 deprecation date as the compliance deadline for federal high-value assets and high-impact systems; OMB M-26-15 directs agencies to align migration plans with IR 8547 and sets 2035 as the full-migration date for remaining systems | NIST IR 8547 (final), same carrier |
| Registered hybrid groups | RFC 10024 defines X25519MLKEM768 (value 4588, 0x11EC, DTLS-OK Y, Recommended Y — combining X25519 ECDH with ML-KEM-768), SecP256r1MLKEM768 (4587, 0x11EB, Recommended N), SecP384r1MLKEM1024 (4589, 0x11ED, Recommended N) for TLS 1.3 | RFC 10024 (rfc-editor.org info page, fetched live) |

## 3. Doctrine — How The Audit Runs

1. **The record prices the risk, not the auditor.** Every sunset
   claim cites the dated record (IR 8547, EO 14412, OMB M-26-15); a
   hand-typed "quantum is coming" is opinion, and opinions do not
   price rows (A2 applied to attribution itself).
2. **The sibling is the ecosystem, not the estate.** The
   key-exchange census is differential: the estate's offered groups
   vs what the ecosystem's Recommended-Y hybrid offers — the gap row
   is the finding, never an absolute "classical = broken" verdict.
3. **Harvest windows are data-class rows.** A transport cipher does
   not carry risk; the DATA it carries does. Every row pairs the
   cipher inventory with the data-class confidentiality horizon, and
   only rows whose horizon crosses the disallowance date carry
   harvest exposure.
4. **Census and report only.** The oracle work is a supported-group
   handshake census at engagement cadence plus the date table; there
   is no interception instrumentation, no decryption tooling, and no
   exploit path — this organ's findings are migration ladders.
5. **The ladder serves the estate owner.** The deliverable is the
   prioritized migration table (inventory item x sunset date x harvest
   window x migration rung), written for the defender — the
   php2shell-forensics precedent: the advisory table IS the organ.

## 4. Procedure — Numbered Actions

1. **Trigger intake.** Entry on: an operator question about
   quantum readiness, a Phase-1 census that surfaces classical-only
   key exchange, a compliance frame (federal scope) that invokes the
   EO/OMB dates, or a data-class review whose confidentiality horizon
   crosses 2030/2035. Register the readiness hypothesis BEFORE the
   census runs (rail discipline).
2. **Handshake census** (QH-001, QH-006): read the estate's offered
   TLS supported groups (published handshake surface, or a census
   connection at engagement cadence); diff against the RFC 10024
   registry set. Recommended-Y adoption (X25519MLKEM768) vs
   non-recommended hybrids vs classical-only — three row classes,
   every row a ledger FACT.
3. **Key-material inventory** (QH-003): census the estate's public
   key classes (RSA-2048, RSA-3072, P-256, P-384, P-224) against the
   112-bit deprecation line; each row carries its sunset date
   (deprecated after 2030, disallowed after 2035).
4. **Harvest-window pricing** (QH-002): pair the inventory with the
   data-class table (which classes ride which transport, and how long
   must each stay confidential); rows whose horizon crosses 2035
   carry harvest-now-decrypt-later exposure, priced by the IR's own
   guidance that migration timelines must account for the scenario.
5. **Hybrid acceptance check** (QH-004): for every proposed
   migration rung, apply the NIST rule — a composite is acceptable if
   at least one component algorithm is NIST-approved (the RFC 10024
   groups qualify: ML-KEM per FIPS 203 combined with ECDHE).
6. **Compliance differential** (QH-005): when the estate is under
   federal scope, price the rows against EO 14412 (2030 for
   high-value assets) and OMB M-26-15 (2035 full migration); the
   differential between the estate's inventory and the federal clock
   is the readiness verdict.
7. **Write the migration ladder**: the report's readiness table
   (inventory item x sunset x harvest window x rung), prioritized by
   exposure product, every row citing its probe records and its dated
   source — for the estate owner.
8. **Exit gate**: every censused surface carries a group-class row
   (or a Park with reason), every key class a sunset row, every
   harvest-exposed data class priced, the ladder present, zero
   unpriced "quantum risk" prose.

## 5. Hard Rules (mechanically enforced)

1. **Census and report only.** No interception instrumentation, no
   decryption claims, no quantum-computer speculation. A request to
   instrument a capture is out of doctrine (and off the organ's
   tooling) — the harvest scenario is a priced row, not a tool.
2. **Dates come from the corpus.** The deprecation and disallowance
   dates, the EO/OMB frame, and the registry values are the versioned
   corpus's bytes (A19); a hand-typed date is a defect.
3. **The differential is mandatory.** No absolute "classical crypto
   is broken" verdicts exist in this organ — only gap rows against
   the ecosystem sibling and the dated record.
4. **Harvest rows are data-class rows.** A row without its
   confidentiality horizon is a cipher inventory line, not a
   harvest-exposure price.
5. **The ladder is the deliverable.** The organ exits on the
   migration table for the estate owner; it does not exit on a
   vulnerability claim.

## 6. Tool Routing

| When | Tool |
| --- | --- |
| Handshake census at engagement cadence (CONTROL-tagged census connections) | `http_probe` (one request per census cell) |
| Readiness rows, harvest-window rows, ladder rows | `ledger_append` (CONTROL/FACT tags) |
| Registering the readiness findings for cross-organ reads | `finding_register` (the chain engine's organ-tagged registry) |
| Corpus entry release (any QH id — census/detection entries tier T1 by hint; date-table entries default conservatively) | `payload_release` — the same vault door every organ corpus releases through (jailbreak scan, corpus resolution, banned-class ban, scope check) |
| Vault accuracy re-verification | `payload_bench` (the labeled release/refusal bench) |
| Classification at report time | `cvss3_score` + `vrt_classify` |

## 7. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| Running any census step — the six entry points with exact probes, oracles, and per-technique failure modes | `references/corpus.json` (versioned quantum-readiness corpus, 1.0.0) |
| Verifying the sunset record — which sources were fetched live, what each contributed, and the transcription notes | `references/sources.md` |

The corpus is versioned (`corpus_version`) and every entry carries its
primary source and its **failure modes** — read them before closing
any readiness hypothesis as negative: a census that failed for a
documented reason (middlebox group stripping, termination at a CDN
edge, census-client bias) leaves the surface unmeasured, not
classical-only. This organ tracks a record that moves (registry
additions, guidance revisions): the corpus grows only by transcribed,
attributed entries as the public record deepens, and every growth
bumps `corpus_version` with the delta on record (A19).

## Description depth (carried from the frontmatter)

The routing description above keeps the organ's role and
its activation clause; the depth it carried in the
frontmatter lives here, unchanged.

— while the transport layer already has a registered hybrid exit: RFC 10024
registers X25519MLKEM768 (0x11EC, Recommended Y), SecP256r1MLKEM768 (0x11EB),
and SecP384r1MLKEM1024 (0x11ED) in the IANA TLS Supported Groups registry,
combining ML-KEM with ECDHE per FIPS 203. The organ runs a readiness audit,
not an attack: it censuses the estate's key-exchange and key-material
inventory against the sunset dates (which surfaces surfaces offering
classical-only groups where the ecosystem sibling offers the hybrid), prices
every row by harvest- now-decrypt-later exposure (data whose confidentiality
lifetime crosses the horizon), applies the NIST hybrid acceptance rule (a
composite is acceptable if at least one component algorithm is NIST-approved),
and writes the migration ladder for the estate owner. It is census and report
only: no quantum-attack claims, no MITM instrumentation, no decryption tooling
— the oracle work is a supported-group handshake census and a public-record
date table. Probes and dates are byte-exact from the public record (NIST IR
8547, EO 14412 / OMB M-26-15 as carried, RFC 10024) in the versioned corpus.
