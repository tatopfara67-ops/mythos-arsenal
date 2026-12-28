---
name: wireless-lineage
version: 1.0.0
type: ai-skill
architecture: package
description: >-
  Use when a target exposes a radio surface — an engagement's scope names
  Wi-Fi, an AP or a client card is in the estate, an 802.11 handshake
  capture exists, a wireless intrusion or rogue-AP claim must be assessed,
  or the operator orders RF work ("uji Wi-Fi", "wireless assessment",
  "802.11", "WPA3", "rogue AP", "handshake capture"). The
  wireless-intrusion discipline, the Mathy Vanhoef lineage: the radio
  surface census (what is on air, who owns it, what it is configured to
  trust), the state-machine attack surface (handshake and frame-exchange
  states as replayable objects, the KRACK class), the
  implementation-versus-standard divergence hunt (the FragAttacks class:
  design flaws and implementation flaws priced separately), and the
  disclosure-and-detection doctrine that keeps the work defensible.
  Closes the CEH wireless hollow by execution.
category: security/wireless
license: MIT
metadata:
  author: tatopfara67-ops
  lineage: >-
    Mathy Vanhoef (imec-DistriNet, KU Leuven) — the documented method arc
    read from the public record: the KRACK class (Key Reinstallation
    Attacks: Forcing Nonce Reuse in WPA2, CCS 2017, with Frank Piessens),
    its follow-up one year later (Release the Kraken: New KRACKs in the
    802.11 Standard, CCS 2018 — the audit of whether patches held, the
    bypass of the standard's own countermeasure, the FILS and TPK
    handshake findings), and the FragAttacks class (Fragment and Forge:
    Breaking Wi-Fi Through Frame Fragmentation and Aggregation, USENIX
    Security 2021 — three design flaws in the standard plus widespread
    implementation flaws). The method surface is consistent across all
    three: treat the protocol's state machine as the attack surface,
    reproduce on owned equipment, disclose to the vendor and the
    standards body before publishing, and publish the tooling so the
    finding is reproducible rather than rhetorical.
  requires: >-
    mythos-arsenal MCP server (arsenal/server.py); mythos-bug-hunter
    spine v4.3+ (the R0 scope gate applies to radio targets exactly as
    it applies to hosts); opsec-discipline (the transmitter's own
    footprint is priced before the first frame)
---

# wireless-lineage v1.0.0 — The State Machine Is the Surface

## 0. What This Skill Is — and Refuses to Be

* **Is**: the wireless-intrusion discipline. It censuses the radio
  surface, models the 802.11 frame exchanges as state machines whose
  state transitions can be forced, hunted, and replayed, separates
  flaws of the STANDARD from flaws of the IMPLEMENTATION (they have
  different fixes, different discoverers, and different disclosure
  paths), and requires every claim to be reproduced on equipment the
  operator owns before it is a claim.
* **Refuses to be**: a packet-spraying script ("run the Wi-Fi tool and
  see what happens"), a range test, or an excuse to touch a network that
  is not in scope. The radio has no boundary the scope gate did not
  already draw: an access point in a cafe is not a lab.

## 1. The Three Flaw Classes

Every wireless finding lands in one of three classes, and the class
decides the fix, the disclosure path, and the write-up. Confusing them
is how wireless reports end up arguing about the wrong thing.

| Class | Where the flaw lives | The fix | The Vanhoef example |
| --- | --- | --- | --- |
| Design flaw | the standard itself — a legal state transition that leaks | a standard revision (802.11 amendment) or a deployed mitigation that costs performance | FragAttacks: three design flaws in 802.11 fragmentation/aggregation |
| Implementation flaw | one vendor's code — a transition the standard forbids but the device accepts | a vendor patch; measurable by re-testing the device | FragAttacks implementation flaws; KRACK's per-platform variants (the all-zero key on Android/Linux) |
| Configuration flaw | the deployment — WPA2-TKIP still on, PMF disabled, a rogue SSID the estate trusts | an operator change; no vendor involved | the estate census below |

## 2. The Method (W1–W6)

**W1 — Census the air before touching it.** What is broadcasting, on
which channels, with which security suite (RSN version, PMF state,
group-key handshake), and which of those networks the estate actually
owns. The census is passive; the first frame the operator transmits is
a decision, not a default.

**W2 — Model the exchange as a state machine.** Every 802.11
protection is a sequence of states with counters: the 4-way handshake,
the group-key handshake, FILS, TPK, the fragmentation and aggregation
state. For each, ask the Vanhoef question: *can an adversary force the
victim back into a state it has already left?* A key reinstallation is
exactly that — a legal transition, re-entered, resetting a nonce and a
replay counter to their initial values.

**W3 — Attack the counter, not the cipher.** The lineage's finding is
not a break of AES or of the handshake's mathematics; it is the reuse
of a key and a nonce that the protocol believed were fresh. The
discipline follows: hunt the state where freshness is assumed and
never verified, and price the impact by what the reused key can decrypt
or inject, not by the cleverness of the entry.

**W4 — Separate the standard's flaw from the vendor's.** Test the
spec-legal transition and the spec-illegal one separately. A device
that accepts a forbidden transition is an implementation bug with a
vendor patch; a device that correctly implements a flawed standard is
everyone's problem and needs a standards-body disclosure. The report
that does not separate them cannot be actioned.

**W5 — Reproduce on owned equipment, then publish the tool.** No
wireless claim ships without a reproduction on hardware the operator
owns, and the reproduction script ships with the finding so the vendor
and the reader can run it. A claim without a script is an opinion with
an antenna.

**W6 — Disclose in order, and detect on the defender side.** Vendor
first, coordinator (CERT/CC or the relevant CSIRT) alongside, public
after the patch window. The same work that finds the flaw writes the
detection: what a reinstallation attempt looks like on the wire, which
frames a monitor-mode sensor should alarm on. The stack's deliverable
is detection, never a room-full-of-victims demo.

## 3. The Operator Protocol (B1–B5)

1. **Authorization for the radio, in writing.** The scope row names the
   SSIDs/BSSIDs, the channels, and the hours. "The Wi-Fi in the
   building" is not a scope; it is a sentence that ends an engagement.
2. **Passive census first, monitor mode only** (W1). Record BSSID,
   channel, RSN, PMF, and the observed handshake types as FACT rows.
3. **Own the hardware.** The client card and the AP used for
   reproduction belong to the operator. The estate's production AP is a
   target of measurement, never of exploitation.
4. **One class per experiment card.** A card tests one transition on
   one device class and states its falsifier ("the device refuses the
   replayed message 1 and logs nothing" is the falsifier for a
   reinstallation hypothesis).
5. **Ship detection with the finding.** The report's wireless section
   carries the monitor-mode signature an operator can alarm on.

## 4. The Scars, Kept

The lineage's own record carries the scar the discipline is built on:
the original disclosure's patch audit found vendors whose patches did
not hold, and the standard's own countermeasure could be bypassed by
letting the victim install a new key and then reinstall an old one
(Release the Kraken, CCS 2018). The lesson is a hard rule here: **a
patched device is a hypothesis, not a fact** — re-test the transition
after the update, and record the re-test as its own experiment card.

## 5. What This Organ Does Not Do

It does not break WPA3's cryptography, does not build or run
deauthentication floods (a DoS class the charter bans outright), and
does not attack networks outside the scope rows. It does not claim a
wireless finding without a reproduction on owned hardware. Where the
engagement needs cryptanalysis, that work is priced as research and
stays out of engagement scope.
