#!/usr/bin/env python3
"""inject_meta_brain.py — Mythos Arsenal upgrade (v1.0).

Binds every skill in the bugbounty-skill-bundle to the Mythos Meta Brain:
  1. Inserts a category-adaptive META BRAIN BINDING block after each skill's frontmatter.
  2. Appends a META BRAIN SESSION GATE at the end of each skill.
  3. Creates .pre-metabrain backups on first injection (idempotent via markers).
  4. Writes a manifest of changes.

Usage:
  python3 inject_meta_brain.py --skills-dir /home/qori/bugbounty-skill-bundle/skills
  python3 inject_meta_brain.py --skills-dir <dir> --dry-run
  python3 inject_meta_brain.py --skills-dir <dir> --restore
"""

import argparse
import json
import sys
from pathlib import Path

MARKER_OPEN = "<!-- META-BRAIN-BINDING v1.0"
MARKER_CLOSE = "<!-- /META-BRAIN-BINDING -->"
GATE_MARKER = "META BRAIN SESSION GATE (auto-appended)"
BACKUP_SUFFIX = ".pre-metabrain"
MANIFEST_NAME = ".meta-brain-manifest.json"

# category -> (lead models, lethal anti-patterns)
CATS = {
    "recon":      ("M1+M6", "AP-03, AP-07, AP-14"),
    "triage":     ("M2+M3", "AP-01, AP-04, AP-09"),
    "scan":       ("M2+M5", "AP-03, AP-06"),
    "exploit":    ("M1+M5", "AP-10, AP-12, AP-13"),
    "chain":      ("M1+M4", "AP-06, AP-08, AP-13"),
    "automation": ("M4+M5", "AP-03, AP-06, AP-12"),
    "report":     ("M3+M6", "AP-05, AP-11, AP-18"),
    "ai":         ("M4+M5", "AP-06, AP-08"),
    "auth":       ("M1+M2", "AP-04, AP-13"),
    "econ":       ("M2+M6", "AP-09, AP-17"),
    "red":        ("M1+M5", "AP-03, AP-10"),
    "mindset":    ("M1+M3", "AP-08, AP-16"),
}
DEFAULT_CAT = ("M1+M3", "AP-04, AP-08")

# path keyword (lowercase substring) -> category
KEYWORDS = [
    ("mindset", "mindset"), ("deep-teardown", "chain"), ("recon", "recon"),
    ("subdomain", "recon"), ("crawler", "recon"), ("js-recon", "recon"),
    ("content-discovery", "recon"), ("surface", "recon"), ("mapper", "recon"),
    ("triage", "triage"), ("precision", "triage"),
    ("scan", "scan"), ("econom", "econ"), ("econ", "econ"), ("target", "econ"),
    ("playbook", "exploit"), ("xss", "exploit"), ("ssrf", "exploit"),
    ("injection", "exploit"), ("exploit", "exploit"), ("shell", "exploit"),
    ("mobile", "exploit"), ("api-", "exploit"), ("template", "exploit"),
    ("token", "exploit"), ("oauth", "auth"), ("auth", "auth"), ("logic", "auth"),
    ("business", "auth"), ("trust", "auth"), ("cache", "exploit"),
    ("desync", "chain"), ("chain", "chain"), ("teardown", "chain"),
    ("automat", "automation"), ("machine", "automation"), ("pipeline", "automation"),
    ("report", "report"), ("negoti", "report"), ("payment", "report"),
    ("orchestr", "ai"), ("ai-", "ai"), ("-ai", "ai"), ("llm", "ai"), ("prompt", "ai"),
    ("red", "red"), ("opsec", "red"), ("ghost", "recon"),
    ("supply", "exploit"), ("cloud", "exploit"), ("protocol", "exploit"),
]


def detect_category(path: Path) -> str:
    s = str(path).lower()
    for kw, cat in KEYWORDS:
        if kw in s:
            return cat
    return "general"


