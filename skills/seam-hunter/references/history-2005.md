# history-2005.md — the Samy worm case file: the mechanics, the hour-by-hour record, the case

The fact table grounding seam-hunter's scar ledger. Every row is
carried by the sources ledger (references/sources.md); the figure's
own account (the sa.my write-up, 2005-10-04) is the primary spine,
multi-sourced by the biography record and the contemporaneous press.

## 1. The target and the seam (as documented)

MySpace, autumn 2005: profile pages with a restricted markup
sandbox — character limits, filtered HTML. The figure's own account
of the opening: he examined "how they restrict things, what they
restrict" and found he could exceed the headline limit and smuggle
HTML through the filter (sa.my). The seam, in this organ's language:
the profile rendering trusted filtered user markup to be inert —
the filter was the only verifier, and the filter was bypassable.
The propagation surface: every viewer's browser executed the
profile's script with the viewer's session, and the viewer's own
profile became the next carrier.

## 2. The mechanics (as documented)

1. Filter evasion: the markup restrictions were evaded (the write-up
   links its own technical explanation and code page; contemporaneous
   press records the XSS class).
2. Payload, stage one: anyone viewing the profile got the figure's
   name added to their "heroes" list — "but most of all, Samy is my
   hero" (the payload line, on the record).
3. Payload, stage two: the viewer sent the figure a friend request,
   without consent.
4. Payload, stage three: the viewer's own profile was infected —
   the worm propagated to the next viewer of the viewer, "and after
   that, well, that's when things get difficult. The math, I mean."
   (sa.my). This is the cascade: each hop inherits the previous
   hop's trust — the friend graph carried the propagation.

## 3. The hour-by-hour record (the figure's own timestamps, sa.my)

| When (2005-10-04) | The count | The figure's own note |
| --- | --- | --- |
| 12:34 pm | 73 friends | the release — "I'm going to be famous…among my friends." |
| 8:35 am next morning (7h) | 74 friends, 221 requests | "Woah. I did not expect this much." — ~200 infected in 8 hours |
| 9:30 am | 480 requests | "Oh wait, it's exponential, isn't it. Oops." |
| 10:30 am | 518 friends, 561 requests | first anger from the infected; re-infection on re-view |
| 1:30 pm | 2,503 friends, 6,373 requests | "I'm canceling my account. This has gotten out of control." — the abort that touched the wrong object |
| 6:20 pm | 2,503 friends, 917,084 requests | refreshes at 3-second intervals: 918,268… 919,664… then past one million |
| 7:05 pm | the outage | "Nothing on myspace works" — the site dark while the staff cleaned it |
| 9:40 pm | recovery | the hero line persisting on cleaned profiles; the evening vow: "I am never doing anything even near illegal ever again." |

The count crossed one million unique logged-in users in under 20
hours — the fastest-spreading infection recorded to that date, by
the figure's own account and the press record.

## 4. The fear arc (documented, in the figure's own words)

The write-up documents the stress response in real time: excitement
("It's villainous. I was ecstatic."), the growth realization, anger
from victims, the fear of News Corporation's legal department
(Myspace had been acquired weeks earlier for $580 million — "I don't
want FOX after me"), the attempted abort, and the evening
resolution. The postmortem is an apology to the platform ("I'm sorry
myspace and FOX"). This arc is the D3 evidence row in the
full-spectrum profile — public conduct in documented crisis, cited
as behavior, never diagnosed.

## 5. The case record (as publicly documented)

* 2006: the residence was raided by the United States Secret Service
  and its Electronic Crimes Task Force (the biography record; the
  figure's own site carries the raid in his history).
* 2007: the plea — a felony count relating to the release, in a Los
  Angeles court; no prison; a $20,000 fine; three years probation;
  720 hours of community service; one computer, not connected to any
  network; no internet access during the term (the biography record,
  multi-sourced by the contemporaneous press: itnews on the
  sentencing, BetaNews on the interview record).
* 2008: the restrictions lifted; the independent research era began
  in the same year (the biography record's career table).

The organ's reading of the case, as negative constraints only: the
conviction prices the unauthorized release — not the craft of
reading the seam, which the post-2008 corpus continued to practice
legally for two decades on owned equipment with disclosure. The
craft and the license are separated in the record itself, and the
organ ships the first and gates the second behind hard rule 2.

## 6. What the case teaches the organ (the scar rows, restated)

1. The exponent was discovered live (W1) → the cascade model is a
   pre-build gate (M3, hard rule 1).
2. The abort touched the operator, not the propagation (W2) → the
   abort surface is owned before release (hard rule 3).
3. Authorization was priced in fear after the fact (W3) → priced
   before contact, on the record (hard rule 2).
4. The release's reward loop was fame (W4) → the gates own the
   release, the demo is the recognition surface (hard rule 7).
