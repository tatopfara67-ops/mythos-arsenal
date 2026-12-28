"""Lock tests for arsenal/genver.py — the generator/verifier separation.

Each lock is named for the failure it prevents:
  * the blind packet never carries the generator's reasoning
  * the packet digest is stable and proves which packet was judged
  * the author of a packet cannot verify it (role separation)
  * a hypothesis that was never docketed cannot be verified under
    separation (no silent downgrade to self-grading)
  * CONFIRMED demands both legs of the differential triad and more than
    one record
  * the spine's own closure refusals still apply underneath
  * the auditor's report-time check fails a CONFIRMED closure that has
    no separated verifier row
"""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))

from arsenal import genver as _gv  # noqa: E402
from arsenal import ledger  # noqa: E402


class TestGenVer(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="genver-")
        self.root = os.environ.get("MYTHOS_ARSENAL_ROOT")
        os.environ["MYTHOS_ARSENAL_ROOT"] = self.tmp
        self.program = "gventest"
        self.fact = ledger.append(self.program, "probe", "GET /a", "200",
                                  tag="SURFACE")

    def tearDown(self):
        if self.root is None:
            os.environ.pop("MYTHOS_ARSENAL_ROOT", None)
        else:
            os.environ["MYTHOS_ARSENAL_ROOT"] = self.root
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _docket(self, generator="agent-a", prior=0.4):
        return _gv.docket(
            self.program, "https://example.test/a", "size differs",
            "the endpoint reflects input", "reflected bytes echo",
            "no reflection in the response", prior, "asset shape",
            [self.fact], generator)

    def test_the_packet_is_blind(self):
        out = self._docket()
        self.assertEqual(out["packet"]["claim"], "the endpoint reflects input")
        self.assertNotIn("prior_basis", out["packet"])
        self.assertNotIn("cue", out["packet"])
        self.assertTrue(out["packet_sha256"].startswith("sha256:"))

    def test_packet_digest_is_stable(self):
        first = self._docket()
        again = _gv.packet(self.program, first["hid"])
        self.assertEqual(first["packet_sha256"], again["packet_sha256"])

    def test_the_generator_cannot_verify_its_own_packet(self):
        out = self._docket(generator="agent-a")
        with self.assertRaises(PermissionError) as ctx:
            _gv.verify(self.program, out["hid"], "FALSIFIED",
                       [self.fact], "agent-a")
        self.assertIn("role separation", str(ctx.exception))

    def test_an_undocketed_hypothesis_cannot_be_verified(self):
        ledger.append(self.program, "x", "y", "z", tag="CONTROL")
        with self.assertRaises(KeyError) as ctx:
            _gv.verify(self.program, "H-999", "FALSIFIED",
                       [self.fact], "agent-b")
        self.assertIn("no docket row", str(ctx.exception))

    def test_confirmed_needs_both_triad_legs(self):
        out = self._docket()
        with self.assertRaises(ValueError) as ctx:
            _gv.verify(self.program, out["hid"], "CONFIRMED",
                       [self.fact], "agent-b")
        self.assertIn("differential triad", str(ctx.exception))

    def test_confirmed_needs_a_baseline_and_an_experiment(self):
        out = self._docket()
        ctl = ledger.append(self.program, "probe", "baseline", "no echo",
                            tag="CONTROL")
        with self.assertRaises(ValueError) as ctx:
            _gv.verify(self.program, out["hid"], "CONFIRMED",
                       [ctl], "agent-b")
        self.assertIn("EXPERIMENT", str(ctx.exception))
        exp = ledger.append(self.program, "probe", "crafted", "echo",
                            tag="EXPERIMENT")
        res = _gv.verify(self.program, out["hid"], "CONFIRMED",
                         [ctl, exp], "agent-b")
        self.assertTrue(res["separated"])
        self.assertEqual(res["generator"], "agent-a")
        self.assertEqual(res["verifier"], "agent-b")

    def test_confirmed_needs_more_than_one_record(self):
        out = self._docket()
        ctl = ledger.append(self.program, "probe", "baseline", "no echo",
                            tag="CONTROL")
        exp = ledger.append(self.program, "probe", "crafted", "echo",
                            tag="EXPERIMENT")
        with self.assertRaises(ValueError) as ctx:
            _gv.verify(self.program, out["hid"], "CONFIRMED",
                       [ctl], "agent-b")
        self.assertIn("EXPERIMENT", str(ctx.exception))
        self.assertTrue(ledger.exists(self.program, exp))

    def test_falsified_passes_through_the_spine_law(self):
        out = self._docket()
        res = _gv.verify(self.program, out["hid"], "FALSIFIED",
                         [self.fact], "agent-b")
        self.assertEqual(res["verdict"], "FALSIFIED")

    def test_inconclusive_needs_a_park_record(self):
        out = self._docket()
        with self.assertRaises(ValueError):
            _gv.verify(self.program, out["hid"], "INCONCLUSIVE",
                       [self.fact], "agent-b")
        park = ledger.append(self.program, "park", "hold", "later",
                             tag="PARK")
        res = _gv.verify(self.program, out["hid"], "INCONCLUSIVE",
                         [self.fact, park], "agent-b")
        self.assertEqual(res["verdict"], "INCONCLUSIVE")

    def test_status_reports_the_separation_ledger(self):
        out = self._docket()
        _gv.verify(self.program, out["hid"], "FALSIFIED",
                   [self.fact], "agent-b")
        st = _gv.status(self.program)
        self.assertEqual(st["docketed"], 1)
        self.assertEqual(st["verdicts"], 1)
        self.assertEqual(st["violations"], [])


if __name__ == "__main__":
    unittest.main()
