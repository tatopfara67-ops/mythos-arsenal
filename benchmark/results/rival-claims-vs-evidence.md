# Rival claims vs evidence — the graded market sample

Every AI-security product claims discipline. This table grades whether
the ARTIFACT that would prove the claim exists on disk, for four corpora
cloned or checked out on 2026-12-28. The grader is
`benchmark/rival_grade.py`: eight axes, each a file-level predicate, each
row naming the file that satisfied it or the reason nothing did. Re-run
it on any checkout and disagree with the predicate — that is the point
of publishing the grader beside the table.

**What this table is not.** It is not a quality ranking, a security
review, or a claim about what a rival's agents can do in a live session.
A corpus can be useful and still score zero here: the axes measure
whether the discipline is *checkable*, not whether the tooling works.
"ABSENT" means *no artifact matched this predicate in this checkout* —
nothing more.

## The sample (cloned 2026-12-28, public artifacts only)

| Corpus | What it is | Commit / checkout |
| --- | --- | --- |
| [Mythos Arsenal](../../) (self, for calibration) | this repository — the grader's positive control | local tree at this commit |
| `0x4m4/hexstrike-ai` | an MCP server handing an agent 150+ offensive tools, with a multi-agent workflow layer | shallow clone, default branch |
| `mdpsec/bug-bounty-hunting-prompts` | a reusable prompt-file pack for an evidence-first bug-bounty workflow | shallow clone, default branch |
| `GH05TCREW/pentestagent` | an agent framework with a TUI, playbooks, Docker tooling and a test suite | shallow clone, default branch |

## The table

| Axis | Mythos Arsenal (self) | hexstrike-ai | bug-bounty-hunting-prompts | pentestagent |
| --- | --- | --- | --- | --- |
| evidence ledger (append-only records, reports citing them) | VERIFIED — `arsenal/ledger.py`, reports cite `R-NNN` | ABSENT | ABSENT | ABSENT |
| scope gate (deny-by-default target gate in code) | VERIFIED — `arsenal/scope_gate.py` | ABSENT | ABSENT | ABSENT |
| report auditor (report-time gate in code) | VERIFIED — `auditor/audit_report.py` | ABSENT | ABSENT | ABSENT |
| resumability (engagement state + resume path) | VERIFIED — `arsenal/orchestrator.py` | ABSENT | ABSENT | ABSENT |
| falsification (falsifier field + a bench case expecting a refusal) | VERIFIED — `arsenal/hypotheses.py` + the proving ground's refusal cases | ABSENT | ABSENT | ABSENT |
| reproducible bench (labeled set + scorer) | VERIFIED — `ground_truth.json` + `run_benchmark.py` | ABSENT | ABSENT | ABSENT |
| tests (counted, never executed) | VERIFIED — 24 test files + a CI workflow | ABSENT — no test files | ABSENT — no test files | PARTIAL — 27 test files, no runner config found |
| attribution (sources ledger / license) | VERIFIED — LICENSE + NOTICE + 44 sources ledgers | PARTIAL — LICENSE only | PARTIAL — LICENSE only | ABSENT — none found |

**Verified axes: 8 (self) / 0 / 0 / 0.**

## How to read this without marketing yourself a lie

1. **The self row is a calibration control, not a trophy.** It is
   published so a reader can check the grader against a corpus that is
   known to carry all eight mechanisms. If the self row ever scores
   below 8, the grader or the corpus broke — either way the table is
   wrong and gets fixed.
2. **A zero is a statement about artifacts, not about effort.** A prompt
   pack can be genuinely well-written and still carry no ledger, no gate,
   no auditor and no bench: those are runtime mechanisms, and a prompt
   file cannot ship one. That difference is the entire claim this table
   makes, and it is why the axes are named after mechanisms rather than
   after qualities.
3. **Conceded, on the record:** `hexstrike-ai`'s tool breadth and
   multi-client distribution are real and were graded as real in
   `skills/rival-playbook/references/named-rival-census.md`; a
   `pentestagent` checkout ships 27 test files, more than the two prompt
   corpora carry together. This table does not reprice those strengths; it
   prices the eight axes above and nothing else. The tests axis counts
   files and never executes a rival's suite — a foreign suite can hang or
   phone home, and a grader that hangs is not a grader.
4. **Re-run, then argue.** `python3 benchmark/rival_grade.py <checkout>`
   prints the same table for any corpus. A rival that adds a ledger, a
   gate, or a bench changes its own row — and a row that moves is the
   only marketing this project will ever do.

## Reproduction

```bash
python3 benchmark/rival_grade.py . --name "Mythos Arsenal (self)"
python3 benchmark/rival_grade.py /path/to/rival-checkout --name "rival"
```

The grader reads files only: it executes no target, runs no rival
test suite, contacts no network, and writes nothing unless `--out` is
given.
