# The source case II — the killswitch and the conviction, 2014-2019 (case file)

The abort-surface half of this organ is distilled from one interdiction
and one conviction. This file is the case record in fact-table form:
every documented fact carries the method lesson it contributed, and the
criminal arc is kept ONLY as the ethics line and the negative
constraints — it is never method. The method itself lives in
references/killswitch-playbook.md and references/method-upgrade.md.

## Case facts → method lessons

| Date | Documented fact (sourced) | Method lesson kept |
| ---- | ------------------------- | ------------------ |
| 2017-05-12 | WannaCry ransomware, riding a leaked Windows SMB exploit, spread to 230,000+ computers in 150 countries within a day; UK hospitals fell back to paper registration, lab runners, and offline scanners | the campaign's blast radius is the denominator every interdiction claim must state (K6's floor) |
| 2017-05-12 | Hutchins, on vacation, reverse-engineered the sample in his bedroom before reading commentary; he found the malware queried a long, odd, unregistered domain — iuqerfsodp9ifjaposdfjhgosurijfaewrwergwea.com — early in execution and registered it to track infections | the sample-first rule: the binary before the narrative; the abort condition is read from the adversary's own control flow (K3's census method) |
| 2017-05-12 | The registered domain acted as the worm's killswitch: new infections checked it, found it live, and halted. Registration, a defensive act costing about the price of a domain, stopped the outbreak's growth | registration-as-defense: the cheapest piece of ground in the campaign is the one the adversary left unowned (K4) |
| 2017-05-12 onward | Hutchins and Kryptos Logic, with the UK's National Cyber Security Centre, kept the killswitch sinkhole alive for days against DDoS from Mirai offshoots while vendors shipped patches | the hold phase is real work with a capacity floor and a coordination matrix (K5); variants with new killswitch domains were registered by other researchers in turn, and one later variant shipped with no killswitch at all |
| 2017-05 | Asked about the hero framing, Hutchins defused it: "I sort of just registered this domain for tracking... I was just doing my job and I don't really think that I'm a hero at all" (Telegraph interview, carried in the Darknet Diaries ep. 73 transcript) | the interdiction's intent on record is observation, not glory — the tracker's register-first doctrine, stated by the figure himself |
| ~2018 | The same researcher had spent years operating botnet-tracking sinkholes — his own service joined botnets (Kelihos, Necurs) to observe controllers, and in 2016 he tracked down and persuaded the operator of a Mirai offshoot that had hit Lloyds Bank to stop it | the sinkhole is a standing instrument, not an emergency improvisation: observe, then persuade or interdict, with the ledger carrying both (K2/K5 doctrine) |
| 2019 | A fellow researcher who registered a later variant's killswitch held the domain about a year, collected millions of hits, offered it to a vendor whose legal department declined it, and handed it to a security firm's custody team instead (Darknet Diaries ep. 73) | custody outlives the holder: the handoff names a successor or a retirement plan, or the lever dies with its owner (K7) |
| 2014-2017 | The same figure, as a teenager, had written and sold banking-trojan code (UPAS Kit, 2012; merged into Kronos, 2014) under a pseudonymous partner's blackmail-tinged pressure — refusing the web-inject features at first, integrating them later under sunk-cost pressure, as he confessed in full on the record (Wired, May 2020) | the boundary this organ enforces was learned at cost by the lineage himself: never author, never operate, never execute adversary tooling; the refusal line exists, and so does the slide past it — the negative constraints below are the guardrail |
| 2017-08-03 | Arrested by the FBI at Las Vegas airport after DEF CON, six federal charges over Kronos; he had dismissed the black SUV outside the Airbnb that morning — "The FBI would never be so obvious" — and was wrong (Wired, May 2020) | epistemic humility on the adversary's intentions: a dismissed signal is still a recorded row; the runtime's "might be wrong" tempering applies to threat assessment, not only to conclusions |
| 2019-04-19 | Pleaded guilty to two of ten counts (conspiracy to commit wire fraud; distributing, selling, promoting, and advertising a device used to intercept electronic communications), stating: "I regret these actions and accept full responsibility for my mistakes. Having grown up, I've since been using the same skills that I misused several years ago for constructive purposes" | the skills are dual-use; the record is what separates the researcher from the criminal — documentation, authorization, and declared purpose (this organ's hard rules 3, 4, 5) |
| 2019-07-26 | Sentenced to time served plus a year of supervised release; the judge credited a turn to constructive use "well before he had faced justice" | the interdiction craft this organ ships is the constructive use the record credits: the same skills, pointed at the campaign's infrastructure instead of victims |

## What the skill keeps, and what it leaves

| Keeps (method, documented) | Leaves (era, myth, or another organ's lane) |
| -------------------------- | ------------------------------------------- |
| the sample-first reading order | the celebrity framing — the "hero who saved the world" narrative he himself refused |
| the abort-surface census (external checks with ownership state) | the malware-sample live-detonation question entirely: this organ reads control flow statically and never runs the sample |
| registration-as-defense under declared custody | the personal crime arc — kept ONLY as the ethics line and negative constraints in method-upgrade W6-W10, never as technique |
| the sinkhole as a standing observation instrument | victim-callback enrichment of any kind (hard rule 5) |
| the hold phase (capacity + coordination + counter-DDoS endurance) | any illusion that one registration is a takedown: variants re-armed the campaign until vendors patched |
| decay measured with denominators | the laundering of his own guilt into style — the understatement is a rule about evidence, not a persona to imitate |

## Sources consulted

* Wikipedia, "Marcus Hutchins" (read in full this census) —
  https://en.wikipedia.org/wiki/Marcus_Hutchins
* Andy Greenberg, "The Confessions of Marcus Hutchins, the Hacker Who
  Saved the Internet", Wired, May 12, 2020 (read through the sentencing
  arc this census; the truncated tail was carried multi-source by the
  Wikipedia record, which cites this piece throughout) —
  https://www.wired.com/story/confessions-marcus-hutchins-hacker-who-saved-the-internet
* Darknet Diaries, Episode 73: "WannaCry", transcript (read in full
  this census) — https://darknetdiaries.com/transcript/73
* TechCrunch, "The sinkhole that saved the internet", Jul 8, 2019 and
  "What CISOs need to learn from WannaCry", Jul 10, 2019 (headlines and
  opening record carried by the search pass this census; the sinkhole
  mechanics in the playbook cite the read-full records above instead)
* US DOJ, Eastern District of Wisconsin press release, "Marcus
  Hutchins Pleads Guilty to Creating and Distributing Kronos Banking
  Trojan and UPAS Kit", May 2019 — BOUNDED: the page did not render for
  capture this census; the two-count plea is corroborated by BBC News
  ("Marcus Hutchins spared US jail sentence over malware") and the
  Wikipedia record citing the release.
* Marcus Hutchins, "How to Accidentally Stop a Global Cyber Attacks",
  malwaretech.com, May 2017 — BOUNDED: the blog stood behind a bot wall
  this census; the registration-for-tracking intent is carried instead by
  the read-full Telegraph quote and the multi-source record.
