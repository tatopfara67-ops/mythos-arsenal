# description-depth.md — the frontmatter depth, carried on record

The routing description in SKILL.md keeps the organ's role and
its activation clause; the depth it carried in earlier
frontmatter lives here, unchanged. Load when auditing why the
description says what it says.

The routing description above keeps the organ's role and
its activation clause; the depth it carried in the
frontmatter lives here, unchanged.

Three attack families live here because they share one root cause (code trusts
inherited or ambient object properties it never validated): prototype
pollution (a recursive merge writes attacker keys into Object.prototype and
every object downstream inherits them — client-side via URL/hash/JSON sources,
server-side via JSON bodies in Node), DOM clobbering (HTML named elements
become window globals and shadow the references scripts trust), and
postMessage origin confusion (message listeners trusting sender origins
loosely). Carries the WWH registers, the source→gadget→sink hunting order, and
the no-DoS law for server-side pollution detection (Heyes' safe black-box
techniques: harmless canary properties whose only footprint is an observable
response difference). Since v1.2.0 the organ carries the executable method
layer (A16) — a mechanical critique of the Heyes art's floors (DOM-Invader
delivery, error side effects as the only oracle, gadget hunting before
merge-surface mapping, library versions unpinned, single-shot pollution
claims) shipped as protocol M1–M4: the merge-surface inventory, the calibrated
oracle ladder (read-back → signature → refused crash), the __proto__
differential with same-shape controls, and the version-pinned gadget matrix.
Since v1.5.0 the payload corpus deepens (A19): the DOM-clobbering probe
families and the self-owned-both-ends postMessage probe enter the versioned
corpus (corpus.json 1.1.0) — the object-model catalog's probe tables now
resolve to byte-exact entries instead of prose shapes. Since v1.6.0 the
extreme tier rides the weapons vault (A19e): the browser gadget seams from the
Widespread prototype pollution gadgets research — the fetch-API
Object.prototype.body default (PP-013) and the GTM sequence gadget reaching an
eval-family sink (PP-014, the published es.wordpress.org vector) — join corpus
1.2.0, and extreme-tier bytes release only through the arsenal's
`payload_release` gate: instruction-override attempts refused and ledgered,
weaponized classes banned outright, one scope-authorized target per call, the
gate's decision accuracy itself measured by the labeled bench
(`payload_bench`).
