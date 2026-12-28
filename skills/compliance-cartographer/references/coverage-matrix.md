# coverage-matrix.md — the deliverable format, worked rows, the audit checklist

Load when the deliverable is being written: the matrix format, the
worked example rows, and the audit checklist every matrix passes
before it ships. The SKILL.md carries the four states and the hard
rules; this module carries the shape of the artifact itself.

## 1. The matrix header (what the buyer sees first)

    COVERAGE MATRIX — engagement <id>, scope <the R0 record's clauses>
    Frameworks in force: OWASP WSTG v4.2 · OWASP ASVS v4.0.3 ·
    PTES (as published)
    Evidence base: ledger records R-001..R-NNN, findings F-01..F-MM
    Hollows declared: <the honest-hollow rows that apply to this
    engagement — AI surfaces, physical, dependency trust, mobile,
    defender-side>
    Mapping scope: category-level (WSTG categories, ASVS chapters,
    PTES phases); sub-item citations added only from the buyer's
    provided texts

The header is a contract with the auditor: versions pinned, evidence
base named, hollows declared BEFORE a single row is read.

## 2. The row grammar

    | <framework row> | state | evidence | note |

* **state**: TESTED, PARTIAL, NOT-TESTED, or NOT-APPLICABLE — the four
  states, no fifth.
* **evidence**: for TESTED and PARTIAL, the ledger records and
  findings (R-012, F-03) that carry the row. For NOT-TESTED, the scope
  clause that excluded the work. For NOT-APPLICABLE, the target fact
  that removes the surface.
* **note**: the hollows and partials say their reason in one clause.
  An empty note on a PARTIAL row is an incomplete row.

## 3. Worked rows (the shape, from a hypothetical engagement)

    | WSTG-ATHZ Authorization Testing | TESTED | R-004..R-009, F-02, F-03 | role-x-resource matrix from probes; IDOR chain in F-03 |
    | WSTG-CRYP Cryptography | PARTIAL | R-031, R-032 | classical-only key exchange censused; the payment-flow TLS pinning was out of scope (scope.csv row 4) |
    | WSTG-APIT API Testing | NOT-TESTED | — | the partner API was excluded by the program's eligibility table; no records exist and none are implied |
    | ASVS V10 Malicious Code | NOT-APPLICABLE | — | no third-party dependency intake in this target's deployment (dossier D-05) |
    | (evidence-mapped) prompt injection on the assistant endpoint | EVIDENCE-MAPPED | R-047, F-07 | no WSTG 4.2 / ASVS 4.0.3 row exists for AI surfaces; reported as its own row class, gap stated |

The fifth line is the honest-hollow pattern in action: the finding
ships in the matrix as its own row class, visibly outside the
framework columns, so the buyer sees both the work and the framework's
blind spot.

## 4. The assembly procedure (the numbers behind the states)

1. **Inventory**: `ledger_summary` + `finding_query` produce the
   evidence census — every record and finding with its organ tag and
   finding class.
2. **Map**: `compliance_map` resolves each organ and class to its
   framework rows; each resolved row inherits the citation of the
   record that produced it.
3. **Walk the frameworks**: every category of every pinned framework
   gets its row. The walk is exhaustive by construction — a category
   with no evidence lands NOT-TESTED or NOT-APPLICABLE with its
   reason.
4. **Declare the hollows**: the classes the frameworks predate get
   their evidence-mapped rows outside the framework columns.
5. **Ledger the matrix**: the matrix lands in the engagement ledger as
   report-phase output (one record, the matrix attached), so the
   auditor can trace every cell back through the records.

## 5. The audit checklist (before the matrix ships)

1. Every TESTED and PARTIAL cell cites at least one R-NNN record or
   F-NN finding. (No row without a record.)
2. Every NOT-TESTED cell names its scope clause. (Silence is not a
   state.)
3. Every NOT-APPLICABLE cell names the target fact. (N/A without a
   fact is a shrug, not a verdict.)
4. Every framework column header carries its pinned version.
5. The hollows are declared in the header, not discovered by the
   auditor.
6. No sub-item id appears that the operator did not read in the
   buyer's provided text.
7. The matrix itself is a ledger record. (An unledgered matrix is a
   claim without provenance.)
8. The matrix promises nothing: no "will be tested next quarter"
   language anywhere.

A matrix that fails any checklist row does not ship — the failure is
fixed or the row is reclassified, never deleted.
