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


class TestCognitiveTrail(unittest.TestCase):
    """Locks the cognitive rows: skill verdicts, hypotheses with a
    falsifying test, decisions with the options not taken, adaptations
    as their own event, and the two clocks the benchmark reports."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="sesslog-cog-")
        self.root = os.environ.get("MYTHOS_ARSENAL_ROOT")
        os.environ["MYTHOS_ARSENAL_ROOT"] = self.tmp
        self.program = "cogtest"

    def tearDown(self):
        if self.root is None:
            os.environ.pop("MYTHOS_ARSENAL_ROOT", None)
        else:
            os.environ["MYTHOS_ARSENAL_ROOT"] = self.root
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_a_skill_row_records_its_verdict(self):
        _sl.skill(self.program, "recon", "auth-boundary-mapper",
                  "403 on the auth POST", "applied", "switched to the mobile UA")
        row = _sl.rows(self.program)[0]
        self.assertEqual(row["kind"], "skill")
        self.assertEqual(row["verdict"], "APPLIED")
        self.assertEqual(row["trigger"], "403 on the auth POST")
        m = _sl.metrics(self.program)
        self.assertEqual(m["skill_events"], 1)
        self.assertEqual(m["skill_verdicts"], {"APPLIED": 1})

    def test_a_think_row_names_its_falsifying_test(self):
        _sl.think(self.program, "recon", "H-012", "the limiter is per-device",
                  0.6, "dispatch twice from one device")
        row = _sl.rows(self.program)[0]
        self.assertEqual(row["kind"], "think")
        self.assertEqual(row["hid"], "H-012")
        self.assertEqual(row["confidence"], 0.6)
        m = _sl.metrics(self.program)
        self.assertEqual(m["hypotheses_distinct"], 1)
        self.assertEqual(m["confidence_mean"], 0.6)

    def test_a_decide_row_keeps_the_options_not_taken(self):
        _sl.decide(self.program, "recon", "which door next",
                   "login|register|oauth", "register", "least tested")
        row = _sl.rows(self.program)[0]
        self.assertEqual(row["kind"], "decide")
        self.assertIn("login", row["options"])
        self.assertEqual(row["chosen"], "register")
        self.assertEqual(_sl.metrics(self.program)["decisions"], 1)

    def test_an_adapt_row_is_its_own_event(self):
        _sl.adapt(self.program, "recon", "403 WAF", "researcher UA",
                  "bridge egress", "egress is the variable")
        row = _sl.rows(self.program)[0]
        self.assertEqual(row["kind"], "adapt")
        self.assertEqual(row["old"], "researcher UA")
        self.assertEqual(_sl.metrics(self.program)["explicit_adaptations"], 1)

    def test_signal_and_bug_rows_start_the_two_clocks(self):
        _sl.note(self.program, "recon", "x", "y", "z")
        _sl.signal(self.program, "proof", "missing captcha", "H-012")
        _sl.bug(self.program, "proof", "H-012", "OTP without captcha",
                "high", "confirmed")
        m = _sl.metrics(self.program)
        self.assertEqual(m["signals"], 1)
        self.assertEqual(m["bugs_confirmed"], 1)
        self.assertGreaterEqual(m["time_to_first_signal_s"], 0.0)
        self.assertGreaterEqual(m["time_to_first_bug_s"], 0.0)

    def test_a_candidate_bug_does_not_start_the_bug_clock(self):
        _sl.bug(self.program, "proof", "H-012", "maybe", "low", "candidate")
        m = _sl.metrics(self.program)
        self.assertEqual(m["bugs_confirmed"], 0)
        self.assertEqual(m["time_to_first_bug_s"], 0.0)

    def test_decision_latency_is_measured_not_invented(self):
        _sl.think(self.program, "recon", "H-013", "claim", 0.5, "test it")
        _sl.decide(self.program, "recon", "point", "A|B", "A", "why")
        m = _sl.metrics(self.program)
        self.assertGreaterEqual(m["decision_latency_p50_s"], 0.0)
        self.assertIn("decide", _sl.render(self.program))

    def test_empty_log_reports_zero_trail(self):
        m = _sl.metrics("cog-empty")
        for key in ("skill_events", "hypotheses_think", "decisions",
                    "explicit_adaptations", "signals", "bugs_triaged",
                    "bugs_confirmed", "time_to_first_signal_s",
                    "time_to_first_bug_s", "decision_latency_p50_s",
                    "adaptation_latency_p50_s"):
            self.assertEqual(m[key], 0, key)

    def test_a_session_scopes_the_trail_and_its_clocks(self):
        """Two runs share one log; the clocks must start at the run, not
        at the first row ever written."""
        _sl.note(self.program, "recon", "x", "y", "z")  # an older run
        _sl.event(self.program, "recon", "x", "note", session="run-b")
        _sl.signal(self.program, "proof", "first signal of run b",
                   "H-020", session="run-b")
        m_all = _sl.metrics(self.program)
        m_b = _sl.metrics(self.program, session="run-b")
        self.assertEqual(m_all["signals"], 1)
        self.assertEqual(m_b["signals"], 1)
        self.assertEqual(m_b["session"], "run-b")
        self.assertLessEqual(m_b["time_to_first_signal_s"],
                             m_all["time_to_first_signal_s"])
        text_b = _sl.render(self.program, session="run-b")
        self.assertIn("first signal of run b", text_b)

    def test_coverage_counts_executed_organs_against_roster(self):
        skills = os.path.join(self.tmp, "skills")
        for name in ("organ-a", "organ-b", "organ-c"):
            os.makedirs(os.path.join(skills, name), exist_ok=True)
        os.environ["MYTHOS_ARSENAL_SKILLS"] = skills
        self.addCleanup(os.environ.pop, "MYTHOS_ARSENAL_SKILLS", None)
        _sl.skill(self.program, "recon", "organ-a", "trigger", "EXECUTED")
        _sl.skill(self.program, "recon", "organ-b", "trigger", "BLOCKED")
        cov = _sl.metrics(self.program)["coverage"]
        self.assertEqual(cov["roster"], 3)
        self.assertEqual(cov["executed"], 1)
        self.assertEqual(cov["ratio"], round(1 / 3, 3))
        self.assertEqual(cov["missing"], ["organ-b", "organ-c"])
        self.assertIn("Organ coverage", _sl.render(self.program))

    def test_coverage_gate_refuses_a_phase_missing_mandatory_organs(self):
        skills = os.path.join(self.tmp, "skills")
        for name in ("subdomain-hunter", "surface-cartographer",
                     "content-discovery"):
            os.makedirs(os.path.join(skills, name), exist_ok=True)
        os.environ["MYTHOS_ARSENAL_SKILLS"] = skills
        self.addCleanup(os.environ.pop, "MYTHOS_ARSENAL_SKILLS", None)
        _sl.skill(self.program, "recon", "subdomain-hunter", "t", "EXECUTED")
        gate = _sl.coverage_gate(self.program, 1)
        self.assertFalse(gate["ok"])
        self.assertEqual(gate["missing"], ["surface-cartographer"])
        _sl.skill(self.program, "recon", "surface-cartographer", "t",
                  "EXECUTED")
        gate = _sl.coverage_gate(self.program, 1)
        self.assertTrue(gate["ok"])
        self.assertEqual(gate["missing"], [])


if __name__ == "__main__":
    unittest.main()


