"""compliance_map — the framework crosswalk as a tool.

Enterprise buyers audit against frameworks (OWASP WSTG, OWASP ASVS,
PTES), not against bug-bounty triage vocabularies. This tool maps the
corpus's own routing vocabulary — organs and finding classes — onto
the framework rows they cover, from the shipped, version-pinned
crosswalk in the compliance-cartographer bundle.

The mapping is CATEGORY-LEVEL by design (WSTG categories, ASVS
chapters, PTES phases): sub-item citations are added per engagement
from the framework texts the buyer provides. A row the corpus does
not cover is returned as an honest hollow (empty list + note), never
fabricated — a coverage matrix that overstates coverage is worse than
no matrix.
"""

import json
import os

from .. import paths

_MODULE = "compliance-cartographer"
_CROSSWALK_RELPATH = os.path.join("references", "crosswalk.json")

_FRAMEWORK_KEYS = ("wstg", "asvs", "ptes")


def _crosswalk_path() -> str:
    return os.path.join(paths.skills_dir(), _MODULE, _CROSSWALK_RELPATH)


def _load_crosswalk() -> dict:
    with open(_crosswalk_path(), encoding="utf-8") as fh:
        return json.load(fh)


def _normalize(target: str) -> str:
    return (target or "").strip().lower().replace(" ", "_")


def _candidates(target: str):
    """Lookup keys for a target: organs ship dash-case
    (auth-boundary-mapper), finding classes snake_case (idor); accept
    either spelling for both."""
    raw = (target or "").strip().lower()
    return [raw, raw.replace("-", "_"), raw.replace("_", "-")]


def compliance_map(target: str, framework: str = "") -> dict:
    """Map one organ or finding class onto the framework rows it covers.

    `target` is an organ name (the bundle name, e.g. auth-boundary-mapper)
    or a finding class (the vrt_classify vocabulary, e.g. idor).
    `framework` optionally filters to one of: wstg, asvs, ptes.

    Returns the category-level rows from the shipped, version-pinned
    crosswalk, the framework versions in force, and the notes —
    including the honest hollows: a target with no row in a framework
    comes back with an empty list and the note that says so. An
    engine-tier organ is refused (engine cognition is not engagement
    surface); an unknown target is refused with the supported list.
    """
    walk = _load_crosswalk()
    fw = (framework or "").strip().lower()
    if fw and fw not in _FRAMEWORK_KEYS:
        raise ValueError(
            "framework %r not supported — supported: %s (or omit for all)"
            % (framework, ", ".join(_FRAMEWORK_KEYS)))

    kind = None
    entry = None
    key = None
    for cand in _candidates(target):
        if cand in walk["organs"]:
            kind, entry, key = "organ", walk["organs"][cand], cand
            break
        if cand in walk["finding_classes"]:
            kind, entry, key = ("finding_class",
                                walk["finding_classes"][cand], cand)
            break
    if kind is None:
        excluded = {str(n).lower() for n in walk.get("engine_tier_excluded", [])}
        if any(cand in excluded for cand in _candidates(target)):
            raise ValueError(
                "%s is an engine-tier organ — engine cognition is not "
                "engagement surface and appears in no coverage matrix"
                % target)
        raise ValueError(
            "target %r not supported — supported organs: %s; supported "
            "finding classes: %s (see the compliance-cartographer bundle's "
            "references/crosswalk.json)"
            % (target, ", ".join(sorted(walk["organs"])),
               ", ".join(sorted(walk["finding_classes"]))))

    maps = {f: list(entry.get(f, [])) for f in _FRAMEWORK_KEYS}
    if fw:
        maps = {fw: maps[fw]}
    notes = []
    if entry.get("note"):
        notes.append(entry["note"])
    hollows = [f for f in maps if not maps[f]]
    if hollows and not entry.get("note"):
        notes.append("no row in: %s — the honest hollow is stated, not "
                     "hidden" % ", ".join(hollows))

    return {
        "target": key,
        "kind": kind,
        "maps": maps,
        "notes": notes,
        "frameworks": {
            f: {"name": walk["frameworks"][f]["name"],
                "version": walk["frameworks"][f]["version"]}
            for f in maps
        },
        "mapping_scope": walk["mapping_scope"],
        "resolved": True,
    }
