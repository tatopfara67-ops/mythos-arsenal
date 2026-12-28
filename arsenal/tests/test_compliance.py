"""The compliance crosswalk suite — the enterprise-mapping tool and its
shipped data locked: every organ and finding class resolves (or states
its hollow), the frameworks are version-pinned, the honest hollows are
admitted rather than faked, and the engine tier is refused as
non-surface. The lock follows the corpus's own law: a coverage map
that overstates coverage is worse than no map."""
import json
import os
import unittest

from arsenal.tools import compliance
from arsenal.tools import mythos as _mythos

_TREE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))


class TestComplianceMap(unittest.TestCase):

    def test_organ_maps_resolve(self):
        out = compliance.compliance_map("auth-boundary-mapper")
        self.assertTrue(out["resolved"])
        self.assertEqual(out["kind"], "organ")
        self.assertEqual(out["maps"]["wstg"],
                         ["WSTG-ATHN", "WSTG-ATHZ"])
        self.assertEqual(out["maps"]["asvs"], ["V2", "V4"])
        self.assertIn("vulnerability-analysis", out["maps"]["ptes"])

    def test_finding_class_maps_resolve(self):
        idor = compliance.compliance_map("idor")
        self.assertEqual(idor["kind"], "finding_class")
        self.assertEqual(idor["maps"]["wstg"], ["WSTG-ATHZ"])
        self.assertEqual(idor["maps"]["asvs"], ["V4"])
        sqli = compliance.compliance_map("sql_injection")
        self.assertEqual(sqli["maps"]["wstg"], ["WSTG-INPV"])
        self.assertEqual(sqli["maps"]["asvs"], ["V5"])

    def test_honest_hollows_admitted_not_faked(self):
        # AI surfaces predate both frameworks: the hollow is stated,
        # never papered over with a nearest-row fake
        prompt = compliance.compliance_map("ai_prompt_injection")
        self.assertEqual(prompt["maps"]["wstg"], [])
        self.assertEqual(prompt["maps"]["asvs"], [])
        self.assertTrue(prompt["notes"], "the hollow must carry its note")
        mirror = compliance.compliance_map("mirror-hunter")
        self.assertEqual(mirror["maps"]["wstg"], [])
        self.assertTrue(mirror["notes"])

    def test_framework_filter(self):
        out = compliance.compliance_map("idor", framework="wstg")
        self.assertEqual(sorted(out["maps"]), ["wstg"])
        self.assertEqual(out["maps"]["wstg"], ["WSTG-ATHZ"])
        self.assertIn("wstg", out["frameworks"])
        self.assertNotIn("asvs", out["frameworks"])

    def test_unknown_target_refused_with_supported_list(self):
        with self.assertRaises(ValueError) as ctx:
            compliance.compliance_map("nosuch-organ")
        self.assertIn("auth-boundary-mapper", str(ctx.exception))
        self.assertIn("idor", str(ctx.exception))

    def test_unknown_framework_refused(self):
        with self.assertRaises(ValueError) as ctx:
            compliance.compliance_map("idor", framework="iso")
        self.assertIn("wstg", str(ctx.exception))

    def test_engine_tier_refused_as_non_surface(self):
        for engine_organ in ("glm-self-model", "token-thrift",
                             "mythos-cortex", "council-convener"):
            with self.assertRaises(ValueError) as ctx:
                compliance.compliance_map(engine_organ)
            self.assertIn("engine-tier", str(ctx.exception))

    def test_every_vrt_finding_class_is_mapped(self):
        """The finding side of the crosswalk cannot lag the triage
        vocabulary: every class vrt_classify supports carries a
        crosswalk row (possibly all-empty with its stated hollow)."""
        walk = compliance._load_crosswalk()
        missing = set(_mythos.FINDING_CLASSES) - set(walk["finding_classes"])
        self.assertFalse(
            missing,
            "crosswalk.json is missing finding classes: %s" % sorted(missing))
        extra = set(walk["finding_classes"]) - set(_mythos.FINDING_CLASSES)
        self.assertFalse(
            extra,
            "crosswalk.json carries unknown finding classes: %s" % sorted(extra))

    def test_frameworks_version_pinned(self):
        """An unpinned framework reference cannot be audited: every
        framework in the crosswalk carries its version, and the WSTG
        category / ASVS chapter sets are the full official sets."""
        walk = compliance._load_crosswalk()
        for fw in ("wstg", "asvs", "ptes"):
            self.assertIn("version", walk["frameworks"][fw])
            self.assertTrue(walk["frameworks"][fw]["version"])
        self.assertEqual(len(walk["frameworks"]["wstg"]["categories"]), 12)
        self.assertEqual(len(walk["frameworks"]["asvs"]["chapters"]), 14)

    def test_every_mapped_row_id_exists_in_the_framework_sets(self):
        """No fabricated row ids: every WSTG/ASVS/PTES id the map
        returns exists in the shipped framework tables."""
        walk = compliance._load_crosswalk()
        wstg_ids = set(walk["frameworks"]["wstg"]["categories"])
        asvs_ids = set(walk["frameworks"]["asvs"]["chapters"])
        ptes_ids = set(walk["frameworks"]["ptes"]["phases"])
        for side in ("organs", "finding_classes"):
            for name, entry in walk[side].items():
                for row in entry.get("wstg", []):
                    self.assertIn(row, wstg_ids,
                                  "%s maps unknown WSTG id %s" % (name, row))
                for row in entry.get("asvs", []):
                    self.assertIn(row, asvs_ids,
                                  "%s maps unknown ASVS id %s" % (name, row))
                for row in entry.get("ptes", []):
                    self.assertIn(row, ptes_ids,
                                  "%s maps unknown PTES phase %s" % (name, row))

    def test_the_bundle_doctrine_locks_the_discipline(self):
        """The compliance-cartographer organ ships its four honest
        states, its evidence-citation rule, and its hollows register —
        the matrix discipline is not prose decoration, it is the
        deliverable's contract."""
        skill = os.path.join(_TREE_ROOT, "skills",
                             "compliance-cartographer", "SKILL.md")
        with open(skill, encoding="utf-8") as fh:
            body = fh.read()
        for anchor in ("TESTED", "PARTIAL", "NOT-TESTED",
                       "NOT-APPLICABLE", "No row without a record",
                       "hollows are stated, never papered",
                       "crosswalk.json", "compliance_map",
                       "coverage-matrix.md", "Falsifiers"):
            self.assertIn(anchor, body,
                          "the compliance-cartographer doctrine lost its "
                          "%s anchor" % anchor)


if __name__ == "__main__":
    unittest.main()
