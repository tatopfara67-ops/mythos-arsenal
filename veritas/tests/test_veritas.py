"""Stdlib-only test suite for mythos-veritas.

Run from the repo root:
    python -m unittest discover -s tests -v

Positive control: examples/confirmed-xss.chain.json (disciplined chain).
Negative control: examples/hallucinated.chain.json (fabricated response
digest, missing state_after, missing falsification, empty invariant,
single run) - the classic shape of an AI-hallucinated finding.
"""
import copy
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mythos_veritas.gate import gate_chain          # noqa: E402
from mythos_veritas.report import render_report     # noqa: E402
from mythos_veritas.verify import verify_chain      # noqa: E402


def load_example(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


class StructureTests(unittest.TestCase):
    def test_confirmed_example_is_structurally_valid(self):
        self.assertEqual(verify_chain(load_example("confirmed-xss.chain.json")), [])

    def test_hallucinated_example_catches_fabricated_digest(self):
        problems = verify_chain(load_example("hallucinated.chain.json"))
        self.assertTrue(any("DIGEST MISMATCH" in p for p in problems), problems)

    def test_tampered_artifact_fails_verification(self):
        chain = copy.deepcopy(load_example("confirmed-xss.chain.json"))
        chain["evidence"]["response"]["raw"] += " "
        problems = verify_chain(chain)
        self.assertTrue(any("DIGEST MISMATCH" in p for p in problems), problems)


class GateTests(unittest.TestCase):
    def test_disciplined_confirmed_passes(self):
        result = gate_chain(load_example("confirmed-xss.chain.json"))
        self.assertTrue(result["passed"], result)
        self.assertEqual(result["blocking"], [])
        self.assertEqual(result["advisory"], [])

    def test_hallucinated_confirmed_is_blocked(self):
        result = gate_chain(load_example("hallucinated.chain.json"))
        self.assertFalse(result["passed"], result)
        self.assertTrue(
            any("DIGEST MISMATCH" in p for p in result["structural_problems"]),
            result["structural_problems"],
        )
        self.assertTrue(any("evidence.state_after" in b for b in result["blocking"]), result["blocking"])
        self.assertTrue(any("falsification" in b for b in result["blocking"]), result["blocking"])
        self.assertTrue(any("invariant" in b for b in result["blocking"]), result["blocking"])

    def test_suspected_gets_advisory_not_block(self):
        chain = load_example("confirmed-xss.chain.json")
        chain["verdict"] = "suspected"
        chain.pop("invariant")
        chain["reproductions"] = 1
        result = gate_chain(chain)
        self.assertTrue(result["passed"], result)
        self.assertEqual(result["blocking"], [])
        self.assertTrue(len(result["advisory"]) >= 2, result["advisory"])

    def test_legacy_disproven_without_refutation_is_blocked(self):
        """The legacy `disproven` token rides the alias adapter into the
        falsified branch and is held to the same bar."""
        chain = {
            "schema_version": "0.1",
            "chain_id": "MV-T-0001",
            "target": {"name": "taskboard-lite"},
            "hypothesis": "x",
            "verdict": "disproven",
            "created_at": "2026-12-27T00:00:00Z",
        }
        result = gate_chain(chain)
        self.assertFalse(result["passed"], result)
        self.assertEqual(result["verdict"], "falsified")
        self.assertTrue(any("refuting" in b for b in result["blocking"]), result["blocking"])

    def test_falsified_without_refutation_is_blocked(self):
        chain = {
            "schema_version": "0.1",
            "chain_id": "MV-T-0003",
            "target": {"name": "taskboard-lite"},
            "hypothesis": "x",
            "verdict": "falsified",
            "created_at": "2026-12-27T00:00:00Z",
        }
        result = gate_chain(chain)
        self.assertFalse(result["passed"], result)
        self.assertTrue(any("FALSIFIED" in b for b in result["blocking"]), result["blocking"])

    def test_falsified_with_refutation_passes(self):
        chain = {
            "schema_version": "0.1",
            "chain_id": "MV-T-0004",
            "target": {"name": "taskboard-lite"},
            "hypothesis": "x",
            "verdict": "falsified",
            "refuting_observation": "control run rejected the forged token (R-004)",
            "created_at": "2026-12-27T00:00:00Z",
        }
        self.assertEqual(verify_chain(chain), [])
        result = gate_chain(chain)
        self.assertTrue(result["passed"], result)

    def test_legacy_disproven_alias_normalizes_to_falsified(self):
        legacy = {
            "schema_version": "0.1",
            "chain_id": "MV-T-0005",
            "target": {"name": "taskboard-lite"},
            "hypothesis": "x",
            "verdict": "disproven",
            "refuting_observation": "control run rejected the forged token (R-004)",
            "created_at": "2026-12-27T00:00:00Z",
        }
        self.assertEqual(verify_chain(legacy), [])
        result = gate_chain(legacy)
        self.assertTrue(result["passed"], result)
        self.assertEqual(result["verdict"], "falsified")

    def test_missing_verdict_is_blocked(self):
        result = gate_chain({"chain_id": "MV-T-0002"})
        self.assertFalse(result["passed"], result)


class ReportTests(unittest.TestCase):
    def test_clean_report_renders_confirmed(self):
        chain = load_example("confirmed-xss.chain.json")
        text = render_report(chain, gate_chain(chain))
        self.assertIn("CONFIRMED (chain verified)", text)
        self.assertNotIn("GATE-BLOCKED", text)

    def test_blocked_report_never_prints_clean_confirmed(self):
        chain = load_example("hallucinated.chain.json")
        result = gate_chain(chain)
        text = render_report(chain, result)
        self.assertIn("GATE-BLOCKED", text)
        self.assertNotIn("CONFIRMED (chain verified)", text)
        self.assertIn("Why the gate blocked this report", text)


if __name__ == "__main__":
    unittest.main()
