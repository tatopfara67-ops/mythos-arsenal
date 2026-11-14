# supply-chain-hunter — sources ledger

Reading ledger for the supply-surface corpus (organ 1.0.0, corpus
SH 1.0.0). Every carrier below was fetched live and its bytes read off
the fetched page at organ build time (2026-11-15); no entry ships from
parametric memory (A2 applied to attribution).

## Verified carriers

| # | Source | Fetched | What it carries (byte-verified) |
|---|--------|---------|--------------------------------|
| 1 | Cloud Security Alliance — Slopsquatting: AI Code Hallucinations Fuel Supply Chain Attacks (research note, `labs.cloudsecurityalliance.org/research/csa-research-note-slopsquatting-ai-supply-chain-20260419-csa`) | live, 2026-11-15 | The statistics verbatim: 19.7% of AI-generated code samples contained at least one hallucinated package name; 2.23 million samples across 16 code-generating models; 440,445 samples and 205,474 unique fabricated names; open-source models 21.7% average, commercial 5.2%, CodeLlama family exceeding 33%, GPT-4 Turbo 3.59%; 43% of hallucinated names reappeared on every run (58% on more than one). The class table verbatim: pure fabrications 51%, conflations 38%, typo variants 13%. The incidents verbatim: unused-imports (~233 weekly downloads despite security-hold), the Alibaba huggingface-cli documentation incident (30,000+ downloads within three months), react-codeshift (237-repository propagation via AI-generated agent skills). The gates verbatim: publisher-identity and registration-date verification, lockfile pinning and hash verification across CI/CD, SCA 30-90 day freshness flags, the agent human-review gate, SBOM maintenance, temperature lowering. Carries SH-001/002/005/006/007. |
| 2 | Endor Labs — Dependency Confusion: How Attackers Poison Your Build (`endorlabs.com/learn/dependency-confusion-how-attackers-poison-your-build`) | live, 2026-11-15 | The mechanism verbatim: an attacker publishes a public package with the same name as a company's private package with a high version number and the build resolves to it; package managers prefer the highest version number and may check public registries along with private ones; a design flaw, not a bug - the resolver works as intended. The incident record verbatim: the Birsan 2021 campaign reached more than 35 major companies, including Apple, Microsoft, and PayPal, earning over $130,000 in bug bounties, with DNS callbacks proving execution; the December 2022 torchtriton incident (malicious package on PyPI for five days, targeting nightly builds, stealing SSH keys). The reconnaissance-source list verbatim: leaked package.json files, build configs exposed in public repositories, error messages in CI logs, documentation leaks. The prevention list verbatim: name reservation, scoped packages, registry scoping (.npmrc / index-url / packageSourceMapping), lockfiles and checksums, public-name hygiene, package firewalls. Carries SH-003/004/005. |

## Transcription notes

* SH-003's Birsan record transcribes the carrier's own campaign
  narrative (35+ companies, $130,000+ in bounties, DNS-callback
  proof). The organ's doctrine converts it to a PRICED exposure row
  and explicitly refuses the reproduction path — the record is the
  carrier, not the recipe (hard rule 1).
* SH-002's react-codeshaft conflation example is transcribed as the
  carrier states it (jscodeshift + react-codemod merged, 237
  repositories); the propagation figure belongs to the carrier's
  incident narrative, cited as record.
* The Endor Labs page title contains the phrase "Poison Your Build"
  (the vendor's own words for the attack class); the corpus cites
  the title as published. The organ's own prose uses the carrier's
  mechanism words (shadow, resolve, highest-version-wins).
* unused-imports carries ~233 weekly downloads as of early February
  2026 per the carrier — the row's date is the carrier's read date,
  not this session's.

## Honest discards (the list that keeps the corpus law intact)

* **ReversingLabs 73% malicious-package increase (2026 report)** —
  the press release surfaced in search with the 73% figure for 2025
  detections, but the page was not fetched live this session; the
  number stays out of the corpus until a carrier page is fetched and
  byte-verified. Queued as an ecosystem-context candidate.
* **TeamPCP campaign (litellm / telnyx compromises, March 2026)** —
  named in the CSA note as credential-theft rather than
  hallucination-class; not transcribed into an entry (no oracle
  bytes this organ needs from it). Background reading only.
* **Trend Micro slopsquatting white paper** — surfaced in search as
  a second record of the same attack class; not fetched live this
  session, so the corpus's slopsquatting statistics carry the CSA
  note alone. The Trend Micro paper queues for a future wave's
  cross-check.

The corpus grows only by transcribed, attributed entries; every growth
bumps `corpus_version` with the entries delta on record (A19).
