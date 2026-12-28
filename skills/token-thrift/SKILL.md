---
name: token-thrift
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when a session's context bill must be priced before it is paid —
  when skills or references are about to be loaded and the question is
  which ones the current phase actually needs, when the always-loaded
  routing tax needs its audit (every description is paid on every
  session), when an engagement resumes and the choice is re-reading
  prose vs resuming from the ledger, or when the operator asks why the
  agent burned its window, drifted mid-session, or re-derived what the
  ledger already held ("token budget", "hemat konteks", "context
  economy", "routing layer"). The session-level allocation discipline
  for the engine that runs every skill: token-sniper governs how a
  FILE is read (digest before the window pays); this organ governs how
  a SESSION allocates — the routing budget, the load-on-demand law,
  the resume-from-ledger economy, and the batch discipline that makes
  one well-formed command beat five exploratory ones.
category: security/agent-cognition
license: MIT
metadata:
  author: tatopfara67-ops
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); glm-self-model
    (the engine geometry this organ budgets within: the window is all
    the memory there is); token-sniper (the per-file reading economy
    this organ composes with — allocation decides WHICH reads pay,
    sniping decides HOW each read pays)
---

# token-thrift v1.0.0 — Pay for Context Like It Is the Scarce Resource, Because It Is

## 0. What This Skill Is — and Refuses to Be

* **Is**: the session-level token allocation discipline. glm-self-model
  names the geometry (T1: the window is all the memory there is; T2:
  what fills the window crowds out what matters); token-sniper governs
  the per-file read (profile, index, extract, coverage ledger). This
  organ governs everything AROUND the reads: what loads at startup,
  what loads on trigger, what resumes from state instead of re-reading,
  and what never enters the window at all because a shell command
  returns forty characters instead of four thousand.