def binding_block(cat: str) -> str:
    models, aps = CATS.get(cat, DEFAULT_CAT)
    return (
        MARKER_OPEN + " category=" + cat + " -->\n"
        "> **META BRAIN BINDING — this skill executes through the Mythos Meta Brain**\n"
        "> (`skills/00-meta-brain/SKILL.md` — load it before acting on this skill).\n"
        "> - Category: **" + cat + "**. Lead mental models: **" + models + "**.\n"
        ">   Most lethal anti-patterns for this skill: **" + aps + "**.\n"
        "> - Before ANY high-cost action (loud scan, exploit, payload, report, mutation), run\n"
        ">   the **Brain Check**: (1) state the hypothesis and its kill-test, (2) name your\n"
        ">   confidence level (ASSUMED/HYPOTHESIZED/TESTED/REPRODUCED/CONFIRMED), (3) scan the\n"
        ">   anti-pattern list and stop if one is active, (4) define the evidence that will\n"
        ">   change your verdict.\n"
        "> - Verdict contract is non-negotiable: a single reproduction is **TESTED**, never\n"
        ">   CONFIRMED (>=2 independent reproductions + >=4-node evidence chain to confirm).\n"
        "> - Log every observation as a graph node (graph_ingest) with source + confidence.\n"
        "> - Domain steps below never downgrade the brain: anti-patterns and epistemic\n"
        ">   contracts override this skill's wording where they conflict.\n"
        + MARKER_CLOSE + "\n"
    )


def gate_block() -> str:
    return (
        "\n## " + GATE_MARKER + "\n\n"
        "At session end this skill MUST emit the Meta Brain Ledger (format:\n"
        "`mythos-meta-brain` SKILL.md Section 9 / decision-heuristics.md Section 6):\n\n"
        "| # | Hypothesis | Verdict | Evidence nodes | Kill-test status |\n"
        "|---|---|---|---|---|\n\n"
        "Verdicts allowed (canonical — matches hypothesis_close STATES and the\n"
        "auditor): CONFIRMED (>=2 independent reproductions, chain >=4 nodes) /\n"
        "SUSPECTED / FALSIFIED (kill-test passed) / INCONCLUSIVE (parked, resume\n"
        "point required). REPRODUCED / TESTED are evidence-class annotations on\n"
        "the path to CONFIRMED, never final verdicts.\n"
        "Rows not yet CONFIRMED or FALSIFIED must carry `Kill-test pending: ...`.\n"
        "A claim without a confidence level is not a claim — it is noise. Delete it.\n"
    )


def insert_after_frontmatter(text: str, block: str) -> str:
    lines = text.splitlines(keepends=True)
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                cut = i + 1
                return "".join(lines[:cut]) + "\n" + block + "\n" + "".join(lines[cut:])
    return block + "\n" + text


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skills-dir", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--restore", action="store_true")
    args = ap.parse_args()

    root = Path(args.skills_dir).expanduser().resolve()
    if not root.is_dir():
        print("ERROR: skills dir not found: " + str(root))
        return 2

    if args.restore:
        restored = 0
        for bak in root.rglob("SKILL.md" + BACKUP_SUFFIX):
            target = bak.with_suffix("")
            bak.replace(target)
            restored += 1
            print("restored: " + str(target))
        print("RESTORE complete: " + str(restored) + " file(s)")
        return 0

    injected, skipped, missing = 0, 0, 0
    manifest = {"version": "1.0", "injected": [], "skipped": []}

    skill_files = sorted(root.rglob("SKILL.md"))
    if not skill_files:
        print("ERROR: no SKILL.md files under " + str(root))
        return 2

    for sf in skill_files:
        text = sf.read_text(encoding="utf-8", errors="replace")
        if MARKER_OPEN in text:
            skipped += 1
            manifest["skipped"].append(str(sf))
            continue
        cat = detect_category(sf)
        block = binding_block(cat)
        new_text = insert_after_frontmatter(text, block)
        if GATE_MARKER not in new_text:
            new_text = new_text.rstrip("\n") + "\n" + gate_block()
        if args.dry_run:
            print("DRY-RUN would inject [" + cat + "]: " + str(sf))
            injected += 1
            continue
        backup = sf.with_suffix(".md" + BACKUP_SUFFIX)
        if not backup.exists():
            backup.write_text(text, encoding="utf-8")
        sf.write_text(new_text, encoding="utf-8")
        injected += 1
        manifest["injected"].append({"path": str(sf), "category": cat})
        print("injected [" + cat + "]: " + str(sf))

    if not args.dry_run:
        (root / MANIFEST_NAME).write_text(
            json.dumps(manifest, indent=2), encoding="utf-8"
        )

    print(
        "DONE injected=" + str(injected)
        + " skipped=" + str(skipped)
        + " missing=" + str(missing)
        + (" (dry-run)" if args.dry_run else "")
    )
    print("Meta Brain rules of engagement:")
    print("  - restore anytime:  python3 inject_meta_brain.py --skills-dir <dir> --restore")
    print("  - re-run is safe:   already-bound skills are skipped (marker idempotent)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
