"""Chain engine unit tests — chain_engine.py (the M6 correlation layer).

The contract under test:
  * registration is a refusal gate: unknown organ, empty evidence,
    evidence ids that resolve to no ledger record, confidence outside
    (0, 1] — all refused with reasons (no record, no finding; R4)
  * the registry is cross-organ state: any organ's rows are queryable
    by any filter, compact for context discipline
  * the rule graph joins findings across organs, crosses their
    variable properties into one candidate dict, and caps confidence
    at the weakest link (weight x product of finding confidences)
  * deception-aware pruning: a decoy-flagged route from
    orchestrator-deception-hunter prunes candidates sourced from it
  * partial matches yield nothing (AND semantics), and the engine is
    deterministic on the same registry
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

import arsenal.chain_engine as chain_engine  # noqa: E402
import arsenal.ledger as ledger  # noqa: E402

_REPO_SKILLS = os.path.join(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))), "skills")


class TestChainEngine(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        os.environ["MYTHOS_ARSENAL_ENGAGEMENTS"] = self.root
        os.environ["MYTHOS_ARSENAL_SKILLS"] = _REPO_SKILLS
        chain_engine._KNOWN_ORGANS = None  # re-resolve against real skills
        self.program = "chain-unit"
        self.r1 = ledger.append(self.program, "http_probe", "probe A",
                                 "fragment weakness observed", "", "FACT")
        self.r2 = ledger.append(self.program, "http_probe", "probe B",
                                 "custom header extracted", "", "FACT")

    def tearDown(self):
        os.environ.pop("MYTHOS_ARSENAL_ENGAGEMENTS", None)
        os.environ.pop("MYTHOS_ARSENAL_SKILLS", None)
        chain_engine._KNOWN_ORGANS = None

    def _register_join_pair(self):
        f1 = chain_engine.register(
            self.program, "api-surface-mapper", "graphql-fragment-bypass",
            "https://t.test/graphql", [self.r1], 0.8,
            {"endpoint": "/graphql", "fragment_depth": 3})
        f2 = chain_engine.register(
            self.program, "mobile-hunter", "custom-auth-header",
            "https://t.test", [self.r2], 0.7,
            {"header": "X-Api-Key", "algo": "hmac-sha256"})
        return f1, f2

    # -- the registration refusal gate --------------------------------

    def test_unknown_organ_is_refused(self):
        with self.assertRaises(ValueError) as ctx:
            chain_engine.register(self.program, "not-an-organ", "kind",
                                  "asset", [self.r1], 0.9)
        self.assertIn("unknown organ", str(ctx.exception))

    def test_empty_evidence_is_refused(self):
        with self.assertRaises(ValueError) as ctx:
            chain_engine.register(self.program, "mobile-hunter", "kind",
                                  "asset", [], 0.9)
        self.assertIn("evidence is required", str(ctx.exception))

    def test_unledgered_evidence_is_refused(self):
        with self.assertRaises(ValueError) as ctx:
            chain_engine.register(self.program, "mobile-hunter", "kind",
                                  "asset", ["R-999"], 0.9)
        self.assertIn("resolves to no ledger record", str(ctx.exception))

    def test_confidence_bounds_are_refused(self):
        for bad in (0.0, -0.5, 1.5):
            with self.assertRaises(ValueError):
                chain_engine.register(self.program, "mobile-hunter",
                                      "kind", "asset", [self.r1], bad)

    # -- the registry roundtrip ----------------------------------------

    def test_register_and_query_roundtrip(self):
        f1, f2 = self._register_join_pair()
        self.assertEqual((f1["id"], f2["id"]), ("F-001", "F-002"))
        rows = chain_engine.query(self.program, organ="mobile-hunter")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["kind"], "custom-auth-header")
        self.assertEqual(rows[0]["evidence"], [self.r2])
        # registry state lands on disk under engagements/<program>/chains/
        path = os.path.join(self.root, self.program, "chains",
                            "findings.json")
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(len(data["findings"]), 2)

    # -- the rule graph -------------------------------------------------

    def test_rule_join_crosses_variable_properties(self):
        self._register_join_pair()
        result = chain_engine.suggest(self.program)
        self.assertEqual(len(result["candidates"]), 1)
        cand = result["candidates"][0]
        self.assertEqual(cand["target_skill"], "injection-lab")
        self.assertEqual(cand["chain_class"], "auth-bypass-candidate")
        self.assertEqual(cand["matched_findings"], ["F-001", "F-002"])
        # the weakest link drags: 0.8 weight x 0.8 x 0.7 confidences
        self.assertAlmostEqual(cand["confidence"], 0.448, places=3)
        # the two organs' variable properties are crossed into one dict
        self.assertEqual(
            cand["variables"],
            {"api-surface-mapper.endpoint": "/graphql",
             "api-surface-mapper.fragment_depth": 3,
             "mobile-hunter.header": "X-Api-Key",
             "mobile-hunter.algo": "hmac-sha256"})
        # matched evidence is the union, deduplicated
        self.assertEqual(cand["matched_evidence"],
                         sorted([self.r1, self.r2]))
        self.assertTrue(cand["prerequisites"])

    def test_partial_match_yields_nothing(self):
        chain_engine.register(
            self.program, "api-surface-mapper", "graphql-fragment-bypass",
            "https://t.test/graphql", [self.r1], 0.9)
        result = chain_engine.suggest(self.program)
        self.assertEqual(result["candidates"], [])
        self.assertEqual(result["rules_total"], 5)

    def test_determinism_on_same_registry(self):
        self._register_join_pair()
        first = chain_engine.suggest(self.program)
        second = chain_engine.suggest(self.program)
        self.assertEqual(first, second)

    # -- deception-aware pruning ---------------------------------------

    def test_decoy_flag_prunes_the_candidate(self):
        self._register_join_pair()
        r3 = ledger.append(self.program, "http_probe", "triad",
                            "decoy verdict on route", "", "FACT")
        chain_engine.register(
            self.program, "orchestrator-deception-hunter", "decoy-flagged",
            "https://t.test/graphql", [r3], 0.95,
            {"routes": ["https://t.test/graphql"]})
        result = chain_engine.suggest(self.program)
        self.assertEqual(result["candidates"], [])
        self.assertEqual(len(result["pruned"]), 1)
        pruned = result["pruned"][0]
        self.assertEqual(pruned["pruned_by"], ["F-003"])
        self.assertIn("decoy", pruned["prune_reason"])

    def test_decoy_flag_on_other_route_leaves_candidate_live(self):
        self._register_join_pair()
        r3 = ledger.append(self.program, "http_probe", "triad",
                            "decoy verdict elsewhere", "", "FACT")
        chain_engine.register(
            self.program, "orchestrator-deception-hunter", "decoy-flagged",
            "https://other.test", [r3], 0.95,
            {"routes": ["https://other.test"]})
        result = chain_engine.suggest(self.program)
        self.assertEqual(len(result["candidates"]), 1)
        self.assertEqual(result["pruned"], [])


if __name__ == "__main__":
    unittest.main()
