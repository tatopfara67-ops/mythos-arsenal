# session-economy.md — the resume discipline, the load ledger, and the pressure protocol

Load when a session is resuming, when context pressure has fired
(glm-self-model's triggers), or when the session's actual loads have
drifted from the planned ones. This module is the session-level
allocation doctrine in executable form.

## 1. The resume discipline (state, not prose)

An engagement that resumes reads, in this order, and nothing else
until a decision needs more:

1. The mission block (R-002-class): mission, done-criteria, legal
   stops, budget.
2. The last phase exit gate: the numbers that closed the last phase
   (counts, states, deviations).
3. The open hypotheses (hypothesis_list): what is registered, what
   the priors are, what the closing measurements were named.
4. The park records: what was parked, why, with what resume point.

Only then, and only if a decision needs it: the row-ranged ledger
read (ledger_read with a row range, never the full log). The
re-derivation failure mode this replaces: reading artifacts, re-
fetching pages, re-running the census to "get back up to speed" —
paying full price for facts the ledger already holds. The benchmark
from the field: a resumed session should reach its first NEW decision
in single-digit tool calls; if it cannot, the exit gates were written
thin and that is the defect to fix.

## 2. The load ledger (plan the loads, then diff the plan)

At session start the operator (or agent) writes the load plan as part
of the mission block: which organs the phase needs, which ONE
reference per organ the first step needs. The load ledger is the
diff of that plan: every actual load recorded (organ, module, why —
which load-when row fired). Drift is a finding, not a sin: a session
that loads three references when the plan said one either had a thin
plan (fix the plan) or is reading for comfort (fix the behavior).
The load ledger lives in the engagement ledger as FACT rows; the
auditor can read it.

## 3. The pressure protocol (when the window bends)

glm-self-model's triggers (positional decay, salience capture, the
ending gradient, confidence without measurement) fire under context
pressure. The thrift response, in order:

1. **Merge and snapshot**: ledger_merge, phase-state JSON written —
   the state must survive the window before anything else pays. This
   is rule 5 of the SKILL.md: an engagement that loses its state to
   save a merge has optimized the wrong budget.
2. **Compress the surface, not the facts**: re-read only the exit
   gates and open hypotheses (the resume discipline above) — the
   compressed session IS the resume list.
3. **Re-price the reads**: every read that was affordable at 20%
   window is re-priced at 80% — digests get shorter (extract-only
   mode), row-ranges get narrower, and the "for background" reads
   are refused outright.
4. **Fresh-eyes re-derivation before CONFIRMED**: inherited from
   glm-self-model and unchanged here — the one place thrift spends
   freely is the independent re-derivation before a claim ships,
   because a false CONFIRMED is the most expensive artifact in the
   corpus.

## 4. The batch discipline (one shaped command beats five hopeful ones)

The tool-call surface is a budget with a receipts problem: the
request is nearly free, the RETURN is billed in full. The discipline:

* State the expected return class before the call (a count, five
  lines, one JSON object) — the call whose return class is unknown
  gets shaped first: head, wc, jq '.[:5]', sed -n 'Np'.
* Batch independent lookups into one command when the shell can
  compose them (the semicolon is a budget instrument); keep
  dependent lookups sequential — a batched call that must be re-run
  because one leg failed has paid twice.
* The census budget pattern from the field: design the round's tool
  calls to a total return budget (the benchmark session's 25 calls /
  4.9 KB), and count the round's returns at the exit gate — the
  number is the receipt.

## 5. Falsifiers

1. A resumed session that reaches its first new decision faster by
   re-reading than by the resume list — then the exit gates are not
   a memory, and the discipline is false economy.
2. A load-ledger drift that never correlates with verdict quality —
   then the plan is ceremony, and only the pressure protocol earns
   its keep.
3. A shaped command that measurably loses findings versus the full
   return — then the shaping was sampling, not budgeting, and the
   coverage-ledger law (token-sniper's) applies to command output
   too.

## The tool-return envelope (measured, not guessed)

Every network tool now returns `ok`, `ms`, and `ctx_bytes`. `ms` is wall
time for the call; `ctx_bytes` is the serialized size of the return
before the field itself is added. Use it as the price tag on a tool call:
when `ctx_bytes` climbs past a few kilobytes, the return is no longer a
receipt — it is a read, and the digest protocol applies. `artifact_oversize`
on a probe return means the body is on disk and must be digested with
token-sniper, never read wholesale. Governance and query tools (the
loader, `scope_check`, `cvss3_score`, and their kin) intentionally omit
`ms`: they perform no I/O, so a timing field would be noise, not economy.
