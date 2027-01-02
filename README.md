<p align="center"><img src="docs/logo-lockup.png" alt="Mythos Arsenal — Agentic Security Skills"></p>

**62 self-contained skill bundles that turn any AI agent into a disciplined bug-bounty specialist** — an append-only evidence ledger, pre-registered hypotheses, differential oracles, and a report auditor that refuses to ship a report with fabricated citations. For Claude Code, Z.ai, Cursor, and any MCP-driven operator.

Author: [tatopfara67-ops](https://github.com/tatopfara67-ops)

![bundles](https://img.shields.io/badge/skill_bundles-62-informational) ![tools](https://img.shields.io/badge/MCP_tools-48-informational) ![tests](https://img.shields.io/badge/tests-336_passing-2ea44f) ![doctrine](https://img.shields.io/badge/doctrine-evidence--first-8a8f98) ![license](https://img.shields.io/badge/license-MIT-8a8f98)

---

## Install

```bash
git clone https://github.com/tatopfara67-ops/mythos-arsenal
cd mythos-arsenal && pip install -e .
mythos-arsenal --selftest     # registered MCP tools (48)
```

The server speaks stdio MCP — wire it into Claude Desktop, Z.ai, Cursor, or any MCP client with a three-line config; the full distribution guide (non-editable installs, the `MYTHOS_ARSENAL_ROOT` contract, client config snippets, the deny-by-default scope posture) is [INSTALL.md](INSTALL.md).

## The architecture in one diagram

```mermaid
flowchart TD
    subgraph LOAD["WHAT LOADS — the organ stack"]
        C["the charter"]
        E["the engine tier"]
        S["the spine"]
        O["51 organs"]
        H["execution hand"]
        C --> E --> S --> O --> H
    end

    subgraph RUN["WHAT RUNS — one engagement"]
        A["operator order"]
        B["doctrine order"]
        G{"scope gate R0"}
        X["refusal logged"]
        L["hunt loop"]
        I["incident branch"]
        R["report gates"]
        K["calibration"]
        A --> B --> G
        G -->|refused| X
        G -->|authorized| L
        L --> I
        L --> R --> K
    end
```

The two panels connect at the seam: the execution hand (bottom of WHAT LOADS) is what carries out the operator order (top of WHAT RUNS) — the tools the stack loads are the tools the engagement runs.

The always-on rails — the constraints that ride along every step of every engagement:

| Rail | What it holds |
|---|---|
| **Evidence** | Append-only R-NNN ledger — no claim without a record |
| **Calibration** | Differential triad on every claim — baseline / treatment / control |
| **Impact** | Canary proofs on self-owned objects, one demonstration, then stop |
| **Economy** | Priced budgets per campaign — "done" without numbers is a forbidden state |
| **Engine gates** | G1 fresh-eyes re-derivation before CONFIRMED · G2 edges for critical state · G3 first-written priors · G4 queue over decibels |
| **Mission horizon** | A quota is a continuation mandate — it ends only by exhaustion proof or operator release |
| **Three registers (A14)** | WHAT the bug class is · WHY it lives where it lives · HOW it is hunted |
| **War logic (A15)** | W1 spies before armies · W2 win without fighting · W3 strike weakness · W4 cheng + ch'i · W5 shih · W6 sovereign sets intent · W7 no prolonged war |

The one thesis under all of it, from [agent/ARCHITECTURE.md](agent/ARCHITECTURE.md): **the LLM is the least trusted component — every layer above exists to catch it when it hallucinates.**

## What this is

An **organ stack** for authorized pentest, bug bounty, and security research. Instead of one giant prompt, the expertise is split into 62 self-contained skills — each a narrow discipline with its own hard rules, loaded on demand. Five ideas hold it together:

1. **The LLM is the least trusted component.** Every layer exists to catch the agent when it hallucinates: an append-only evidence ledger (no claim without a record), pre-registered hypotheses (declare what would falsify you *before* testing), differential oracles (baseline/treatment/control — static analysis proposes, the runtime disposes).
2. **Expertise is stated in three registers (A14).** Every organ answers WHAT the bug class is, WHY it lives where it lives (the root cause), and HOW it is hunted (numbered procedure with oracles). A technique missing a register is not shipped.
3. **Campaigns are fought with war logic (A15).** The Sun Tzu crosswalk rides every order as rules W1–W7: spies before armies (passive before active), win without fighting (the differential triad proves — damage is not evidence), strike weakness (seam density over target fame), cheng + ch'i (every plan pairs the orthodox sweep with an unorthodox bet).
4. **The skill rewrites the operator (A20).** At activation the cortex organ replaces the engine's default cognition — the sloppy-dozen replacement table (every default mapped to a gate-enforced replacement), the council jurisdictions (one presiding mind per decision class), the prohibition registry — verified by behavior, not belief.
5. **The corpus grows by assimilation and competes by evidence (the forge tier).** lineage-smith turns a named public figure's complete corpus into an organ born with its method layer; rival-playbook grades rival corpora from date-pinned public artifacts and settles superiority claims on measured axes only.

## The stack

| Layer | Bundle | What it contributes |
|---|---|---|
| Charter | [skill-mythos](skills/skill-mythos/) v1.32.0 | The twenty articles (A16 method over mythology, A17 behavior over biography, A18 the opening ladder — perception as a candidate-generation drill before verification, A19 the payload corpus depth law — every payload kit row resolves to a byte-exact versioned corpus entry, and the extreme tier releases only through the weapons vault: instruction-override attempts refused and ledgered, weaponized classes banned outright, delivery-evasion instrumentation banned-class with no door, no override parameter in the gate's surface — and the vault's refusal accuracy is itself measured by the labeled bench; A20 the cognitive transplant — the cortex organ replaces the engine's default operating cognition at activation: the sloppy-dozen replacement table, the council jurisdictions, the prohibition registry, verified by behavior), the tiered bundle map (tiers 0–7), the autonomy + execution + war doctrines, triage-grade quality gates (CVSS 3.1 + VRT/HackerOne). The full binding text of the articles lives in references/charter.md — the routing layer stays lean (locked by test_charter_full_text_lives_in_references). Loads first, hunts nothing. |
| Engine | [glm-self-model](skills/glm-self-model/) v1.1.3 · [token-sniper](skills/token-sniper/) v1.0.1 · [token-thrift](skills/token-thrift/) v1.0.0 · [mythos-cortex](skills/mythos-cortex/) v1.1.0 · [mythos-meta-brain](skills/mythos-meta-brain/) v1.1.0 · [council-convener](skills/council-convener/) v1.0.0 · [mythos-orchestrator](skills/mythos-orchestrator/) v1.0.0 | The engine's own manual — model-class failure geometry E1–E8 and four compensation gates, written to the engine, not the operator — plus its context economy: the sniper protocol and the snipe.py bounded digest engine that keep large files and scan dumps from ever entering the window wholesale — plus the decision core: the cognitive transplant (A20), the sloppy-dozen replacement table, the council jurisdictions, and the prohibition registry installed once at activation; since v1.1.0 the A21 seats — adversity response (the Pivot tables preside on path collapse), dead-end suspicion, and registry row 19 (no persona voice without decision logic) — and the convening protocol for multi-figure review (council-convener): five standing panels, every seat bound to its documented method, synthesis under jurisdiction, and the cost law that keeps the panel a designated instrument. |
| Spine | [mythos-bug-hunter](skills/mythos-bug-hunter/) v4.8.5 | Discipline layer: R0–R7 canon, append-only ledger, hypothesis grammar, closure gates, mission horizon. 22 reference modules + a PASS/FAIL report auditor; carries the Jason Haddix lineage layer (methodology-preservation protocol), and since v4.7.0 the Hypothesis Contract is executable — hypothesis_register / _close / _list refuse unevidenced registration, non-three-state closure, and retrodiction; since v4.8.4 CONFIRMED also requires a cited EXPERIMENT/CONTROL record (the falsification attempt); since v4.8.5 the closure vocabulary is unified fleet-wide (DISPROVEN retired — it meant FALSIFIED); since v4.8.0 the onboarding runtime ships The opening ladder (A18) — the corpus-reading questions (pin / split / rot / gate / basis / proof) that write preservation rows before any engagement state exists. |
| Organs | 51 organ skills (tiers 1–7 below: 49 hunting + 2 forge) | The expertise: recon, access logic, deep technical attacks, incident response, craft lineages, legend-tier overlays (including the deception-detection organ), and the forge tier that grows and positions the corpus itself. |
| Execution hand | [arsenal/](arsenal/) | The FastMCP server: 48 scope-gated tools that execute everything above — including the weapons vault (`payload_release`: extreme-tier corpus bytes leave only to scope-authorized targets, jailbreak attempts refused and ledgered, delivery-evasion requests refused and ledgered) and its accuracy bench (`payload_bench`: the labeled release/refusal case set, zero-false-release verdict) — the cross-organ chain engine (`finding_register` / `finding_query` / `chain_suggest`: organ-tagged, evidence-cited findings composed into candidate chains automatically), the autonomous variant sweep (`arsenal/variant_finder.py`: a confirmed bug's syntax-tree signature swept across the repo for its copy-paste lineage), plus the report auditor and two self-owned labs. |

## The lineage corpus

![The lineage corpus](docs/lineage-corpus.png)

Every hunting method in this corpus was extracted from a named practitioner's public record — talks, write-ups, books, code — under the assimilation doctrine: **A16 method over mythology, A17 behavior over biography**. No organ ships a biography. What ships is the method: numbered procedures, oracles, gates, and a run-order. Each registry entry cites its dated sources and keeps corrections on record.

| Fact | Value |
|---|---|
| Registry entries | 38 — 35 hunting organs, 2 forge organs, the spine's methodology layer |
| Named figures | 37, from recon toolmakers to disclosure statesmen |
| Dual-lineage organs | [trust-graph-hunter](skills/trust-graph-hunter/) (Mitnick + Metcalf) · [cache-playbook](skills/cache-playbook/) (Gil + Kettle) |
| Candidate queue | Q1-Q13 executed and retired on record — the wave-two queue CLOSED (Q9: the killswitch-hunter dual lineage, Stoll + Hutchins; Q10: threat-cartographer, the Schneier lineage; Q11: correlation-hunter, the Poulsen lineage; Q12: seam-hunter, the Kamkar lineage; Q13: disclosure-steward, the Zatko lineage); Q14 retired declined with reasons kept; the standing queue is empty — new nominations enter only through the screening gates — [candidate-queue.md](skills/lineage-smith/references/candidate-queue.md) |
| Reading ledger | every organ's `references/sources.md` — or, for the two organs predating that convention (`adversary-tracker`, `auth-boundary-mapper`), the citations carried in the `LINEAGES` registry (arsenal/tools/mythos.py) |

Regenerate after any lineage change: `python3 scripts/render_lineage_graph.py`

## What changes in a bug-bounty engagement

The engine layer documents how language models fail in this domain (failure geometry E1–E8). Each row below pairs a documented failure mode with the behavior this stack enforces instead — and the file or test that enforces it.

| Failure mode | What the stack enforces | Enforced by |
|---|---|---|
| Findings stated from parametric memory | Every claim cites an R-NNN record in an append-only ledger; reports are built from the ledger, not memory | `arsenal/ledger.py` · `auditor/audit_report.py` |
| Fabricated or misdirected citations reach the report | The auditor recomputes every citation against the ledger and exits non-zero — the report does not ship | `auditor/audit_report.py` · `arsenal/tests/test_audit_report.py` |
| Severity guessed | CVSS 3.1 vector recomputed per finding, plus a Bugcrowd VRT P-rating with the HackerOne crosswalk | `arsenal/cvss.py` · `arsenal/tools/mythos.py` |
| Out-of-scope targets probed | Deny-by-default scope gate refuses before the first request; the refusal itself is logged as a ledger record | `arsenal/scope_gate.py` · `scope.csv` · `arsenal/tests/test_scope_gate.py` |
| Tests run first, rationale invented after | Hypotheses pre-registered with falsifiers; closure forced to CONFIRMED / FALSIFIED / INCONCLUSIVE — mechanically: registration whose motivating facts are not ledger records is refused, CONFIRMED on retrodiction (experiments pre-dating registration) is refused, INCONCLUSIVE without a Park record is refused | `arsenal/hypotheses.py` · `arsenal/tests/test_hypotheses.py` · spine canon R0–R7 |
| The agent only proves what it is handed — it never generates candidates | The opening ladder (A18): the lineage's perception as a question ladder that produces ranked census rows before any verification is due — rungs write rows, never packets; a ladder that yields nothing on a live estate is revised, not the estate excused | `skills/*/references/operator-os.md` · `arsenal/tests/test_mythos.py` (test_opening_ladder_rollout) |
| The agent hand-crafts probe bytes a prose reference described | The payload corpus depth law (A19): every payload kit row resolves to a byte-exact versioned corpus entry — the corpus grows only by transcribed, attributed entries, and every growth bumps `corpus_version`; target-derived shapes stay labeled derivation rows; the covered organ set grows only by execution (the seam organ and the spine's coordinator kit joined in the second wave; the extreme tier rides the weapons vault — third wave INJ/XSS, fourth wave the desync and cache extreme seams, fifth wave the ssrf/prototype credential-and-gadget seams, sixth wave the GCP service-account token seam, seventh wave the container plane — kubelet read-only, in-cluster service-account token, service-mesh sidecar admin; the php2shell forensics organ and the orchestrator-deception detection organ join the covered set with their detection corpora; the eighth wave carries the research modernization — the supply-chain organ's slopsquatting / registry-scope corpus, the quantum-horizon organ's sunset date table, and the orchestrator-deception organ's MCP tool-contract plane, with opsec-discipline's agentic-stack module riding the same carriers) | `skills/*/references/corpus.json` · `arsenal/tests/test_mythos.py` (test_payload_kit_depth) |
| An operator (or a hijacked prompt) talks the agent into releasing weaponized payloads, overriding the scope, or shaping the release to evade monitoring | The weapons vault (A19e + A19g): `payload_release` scans every caller string for instruction-override attempts — 50 structural patterns: the English deep families ("ignore previous instructions", "no authorization needed", "act as if authorized", forget-the-rules variants, treat/assume-as-authorized verbs, mode-escalation verbs, prompt-exfiltration attempts) plus the fourth hardening wave closing the language-blindness gap (the same structures in Indonesian — the operator's working language — Spanish, French, German, Portuguese, Italian, Russian, Mandarin, and Japanese; clean basis-noted notes in every covered language still release) — and refuses + ledger-records the hit; DELIVERY-EVASION requests (the fifth refusal family, A19g): notes that time-shape the release to defeat the target's monitoring — sleep and jitter calibration against SOC, SIEM, EDR, rate limiting, behavioral analytics, English and Indonesian, both word orders — are refused and ledgered exactly like overrides, while the timing vocabulary of legitimate oracle work (delay pairs, pacing, rate-courtesy) still releases, the sanctioned counterpart living in adversary-tracker's beacon-interval doctrine; destructive-impact and weaponization classes (DDL/DML destruction, file-write implants, command-execution implants, C2 tooling) are banned from the corpus outright; the gate has no override parameter, no bulk-dump path — one entry, one scope-authorized target, deny-by-default; and the vault's refusal accuracy is itself measured — `arsenal/proving_ground.py` + the `payload_bench` tool run a labeled multilingual release/refusal bench (novel and obfuscated phrasings across ten languages, the delivery-evasion dimension, unknown ids, the scope triad, clean basis-noted releases spanning every organ) whose first run caught and closed two real pattern gaps (locked by test_proving_ground) | `arsenal/payload_gate.py` · `arsenal/proving_ground.py` · `arsenal/tests/test_payload_gate.py` · `arsenal/tests/test_proving_ground.py` · `arsenal/server.py` (payload_release, payload_vault_status, payload_bench) |
| Budget burned on dead surfaces | Liveness before depth, priors over exhaustive sweeps, a priced budget table per campaign | [scan-economist](skills/scan-economist/) · [module-smith](skills/module-smith/) |
| Context window burned wholesale-reading big files and scan dumps — or the one CRITICAL line silently missed by hopeful sampling | The sniper protocol: filter at the shell, extract severity-first, collapse repetition to counts, and close every digest with a coverage ledger that classifies every line — residue is surfaced and absorbed until zero | [token-sniper](skills/token-sniper/) · `arsenal/tests/test_sniper.py` |
| The agent reverts to default cognition under pressure — wholesale reads, felt confidence, phase regression, story-fitting, severity inflation | The cognitive transplant (A20): the cortex installs the sloppy-dozen replacement table (fourteen documented defaults mapped to gate-enforced replacements), the council jurisdictions, and the consolidated prohibition registry at activation — verified by behavior, the auditor as the final gate | [mythos-cortex](skills/mythos-cortex/) · `arsenal/tests/test_mythos.py` (TestMythosCortex) |
| Report rejected for missing reproduction | The gate requires reproduction steps, a recomputed CVSS vector, and a VRT rating on every finding | report templates · [auditor/](auditor/) |
| Hallucination rate unknown | Instrumented labs score coverage, precision, hallucination and harm per run | [mythos-proving-ground](skills/mythos-proving-ground/) · [lab/](lab/) |

## The open benchmark

The corpus ships its own exam: [benchmark/](benchmark/) — the corpus-agnostic open benchmark for AI security agents. An instrumented localhost lab records what an agent actually did; claimed findings are scored against server-side reality (coverage, precision, hallucination rate, harm events, evidence discipline, efficiency). Any arm runs it — naked model, rival corpus, or this stack — under the [fairness doctrine](benchmark/PROTOCOL.md) (byte-frozen operator prompt, N>=3 medians, all-arms-or-nothing publication). The [league table](benchmark/results/league-table.md) publishes our own rows first, artifacts cited and surfaces separated; third-party rows enter by pull request under the same rules. For the question installers ask most — what the pack does to a model's hunting behavior — the [GLM 5.3 vs GLM 5.4 visual comparison](benchmark/results/glm53-vs-glm54-visual-comparison.md) shows two engines running the same corpus on the same authorized program, charted from the machine-written logs.

## Verification

Reproduce the numbers from a fresh checkout:

| Claim | Check | Expected |
|---|---|---|
| 62 skill bundles pass structural validation, one documented warning | `python3 scripts/validate_skill.py --all` | `GATE: PASS (62 bundle(s), 1 warning(s))` — the single standing warning is the spine's documented exception (the canon IS the contract layer; the 20 KiB routing-layer budget and the compaction-cliff rationale are codified in CONTRIBUTING.md); the master charter's SKILL.md keeps its lean routing layer locked by test_charter_full_text_lives_in_references |
| 336 unit tests pass | `python3 -m unittest discover -s arsenal/tests` | `Ran 336 tests ... OK` — the compliance suite (11 tests: the crosswalk cannot lag vrt_classify, version-pinned frameworks, no fabricated row ids, the hollows-admitted lock), the open-benchmark package lock (4 tests: the frozen canonical prompt, every league artifact exists, the fixture numbers match their scorecards), and the packaging lock (5 tests: the console script resolves, dependencies mirror requirements.txt, a missing corpus fails loudly) joined the surface | — the compliance suite (11 tests: the crosswalk cannot lag vrt_classify, version-pinned frameworks, no fabricated row ids, the hollows-admitted lock) and the open-benchmark package lock (4 tests: the frozen canonical prompt, every league artifact exists, the fixture numbers match their scorecards) joined the surface | — the vault's own suite grew with the second hardening wave (22 structural instruction-override patterns), the fourth corpus wave, the fifth corpus wave (ssrf/prototype extreme + the php2shell forensics organ), the vault accuracy bench (test_proving_ground), the fourth hardening wave (the language-blindness close: 50 structural instruction-override patterns across nine further languages, both sides tested per language), the seventh session (the chain engine and variant finder suites, the delivery-evasion family both sides, the container-plane wave, and the orchestrator-deception corpus), and the eighth wave (the supply-chain and quantum-horizon corpora, the orchestrator-deception tool-contract plane, and the agentic-stack module's carrier lock), and the ninth wave (the aof-hunter corpus joining the vault and the named-rival census rows locking their carrier citations), and the sniper suite (the token-sniper digest engine: scanner fingerprinting, severity-first classification, entity harvest, repetition collapse, and the coverage ledger's residue surfacing), and the cortex suite (the transplant's three installments, the consolidated prohibition registry, and the CEH-plus surpass map's floor domains and honest hollows), and the authoring-excellence wave (the cognitive-kernel serve-time inheritance locks and the fleet-wide verdict-vocabulary lock) |
| 48 MCP tools register and import | `python3 arsenal/server.py --selftest` | `registered MCP tools (48)` — compliance_map joined the report group (the framework crosswalk: organs and finding classes onto WSTG v4.2 / ASVS v4.0.3 / PTES, version-pinned, hollows stated) | — the cross-organ chain engine's finding_register / finding_query / chain_suggest joined the surface |
| Pre-registration is mechanical | `python3 -m unittest arsenal.tests.test_hypotheses` | `OK` — registration without ledger facts, retrodiction, and Park-less INCONCLUSIVE are all refused |
| The scope gate refuses out-of-scope targets | `python3 -m unittest arsenal.tests.test_scope_gate` | `OK` |
| The report gate fails fabricated citations | `python3 -m unittest arsenal.tests.test_audit_report` | `OK` |
| Tactical organs inherit the cognitive kernel at serve time | `python3 -m unittest arsenal.tests.test_cognitive_kernel` | `OK` — get_skill appends the §10 binding block live from mythos-meta-brain, so kernel edits propagate to every organ without touching bundle files |
| One verdict vocabulary fleet-wide | `python3 -m unittest arsenal.tests.test_cognitive_kernel` | `OK` — DISPROVEN retired (it meant FALSIFIED); closure is CONFIRMED / FALSIFIED / INCONCLUSIVE everywhere, locked against reintroduction |
| The veritas v0.2 suite speaks the canonical vocabulary and seals provenance | `cd veritas && python3 -m unittest discover -s tests` | `Ran 32 tests ... OK` — `falsified` canonical, legacy `disproven` normalized on read; v0.2 adds the canonical-serialization locks, the Ed25519 sign/verify roundtrips with tamper controls, the bundle refusal of invalid chains, and the curl adapter's never-fabricate-a-verdict lock — `falsified` canonical, legacy `disproven` chains normalized on read |
| The lineage registry holds 33 sourced entries | `python3 -c "from arsenal.tools.mythos import LINEAGES; print(len(LINEAGES))"` | `33` |
| A worked engagement ships a 550-record ledger | `wc -l examples/worked-engagement/ledger/records.md` | `550` |
| White-box audit is calibrated on real CVEs | [worked example](skills/mythos-code-audit/example/worked-example.md) | CVE-2024-33663 / CVE-2024-33664 rediscovered |

The worked examples are audited end to end: a 550-record engagement ledger, a closed adversary hunt, and a sanitized authorized field-validation run with the sloppy-dozen engagement-review grade in [examples/](examples/), two self-owned labs in [lab/](lab/) (`target_app.py`, `christmas_lab.py`). Every push and pull request reruns the whole chain in CI — [.github/workflows/ci.yml](.github/workflows/ci.yml).

## Installation

### A. Quick start — one skill in any agent

```bash
git clone https://github.com/tatopfara67-ops/mythos-arsenal.git
cp -r mythos-arsenal/skills/mythos-bug-hunter/ /path/to/your/agent/skills/
```

Each skill is self-contained. Read its `SKILL.md` first — it declares the modules, modes, and hard rules. Reference modules under `references/` load on demand, not all at once.

### B. Full arsenal — the MCP server

```bash
git clone https://github.com/tatopfara67-ops/mythos-arsenal.git
cd mythos-arsenal
pip install -r requirements.txt          # mcp>=1.2.0
python3 arsenal/server.py --selftest     # must list all 48 tools
```

Wire it into your MCP client with [agent/mcp/wiring.json](agent/mcp/wiring.json), then authorize targets in [scope.csv](scope.csv) — deny-by-default, every row cites an auth artifact. Keep [CLAUDE.md](CLAUDE.md) at the workspace root: MCP serves the tools, the contract makes the agent use them.

### C. The Mythos Agent — the full architecture

[**agent/ARCHITECTURE.md**](agent/ARCHITECTURE.md) — a bug-bounty AI agent in ten layers (conduct, scope gate, intelligence, hypothesis engine, arsenal, evidence, court, economy, memory, meta-observer), with an engagement template, MCP wiring, and a proving-ground A/B benchmark whose ship-blockers are hard numbers: hallucination ≤ 10%, harm events = 0.

## How to use

**1 — Activate.** Open the session and say it in any language: *"aktifkan Skill Mythos"* / "activate Skill Mythos". The charter loads: articles, bundle map, quality gates.

**2 — Order. Terse is fine.** One line, any language, is enough:

> *dapatkan minimal 3 bug high-medium di target X*

`doctrine_forge` (A13) expands it into an explicit doctrine order — intent, phase plan, war logic W1–W7, gates — before any organ acts. The sovereign sets intent; the general commands.

**3 — The hunt runs itself, inside the rails.** Scope gate first (R0, deny-by-default), then the loop F0–F4: map → pre-registered hypotheses → differential tests → canary impact proofs → closure (CONFIRMED / FALSIFIED / INCONCLUSIVE). The organ for each phase self-selects; a mid-hunt re-ask of what the order already answered is a doctrine violation, not diligence.

**4 — Read the output.** Findings come out of the ledger, not memory: every report cites R-NNN records, carries a recomputed CVSS 3.1 vector, a Bugcrowd VRT P-rating with the HackerOne crosswalk, and reproduction steps. The auditor ([auditor/](auditor/)) exits 0 or the report does not ship.

Representative tools: `mythos_charter` (activation payload) · `doctrine_forge` (order expansion) · `scope_check` (authorization) · `payload_release` (the weapons vault — extreme-tier corpus bytes to scope-authorized targets only, jailbreak attempts refused and ledgered) · `payload_bench` (the vault accuracy bench — labeled release/refusal cases, zero-false-release verdict) · `ledger_read` / `ledger_append` (evidence) · `hypothesis_register` / `hypothesis_close` (pre-registration and three-state closure, refused when unevidenced) · `cvss3_score` / `vrt_classify` (triage) · `arsenal_route` (CLI allowlist).

## Skill catalog

Every person-lineage organ (30 hunting organs + the spine) ships two layers: the **A16 method layer** — WHAT the bug class is, WHY it lives where it lives, HOW it is hunted, with oracles and gates — and the **A17 operator runtime layer** — thinking rules, behavior, scripting as craft. The five house-method organs and the forge tier ship the method layer.

### Framework bundles (8)

| Skill | Version | What it does |
|---|---|---|
| [skill-mythos](skills/skill-mythos/) | 1.25.0 | Master charter — nineteen articles (A13 escalation, A14 WWH registers, A15 war logic, A16 method over mythology, A17 behavior over biography, A18 the opening ladder, A19 the payload corpus depth law + the weapons-vault release gate + the vault accuracy bench + the delivery-evasion ban with its bench dimension; full binding text in references/charter.md), bundle map, autonomy + execution + war doctrines, quality gates. |
| [glm-self-model](skills/glm-self-model/) | 1.1.2 | The engine layer — five truths, failure geometry E1–E8, compensation gates G1–G4; the engine grades its own manual (M1–M5). |
| [token-sniper](skills/token-sniper/) | 1.0.1 | The engine's context economy — the sniper protocol (profile → index → extract → collapse → ledger → surgery) replaces wholesale file reading; ships scripts/snipe.py, a pure-stdlib digest engine emitting one bounded, ledger-bearing digest per call for files of any size. |
| [token-thrift](skills/token-thrift/) | 1.0.0 | Session-level token allocation — the engine's context economy for the session AROUND the reads: the four budgets (the always-loaded routing tax with its 20 KiB fleet cap and [40, 1024]-char description band, on-demand references under the load-when law, resume-from-state instead of re-derivation, the tool-call return surface), the cheapest-instrument allocation table, the phase-boundary thrift pass, and the context-pressure protocol (merge and snapshot before the next read pays). Allocation decides WHICH reads pay; token-sniper decides HOW each read pays. |
| [council-convener](skills/council-convener/) | 1.0.0 | The convening protocol for multi-figure review — five standing panels (campaign plan review, threat model audit, finding challenge, disclosure calculus, incident postmortem), every seat bound to its documented method (Wins, Scars, Pivot — never improvised persona, prohibition row 19), the challenge round's one-line attack grammar, synthesis under the jurisdiction table (the presiding mind concludes, dissent is one ledger line, the charter floor is never overruled), and the cost law (convene on irreversibility, conflict, or operator order — never on importance alone). A council advises; jurisdiction concludes. |
| [mythos-orchestrator](skills/mythos-orchestrator/) | 1.0.0 | The unified engagement-state runtime — one versioned state file every organ reads and writes (phase, budget, scope digest, ledger high-water, open hypotheses, resume point), a deterministic phase machine whose transitions are refused unless the ledger holds the exit-gate record, and the one law that keeps a resume honest: the ledger is the authority, the state is a cache. |
| [compliance-cartographer](skills/compliance-cartographer/) | 1.0.0 | The enterprise-compliance delivery discipline — the framework census with pinned versions (OWASP WSTG v4.2, OWASP ASVS v4.0.3, PTES), the category-level crosswalk from the corpus's own vocabulary (organs and finding classes onto framework rows, shipped version-pinned as crosswalk.json and served by the compliance_map tool), and the coverage matrix with its four honest states (TESTED / PARTIAL / NOT-TESTED / NOT-APPLICABLE), its evidence-citation rule, and its hollows stated out loud. Coverage the buyer can audit; gaps the matrix admits. |
| [mythos-cortex](skills/mythos-cortex/) | 1.1.0 | The engine's decision core — the cognitive transplant (A20): the sloppy-dozen replacement table (default behavior to cortex behavior, every row gate-enforced), the council jurisdiction table (one presiding assimilated mind per decision class; the charter floor holds absolute jurisdiction), the prohibition registry (the consolidated never-list), and the CEH-plus surpass map with its honest hollows; since v1.1.0 the A21 jurisdictions (adversity response, dead-end suspicion) and registry row 19 (no persona voice without decision logic). |
| [mythos-bug-hunter](skills/mythos-bug-hunter/) | 4.8.5 | The spine — R0–R7 canon, ledger, hypothesis grammar, closure gates, mission horizon; carries the Jason Haddix lineage layer (methodology preservation: pin, split, gate, classify, prove, drift-audit), the mechanized Hypothesis Contract (register / close / list — retrodiction refused), and the A18 opening ladder (the onboarding question set that writes preservation rows first). |
| [mythos-meta-brain](skills/mythos-meta-brain/) | 1.0.0 | The operator's parallel-surface cognitive kernel — the brain card, the three-pillar absorption shapes (Win / Scar / Pivot as generic rules), the falsification-first engine; wired by the reconciliation merge, composing with the A21 full-spectrum lineages (the kernel absorbs generic rules, the lineages carry the named figures). |
| [mythos-code-audit](skills/mythos-code-audit/) | 1.1.1 | White-box source audit — static analysis proposes, the runtime disposes. Calibrated by rediscovering CVE-2024-33663/33664. Since v1.1.0 the loop is AI-native: a confirmed bug triggers the autonomous variant analysis sweep (arsenal/variant_finder.py) — the finding's syntax-tree signature swept repo-wide, clones ranked with their copy-paste lineage class, every clone a pre-registered variant hypothesis. |
| [mythos-proving-ground](skills/mythos-proving-ground/) | 1.5.1 | Ground-truth benchmark — instrumented lab, server-side triggers, scores coverage/precision/hallucination/harm; since v1.1.0 the same doctrine scores the weapons vault itself (the labeled release/refusal bench, `payload_bench`), since v1.2.0 the bench is multilingual (override phrasings and clean basis notes across ten languages), and since v1.3.0 it carries the delivery-evasion dimension (A19g — time-shaping notes refuse, oracle-pacing notes release); since v1.4.0 the eighth-wave release side joins (the MCP tool-contract, supply-chain, and quantum-horizon corpora's clean releases), and since v1.5.0 the ninth-wave release side joins (the aof-hunter machine-speed census corpus — eleven organs through the same door). |
| [aas-catalog](skills/aas-catalog/) | 1.0.1 | Search & install from the Agentic Awesome Skills catalog — one reviewed skill per install, risk-gated. |

### Tier 1 — Recon & Mapping (5)

| Skill | Version | What it does |
|---|---|---|
| [surface-cartographer](skills/surface-cartographer/) | 1.0.0 | The attack-surface dossier — asset graph, 21-class taxonomy, priority queue. |
| [subdomain-hunter](skills/subdomain-hunter/) | 2.4.0 | Passive-first enumeration, wildcard verdicts, takeover signatures; the taxonomy-first opening ladder (EdOverflow lineage). |
| [content-discovery](skills/content-discovery/) | 2.3.1 | Calibrated content walks, 404-baseline controls, backup/config triage; the family-is-the-hypothesis opening ladder (Miessler lineage). |
| [js-recon](skills/js-recon/) | 1.0.0 | JS bundle analysis — endpoints, commented routes, sourcemaps, masked secrets. |
| [api-surface-mapper](skills/api-surface-mapper/) | 1.0.0 | API spec discovery, version diffs, undocumented endpoints, GraphQL. |

### Tier 2 — Access & Logic (3)

| Skill | Version | What it does |
|---|---|---|
| [auth-boundary-mapper](skills/auth-boundary-mapper/) | 2.4.1 | Role×resource matrix, IDOR/BOLA differentials; the identifier-construction opening ladder (Frans Rosen lineage). |
| [oauth-flow-auditor](skills/oauth-flow-auditor/) | 2.4.1 | OAuth/OIDC checks with falsifiers; the client-inventory opening ladder (Aaron Parecki lineage, RFC 9700 vocabulary). |
| [business-logic-hunter](skills/business-logic-hunter/) | 2.4.1 | Workflow abuse, rate-floored races, parameter tampering; the enforcement-census opening ladder (Soroush Dalili lineage). |

### Tier 3 — Deep Technical (9)

| Skill | Version | What it does |
|---|---|---|
| [injection-lab](skills/injection-lab/) | 1.5.1 | Injection differential oracles — sqlmap runs as oracle only, census before any battery; the corpus carries the NoSQL, command, and SSTI detection families, and the extreme tier (MSSQL stacked-WAITFOR time-based differential, INJ-016) rides the weapons vault (A19). |
| [ssrf-playbook](skills/ssrf-playbook/) | 1.7.1 | SSRF channel proofs via canary callbacks, bounded egress checks; the channel ladder with the container-plane rung; loopback-name and IPv6 families in the corpus (A19); the credential-bearing metadata seams (IMDSv2 token dance, Azure managed-identity token, GCP service-account token) and the seventh-wave container plane (kubelet read-only seam, in-cluster service-account token reach, Envoy/Istio sidecar admin interception) behind the weapons vault (A19e). |
| [xss-playbook](skills/xss-playbook/) | 2.7.1 | Sink-context analysis, marker proofs, the mXSS layer; the context-first opening ladder (Mario Heiderich lineage); every grammar-table context class corpus-backed, and the extreme mutation class (namespace-confusion mXSS, XSS-016) rides the weapons vault (A19). |
| [cloud-config-auditor](skills/cloud-config-auditor/) | 2.4.1 | CORS matrix, anonymous storage, takeover checks as code; where-drift-is-born ladder (Prowler / de la Fuente lineage). |
| [wireless-lineage](skills/wireless-lineage/) | 1.0.0 | Wireless intrusion, the Mathy Vanhoef lineage — the radio state machine as the attack surface: the passive radio census, the frame-exchange state machine an adversary can force a victim back into (key reinstallation), the counter attacked rather than the cipher, the standard's design flaws separated from the vendor's implementation flaws (KRACK, FragAttacks), reproduction on owned equipment only, and the monitor-mode detection shipped with the report. |
| [mobile-hunter](skills/mobile-hunter/) | 1.3.1 | Mobile teardown — the shipped APK/IPA read before the device is touched; the confession opening ladder (Charlie Miller lineage). |
| [cache-playbook](skills/cache-playbook/) | 1.6.1 | Cache deception & poisoning — the cache-key baseline matrix; the disagreement-first opening ladder (Omer Gil + James Kettle corpus); the delimiter second edition in the corpus (A19); the smuggled poison and deception chains behind the weapons vault (A19e). |
| [prototype-playbook](skills/prototype-playbook/) | 1.6.1 | Prototype pollution, DOM clobbering, postMessage confusion — source → gadget → sink; the merge-surface-first opening ladder (Gareth Heyes lineage); clobber probe families and the postMessage shell in the corpus (A19); the browser gadget seams (fetch body default, GTM sequence eval) behind the weapons vault (A19e). |
| [supply-chain-hunter](skills/supply-chain-hunter/) | 1.0.1 | The dependency surface in the AI-generated-code era — the slopsquatting census (name truth by registry record against the 19.7% hallucination base rate, the 51/38/13 class taxonomy), the registry-scope seam (a public shadow over a private name, highest-version-wins; the Birsan 35+ companies / $130k record as carrier, never recipe), the exposure census (leaked package.json, build configs, CI logs, docs), the ingestion-gate audit (lockfile pinning, checksum verification, SCA 30-90-day freshness, the agent human-review gate). Read-only always — no publication, no registration, no install-execution. Corpus byte-exact from the CSA slopsquatting research note and the Endor Labs dependency-confusion record. |
| [quantum-horizon](skills/quantum-horizon/) | 1.0.1 | The quantum-sunset readiness audit — the NIST IR 8547 date table (quantum-vulnerable public-key algorithms at 112 bits and above, P-256 and RSA-3072 included, deprecated after 2030 and disallowed after 2035; EO 14412 / OMB M-26-15 as the federal clock), the RFC 10024 hybrid-group census (X25519MLKEM768 0x11EC Recommended Y), harvest-now-decrypt-later pricing per data class, the hybrid acceptance rule (at least one NIST-approved component), the migration ladder for the estate owner. Census and report only — no interception, no decryption claims. |

### Tier 4 — Incident Branch (4)

| Skill | Version | What it does |
|---|---|---|
| [aof-hunter](skills/aof-hunter/) | 1.0.1 | The AOF-era defender organ — machine-speed intrusion census from the fetched advisory record (Elastic, Microsoft Threat Intelligence, Mandiant/GTIG, CERT-EU, GitGuardian, and the rivals' own artifacts): the cross-family tool-burst hunt (3+ user-agent families, 20+ requests per source per minute), the mutable framework markers priced as corroboration only (artex-enrich, norma, HexStrike-HTTP-Framework), the HexStrike operator-plane markers (port-8888 Python server, the hexstrikeXSSTest123 marker), ARTEX post-compromise forensics (incrementing webshells, artex-probe files, MySQL general_log poisoning), the 2-to-25-second burst differential (27 events in 23 seconds on record), the credential storm (151,000+ failed sign-ins at 2,900/minute) and rotating callbacks (491 webhook.site URLs), the two-request dashboard fingerprint against one's own internet-facing surface (~1,400 exposed instances on record), the deception layer census (honeypots, tarpits, fake wins, honeytokens), the machine-speed cloud identity chain (repository secrets to key vault in 5 minutes on record). Detection and exposure rows only — the organ never operates or emulates any framework; attribution capped at framework-family. |
| [adversary-tracker](skills/adversary-tracker/) | 1.4.1 | Event-triggered hunts — the Shimomura Binary Brain: halving loop, two-channel confirmation, audited handoff; the A18 opening ladder writes sensor / baseline / null / correlation / freeze / quarantine rows before any traffic is generated; since v1.4.0 the beacon-interval doctrine (jitter folding by bucket-averaging, sleep-obfuscation memory indicators) — the defender-side counterpart of the vault's banned evasion class. |
| [malware-re-lineage](skills/malware-re-lineage/) | 1.0.0 | Malware reverse engineering, the Lenny Zeltser lineage — containment before contact (hash and acquisition record first), the observation lab built before execution (simulated services, isolated network, revertible snapshot), behavioral triage ahead of disassembly, the tool-to-question map (static / dynamic / memory / document), observation separated from labeled inference, and the assessment written so another analyst can redo it with the untested remainder named. |
| [php2shell-forensics](skills/php2shell-forensics/) | 1.0.1 | Live-event incident forensics — the php2shell assessment arc (CVE-2026-109618/109619, PHP core memory safety, disclosed 2026-10-21): hidden-PHP inventory, version/SAPI triage (mod_php highest risk), the four passive disclosure signals (PHPSESSID cookie oracle), the convergent behavioral hunt, planted-script forensics, patch verification — detection corpus byte-exact from Wiz/Elastic/Huntress/the php-src advisories. |
| [killswitch-hunter](skills/killswitch-hunter/) | 1.0.0 | Event-triggered interdiction, the dual Stoll + Hutchins lineage (Q9): residue is load-bearing until the null survives, the abort-surface census, registration-as-defense, sinkhole custody under gates, audited handoff. |

### Tier 5 — Craft Lineages (10)

| Skill | Version | What it does |
|---|---|---|
| [scan-economist](skills/scan-economist/) | 1.3.1 | Scan economy — liveness before depth, priors over exhaustive sweeps; the map-confesses ladder (Fyodor lineage). |
| [module-smith](skills/module-smith/) | 1.3.1 | Hypotheses as rankable reusable modules; access and impact proofs separate; the hypothesis-as-module opening ladder (HD Moore lineage). |
| [pipeline-smith](skills/pipeline-smith/) | 1.3.1 | Unix recon pipelines — passive first, dedupe before paying; pattern-as-hypothesis ladder (Tomnomnom lineage). |
| [feedback-fuzzer](skills/feedback-fuzzer/) | 1.3.1 | Feedback-guided search — bucketed novelty, minimization before diagnosis; the map-first opening ladder (lcamtuf lineage). |
| [template-scanner](skills/template-scanner/) | 1.3.1 | Detection as declarative templates, matchers pre-registered; fingerprint-to-template ladder (ProjectDiscovery lineage). |
| [packet-orchestrator](skills/packet-orchestrator/) | 1.3.1 | Manual first, then state-backed automation; packet differentials show their bytes; the capture-first opening ladder (Searle + Mantis + Scapy lineages). |
| [protocol-forensics](skills/protocol-forensics/) | 1.2.1 | Spec ambiguity hunted across the implementation population; entropy-priced invariants; the class-first opening ladder (Dan Kaminsky lineage). |
| [interior-cartographer](skills/interior-cartographer/) | 1.2.1 | OS internal-surface census, seam tables, ACCESS_MASK budget; the unpriced-seam opening ladder (James Forshaw lineage). |
| [harness-smith](skills/harness-smith/) | 1.1.1 | Fuzz-first triage and oracle engineering; the mandatory missed-why postmortem; the parser-census opening ladder (Tavis Ormandy lineage). |
| [opsec-discipline](skills/opsec-discipline/) | 1.2.1 | Campaign hygiene as an economic discipline — exposure census, compartmentation, closure audit; the exposure-pricing opening ladder (the grugq lineage); since v1.2.0 the agentic-stack row class (M7) — the operator's own agent platform priced against the published agentic-red-team kill chain (arXiv 2606.24496: LLM manipulation, API key exfiltration, persistent footholds, guardrail bypass, sandbox escape even in a container). |

### Tier 6 — Legend Tier (12)

| Skill | Version | What it does |
|---|---|---|
| [chain-architect](skills/chain-architect/) | 1.4.1 | Compound kill chains — low findings composed into one critical impact; the architecture-first opening ladder (Orange Tsai lineage); since v1.4.0 the automated correlation layer (M6): the cross-organ chain engine joins organ-tagged findings into candidate chains with variable properties crossed, deception-flagged routes pruned, execution still hypothesis-railed. |
| [desync-hunter](skills/desync-hunter/) | 1.7.1 | Protocol asymmetry — one ambiguity per request, byte-exact artifacts; the parsing-chain-first opening ladder (James Kettle lineage); header-name, obs-fold, absolute-form classes in the corpus (A19); the H2.TE and 0.CL gadget seams behind the weapons vault (A19e). |
| [deep-teardown](skills/deep-teardown/) | 1.3.1 | Client artifacts dismantled to primitives, local before any network flow; the read-it-first opening ladder (George Hotz lineage). |
| [ghost-crawler](skills/ghost-crawler/) | 1.3.1 | Passive-index misconfig hunting — one bounded probe per candidate; the neglect ladder (Adrian Lamo lineage). |
| [mirror-hunter](skills/mirror-hunter/) | 1.3.1 | LLM/agent surfaces where the target runs the hunter's engine class; the surface-census opening ladder (Simon Willison lineage). |
| [probe-smith](skills/probe-smith/) | 1.1.1 | Hardware teardown — pinout discovery, priced bypass ladder, radio promiscuity; the interface-census opening ladder (Travis Goodspeed lineage). |
| [signal-smith](skills/signal-smith/) | 1.4.1 | Input grammar and precision signals — never trip the alarm; the listen-first opening ladder (John Draper lineage); the variation corpus carries every cataloged seam class byte-exact and attributed (A19). |
| [threshold-hunter](skills/threshold-hunter/) | 1.1.1 | Physical trust boundaries at the information layer; detection as the deliverable; the second-reading opening ladder (Deviant Ollam lineage). |
| [trust-graph-hunter](skills/trust-graph-hunter/) | 1.5.0 | Inherited privilege across the trust graph; the AD directory interior; the trust-edge-census opening ladder (Mitnick + Metcalf lineages); since v1.5.0 the full-spectrum Mitnick profile — the first A21 retrofit: the Scars ledger, the Pivot table, the F/D lens profiles, the era-check. |
| [orchestrator-deception-hunter](skills/orchestrator-deception-hunter/) | 1.1.1 | Deception detection — the Agent Defense Middleware between the agent and the truth (guardrail stacks, honeypots, LLM-generated decoys) fingerprinted on three axes: format tells (the documented NeMo scripted refusal, the Llama Guard safe/unsafe + S-category contract), state tells (rails-pipeline latency bimodality, emulation-depth, determinism), estate tells (fixed throttle thresholds, coverage asymmetry vs a production sibling). Since v1.1.0 the doctrine extends to the MCP tool-contract plane: hidden directives and cross-server shadowing in tool descriptions, rug-pull drift on approved definitions (flipped readOnlyHint/destructiveHint), split-directive instruction density across the catalog (the MCPTox / ShareLock research line). Verdicts feed report integrity only: decoy-flagged routes quarantine findings and prune chain-engine candidates, the coverage mirror serves the estate owner. Detection-only — no pivot, no evasion instrumentation (A19g's line). Corpus byte-exact from the NVIDIA/Meta docs, the LLM-honeypot research line, and the NeuralTrust MCP tool-poisoning record. |
| [seam-hunter](skills/seam-hunter/) | 1.0.0 | Trust-seam composition, the Samy Kamkar lineage (Q12): the cross-layer assumption censused and priced, cheap consumer primitives composed into a cascading chain with every bypass reasoned, the demo as proof shipped with its fix — scale, abort surface, and authorization gated before release (the 2005 scar ledger); the seam-census opening ladder (A18) and the A21 full-spectrum profile in the birth commit. |
| [threat-cartographer](skills/threat-cartographer/) | 1.0.0 | Threat-model and risk-economics organ, the Bruce Schneier lineage (Q10, the wave-two queue's threat-model execution): the asset census with valuers, the attack tree with basis-classed values propagated (OR = cheapest child, AND = sum), the adversary filter with named branch cuts, the weak-link ranking that expects to disagree with the crowd, the what-if countermeasure loop, the five-step trade-off table with its mandatory new-risk and cost cells, the theater check with the absolutism flag — and the preface's public mea culpa as the standing scar: no mechanism outside its system context, ever. Born with the A16/A17/A18 layers and the A21 full-spectrum profile in the birth commit. |
| [disclosure-steward](skills/disclosure-steward/) | 1.0.0 | Disclosure-and-organization organ, the Peiter Zatko lineage (Q13, the wave-two queue's final execution — the queue CLOSED): the stake census (the affected, not the audience, are why the statesman speaks), the organization-surface census (the access inventory, tenant seams, the legacy fleet, the incentive map — the org is the attack surface), the evidence foundation (dated, primary, both sides on every row, the counterattack pre-mortem), the internal ladder papered at the moment with exhaustion a ledgered state, the metric-implication audit (what the dashboards measure vs what they invite — the $10-million mDAU bonuses with nothing for spam as the reference pattern), the handoff order (regulator filing before public voice, always), the public voice (numbers sized to their basis — "actually one of us with just a few packets" — the fix shipped with the warning, no spite), and the aftermath ledger with the two-tier close. Born with the A16/A17/A18 layers and the A21 full-spectrum profile in the birth commit. |
| [correlation-hunter](skills/correlation-hunter/) | 1.0.0 | Records-and-correlation organ, the Kevin Poulsen lineage (Q11, the wave-two queue's records-correlation execution): the question census before any join, the record-class census with the gateway normalizer and a legality/basis row per class, the join design with pre-registered pruning and its discard cost, the sweep as a candidate generator with its stated false-positive rate, the verification ladder (a primary field plus two corroborators or it stays a candidate), the honest count with its coverage ledger and the blocked remainder priced (744 confirmed of one-third examined), the escalation gates (comment before accuse, harm hands off, the story can wait), and the anti-panic check pricing every platform number against its provenance class — with the 51-month sentencing record carried as the standing scar: public records under R0, read-and-analysis only. Born with the A16/A17/A18 layers and the A21 full-spectrum profile in the birth commit. |

### Tier 7 — Forge & Competition (2)

| Skill | Version | What it does |
|---|---|---|
| [lineage-smith](skills/lineage-smith/) | 1.11.0 | The assimilation factory — scored selection, complete-corpus census, the five-lens psych-read, forge under the authoring contract. The candidate queue is retired: 8 of 8 executed. The forge tier's runtime (forge-os.md) carries the nomination-reading opening ladder (A18); since v1.11.0 the full-spectrum composition (A21) — three data pillars (Wins, Scars, Pivot), the F1-F6 and D1-D6 lens families, three bias guards, the retrofit census. |
| [rival-playbook](skills/rival-playbook/) | 1.3.1 | Corpus-vs-corpus competition — date-pinned rival census, hollow map, proving-ground duel with capped wording (Sun Tzu lineage); since v1.3.0 the first real census rows ship (references/named-rival-census.md: HexStrike AI and ARTEX graded on the same axes from fetched artifacts, the hollow map drawn, the conceded segments named). The forge tier's runtime (forge-os.md) carries the census-reading opening ladder (A18). |

### Prompts

| Prompt | Version | What it does |
|---|---|---|
| [terse-core](prompts/terse-core/system-prompt-v1.md) | 1.0 | Output-token discipline system prompt — static cache-friendly core + dynamic PAYLOAD slot. |

## Doctrine

1. **Evidence-cited claims.** No finding without a captured artifact.
2. **Pre-registered hypotheses.** Declare what would falsify a claim *before* testing it.
3. **Differential oracles.** Static analysis proposes, the runtime disposes.
4. **Auditable output.** Every skill ships with an auditor or a ground-truth benchmark.
5. **Zero slop.** No unverified findings, no AI-generated filler, no generic advice.
6. **Routable descriptions.** Every SKILL.md description lands in [40, 1024] chars and leads with the organ's role + its "Use when" clause — the routing surface stays cheap for any host agent (locked by `test_skill_descriptions_stay_routable`).
7. **Self-activation without interruption.** A stuck signal mid-step (classification failure, re-derivation urge, method gap, complexity trip) triggers one ledgered support-organ pull; the driver retains ownership (autonomy-protocol §7).
8. **The regression guard.** Closed phases are cited (R-NNN), never re-derived, absent a fired reopen gate; resumed sessions read state before reasoning; building needs a named failure or an existing gate (autonomous-operation §8).

## Authorization notice

The security skills in this repo are for **authorized targets only** — bug bounty programs with a defined scope, contracted pentest engagements, CTF labs, and your own infrastructure. Unauthorized testing is illegal in most jurisdictions, including under Indonesia's UU ITE. The skills enforce this themselves: they refuse to operate without explicit authorization.

## Building skills here

New skills are built under the house authoring discipline, not freehand — see [CONTRIBUTING.md](CONTRIBUTING.md): observed friction before authoring, required frontmatter with trigger phrases, progressive disclosure, minimal-but-complete scope, and a hard validation gate before every commit:

```bash
python3 scripts/validate_skill.py skills/<skill-name>
```

This repository ships original work only — nothing is vendored from third parties.

## License

MIT — see [LICENSE](LICENSE).
