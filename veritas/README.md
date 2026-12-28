# Mythos Veritas

> **The anti-hallucination standard for AI-assisted security testing.**
> Structure check. Digest seal. Falsification gate. **CONFIRMED without proof does not ship.**

**Ringkasan (ID):** Standar terbuka untuk rantai bukti yang dapat diverifikasi pada temuan keamanan yang dihasilkan AI. Veritas memeriksa struktur rantai, memverifikasi segel SHA-256 setiap artefak, dan menolak verdict CONFIRMED yang tidak dihasilkan oleh disiplin bukti (invarian + falsifikasi + reproduksi). Bagian dari ekosistem **Mythos Arsenal** — *"NO MORE HALLUCINATION"*.

---

## Why this project exists

AI agents now write security findings. The reports look impeccable. Too often the evidence behind them is:

- **Fabricated** — outputs that never existed, commands that were never run
- **Unsealed** — copy-paste "evidence" that anyone could have edited after the fact
- **Unearned** — "CONFIRMED" after a single run, with no attempt to kill the hypothesis

SARIF standardizes static-analysis results. CVSS standardizes severity. OSV/CVE standardize advisories. **Nobody standardizes the evidence chain of an offensive finding** — and the AI era makes that gap dangerous: a report that cannot be verified cannot be trusted, and a verdict that costs nothing to print will be printed.

Mythos Veritas is the Mythos Arsenal's internal evidence doctrine, extracted into a dependency-free public tool.

## What it is

Three small artifacts, stdlib only:

1. **A standard** — `schema/chain.schema.json`: a finding is a *chain*, not a sentence. Eight slots carried over from the mythos-meta-brain evidence protocol: raw request, raw response, state before, action, state after, delta (the broken invariant), falsification attempt + result, impact.
2. **A verifier** — `mythos_veritas verify`: structural checks plus **sha256 digest replay** of every artifact. A declared digest that does not match the raw artifact is reported as `DIGEST MISMATCH ... (artifact fabricated or tampered)`.
3. **A gate** — `mythos_veritas gate`: verdict discipline as code. It refuses to bless a verdict the chain has not earned, and explains exactly what is missing.

### The hard laws

| Verdict | The gate requires |
|---|---|
| `confirmed` | invariant named · all 4 evidence slots captured + digest-sealed · impact in one concrete sentence · falsification attempted **and survived** · reproduced >= 2x (or 1x with artifact-level proof) |
| `suspected` | a hypothesis. Shippable as a lead; the gate prints the advisory *path to CONFIRMED* |
| `falsified` | the refuting observation recorded. Dead hypotheses are knowledge; silence is not |

A fabricated artifact blocks **every** verdict — a chain that lies about its paper cannot be trusted on its word.

> **Vocabulary:** `falsified` is the canonical closure token, shared with the arsenal's hypothesis machinery (`arsenal/hypotheses.py` STATES) and the mythos-meta-brain kernel. Legacy chains may say `disproven`; the verifier and the gate normalize it to `falsified` on read.

## Quickstart

```bash
# ships inside the Mythos Arsenal repository
git clone https://github.com/tatopfara67-ops/mythos-arsenal.git
cd mythos-arsenal/veritas
python3 -m unittest discover -s tests -v      # 32 tests; core needs zero dependencies

# verify a chain's structure + digest seals
python3 -m mythos_veritas verify examples/confirmed-xss.chain.json

# is the verdict EARNED?
python3 -m mythos_veritas gate examples/confirmed-xss.chain.json       # PASS
python3 -m mythos_veritas gate examples/hallucinated.chain.json        # FAIL

# render a gate-aware markdown report (never prints CONFIRMED for a blocked chain)
python3 -m mythos_veritas report examples/hallucinated.chain.json

# v0.2 — provenance: sign, bundle, import real captures
python3 -m mythos_veritas keygen --out-prefix engagement-key   # Ed25519 (optional layer)
python3 -m mythos_veritas sign chain.json --key engagement-key.key.pem -o chain.sig.json
python3 -m mythos_veritas verify chain.json --sig chain.sig.json
python3 -m mythos_veritas bundle finding-1.json finding-2.json -o engagement.json --engagement "Q4"
python3 -m mythos_veritas import-curl transcript.txt -o chain.json --target lab --hypothesis "..."
```

