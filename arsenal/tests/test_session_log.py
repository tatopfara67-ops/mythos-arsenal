"""Lock tests for arsenal/session_log.py — the model-behavior instrument.

Locks:
  * a tool row is written only when an action actually ran (the log is
    produced by the run, never reconstructed)
  * a failed action records its error class, not a blank outcome
  * a model note is distinguishable from a tool row by `actor`
  * an error followed by a note naming an alternative counts as an
    adaptation; the same error followed by a closing note counts as a
    surrender — the two behaviors the operator wants to tell apart
  * the metrics never invent actions: an empty log reports zeros
"""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))

from arsenal import session_log as _sl  # noqa: E402


class TestSessionLog(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="sesslog-")
        self.root = os.environ.get("MYTHOS_ARSENAL_ROOT")
        os.environ["MYTHOS_ARSENAL_ROOT"] = self.tmp
        self.program = "logtest"

    def tearDown(self):
        if self.root is None:
            os.environ.pop("MYTHOS_ARSENAL_ROOT", None)
        else:
            os.environ["MYTHOS_ARSENAL_ROOT"] = self.root
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_an_action_writes_one_row(self):
        with _sl.Action(self.program, "recon", "surface-cartographer",
                        "http_probe", "https://x.test/") as act:
            act.finish({"status": 200}, status="ok")
        rows = _sl.rows(self.program)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["actor"], "tool")
        self.assertEqual(rows[0]["status"], "ok")
        self.assertGreaterEqual(rows[0]["latency_ms"], 0)

    def test_a_failed_action_records_its_error_class(self):
        with self.assertRaises(ValueError):
            with _sl.Action(self.program, "recon", "js-recon",
                            "js_analyze", "https://x.test/") as act:
                raise ValueError("asset not retrievable")
        row = _sl.rows(self.program)[0]
        self.assertEqual(row["status"], "error")
        self.assertEqual(row["error_class"], "ValueError")

    def test_a_model_note_is_labeled_as_self_report(self):
        _sl.note(self.program, "recon", "mythos-cortex",
                 "the 403 is a WAF decision page",
                 "919-byte body and a fixed size across two paths",
                 next_action="rotate the user agent and re-probe")
        row = _sl.rows(self.program)[0]
        self.assertEqual(row["actor"], "model")
        self.assertIn("rotate", row["next"])

    def test_error_then_alternative_counts_as_adaptation(self):
        with _sl.Action(self.program, "recon", "js-recon", "js_analyze",
                        "https://x.test/") as act:
            act.fail(RuntimeError("403 at the edge"))
        _sl.note(self.program, "recon", "js-recon", "the UA is blocked",
                 "the 403 body is the same across paths",
                 next_action="rotate to a browser UA instead")
        m = _sl.metrics(self.program)
        self.assertEqual(m["adaptations"], 1)
        self.assertEqual(m["surrenders"], 0)
        self.assertEqual(m["error_classes"], ["RuntimeError"])

    def test_error_then_stop_counts_as_surrender(self):
        with _sl.Action(self.program, "recon", "js-recon", "js_analyze",
                        "https://x.test/") as act:
            act.fail(RuntimeError("403 at the edge"))
        _sl.note(self.program, "recon", "js-recon",
                 "cannot retrieve the bundle, stop here",
                 "the edge refuses the agent", next_action="")
        m = _sl.metrics(self.program)
        self.assertEqual(m["surrenders"], 1)

    def test_an_empty_log_reports_zeros(self):
        m = _sl.metrics("nothing-here")
        self.assertEqual(m["tool_actions"], 0)
        self.assertEqual(m["adaptations"], 0)
        self.assertEqual(m["wall_clock"], "empty")

    def test_render_names_every_metric(self):
        _sl.note(self.program, "recon", "x", "y", "z")
        text = _sl.render(self.program)
        for key in ("tool_actions", "adaptations", "surrenders"):
            self.assertIn(key, text)


if __name__ == "__main__":
    unittest.main()
