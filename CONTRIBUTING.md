# Contributing Skills

This repo builds skills under one house discipline. Read this before creating or changing a skill here.

The doctrine below is distilled from three upstream bodies of craft —
obra/superpowers `writing-skills` (skills as TDD'd process documentation),
anthropics/skills `skill-creator` + the official authoring best practices,
and the agentskills.io specification — fused with the house law
(evidence-first, minimal but complete). What a machine can check, the
validator checks (`scripts/validate_skill.py`); what needs judgment, this
document carries.

## House rules

1. **Evidence-first.** A claim ships only with an artifact behind it (README → Doctrine).
2. **Minimal but complete.** Ship the smallest skill that fully covers the job. If a section doesn't earn its place, it goes; if callers, examples, or the auditor a change breaks need updating, they ship in the same change. Bloat is a bug.
3. **Original work only.** This repository contains original work — nothing is vendored. External material (tools, catalogs, references) is called at runtime or cloned outside the repo, never committed. If a dependency must land here, write an in-house implementation under this workflow instead.

## The authoring doctrine

### What a skill is — and is not

A skill is a reference guide for a proven technique, pattern, or model:
reusable across engagements, written for an agent that is already smart.
It is NOT a narrative about how a problem was solved once. Every paragraph
must answer: *does the agent need this to act differently?* Assume the
agent knows what a PDF is; tell it what THIS house demands that it would
not do alone.

### The description law (the trigger surface)

The `description` is the only part of the skill that is always in context.
It decides whether the skill fires.

- Opens with **"Use when" + the concrete triggers** (validator: FAIL).
  The trigger surface comes first; identity, lineage, and tier
  narrative follow the triggers, never lead them — an agent reads the
  description to decide whether to load the skill, and "Legend-tier
  organ built from X" is not a trigger. This is the tested
  obra/superpowers finding: a description that leads with anything
  other than the firing conditions gets skimmed past exactly when it
  matters.
- Third person, ≤ 1024 chars — the spec ceiling; host platforms reject
  longer ones outright (validator: FAIL).
- Carries WHAT the skill does + WHEN to use it: concrete triggers,
  symptoms, operator phrasings, tool and error names (keyword coverage —
  quoted operator phrases are exempt from the third-person rule; they are
  search terms, not self-narration).
- NEVER summarizes the skill's workflow. A description that walks through
  the process becomes a shortcut the agent follows instead of reading the
  body — the tested failure mode where a summary saying "review between
  tasks" made agents run one review where the flowchart demanded two.
- Starts from the problem, not the technology, unless the skill is
  technology-bound; if it is bound, say so explicitly.

### Progressive disclosure (the cost model)

- `SKILL.md` is the routing layer: what it does, when to load it, hard
  rules, pointers. Depth lives in `references/`, loaded on demand at the
  step that needs it. Bodies sit under the obra/superpowers **20 KiB
  on-demand token budget** (`wc -c` ≤ 20480; validator: WARN above it —
  and broken past 128 KiB, FAIL). The compaction cliff is the reason:
  harnesses re-attach an invoked skill cut at ~20,000 characters, so
  anything past the cut is gone from context exactly when context
  pressure is highest.
- **The one documented exception is the spine** (`mythos-bug-hunter`):
  a discipline skill whose canon IS the contract layer — obra's own
  writing-skills keeps rules and rationalization counters inline for
  discipline skills. The spine carries its WARN as the standing
  reminder and stays under the 128 KiB FAIL line.
- References stay ONE level deep: every reference is pointed at directly
  from `SKILL.md`. A sibling link the routing layer does not also carry
  is a hidden depth-2 chain (validator: WARN) — agents skim chains, they
  do not read them.
- A reference file longer than ~100 lines gains a short Contents block at
  the top when you touch it (phased rule — the gate arrives once the
  fleet is compliant; the debt is on record here).
- Reference files carry descriptive names (`operator-os.md`, not
  `doc2.md`); invoke bundled scripts through their interpreter in prose
  (`python3 scripts/x.py`), never by bare path.

### Match the form to the failure

Before writing a rule, classify the failure it guards. The wrong form
backfires measurably.

| Baseline failure | Right form | Wrong form |
| --- | --- | --- |
| Violates a rule under pressure (knows better, does it anyway) | Prohibition + rationalization counters + red flags | Soft guidance ("prefer…", "consider…") |
| Output has the wrong shape (bloat, buried verdict, restated spec) | Positive recipe: state what the output IS, its parts in order | Prohibition list ("don't restate", "never narrate") |
| Omits a required element it already produces | Structural: a required slot in the template it fills | Prose reminders near the template |
| Behavior should depend on a condition | Conditional keyed to an observable predicate ("if a park record exists, resume from it") | Unconditional rule + exemption clauses |

No nuance clauses ("don't X unless it matters") — they reopen the
negotiation. A real exception becomes its own conditional on an
observable predicate.

### Degrees of freedom

Match specificity to fragility: exact script (low freedom) for operations
where one wrong flag harms; template with parameters (medium) when a
preferred pattern exists; principles (high freedom) when context decides
and many paths win. A database migration gets a narrow bridge with
guardrails; a code review gets an open field.

### One excellent example

One complete, runnable, commented example from a real scenario beats five
mediocre ones and loses to none. No multi-language dilution, no
fill-in-the-blank templates, no generic labels (`helper1`, `step3`).

### Consistent terminology

One term, one meaning, everywhere: pick "endpoint" or "URL", never both;
"record" or "entry", never both. Do not capture current state (dates,
session tokens, "today") — state rides in payload slots and operator
messages, never the skill body.

One verdict vocabulary fleet-wide: closure states are CONFIRMED /
FALSIFIED / INCONCLUSIVE — exactly what `arsenal/hypotheses.py` STATES
accepts and the auditor enforces; pre-closure tags are open / SUSPECTED.
DISPROVEN is retired — it meant FALSIFIED (the preserved v3 spine protocol
and the veritas package accept it as a legacy alias only). REPRODUCED /
TESTED are evidence-class annotations on the path to CONFIRMED, never
final verdicts. Locked by `arsenal/tests/test_cognitive_kernel.py`.

### Skills are tested like code (RED-GREEN-REFACTOR)

No skill without a failing test first — the superpowers Iron Law, and the
house already owns the instrument: the proving ground.

- **RED**: run the scenario WITHOUT the skill (or with the old version) —
  naked-versus-skilled, same model, same budget. Document the exact
  failure verbatim. A skill for a failure you never observed is bloat.
- **GREEN**: write the minimal skill that changes that observed behavior.
  Nothing for hypothetical cases.
- **REFACTOR**: the agent finds a loophole or relapses under context
  pressure → add the explicit counter, re-run. Compliance is verified by
  behavior (lock tests, proving-ground cases), never by re-reading the
  prose and nodding.

For discipline-carrying rules, prefer the enforcement a machine can run
(a validator, a lock test, an auditor gate) over prose the model must
remember. A rule nobody verifies is decoration.

### Scripts solve, they do not punt

Bundled scripts handle their own errors (default values, clear messages
that name the fix), document their constants (no voodoo numbers), and
print verbose diagnostics on failure so the agent's next action is
obvious. Execute scripts from the prose; read them as reference only when
the algorithm itself is the lesson.

## Workflow

1. **Observe before authoring.** Is the friction you're fixing real (seen at least twice) or imagined? A skill for an imagined problem is bloat. Log the pattern first in your session/observation notes.
2. **Draft with required frontmatter.** Every skill ships with `name`, `version`, `description` (what + when, trigger phrases, third person), `license`, `author` (top level or under `metadata:`). Without triggers, a skill never fires; without license/author, it can't leave this repo.
3. **Progressive disclosure.** `SKILL.md` is the routing layer (see the doctrine above). Depth lives in `references/` loaded on demand. The core file is measured by the gate, not guessed.
4. **Rules need enforcement.** If the skill has rules, it needs a mechanism that checks output against them (an auditor script, a PASS/FAIL gate, a checklist the agent must run before delivery). A rule nobody verifies is decoration.
5. **Timelessness.** Shared skills must not capture current state (dates, session tokens, "today"). State goes in the payload slot or the operator's message, never the skill body.
6. **Validation gate — must pass before commit:**

   ```bash
   python3 scripts/validate_skill.py skills/<skill-name>
   ```

   Exit non-zero or a FAIL line = fix the skill, not the gate. `--all` checks every bundle under `skills/`.
7. **Behavior gate for new doctrine.** A new rule or organ ships with the test that proves the agent (or the toolchain) now behaves differently — lock test, proving-ground case, or auditor fixture, in the same change.
8. **Commit message format:** `feat|fix|docs(skill-name): <what and why>`. One skill change per commit when practical.

## Versioning

- Patch: clarifications, reference fixes, description re-wording, no behavior change.
- Minor: new references, new triggers, relaxed/added non-breaking rules.
- Major: changed doctrine, renamed skill, incompatible activation.

## Sources on record

- obra/superpowers — `skills/writing-skills` (+ `references/discovery.md`,
  `references/bulletproofing.md`): TDD for skills, the description law
  (trigger-first openings, no workflow summaries), form-matches-failure,
  token budgets (the 20,000-byte on-demand SKILL.md ceiling, enforced
  here at 20 KiB with the spine's documented exception).
- anthropics/skills — `skills/skill-creator` and the official authoring
  best practices: progressive disclosure, degrees of freedom, workflows
  with checklists, evaluation-driven iteration.
- agentskills.io specification — frontmatter ceilings and structure.