> Prefer it as its own repository? The package is relocatable: drop the contents of `veritas/` into an empty repo root and every command above works unchanged.

### The negative control (try it first)

`examples/hallucinated.chain.json` is the classic shape of an AI-hallucinated finding:

- `verdict: confirmed` with an **empty invariant**
- a "response" whose declared digest matches **nothing** — the output was invented
- `state_after` never captured; the falsification step never happened; one run
- and the detail that makes it painful: its own captured `state_before` (`guest session receives HTTP 403 on GET /admin`) **refutes the claim it was written to support**

The gate blocks all of it, by name, with the exact reason each violation matters.

## Repository layout

| Path | Purpose |
|---|---|
| `schema/chain.schema.json` | Evidence Chain Standard v0.1 (JSON Schema) |
| `mythos_veritas/verify.py` | structure check + sha256 digest replay |
| `mythos_veritas/gate.py` | verdict discipline (the reportability gate) |
| `mythos_veritas/report.py` | gate-aware markdown renderer |
| `mythos_veritas/canonical.py` | v0.2: the byte-stability rule (sorted keys, ASCII-escaped, NaN refused) |
| `mythos_veritas/signing.py` | v0.2: Ed25519 detached signatures — the optional `cryptography` layer; the refusal message is the contract |
| `mythos_veritas/bundles.py` | v0.2: multi-chain report bundles (one engagement, many findings, one signature) |
| `mythos_veritas/adapters.py` | v0.2: curl transcript -> verdict=suspected chain skeletons (never fabricated verdicts) |
| `mythos_veritas/cli.py` | `verify` (+`--sig`) / `gate` / `report` / `keygen` / `sign` / `bundle` / `import-curl` |
| `examples/` | positive control (disciplined chain) + negative control (hallucinated chain) |
| `tests/` | unittest suite (32 tests; the core stays stdlib-only, the signing tests run when the optional layer is installed) |
| `ROADMAP.md` | replay engine, Burp/ZAP adapters, v1.0 |

## Relationship to the Mythos Arsenal

Veritas is the **public verification layer** of a three-piece doctrine:

- **mythos-meta-brain** (the cognitive kernel) — *emits* disciplined chains: its evidence protocol (§6.4, §6.5) is the source of the eight slots and the gate's hard laws
- **mythos-proving-ground** (the examiner) — *scores* agents against ground-truth labs, measuring hallucination rate; its scorer can consume Veritas chains as the agent results format
- **mythos-veritas** (this project) — *verifies* any chain, from any agent, in any pipeline: `chain.json or it didn't happen`

## Honest limits

- Verifying a chain proves **the chain is internally coherent and tamper-evident**, not that the target really behaves as claimed — replay against the (authorized) target is the v0.3 engine's job.
- A digest seal proves an artifact was not altered after sealing; a v0.2 signature proves the holder of an Ed25519 private key signed these exact canonical bytes — it still cannot prove *who* that key holder is; key identity is an out-of-band contract.
- The gate judges verdict discipline, not prose quality or severity calibration.
- The signing layer needs the optional `cryptography` package (`pip install cryptography`, or `pip install 'mythos-arsenal[sign]'` from the parent repo); without it, signing refuses with the install hint and the core remains fully functional.
- The curl adapter produces **suspected** skeletons only — turning captures into CONFIRMED is the discipline the gate enforces; Burp XML / ZAP adapters stay on the roadmap until their version-varied export formats can be parsed byte-honestly.
- Veritas never touches targets. It reads and judges documents. Authorization is the chain's `target.authorization_basis` field and your responsibility.

## Roadmap snapshot

**v0.1** — standard + verifier + gate + renderer + controls + tests.
**v0.2 (now)** — canonical serialization; Ed25519 detached signatures (`sign` / `verify --sig` / `keygen`, the optional layer); multi-chain report bundles (`bundle`); the curl transcript adapter (`import-curl`).
**v0.2.1** — Burp XML / ZAP export adapters (open with reasons: version-varied formats, byte-honest parsing or nothing).
**v0.3** — opt-in replay engine: execute chain commands against the authorized lab, diff captured vs live outputs; proving-ground scorer consumes replay results.
**v1.0** — stable standard, third-party implementations, signed-chain registry.

See `ROADMAP.md`.

## License

MIT — see `LICENSE`.
