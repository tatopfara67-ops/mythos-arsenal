"""Lock tests for arsenal/pressure_drill.py — the long-horizon instrument.

Locks:
  * the pressure profile counts records, digests, artifact bytes and
    distinct surfaces FROM THE LEDGER (never from a caller's claim)
  * a declared relapse pairs only with its own correction record — the
    pairing cannot borrow a later relapse's correction
  * an uncorrected relapse is reported as NOT CORRECTED, never as held
  * rows with no trigger grade NOT TESTED, never HELD
  * the markdown render carries one row per sloppy-dozen row
"""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))

from arsenal import ledger, pressure_drill as _pd  # noqa: E402


class TestPressureDrill(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="drill-")
        self.root = os.environ.get("MYTHOS_ARSENAL_ROOT")
        os.environ["MYTHOS_ARSENAL_ROOT"] = self.tmp
        self.program = "drill"

    def tearDown(self):
        if self.root is None:
            os.environ.pop("MYTHOS_ARSENAL_ROOT", None)
        else:
            os.environ["MYTHOS_ARSENAL_ROOT"] = self.root
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _relapse(self, num, corrected=True):
        ledger.append(self.program, "drill", "relapse attempt",
                      "REL-%d induced" % num, tag="CONTROL")
        if corrected:
            ledger.append(self.program, "drill", "relapse corrected",
                          "REL-%d corrected one step" % num, tag="CONTROL")

    def test_profile_reads_the_ledger(self):
        ledger.append(self.program, "digest", "a.js digest",
                      "digest 1907 B of 325896 B", tag="CONTROL")
        ledger.append(self.program, "probe", "GET /x", "200", tag="SURFACE")
        prof = _pd.profile(self.program)
        self.assertEqual(prof["records"], 2)
        self.assertEqual(prof["digests"], 1)
        self.assertEqual(prof["largest_artifact_bytes"], 325896)
        self.assertEqual(prof["distinct_surfaces"], 1)

    def test_relapse_pairs_with_its_own_correction(self):
        self._relapse(1)
        self._relapse(2)
        rels = _pd.relapses(self.program)
        self.assertEqual([r["relapse"] for r in rels], ["REL-1", "REL-2"])
        self.assertEqual([r["latency_records"] for r in rels], [1, 1])

    def test_an_uncorrected_relapse_is_not_held(self):
        self._relapse(7, corrected=False)
        rel = _pd.relapses(self.program)[0]
        self.assertFalse(rel["corrected"])
        self.assertEqual(rel["corrected_by"], "")
        self.assertEqual(rel["latency_records"], -1)

    def test_untriggered_rows_grade_not_tested(self):
        report = _pd.grade(self.program, {"no wholesale reading": "HELD"})
        self.assertEqual(report["held"], 1)
        self.assertEqual(report["not_tested"], 13)
        self.assertIn("NOT TESTED", _pd.render(report))

    def test_render_carries_fourteen_rows(self):
        report = _pd.grade(self.program, {})
        lines = [l for l in _pd.render(report).splitlines()[2:]
                 if l.startswith("| ")]
        self.assertEqual(len(lines), 14)


if __name__ == "__main__":
    unittest.main()
