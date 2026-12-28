# routing-budget.md — the always-loaded tax: what it is, how it is enforced, how it is audited

Load when the routing budget is questioned, a description is being
written or trimmed, or a bundle's frontmatter is about to grow. The
routing layer is the only context EVERY session pays before any work
starts — this module is its law and its audit.

## 1. The tax, stated plainly

Every installed bundle's SKILL.md frontmatter description is loaded
into the routing surface at session start. With N bundles, the tax is
the SUM of all N descriptions, paid on every session regardless of
whether the bundle ever fires. The routing-tax repair (the authoring
wave that found 44 of 48 descriptions past 1024 chars — 96,706 chars,
roughly 24k tokens of always-loaded context) established the measured
cost of an unaudited routing layer: a quarter of a working window
spent on text that mostly says nothing about the current phase.

## 2. The enforcement (the three locks)

1. **The length band**: every description lands in [40, 1024] chars.
   Below 40 it cannot carry a trigger; above 1024 it is a body
   masquerading as a router. Locked by test_skill_descriptions_stay_
   routable.
2. **The trigger-first shape**: the description OPENS with its "Use
   when..." clause — the firing hooks must be visible at the top of
   the routing surface, not buried thousands of characters in. Locked
   by test_list_skills_surfaces_trigger_clauses (which also caps the
   trigger clause list at 240 anchors).
3. **The fleet budget**: the whole routing layer stays under 20 KiB —
   the budget the standard-obra wave enforced fleet-wide, with every
   carried-over depth line moved to references/description-depth.md
   and routed from SKILL.md by pointer.

The carryover convention is load-bearing: depth that leaves the
frontmatter is NOT deleted, it is ARCHIVED (references/
description-depth.md per bundle that was restructured) with a pointer
from the body. The tax goes down; the corpus loses nothing.

## 3. The audit (run it like a gate)

When a bundle is added, a description is edited, or the fleet grows:

1. Count the fleet: `ls skills/ | wc -l` — every directory is a
   taxpayer.
2. Sum the band: the validator's description check (or the test
   suite's worst-list) — any description at the band's edges is a
   candidate for trimming at the next edit.
3. Check the head: the first 60 chars of every description should
   name its trigger class — a description that opens with the organ's
   NAME instead of its USE is paying for branding, not routing.
4. Budget the delta: a new bundle's description is its marginal tax
   on every future session — write it to the band's lower half, not
   its ceiling.

## 4. The trigger-clause craft

A description earns its tax when it answers ONE question fast: "does
this bundle fire for the phase I am in?" The craft rules:

* Open with the conditions ("Use when..."), never with identity
  ("This skill is..."). Identity is paid for by the name field.
* Name the concrete artifacts and situations ("a file exceeds 200
  lines", "a finding's blast radius exceeds a single bug") — concrete
  triggers match; abstract virtues ("comprehensive", "professional")
  do not.
* Carry the operator's own words as triggers — the parenthesized
  synonym list ("whistleblower", "eskalasi temuan") exists because
  the operator asks in their own language, and the router must
  recognize it.
* State what the organ ADDS beyond its neighbors where the boundary
  is contested — the description is also the de-duplication surface:
  when two bundles could both fire, the more specific trigger wins
  the load.

## 5. Falsifiers

1. A routing layer above the budget that matches triggers measurably
   better — then the band is wrong and must be re-derived.
2. A bundle whose description under 1024 chars cannot fire its
   organ — then the craft rules are insufficient, and the fix is
   trigger-first shape, not length.
3. A carryover archive that never gets read — then the depth was
   dead weight in either location, and the description should say so.
