---
name: compliance-cartographer
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when an engagement's output must speak a compliance buyer's
  language — a coverage matrix is requested (WSTG, ASVS, PTES),
  procurement or vendor-security review asks what the pentest covered,
  or a report needs framework citations ("compliance", "coverage
  matrix", "WSTG", "ASVS", "PTES", "ISO 27001 mapping", "matriks
  coverage"). The enterprise-compliance delivery discipline: the
  framework census (pin the versions before mapping anything), the
  category-level crosswalk from the corpus's own vocabulary (organs
  and finding classes onto WSTG categories, ASVS chapters, PTES
  phases — shipped version-pinned as references/crosswalk.json and
  served by the compliance_map tool), and the coverage matrix with its
  four honest states (TESTED, PARTIAL, NOT-TESTED, NOT-APPLICABLE),
  its evidence-citation rule (every mapped row cites its ledger
  record), and its hollows stated out loud (an AI-surface or physical
  finding has no WSTG 4.2 row — the matrix says so, it never fakes
  one).
category: security/delivery
license: MIT
metadata:
  author: tatopfara67-ops
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); the engagement
    ledger (every mapped row cites its R-NNN record); vrt_classify
    (the finding-class vocabulary the crosswalk's finding side speaks)
---

# compliance-cartographer v1.0.0 — Coverage the Buyer Can Audit, Gaps the Matrix Admits

## 0. What This Skill Is — and Refuses to Be

* **Is**: the delivery discipline that converts an engagement's
  evidence-first output (the R-NNN ledger, findings with VRT classes
  and CVSS vectors) into the artifact enterprise buyers audit against:
  a framework coverage matrix with pinned framework versions, per-row
  evidence citations, and stated hollows. Bug-bounty platforms speak
  VRT; procurement speaks WSTG/ASVS/PTES; this organ is the honest
  translator between them.
* **Refuses to be**: a coverage inflator (a row is TESTED only when a
  ledger record exists for it — everything else is NOT-TESTED or
  NOT-APPLICABLE, on the record), a framework fabricator (the shipped
  crosswalk maps at CATEGORY level and never invents sub-item ids;
  classes the frameworks predate — AI surfaces, physical seams — come
  back as stated hollows, not nearest-row fakes), or a re-test
  promise (the matrix reports what THIS engagement did; it never
  implies next-quarter coverage).

## 1. The Framework Census (before anything is mapped)

1. **Name the frameworks the buyer requires** — WSTG, ASVS, PTES are
   the three the shipped crosswalk speaks; ISO 27001 Annex A, NIST SP
   800-115, PCI DSS, or CSA CCM overlays are per-buyer additions,
   added as named columns only when the buyer's contract names them.
2. **Pin the versions** — the crosswalk ships WSTG v4.2, ASVS v4.0.3,
   PTES as published; the matrix header states each version in force.
   An unpinned framework reference is an unauditable one.
3. **State the mapping scope** — category-level by design (WSTG
   categories, ASVS chapters, PTES phases); sub-item citations are
   added per engagement from the framework texts the buyer provides.
   The matrix never cites a sub-item id the operator has not read.

## 2. The Crosswalk (the corpus vocabulary -> framework rows)

The shipped map (references/crosswalk.json, served by the
`compliance_map` tool) holds two sides:

* **The organ side**: every engagement-surface organ mapped to the
  framework rows its method actually covers — auth-boundary-mapper to
  WSTG-ATHN/ATHZ and ASVS V2/V4, business-logic-hunter to WSTG-BUSL
  and ASVS V11, cloud-config-auditor to WSTG-CONF and ASVS V14, and
  so on. Engine-tier organs are excluded by design: engine cognition
  is not engagement surface and appears in no matrix.
* **The finding side**: every finding class in the vrt_classify
  vocabulary mapped to its rows — idor to WSTG-ATHZ / ASVS V4,
  sql_injection to WSTG-INPV / ASVS V5, oauth_account_takeover to
  WSTG-ATHN+SESS / ASVS V2+V3.
* **The hollows**: supply-chain, AI-surface, and physical classes have
  no WSTG 4.2 row; mobile-hunter's honest home is MASVS. The crosswalk
  says so on every such row — the note IS the deliverable.

## 3. The Coverage Matrix (the deliverable)

Four states, no fifth:

| State | Meaning | Evidence rule |
| --- | --- | --- |
| TESTED | the engagement ran the mapped work | cites >= 1 ledger record (R-NNN) |
| PARTIAL | some of the category's surface was in scope | cites the records AND names the out-of-scope remainder |
| NOT-TESTED | in framework scope, not in this engagement's scope | names the scope clause that excluded it |
| NOT-APPLICABLE | the category has no surface on this target | names the target fact that makes it N/A |

Assembly procedure:

1. Inventory the evidence: ledger records and findings, each with its
   organ tag and finding class.
2. Map each row: `compliance_map` resolves organ and class to
   framework rows; the matrix cell inherits the record's citation.
3. Walk the framework: every category of every pinned framework gets a
   row — tested or not. Silent omission is the cardinal sin; the
   NOT-TESTED row with its scope clause is the honest product.
4. State the hollows up front: the matrix preamble lists the classes
   the frameworks predate (AI surfaces, physical seams, dependency
   trust) and how they were reported instead (evidence-mapped rows).
5. Cite the versions: every framework column header carries its
   pinned version.

## 4. Hard Rules

1. **No row without a record.** A TESTED or PARTIAL cell that cites no
   R-NNN record is an audit failure — the matrix is a claim surface,
   and the No-Slop Law rides it.
2. **The hollows are stated, never papered.** A class with no
   framework row is reported as evidence-mapped with the gap named;
   mapping it to a nearest-row fake to fill a column is the failure
   mode this organ exists to refuse.
3. **NOT-TESTED is a first-class state.** A matrix with no NOT-TESTED
   rows on a scoped engagement overstates coverage; the buyer's
   auditor will find the gap, and the report's credibility dies with
   it.
4. **Versions are pinned or the map is void.** An unpinned framework
   citation cannot be audited; the census pins before the mapping
   starts.
5. **The matrix reports, it never promises.** Coverage next quarter is
   the buyer's roadmap question; this matrix states what ran.

## 5. Tool Routing

| When | Tool |
| --- | --- |
| Organ or finding class -> framework rows | `compliance_map` |
| The finding-class vocabulary on the finding side | `vrt_classify` |
| Severity per mapped finding | `cvss3_score` |
| The evidence inventory behind the matrix | `ledger_read` / `ledger_summary`, `finding_query` |
| The matrix rows into the engagement record | `ledger_append` (the matrix is ledgered as report-phase output) |

## 6. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| A matrix is being assembled or a mapping questioned — the full organ and finding-class tables, the design rationale, the honest-hollow list | `references/crosswalk.md` |
| The deliverable is being written — the matrix format, the worked example rows, the audit checklist | `references/coverage-matrix.md` |

## 7. Falsifiers — what would prove this organ wrong

1. A buyer's auditor rejects a matrix this organ produced for
   overstating coverage — then the evidence-citation rule is not being
   enforced and the matrix is slop with a framework header.
2. A framework row mapped from a finding class that the shipped
   crosswalk does not carry — then the map is being improvised
   instead of read, and the version pin is decoration.
3. Matrices assembled with this organ pass audit no more often than
   unmapped reports — then the translation layer adds cost without
   adding acceptance, and the organ is overhead.