* **Refuses to be**: a summarization skill (summaries still pay once;
  thrift asks whether the read should happen at all), a caching scheme
  (there is no persistence to exploit — zero weight-level persistence
  is the engine's own law, so the ledger IS the memory), or a
  compression theater (a "digest" without a coverage ledger is a guess
  wearing a receipt's clothes — that is token-sniper's refusal,
  inherited here).

## 1. The Four Budgets (where the window's money goes)

1. **The routing tax (always loaded).** Every installed SKILL.md's
   frontmatter description is paid on every session, before any work
   starts. At 48+ bundles this is the difference between an engine
   that starts rich and one that starts poor: the routing-layer budget
   (20 KiB fleet-wide, descriptions in [40, 1024] chars, trigger
   clauses up front) is the enforced law, and depth lives in
   references/ — the carryover archive pattern (description-depth.md)
   is the load-bearing convention.
2. **The reference loads (on demand).** references/ modules are
   designed to be loaded only when their load-when row fires. The
   discipline: load the ONE module the phase needs, not the directory;
   a reference read "for background" is a wholesale read with better
   manners.
3. **The session state (resume, don't re-derive).** The append-only
   ledger, the phase-state JSON, and the hypothesis register exist so
   that a resumed session reads its OWN record — summary first,
   detail by row — instead of re-deriving the engagement from prose.
   Re-derivation is the most expensive read in the arsenal: it pays
   full price for facts already owned.
4. **The tool-call surface (the return, not the request).** A command
   may stream gigabytes through the shell — only what it PRINTS is
   billed to the window. wc, rg, jq, awk, sort, uniq are
   context-window-immune. One well-formed command with a bounded
   output beats five exploratory ones whose returns are unpriced.

## 2. The Allocation Law — decide BEFORE the read pays

The law in one sentence: **no context is paid for until the need it
serves is named, and the cheapest instrument that serves the need is
chosen first.**

| The need | The cheapest instrument | The expensive default it refuses |
| --- | --- | --- |
| Does this skill apply to my phase? | the description's trigger clause (already paid in the routing tax) | loading SKILL.md bodies or references "to check" |
| Which reference covers step 4? | the SKILL.md reference table (load-when rows) | loading all references |
| What is in this 300 KB file? | token-sniper digest + coverage ledger | the wholesale read |
| What did the last session conclude? | ledger summary + phase-state JSON | re-reading artifacts, re-deriving prose |
| How many findings are CONFIRMED? | ledger_query / finding_query with counts | reading the full ledger |
| Is this hypothesis still open? | hypothesis_list | re-registering a duplicate |
| What does this config say at line 40? | sed -n '40p' | the full file read |
| What changed since the last commit? | git diff --stat | the full diff inline |

## 3. Procedure — the thrift pass at each phase boundary

1. **At session start**: read the mission block and the last phase
   exit gate from the ledger. Load NOTHING else. The routing tax is
   already paid; do not add to it.
2. **At each phase entry**: name the organs the phase needs (the
   spine's phase routing names them), load each one's SKILL.md only
   if the trigger clause is ambiguous, load the ONE reference whose
   load-when row matches the next concrete step.
3. **At each read decision**: apply the allocation law's table. If
   the read exceeds ~200 lines or 8 KB, token-sniper owns it — the
   digest is mandatory, the coverage ledger is the receipt.
4. **At each tool call**: prefer one command whose output is bounded
   and shaped (head, wc, jq '.[:5]') over N calls whose returns are
   unshaped. The field benchmark: 25 tool calls returning ~4.9 KB
   carried a full passive census — the return size is the budget,
   and the census was designed to that budget.
5. **At phase exit**: write the exit-gate record with numbers (what
   was loaded, what was digested, what was refused) so the next
   session resumes at the ledger, not at the prose.
6. **At context pressure** (glm-self-model's triggers): the first
   move is a ledger_merge and a phase-state snapshot — the state
   survives the window; the window does not survive the state.

## 4. Hard Rules

1. **The routing layer is a budget, not a billboard.** Descriptions
   stay in [40, 1024] chars, trigger-first; depth moves to
   references/ with a pointer. A bundle that inflates the always-paid
   tax bills every other bundle's sessions.
2. **Load-when or not at all.** A reference read without its
   load-when row firing is an unpriced read; the ledger note says
   which row fired.
3. **Resume from state, never from prose.** A session that re-derives
   what the ledger holds has paid for the same facts twice — the
   duplicate is the finding.
4. **Price the return, not the intent.** Every tool call states (to
   itself) the expected return class before it runs; the call whose
   return class is unknown is the call that gets shaped first (head,
   count, extract).
5. **The window is the engagement's memory.** At pressure, the state
   goes to the ledger BEFORE the next read pays — an engagement that
   loses its state to save a merge has optimized the wrong budget.

## 5. Tool Routing

| When | Tool |
| --- | --- |
| Phase-state snapshots, exit-gate records, load ledgers | `ledger_append` / `ledger_merge` |
| What the last session held | `ledger_summary`, `ledger_read` (row-ranged), `finding_query` |
| Open hypotheses at resume | `hypothesis_list` |
| Large-file reads | token-sniper's digest engine (shipped inside the token-sniper bundle — the digest with its coverage ledger) |
| Which organ covers this step | `arsenal_route` (the routing answer without loading bodies) |

## 6. Reference Library (load on demand)

| Load when… | Module |
| --- | --- |
| The routing budget is questioned, a description is being written or trimmed, or the always-loaded tax needs its audit | `references/routing-budget.md` |
| A session is resuming, context pressure fired, or the load ledger shows drift from the plan | `references/session-economy.md` |

## 7. Falsifiers — what would prove this organ wrong

1. A session that loaded more context than the naive baseline and
   still outperformed it on verdict quality — then allocation is not
   the binding constraint and this organ is overhead.
2. A resume-from-ledger that was slower to correct verdicts than a
   full re-read — then the ledger summary is not a memory, and rule 3
   is false economy.
3. A routing layer above 20 KiB whose trigger matching measurably
   beat the budgeted layer — then the budget is arbitrary and should
   be re-derived from measurement, not doctrine.
