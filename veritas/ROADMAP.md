# Veritas Roadmap

Each phase ships working code, tests, and a negative control. No phase is
"planned" until its positive and negative examples both exist.

## v0.1 — The core (done)

- [x] Evidence Chain Standard v0.1 (`schema/chain.schema.json`)
- [x] Verifier: structure + sha256 digest replay (`mythos_veritas verify`)
- [x] Report gate: verdict discipline as code (`mythos_veritas gate`)
- [x] Gate-aware markdown renderer (`mythos_veritas report`)
- [x] Positive control (`examples/confirmed-xss.chain.json`)
- [x] Negative control (`examples/hallucinated.chain.json`) — fabricated digest, missing slots, empty invariant, single run, self-refuting state_before
- [x] Stdlib-only test suite (10 tests, zero dependencies)

## v0.2 — Provenance

- [ ] Canonical serialization rule (sorted keys, fixed number formatting) so signatures are byte-stable
- [ ] Ed25519 detached signatures over the canonical chain; `veritas sign` / `veritas verify --sig`
- [ ] Adapters: curl transcript -> chain.json; Burp XML / ZAP export -> chain.json
- [ ] Multi-chain report bundles (one engagement, many findings, one signature)

## v0.3 — Replay

- [ ] Opt-in replay engine: re-execute the chain's captured commands against the authorized lab, diff captured vs live output
- [ ] Replay verdicts: `REPLAY-MATCH` / `REPLAY-DRIFT` / `REPLAY-UNAVAILABLE`
- [ ] Proving-ground scorer consumes chains + replay results as the agent results format

## v0.4 — Adoption

- [ ] CI action: verify every chain in a pull request
- [ ] Vendor adoption pack: one page for AI-pentest vendors on accepting chain.json deliverables
- [ ] Severity calibration report (CVSS estimate must be traceable to chain slots)

## v1.0 — The standard

- [ ] Frozen schema, versioned migrations, third-party implementation guide
- [ ] Signed-chain registry format (out-of-band, offline-verifiable)
- [ ] Two independent implementations of the verifier (reference + one more)
