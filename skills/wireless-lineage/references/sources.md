# sources.md — the Vanhoef census (read ledger)

What was actually consulted while distilling this organ, per the
assimilation doctrine (public sources, attributed, no fabrication).
This file is the honest ledger: what was read in full, what was
bounded and why, and what this organ does NOT claim.

## Read in full this census

* **Key Reinstallation Attacks: Forcing Nonce Reuse in WPA2**
  (M. Vanhoef, F. Piessens — ACM CCS 2017; the paper PDF at
  papers.mathyvanhoef.com/ccs2017.pdf and the disclosure site
  krackattacks.com, read in full) — the primary spine: the key
  reinstallation technique stated in the authors' own framing
  ("the adversary tricks a victim into reinstalling an
  already-in-use key"), the reset of the incremental transmit packet
  number (nonce) and the receive packet number (replay counter) to
  their initial values, the 4-way handshake as the main attack
  surface, the platform variants (Android/Linux reinstalling an
  all-zero encryption key), the statement that the weaknesses are in
  the standard rather than in individual products, and the
  coordinated-disclosure record (CERT/CC coordination, vendor updates
  before publication, CCS and Black Hat Europe presentation).
* **Release the Kraken: New KRACKs in the 802.11 Standard**
  (M. Vanhoef, F. Piessens — ACM CCS 2018; the site's follow-up page
  krackattacks.com/followup.html read in full) — the scar-class anchor
  and the method's second installment: the audit of whether products
  were properly updated, the bypass of Wi-Fi's official countermeasure
  through EAPOL-Key and WNM-Sleep frame interactions ("the official
  defense states that a device shouldn't reinstall an already in-use
  key... this defense can be bypassed by first letting the victim
  install a new key, to then let it (re)install an old key"), the FILS
  and TPK handshake findings, the encrypted-handshake-message
  improvement that removed the dependence on hard-to-win race
  conditions, and the honest impact statement ("most users should not
  worry").
* **Fragment and Forge: Breaking Wi-Fi Through Frame Fragmentation and
  Aggregation** (M. Vanhoef — USENIX Security 2021; the paper PDF at
  usenix.org/system/files/sec21-vanhoef.pdf, plus the disclosure site
  fragattacks.com) — the third installment: three design flaws in the
  802.11 standard plus widespread implementation flaws, the
  aggregation-then-fragmentation class, the statement that all devices
  are vulnerable to one or more flaws, and the disclosure posture
  (reported through the Wi-Fi Alliance, with a 9-month window before
  publication).

## Read, bounded

* **The WAC4 2021 slides** (papers.mathyvanhoef.com/wac2021-slides.pdf)
  — the FragAttacks talk deck; used only to confirm the design-flaw
  count and the affected-vendor framing. The paper is the citable
  artifact; the slides are supporting material.
* **The Black Hat USA 2021 white paper** (the FragAttacks handout) —
  used to confirm the three-design-flaw framing. Not quoted directly.

## Not claimed

* This organ does NOT claim to reproduce any of these attacks, and
  ships no attack tooling. The method is the deliverable; the
  reproduction belongs to the operator on owned hardware (W5).
* This organ does NOT claim a complete census of the figure's
  publication record. Later work by the same lineage (for example the
  Dragonblood-class WPA3 findings, 2019) is known to exist but was NOT
  read in full for this distillation and is therefore not load-bearing
  here; a future upgrade that reads it may add the
  handshake-downgrade class.
* No inner-life, motive, or personal narrative is claimed anywhere in
  this organ. Only what the figure built, wrote, and demonstrated in
  public enters the distillation.
