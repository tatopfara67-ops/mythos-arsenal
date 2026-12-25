# The source case I — the discrepancy hunt, 1986-1988 (case file)

The patience half of this organ is distilled from one hunt. This file is
the case record in fact-table form: every documented fact carries the
method lesson it contributed, and the era, the personalities, and the
mythology stay out. The method itself lives in
references/killswitch-playbook.md and references/method-upgrade.md.

## Case facts → method lessons

| Date | Documented fact (sourced) | Method lesson kept |
| ---- | ------------------------- | ------------------ |
| 1986 | A 75-cent accounting discrepancy in Lawrence Berkeley Laboratory's computer-usage accounts (the lab rented time to remote users by the minute) was assigned to Stoll to reconcile; it traced to an unauthorized user consuming nine seconds of unpaid time | the discrepancy class is a hunting entry: metered residue is load-bearing until the bookkeeping-error null survives an arithmetic reproduction (K0) |
| 1986 | The intruder held superuser access via a vulnerability in the original GNU Emacs movemail function; account and password files were copied for dictionary attacks; Trojan horses were planted to capture passwords | the adversary's tools betray his dependencies — every collected credential and planted mechanism is an abort-surface census row (K3's input) |
| 1986 (a long weekend) | Stoll physically attached fifty borrowed terminals to fifty incoming phone lines; the intrusion line was located and traced through the Tymnet routing service to a call center at MITRE, a defense contractor in Virginia | find the channel that must carry the adversary, then stand at its edge — identification of the carrier precedes any question of location (K2) |
| 1986-87 | A teleprinter was left attached to the intrusion line; everything the intruder did was recorded as it happened, in a daily logbook — recognized as among the first documented cases of digital forensics | observation is the instrument: capture before change (inherited P0) plus the logbook as a first-class evidence record (K1) |
| 1986-87 | Watched intrusions ran against military bases, an Army base, White Sands, Navy shipyards, Air Force bases, NASA JPL, the CIA, and DoD's MILNET — searching for files containing "nuclear" and "SDI"; many systems still ran factory-default passwords, some allowed bare "guest" logins | the adversary's search pattern states his intent — the census rows he queries are the bait you can engineer for (K2/K4 design input) |
| 1986-87 | Activity clustered around midday Pacific. Reasoning: night calls are cheaper and teenagers hold day jobs or school, so the pattern placed the intruder in a timezone far to the east — Europe, not the US coast | persistence analysis is constraint reasoning from cheap economics, not folklore (K2's tariff logic) |
| 1986-87 | FBI, CIA, NSA, and Air Force OSI were each contacted; jurisdiction confusion and reluctance to share information followed; the FBI was initially uninterested — no large sum, no classified host compromised | the handoff matrix is built BEFORE the hunt needs it: which channel will accept which class of evidence, at what threshold (K7's pre-registration) |
| 1987-88 | A fictitious department with a fictional secretary ("Barbara Sherwin") was created under an invented "SDI" contract; large bureaucratese-laden files filled the "SDInet" account — wired so that engagement lengthened the intruder's sessions enough for the Deutsche Bundespost to trace calls into West Germany, to Bremen, and finally to an address in Hanover | bait engineered to the adversary's stated interest, wired to a carrier's trace, under the eventual tip-off doctrine: the adversary spends exposure, we spend nothing but observation (K4's controlled-feed doctrine — the tip-off gate inherited from adversary-tracker is the gated form) |
| 1988 | The intruder was Markus Hess, who with other young German hackers had been selling stolen access and information to the Soviet KGB's civilian intelligence service; a Hungarian agent mailed the fictitious SDInet with information obtainable only through Hess — the KGB verifying what Hess was selling | the defender's ledger can verify the adversary's OWN chain of trust: our fabricated rows, surfacing in the adversary's channel, are evidence of the campaign's structure (K6's corroboration class) |
| 1988 | Stoll flew to West Germany to testify at the trial in Celle; Hess received a suspended sentence (20 months, per the 30-year retrospective record) | interdiction ends in a handoff and testimony built from records, not in the defender's own retaliation (K7) |
| 1988-89 | Stoll wrote the hunt up twice: "Stalking the Wily Hacker" (CACM, May 1988) and The Cuckoo's Egg (Doubleday, 1989) — the first-person account that seeded the intrusion-detection field; Lawrence Livermore's Todd Heberlein credited the hunt with kick-starting network security monitoring, and practitioners since (Bejtlich: "the mindset, the thoroughness, the commitment... it's all there") treat the book as the ur-narrative of incident response | the hunt's method must survive as replayable records — the logbook, the paper, the book, in that order (this organ's method layer is the replayable form the book never was) |

## What the skill keeps, and what it leaves

| Keeps (method, documented) | Leaves (era, myth, or another organ's lane) |
| -------------------------- | ------------------------------------------- |
| the discrepancy entry (metered residue) with a surviving-null rule | the VAX/VMS, Tymnet, and modem substrate |
| the logbook as first-class evidence | the "lone genius" framing — the hunt worked because observation was total, not because its owner slept under a desk |
| the tariff/timezone constraint logic | the personal sacrifice narrative (the under-desk sleeping is a budget lesson for M-budgets, not a virtue to imitate) |
| bait engineered to stated interest, wired to a trace | the honeypot's ungated execution — the modern form rides adversary-tracker's tip-off gate (Rule P) |
| the multi-agency handoff matrix | jurisdictional specifics of 1980s US/FRO law |
| handoff-then-testimony as the ending | the morality tale; the KGB framing; counter-intrusion |

## Sources consulted

* Wikipedia, "Clifford Stoll" (read in full this census) —
  https://en.wikipedia.org/wiki/Clifford_Stoll
* Wikipedia, "The Cuckoo's Egg (book)" (read in full this census) —
  https://en.wikipedia.org/wiki/The_Cuckoo%27s_Egg_(book)
* Andy Greenberg, "Meet Cliff Stoll, the Mad Scientist Who Wrote the
  Book on How to Hunt Hackers", Wired, Dec 18, 2019 (read in full this
  census) — https://www.wired.com/story/meet-the-mad-scientist-who-wrote-the-book-on-how-to-hunt-hackers
* Clifford Stoll, "Stalking the Wily Hacker", Communications of the
  ACM 31(5), May 1988 — BOUNDED this census: the full text sits behind
  the ACM paywall; existence, authorship, venue, and abstract verified
  via the ACM record and the National Security Archive entry
  (nsarchive.gwu.edu/document/17601), the bait line quoted there
  ("We baited the intruder by creating several files of fictitious
  text..."); the method modules cite the book and paper as the primary
  record without leaning on unread passages.
* Clifford Stoll, The Cuckoo's Egg (Doubleday, 1989) — BOUNDED:
  paywalled print; the case facts above are carried by the two read-full
  Wikipedia records and the Wired retrospective, which quote and
  summarize the book's record.
* NOVA, "The KGB, the Computer, and Me", WGBH/PBS, Oct 3, 1990 — cited
  as the documentary record; not viewed this census.
