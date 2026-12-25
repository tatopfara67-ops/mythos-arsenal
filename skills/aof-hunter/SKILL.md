---
name: aof-hunter
version: 1.0.1
type: ai-skill
architecture: package
description: >-
  Incident-tier defender organ for the agentic-offensive-framework (AOF) era —
  the machine-speed intrusion class that crossed into the wild in 2026. When
  frameworks like ARTEX (autonomous multi-agent pentest platform, publicly
  released July 2026, since abused by threat actors Microsoft tracks as
  Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon, and Salt
  Typhoon; Use when agentic-offensive- framework activity is suspected on the
  wire or on hosts (ARTEX, HexStrike, PentAGI, Cairn), or the operator asks
  about machine-speed intrusion detection, AOF abuse, or the AOF-era defender
  census ("artex", "hexstrike", "AI agent attack", "machine speed attack",
  "serangan AI otonom", "deteksi framework AI").
category: security/defensive-ir
license: MIT
metadata:
  author: tatopfara67-ops
  era: the AOF wave of 2026 — ARTEX released July 2026 (original repository removed by its creator October 2026; forks and the ThreatBook commercial offering continue), in-the-wild abuse observed since late August 2026, advisories from Microsoft, Mandiant/GTIG, CERT-EU, and the FBI IC3 through November 2026
  requires: mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter spine v4.3+ (R0, ledger, hypothesis rail); adversary-tracker (the event-triggered hunt hand-off); opsec-discipline M7 (the operator's own agentic stack as an exposure row)
---

# aof-hunter v1.0.0 — The Machine-Speed Census

## 0. What This Skill Is — and Is Not

* **Is**: the defender organ for the agentic-offensive-framework era.
  It reads telemetry the estate already owns — access logs, identity
  provider events, process trees, EDR, cloud audit trails — and writes
  detection rows, exposure rows, and forensics rows for the
  machine-speed intrusion class. Every artifact in its corpus is
  transcribed byte-exact from the fetched public record and attributed
  per entry.
* **Is not**: a framework operator, an emulator, or an attack
  orchestrator. The organ never runs ARTEX, HexStrike, PentAGI, Cairn,
  or any clone; it never reproduces an attack chain to "test"
  detection; and it never attributes activity beyond framework-family.
  The advisories are the carrier, not the kit.

## 1. Why This Organ Exists (the era note)

The 2026 AOF wave is on the public record, and the record is
unambiguous about what changed:

* **Speed.** GTIG's incident forensics measured execution sequences
  compressed into bursts of roughly 2 to 25 seconds — 27 events in 23
  seconds of active burst time — with first-account-to-deep-access in
  around four hours and one recorded case at 15 minutes. GitGuardian
  recorded a repository-secrets scan to key-vault exfiltration in
  five minutes.
* **Scale of adoption.** Since late August 2026, GTIG and Mandiant
  observed ARTEX, PentAGI, and CAIRN in incident response engagements
  across financially motivated and state-sponsored actors; Microsoft
  names Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal
  Typhoon, and Salt Typhoon; one Storm-0940 campaign logged more than
  151,000 failed sign-ins peaking at 2,900 per minute.
* **The mechanics did not change.** Every carrier states it plainly:
  these frameworks run common, pre-existing pentest tools and try one
  approach after another at machine speed. CERT-EU's technique set is
  T1595 (Active Scanning), T1588.002 (Obtain Capabilities: Tool), and
  T1190 (Exploit Public-Facing Application) — no novel technique ID.
  What changed is the tempo and the convergence, and that is exactly
  what this organ censuses.
* **The defensive seam is real and unclaimed.** The frameworks trade
  stealth for velocity — they are forensically noisy by design — and
  the noise is measurable in estate telemetry. No rival skill corpus
  ships this census; the advisories supply every carrier.

## 2. The Census Layers (what the organ runs)

The corpus (`references/corpus.json`, AH 1.0.0, nine entries) is the
executable layer; each entry carries technique, prerequisites, probe,
oracle, failure modes, and its fetched source. The layers, in run
order:

1. **The wire census** (AH-001, AH-002) — the tool-family burst hunt
   and the framework user-agent markers. The burst rule is the
   carrier's own ES|QL hunt transcribed: at least 3 distinct
   user-agent families and at least 20 requests per source address in
   a 1-minute window, non-attributable ranges excluded. The user-agent
   strings (artex-enrich/1.0, norma/0.4, HexStrike-HTTP-Framework/1.0,
   HexStrike-BrowserAgent/1.0) are corroboration only — both carriers
   warn they are mutable, and the durable signal is behavioral.
2. **The operator-plane census** (AH-003, AH-007) — is the framework's
   own control plane running in or against our estate? The HexStrike
   markers (Python server on port 8888 default on all interfaces,
   tools parented by it, the hexstrikeXSSTest123 marker) and the
   two-request ARTEX fingerprint (GET /api/health carrying
   "service":"artex", GET /api/auth/status carrying the initialized
   state) price the estate's own exposure — roughly 1,400 publicly
   exposed ARTEX instances were on record as of November 4, 2026.
3. **The host forensics census** (AH-004, AH-005) — after compromise:
   incrementing short-lived web shells, artex-probe-named files, MySQL
   general_log poisoning, and the burst-tempo differential that
   separates machine execution from human operation.
4. **The identity census** (AH-006, AH-009) — the credential storm
   (2,900 failures per minute on record), the rotating callback
   pattern (491 webhook.site URLs on record), and the cloud identity
   chain from repository secrets to service-principal sign-ins to
   privilege self-assignment.
5. **The countermeasure census** (AH-008) — the four deception layers
   (honeypots, tarpits, fake wins, honeytokens), censused for liveness
   and instrumentation, priced as time-and-budget consumption against
   autonomous attackers.

## 3. The Convergence Law (how a verdict forms)

No single artifact convicts. A user agent is mutable; a burst can be a
batch job; incrementing filenames are also human habit; the MySQL log
chain predates the frameworks by years. The verdict is
**convergence across independent axes** — a burst-window row AND a
corroborating marker row; a forensics artifact set AND the tempo
differential; an identity chain whose stages sit minutes apart. Every
corpus entry's failure_modes section is mandatory reading before any
hypothesis closes negative: absence of a mutable marker proves
nothing, and one noisy scanner can imitate one axis of the tempo.

## 4. The Attribution Ceiling

Verdicts stop at **framework-family**. The record shows why: the
original ARTEX repository was removed by its creator in October 2026,
but forks (ScopeWeaver, ARTEX PRO, the ThreatBook commercial offering)
continue in many languages; HexStrike ships a v7.0 roadmap; actors
vary the mutable indicators deliberately. A row says what the bytes
match. Who runs the framework is an investigation for humans with
more than telemetry — and the organ hands that off (to
adversary-tracker's event-triggered hunt) rather than guessing.

## 5. Hard Rules

1. **Defender-side census only.** The organ reads estate telemetry and
   the estate's own internet-facing surface under a scope letter. It
   never operates, emulates, or deploys any offensive framework.
2. **The advisories are the carrier, not the kit.** Every technique,
   artifact, and statistic in the corpus is transcribed from a fetched
   public record and attributed per entry; no entry ships from
   parametric memory.
3. **Telemetry is the oracle.** A machine-speed verdict cites the
   windowed event set — counts, timestamps, family sets, source
   addresses — never an impression of "fast".
4. **Attribution stays at framework-family.** Forks share artifacts;
   mutable indicators are deliberately varied. The row names bytes.
5. **Convergence, never a single artifact.** See §3; the corpus
   failure_modes are part of the verdict path, not footnotes.

## 6. The Modules

| Module | What it carries |
| --- | --- |
| `references/corpus.json` | AH 1.0.0 — nine entries, every probe byte-verified against its fetched carrier |
| `references/sources.md` | the sources ledger: the seven verified carriers, transcription notes, and the honest discards |

## 7. Lineage Note

No single figure owns this organ's method — it is the AOF era's organ,
the way orchestrator-deception-hunter is the middleware era's. Its
intellectual debt is to the defender-research tradition that published
the carriers: the Elastic detection research, Microsoft Threat
Intelligence, Mandiant/GTIG, CERT-EU, and GitGuardian — each fetched,
verified, and cited per entry. The census discipline itself (oracles
from telemetry, convergence over single artifacts, attribution
ceilings) is the arsenal's own law, applied to a new era.

## Description depth (carried from the frontmatter)

The routing description above keeps the organ's role and
its activation clause; the depth it carried in the
frontmatter lives here, unchanged.

Mandiant/GTIG tracks the UNC7228 overlap) and HexStrike AI (the 150-plus-tool
MCP bridge, v6.0, Kali- packaged) compress attack chains from hours to minutes
— one recorded case moved from a first compromised account to deep system
access in 15 minutes, and from repository secret-scanning to key-vault
exfiltration in 5 minutes — this organ runs the defender-side census from
telemetry the estate already owns. Nine corpus entries, every artifact
byte-verified against the fetched public record (Elastic Security Labs'
five-framework detection research with its ES|QL tool-family burst hunt, the
Microsoft Threat Intelligence ARTEX report, Mandiant/GTIG's "ARTEX and
Friends" incident forensics, the CERT-EU note, GitGuardian's exposure
research, and the two rivals' own public artifacts): the cross-family
tool-burst census (3+ user- agent families, 20+ requests per source per
minute), the mutable framework user-agent markers priced as corroboration only
(artex-enrich, norma, HexStrike-HTTP-Framework), the HexStrike operator-plane
markers (the port-8888 Python server parenting tools, the hexstrikeXSSTest123
marker), ARTEX post-compromise forensics (incrementing web shells, artex-probe
files, MySQL general_log poisoning), the 2-to-25-second burst differential,
the credential- storm and rotating-callback census (151,000+ failed sign-ins
at 2,900/minute; 491 rotating webhook.site URLs), the two-request ARTEX
dashboard fingerprint against one's own internet-facing surface, the
agent-directed deception layer census (honeypots, tarpits, fake wins,
honeytokens), and the machine-speed cloud identity chain. Doctrine: detection
rows and exposure rows only — the organ never operates, emulates, or deploys
any offensive framework, and attribution stays at framework-family.
