# quantum-horizon — sources ledger

Reading ledger for the quantum-readiness corpus (organ 1.0.0, corpus
QH 1.0.0). Every carrier below was fetched live and its bytes read off
the fetched page at organ build time (2026-11-15); no entry ships from
parametric memory (A2 applied to attribution).

## Verified carriers

| # | Source | Fetched | What it carries (byte-verified) |
|---|--------|---------|--------------------------------|
| 1 | NIST IR 8547, final (October 2026) — as carried by the postquantum.com IR 8547 page (`postquantum.com/security-pqc/nist-ir-8547-ipd`) | live, 2026-11-15 | The deprecation clock verbatim: algorithms providing ~112 bits of security (for example RSA-2048 or ECC P-224) deprecated after 2030; the final IR deprecates quantum-vulnerable public-key algorithms at 112 bits of security and above (P-256 and RSA-3072 included) after 2030 and disallows them after 2035. The harvest guidance verbatim: the IR "explicitly notes that for encryption and key exchange, we must account for the harvest-now-decrypt-later scenario when setting migration timelines" and urges deploying PQC or hybrid for confidentiality as soon as practical. The hybrid acceptance rule verbatim: acceptable if at least one component algorithm is NIST-approved, accommodated in FIPS 140-3 validations when assembled properly. The federal frame verbatim: EO 14412 treats the 2030 date as the compliance deadline for federal high-value assets; OMB M-26-15 sets 2035 as the full-migration date. Carries QH-002/003/004/005. |
| 2 | RFC 10024 — Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3 (rfc-editor.org info page, `rfc-editor.org/info/rfc10024`) | live, 2026-11-15 | The three IANA TLS Supported Groups rows verbatim: X25519MLKEM768 (value 4588, 0x11EC, DTLS-OK Y, Recommended Y, comment "Combining X25519 ECDH with ML-KEM-768"), SecP256r1MLKEM768 (4587, 0x11EB, Recommended N), SecP384r1MLKEM1024 (4589, 0x11ED, Recommended N); the abstract sentence defining the three hybrid mechanisms combining ML-KEM with ECDHE. Carries QH-001/006. |

## Transcription notes

* The corpus cites the postquantum.com page as the CARRIER for the
  NIST IR 8547 sentences because that page was fetched live this
  session and its bytes read; the underlying primary record is the
  NIST IR 8547 final text itself (NIST Computer Security Resource
  Center). The carrier page quotes the IR's sentences directly, and
  those quotes are what the entries transcribe. A future wave may
  fetch the CSRC pages themselves and re-anchor the URLs — the bytes
  will decide (the corpus law, not preference).
* RFC 10024's registry rows were read off the rfc-editor.org info
  page, which renders the IANA registration table (values, DTLS-OK,
  Recommended flags, comments). The IANA TLS Parameters registry
  (`iana.org/assignments/tls-parameters/tls-parameters.xhtml`) is the
  same record; the info page was the fetchable twin this session (the
  registry page truncates before the hybrid section under the
  session's fetch limits — noted here so the next growth wave knows
  where to re-verify).
* QH-003's bits-of-security mapping is the IR's own frame, quoted
  from the carrier: RSA-2048 and ECC P-224 at ~112 bits, with the
  112-and-above class (P-256, RSA-3072) deprecated after 2030 and
  disallowed after 2035. The entry's failure mode records the
  folklore-vs-record trap explicitly.

## Honest discards (the list that keeps the corpus law intact)

* **ML-KEM-768 as the default parameter set / a TLS 1.3 federal
  deadline sentence** — the search record surfaced claims ("NIST now
  recommends ML-KEM-768 as the default parameter set ... Agencies must
  support TLS 1.3 no later than January 2, 2030") whose carrier page
  did not verify live this session (the fetched carrier page stated
  it does not contain those specifics). Not shipped; queued as
  candidates for a future wave once a primary record (the IR text
  itself or a NIST/OMB page) is fetched and byte-verified.
* **Cloudflare adoption percentages (~70% of browser-generated traffic
  PQ-protected)** — the radar and blog pages surfaced in search were
  not fetched live this session; the numbers stay out of the corpus
  (they are ecosystem context, not estate oracle bytes). Queued as a
  candidate for the estate-consistency axis once fetched.
* **PQC signature migration detail (ML-DSA / SLH-DSA deadlines)** —
  the fetched carrier's visible portion did not carry signature-
  algorithm dates; QH-003 prices the public-key clock only. Signature
  rows queue for a future wave against the IR's own tables.

The corpus grows only by transcribed, attributed entries; every growth
bumps `corpus_version` with the entries delta on record (A19).
