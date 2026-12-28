"""Auditor check 11 — the report-time lock on generator/verifier
separation. A CONFIRMED closure with no separated verifier row fails the
report; an engagement without a docket is graded on the other checks and
says so.
"""
import importlib.util
import os
import sys
import tempfile
import unittest

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(_HERE)))

from arsenal import genver as _gv  # noqa: E402
from arsenal import ledger  # noqa: E402

_ROOT = os.path.dirname(os.path.dirname(_HERE))
_SPEC = importlib.util.spec_from_file_location(
    "audit_report_genver", os.path.join(_ROOT, "auditor",
                                        "audit_report.py"))
AR = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(AR)


REPORT = """# Report

### H-001 the endpoint reflects input

facts: R-001 surface
Closure: {closure}
"""


class TestGenVerAudit(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="genver-audit-")
        os.environ["MYTHOS_ARSENAL_ROOT"] = self.root
        self.program = "genver-audit"
        self.ledger_dir = os.path.join(self.root, "engagements",
                                       self.program, "ledger")
        self.report = os.path.join(self.root, "report.md")
        self.fact = ledger.append(self.program, "probe", "GET /a", "200",
                                  tag="SURFACE")

    def tearDown(self):
        os.environ.pop("MYTHOS_ARSENAL_ROOT", None)

    def _audit(self, closure):
        with open(self.report, "w", encoding="utf-8") as fh:
            fh.write(REPORT.format(closure=closure))
        return AR.audit(self.report, ledger_dir=self.ledger_dir)

    def _msgs(self, results, status=None):
        return [m for s, m in results if status is None or s == status]

    def test_no_docket_is_reported_as_not_asserted(self):
        msgs = self._msgs(self._audit("INCONCLUSIVE"))
        self.assertTrue(any("separation not asserted" in m for m in msgs))

    def test_confirmed_without_a_verifier_row_fails(self):
        _gv.docket(self.program, "https://t.lab/a", "obs", "claim",
                   "pred", "falsifier", 0.4, "basis", [self.fact],
                   "agent-a")
        fails = self._msgs(self._audit("CONFIRMED"), "FAIL")
        self.assertTrue(any("without a separated verifier row" in m
                            for m in fails), fails)

    def test_a_separated_confirmed_closure_passes_check_11(self):
        out = _gv.docket(self.program, "https://t.lab/a", "obs", "claim",
                         "pred", "falsifier", 0.4, "basis", [self.fact],
                         "agent-a")
        ctl = ledger.append(self.program, "probe", "baseline", "no echo",
                            tag="CONTROL")
        exp = ledger.append(self.program, "probe", "crafted", "echo",
                            tag="EXPERIMENT")
        _gv.verify(self.program, out["hid"], "CONFIRMED",
                   [ctl, exp], "agent-b")
        msgs = self._msgs(self._audit("CONFIRMED"))
        self.assertTrue(any("separated verifier row" in m for m in msgs))


if __name__ == "__main__":
    unittest.main()
