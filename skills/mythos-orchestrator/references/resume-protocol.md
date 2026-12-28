# resume-protocol.md — the procedure, its refusals, and the drift table

Load when a session resumes, when a context compaction is announced, or
when an operator asks what "resumable" means mechanically. SKILL.md §4
is the routing form; this module is the working procedure.

## 1. The resume procedure, step by step

| Step | Call | What it proves | What it refuses |
| --- | --- | --- | --- |
| 1 | `state_resume(program)` | the cached position, the re-verified ledger numbers, the divergence verdict, whether the phase gate is on record | nothing — it reports |
| 2 | (if divergent) `ledger_summary(program, limit=40)` | which records the cache never saw | a resume that trusts the cache over the ledger |
| 3 | `state_save(program, phase=<the phase the ledger supports>, note=<standing order>)` | a fresh cache at a position the evidence holds | a phase name not in the machine |
| 4 | `orchestrate(program, order)` | the phase contract: allowed tools, exit gate, gate verdict | nothing — it returns the contract |
| 5 | work the phase, write the exit record | the phase is done because the record exists | — |
| 6 | `phase_advance(program)` | the transition, written as a CONTROL record | a transition with no exit record |
| 7 | `ledger_merge(program)` then `state_save(program, phase=<new>)` | the canonical stream and a cache pointing at it | — |

Step 7's order is not cosmetic: merging after the save leaves the cache
pointing at an append-only file that the merge is about to fold, and
the next resume reports a false divergence.

## 2. The divergence table

`state_resume` returns one of three verdicts. Each has exactly one
correct response:

| Verdict | Meaning | Response |
| --- | --- | --- |
| `none (nothing cached)` | no state file exists | start at phase 0 scope; save after the AUTH record |
| `none` | cache and ledger agree | continue at `resume.next` |
| `ledger advanced past the cache (cached R-x, ledger R-y)` | records were written after the last save | trust the ledger; re-save at the phase the ledger supports; record the divergence as a FACT row |

The third row is the common case after a crash: the agent kept working
after its last save. It is not an error and it is never repaired by
editing the ledger — the ledger is append-only by law.

## 3. The gate verdict

`state_resume` also returns `phase_gate_on_record`. False means the
current phase's exit record is missing, and `phase_advance` will refuse.
The correct response is to finish the phase, not to write a synthetic
exit record: an exit record must state the phase's exit fact
(`scope_rows`, `candidates`, `surfaces`, `boundaries`, `closures`,
`report`) as a number derived from the ledger, and the auditor can
re-derive that number.

## 4. What the state never carries

Evidence, secrets, payload bodies, response bodies, or any field an
organ could treat as proof. The state points at records; the records
hold the evidence. A state file that begins to carry evidence has
become a second ledger, and a second ledger is how chain-of-custody
dies.

## 5. The failure modes this protocol exists to prevent

| Failure | Without this organ | With it |
| --- | --- | --- |
| context compaction mid-phase | the phase's plan survives only as prose, if at all | `state_save` on the compaction warning; the resume reads the position |
| process killed | the operator re-derives the phase from the transcript | `state_resume` returns the position and the next step |
| a fabricated "done" | a checkbox, a claim, a vibe | `phase_advance` refuses without the exit record |
| a stale cache | nobody notices | divergence is reported in words, with both record ids |
| two organs disagreeing about the phase | each keeps its own notes | one file, one schema, one revision counter |
