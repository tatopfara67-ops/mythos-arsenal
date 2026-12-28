# round-protocol.md — the session detail, the record format, the anti-patterns

Load when a council session is about to run: the convening gate has
fired, the seats are selected from the seat matrix, and the session
needs its round detail, its record format, and its named anti-patterns.
The SKILL.md carries the procedure; this module carries the depth.

## 1. The convening note (the cost gate, one ledger line)

Before any seat is read, one line answers the three questions:

    CONVENE? question=<class> irreversible=<y/n> conflict=<y/n>
    operator_order=<y/n> -> convene | route-to-<organ>

One yes convenes; three noes route back. The note is part of the
session record — a council that cannot show its convening note was
never under the cost law.

## 2. The opening round — reading order and depth budget

* **Reading order**: presiding mind first (its frame becomes the
  table), then challenger seats in the matrix's listed order. The
  order is part of the protocol: a challenger speaking before the
  presiding frame exists invents a table to attack, and invented
  tables are where panels drift.
* **Depth budget**: the opening round reads each seat's SKILL.md
  layer only. The deeper layers (a Scars ledger, a Pivot table, a
  method module) are read in the challenge round, per challenge —
  token-thrift's load-when law rides every seat: a reference read
  without its row firing is an unpriced read, and a council
  multiplies unpriced reads by its seat count.
* **The contribution classes**: a seat's opening lands as exactly one
  of three classes — METHOD-CITED (with its row: Win W-nn, Scar S-nn,
  Pivot T-nn, or a named method section), SILENT-PASS (no documented
  row for this question), or OUT-OF-SCOPE (the question is outside
  this seat's lens; the seat withdraws). There is no fourth class;
  "general impressions" is not a class.

## 3. The challenge round — the attack grammar

Each challenge is one line with three slots:

    CHALLENGE <seat> FROM <lens>: <the attack> — DEMANDS: <the evidence>

* **From its own lens only.** Schneier prices trade-offs; Kamkar
  prices cascades and abort surfaces; Poulsen demands denominators and
  corroboration; Zatko prices blast radius and ladder order; the
  Binary Brain demands the halving test; Popper demands the falsifier.
  A seat attacking outside its lens has left its mandate — the
  challenge is struck from the record.
* **The presiding mind is challenged too.** Presiding means
  concluding, not immunity; the strongest challenge in a well-run
  panel is usually aimed at the frame.
* **Challenges that propose tests become hypotheses.** A challenge
  whose demand can be met by an experiment goes to
  hypothesis_register pre-registered — the panel does not wait for the
  experiment; it schedules it and proceeds.

## 4. Synthesis — the conclusion under the gate

The presiding mind concludes, and the conclusion is written in the
presiding mind's own gate vocabulary: the differential triad's
vocabulary for verdicts, the five-step table's cells for trade-offs,
the ladder's order for disclosures, the Binary Brain's handoff for
incidents. Challenges that landed are kept as ledger lines; challenges
that did not land are kept too, with one clause on why — the dissent
record IS the council's value; a synthesis that cannot show its
survived challenges has laundered the panel into a rubber stamp.

## 5. The record format (one structured ledger entry)

    COUNCIL <question-class>
      QUESTION: <one sentence>
      CONVENED: <irreversible | conflict | operator-order>  (the convening note)
      SEATS: <presider> + <challengers...>
      OPENING: <seat>:<class> <seat>:<class> ...
      CHALLENGES-LANDED: <count>  (each one line in the merge)
      CHALLENGES-STRUCK: <count>  (each with its reason clause)
      SYNTHESIS: <the presiding mind's conclusion, in gate vocabulary>
      DISSENTS-KEPT: <each one line>
      COST: <seats read, references loaded, ledger lines written>

The COST row is not decoration: falsifier 3 (the cost falsifier)
prices the organ on it.

## 6. The anti-patterns (named, so they get refused)

1. **Panel theater.** The panel convenes, performs disagreement, and
   ratifies the first draft. Detected by: zero struck challenges, zero
   changed conclusions, a synthesis identical to the presiding mind's
   opening frame. The cost law's gate refuses the NEXT convening; the
   theater itself is the defect-catch delta at zero.
2. **Persona drift.** A seat starts performing the figure's voice —
   anecdotes, war stories, flavor — instead of citing its documented
   rows. Prohibition row 19; the contribution is struck; a second
   drift ends the seat's participation in the session.
3. **Consensus laundering.** "The panel agrees" appears in a verdict.
   There is no such row: councils output contributions and challenges;
   presiding minds output verdicts. The phrase is struck on sight and
   the synthesis is rewritten in gate vocabulary.
4. **The unpriced panel.** Five full profiles pre-loaded for a
   one-line question. The token-thrift load-when law rides every seat;
   the COST row shows it.
5. **The immortal session.** A council that re-convenes on every
   follow-up question because the first session felt rigorous. The
   convening gate runs PER question; momentum is not one of its three
   yeses.

## 7. What the record is for

The session record is the council's only durable output: the next
session (or the next operator) reads the record, not the memory of the
performance — resume from state, never re-derive (token-thrift rule
3). A council whose record cannot be replayed by a cold reader did not
happen; a record that can be replayed is a reusable asset: the
survived challenges become the next plan review's opening frame.
