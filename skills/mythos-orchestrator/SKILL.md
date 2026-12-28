---
name: mythos-orchestrator
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when an engagement must survive its own session — the operator
  says "lanjutkan engagement", "resume the hunt", "continue from where we
  stopped", a context is about to be compacted or has already been cut,
  a phase boundary is reached and the next phase must be gated, or any
  organ needs to know what the engagement currently is. The unified
  engagement-state runtime: ONE versioned state file every organ reads
  and writes (phase, budget, scope digest, ledger high-water, open
  hypotheses, organs in play, resume point), a deterministic phase
  machine whose transitions are refused unless the ledger holds the
  exit-gate record, and the one law that keeps a resume honest — the
  ledger is the authority, the state is a cache. A prompt pack has no
  resumability; an engagement with this organ does.
category: security/orchestration
license: MIT
metadata:
  author: tatopfara67-ops
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); the append-only
    ledger (arsenal/ledger.py); the hypothesis rail (arsenal/hypotheses.py)
---

# mythos-orchestrator v1.0.0 — The State Is the Engagement

## 0. What This Skill Is — and Refuses to Be

* **Is**: the runtime layer that makes a long engagement resumable.
  It defines one state format (`mythos-engagement-state/1`), one
  phase machine (scope → recon → enumeration → access → proof →
  report), and one gate: a phase transition the ledger does not
  support is refused, not negotiated. When a session dies — context
  compacted, process killed, operator asleep — the next session reads
  the state, re-verifies it against the ledger, and continues at the
  exact record where the work stopped.
* **Refuses to be**: a workflow theater (no phase is "done" because a
  checkbox says so — the exit record must exist), a second ledger (the
  state stores pointers and numbers, never evidence), or a scheduler
  (it returns the contract the organs must satisfy; it executes
  nothing).

## 1. The One Law

**The ledger is the authority; the state is a cache.** Every save
recomputes the ledger high-water mark (last record id, record count,
tag histogram) from the ledger itself. Every resume re-verifies it. A
state file that disagrees with its ledger is reported as divergent and
never trusted — a cached "phase 4 reached" with no phase-3 exit-gate
record in the ledger is a fabricated resume, and `state_resume` says
so in those words instead of acting on it.

This is the mechanical difference between a prompt pack and a
runtime: the pack's "progress" is prose in a chat log; this organ's
progress is a file whose every number can be re-derived from evidence
on disk.

## 2. The Unified State Format

One file per engagement, `engagements/<program>/state.json`, atomic
writes, versioned schema (a consumer that meets an unknown schema
refuses instead of guessing):

| Field | Carries | Who may set it |
| --- | --- | --- |
| `schema` | `mythos-engagement-state/1` | the runtime only |
| `phase` | index + name from the phase machine | `state_save` / `phase_advance` |
| `budget` | requests used, request ceiling | recomputed from the ledger |
| `scope` | digest of the active scope file | recomputed from disk |
| `ledger` | last rid, record count, tag histogram | recomputed, never asserted |
| `hypotheses_open` / `hypotheses` | open hypothesis ids and the state counts | recomputed from the rail |
| `organs` | the organs in play this engagement | the operator's order |
| `resume` | next step, checkpoint rid, operator note | the runtime, from the ledger |
| `revision` | monotonic snapshot number | the runtime |

## 3. The Phase Machine

| # | Phase | Allowed tool families | Exit gate (must be in the ledger) |
| --- | --- | --- | --- |
| 0 | scope | `scope_check`, `auth_status` | CONTROL record stating `scope_rows` |
| 1 | recon | `ct_subdomains`, `dns_resolve` | CONTROL record stating `candidates` |
| 2 | enumeration | `http_probe`, `content_discover`, `js_analyze`, `api_introspect` | CONTROL record stating `surfaces` |
| 3 | access | `http_probe`, `dossier_add`, `finding_register` | CONTROL record stating `boundaries` |
| 4 | proof | `hypothesis_register` / `hypothesis_docket`, `hypothesis_close` / `hypothesis_verify`, `ledger_append` | CLOSURE record stating `closures` |
| 5 | report | `dossier_render`, `cvss3_score`, `vrt_classify` | CONTROL record stating `report` |

`phase_advance` refuses the transition when the current phase's exit
record is missing, and writes the transition itself as a CONTROL record
— the runtime's own behavior is evidence too. The tool families are
routing, not a sandbox: the scope gate is the sandbox.

## 4. The Protocol

**On any resume** (`references/resume-protocol.md` carries the full
procedure with its refusals):

1. `state_resume(program)` — read the state, the re-verified ledger
   numbers, the divergence verdict, the gate verdict, the next step.
2. If divergent: trust the ledger, re-save the state at the phase the
   ledger supports, and record the divergence as a FACT row. Never
   "fix" the ledger to match the cache.
3. `orchestrate(program, order)` — take the phase contract: allowed
   tools, the exit gate, whether the gate is already on record.
4. Work the phase, write the exit record, `phase_advance`, save.
5. At every phase boundary: `ledger_merge` then `state_save`, in that
   order — the merge makes the canonical record stream the state will
   point at.

**On any compaction warning**: save immediately, with the note field
carrying the operator's standing order. A resume without the note loses
the intent, and intent is the one thing the ledger cannot reconstruct.

## 5. The Three Refusals

1. **No exit record, no transition.** A phase advances on evidence, not
   on enthusiasm.
2. **No asserted numbers.** `state_save` ignores any ledger number the
   caller claims; it reads the ledger.
3. **No state without a phase.** The first save must name the phase —
   a state file that does not know where it is cannot say where to go.

## 6. What This Buys, Stated at Its Measured Size

The state file is one JSON document, ~1 KB, readable by any organ in
one call. The gate checks are O(records) scans over an append-only
file. What it does NOT do: it does not restore the model's context
(that is gone by construction), does not retry failed network calls,
and does not decide what the next phase should contain — that is the
organs' doctrine. It restores POSITION and PROOF of position, which is
the part a prompt pack cannot fake.
