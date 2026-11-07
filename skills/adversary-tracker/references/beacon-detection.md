# Beacon-interval detection — the time-shape hunt

The deception era's most common adversary signal is TIME-SHAPED: malware
that beacons home on a schedule, jitters the schedule to look like
human traffic, or sleeps through the sandbox window entirely. This
module is the Binary Brain's doctrine applied to that signal class —
and it is the DEFENDER-SIDE counterpart of the delivery-evasion class
the weapons vault refuses outright (A19g): the vault will never
calibrate a release to slip past a SOC, and this file is the other half
of that bargain — the knowledge that catches what the vault refuses to
arm. Carriers were fetched live at module build time (2026-11-08):
hunt.io's C2-beaconing detection guide, Active Countermeasures' beacon
analysis writeup, and Binary Defense's sleep-obfuscation analysis.

## 1. What the signal is (the documented record)

* **Beaconing**: "malware sending short, regular messages from an
  infected host to a command-and-control (C2) server" — packets "sent
  from the infected host to the C2 server at regular intervals, known
  as the beacon interval, which can be down to the second to avoid
  suspicion" (hunt.io).
* **Jitter is the adversary's tool**: "Jitter (random variations in
  timing) makes it harder to detect as it makes the beaconing activity
  less predictable" — the documented example: "a Cobalt Strike beacon
  might have an average sleep of 787.5 seconds with jitter added to
  disrupt the pattern" (hunt.io).
* **Sleep obfuscation is the deeper class**: "malware that waits for
  some time period to avoid detection... extended sleeping, where
  malware will wait an extended time (10+ minutes) to start executing
  to evade shorter sandbox analysis" — and the in-memory family that
  "encrypts memory-resident malicious code and data, suspends execution
  for a pre-determined amount of time, decrypts the memory, executes
  the malicious code, then encrypts itself again" (Binary Defense).

## 2. The detection math (the halving applied to intervals)

The Binary Brain's elimination loop, instantiated on inter-arrival
times:

1. **Collect the interval series** per (source, destination) pair over
   a long window — the documented fidelity argument: "The larger time
   block gives us anywhere from 864 to 2,880 data points to work with...
   far greater fidelity to spot beacons as well as weed them out from
   potential false positives" (Active Countermeasures).
2. **Compute mean and standard deviation of the sleep**: "Knowing the
   sleep duration and associated jitter is key to detecting beacons in
   network traffic analysis. By calculating the average beacon sleep
   and its standard deviation, it's possible to better identify these
   patterns" (hunt.io).
3. **Bucket-average the jitter away**: an attacker "varying the timing
   of the signals by +/- 50%" (so "between any two beacon signals, the
   sleep time may be as little as 30 seconds, or as long as 90
   seconds") is normalized by aggregation — "If I take those beacon
   signals and organize them into 2 hour buckets, I can average out the
   variance... I end up with a fairly flat line at 120 beacons per
   bucket. That flat line is what tells me that I'm looking at a beacon
   versus normal user traffic" (Active Countermeasures).
4. **Pair the timing axes with the content axes**: the documented
   characteristic list — "Regular communication intervals, Consistent
   packet sizes, Specific destination IP addresses, Encryption,
   Obfuscation, Jitter, Use of legitimate services and protocols like
   HTTP and HTTPS" (hunt.io) — no single axis confirms; two independent
   channels do (Rule T).

## 3. Hypothesis shapes for the Binary Brain (SBB-ready)

| Hypothesis | Kills-when |
|---|---|
| benign scheduled software (patcher, monitor, NTP) | the destination resolves to a known vendor endpoint AND the payload shape matches the vendor's documented client |
| C2 beacon, fixed interval | interval std-dev near zero AND the pair survives the content axes (payload sizes consistent, destination not vendor-attributable) |
| C2 beacon, jittered | flat line after bucket-averaging (the +/- 50% fold) AND the content axes hold |
| sandbox-evading sleeper (10+ min) | first-execution latency after landing exceeds the sandbox window AND the process shows no user-session parentage |
| in-memory sleep obfuscation | memory-scan indicators: "Modified PE header" and "Inconsistent +x between disk and memory" (the documented Moneta/Ekko indicators) during the sleep cycle |

## 4. The deception gate still applies

A jittered beacon is also a DECEPTION hypothesis: the adversary is
manufacturing the appearance of human traffic. The tip-off gate
applies to any active probe of the destination; passive eliminators
(vendor attribution, cert age, passive DNS) run first — exactly the
P-gating the organ already enforces.

## 5. Sources (fetched live, 2026-11-08)

| Source | What it carries |
|---|---|
| hunt.io — Best Practices for Detecting C2 Beaconing in Your Network (`hunt.io/glossary/c2-beaconing`) | beaconing definition, beacon interval, the Cobalt Strike 787.5 s + jitter example, the mean/std-dev detection statement, the characteristics list |
| Active Countermeasures — Simplifying Beacon Analysis through Big Data Analysis (`activecountermeasures.com/simplifying-beacon-analysis-through-big-data-analysis`) | the +/- 50% jitter evasion example, the 2-hour bucket averaging fold, the flat-line oracle, the data-fidelity argument |
| Binary Defense — Understanding Sleep Obfuscation (`binarydefense.com/resources/blog/understanding-sleep-obfuscation`) | the sleep-obfuscation definition, the 10+ minute sandbox-evasion window, the in-memory encrypt-sleep-decrypt cycle, the Ekko IoC pair (Modified PE header; Inconsistent +x between disk and memory) |

This module states detection knowledge only. The weaponized mirror —
calibrating offensive traffic to defeat these very detectors — is the
banned class A19g refuses at the vault door, and nothing in this
organ may be turned toward that end.
