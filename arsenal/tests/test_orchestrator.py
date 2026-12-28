"""Lock tests for arsenal/orchestrator.py — the unified engagement state
and the phase runtime.

The locks, each named for the failure it prevents:
  * the state file carries the versioned schema (a consumer can refuse
    an unknown schema instead of guessing)
  * save() recomputes the ledger high-water from the ledger itself — a
    caller cannot assert numbers the ledger does not hold
  * resume() reports divergence when the ledger moved past the cache,
    and names the ledger as the authority
  * advance() refuses a transition whose current phase has no exit-gate
    record in the ledger (the fabricated-resume lock)
  * advance() writes its own transition as a CONTROL record — the
    runtime's behavior is evidence too
  * orchestrate() returns the phase contract: allowed tools, the exit
    gate, and the gate's on-record verdict
"""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))

from arsenal import ledger, orchestrator as _orch  # noqa: E402


class TestOrchestrator(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="orch-")
        self.root = os.environ.get("MYTHOS_ARSENAL_ROOT")
        os.environ["MYTHOS_ARSENAL_ROOT"] = self.tmp
        self.program = "orchtest"

    def tearDown(self):
        if self.root is None:
            os.environ.pop("MYTHOS_ARSENAL_ROOT", None)
        else:
            os.environ["MYTHOS_ARSENAL_ROOT"] = self.root
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _exit(self, index, fact="1"):
        return ledger.append(
            self.program, "orchestrator", "phase gate",
            "phase %d exit %s=1" % (index,
                                    _orch.PHASES[index]["exit_fact"]),
            tag=_orch.PHASES[index]["exit_tag"],
            note="test exit gate")

    def test_schema_is_versioned(self):
        state = _orch.save(self.program, "scope")
        self.assertEqual(state["schema"], "mythos-engagement-state/1")
        on_disk = _orch.load(self.program)
        self.assertEqual(on_disk["schema"], _orch.SCHEMA)

    def test_save_recomputes_the_ledger_numbers(self):
        ledger.append(self.program, "t", "a", "r")
        state = _orch.save(self.program, "scope")
        self.assertEqual(state["ledger"]["records"], 1)
        self.assertEqual(state["budget"]["requests_used"], 1)
        # a second record after the save: the cache lags, and says so
        ledger.append(self.program, "t", "b", "r2")
        self.assertEqual(_orch.load(self.program)["ledger"]["records"], 1)

    def test_resume_reports_divergence_and_keeps_the_ledger_authoritative(self):
        _orch.save(self.program, "scope")
        ledger.append(self.program, "t", "late", "r")
        res = _orch.resume(self.program)
        self.assertTrue(res["resumable"])
        self.assertIn("the ledger is the authority", res["divergence"])
        self.assertEqual(res["ledger"]["records"], 1)

    def test_resume_without_state_starts_at_scope(self):
        res = _orch.resume("nosuchprogram")
        self.assertFalse(res["resumable"])
        self.assertEqual(res["phase"]["index"], 0)

    def test_advance_refuses_a_phase_without_its_exit_record(self):
        _orch.save(self.program, "scope")
        with self.assertRaises(_orch.PhaseGateError) as ctx:
            _orch.advance(self.program)
        self.assertIn("no exit-gate record", str(ctx.exception))
        self.assertEqual(_orch.load(self.program)["phase"]["index"], 0)

    def test_advance_writes_the_transition_as_evidence(self):
        _orch.save(self.program, "scope")
        self._exit(0)
        out = _orch.advance(self.program, note="gate on record")
        self.assertTrue(out["advanced"])
        self.assertEqual(out["phase"]["name"], "recon")
        record = ledger.read(self.program, out["record"])
        self.assertIn("phase 0 scope -> phase 1 recon", record)
        self.assertEqual(_orch.load(self.program)["phase"]["index"], 1)

    def test_advance_is_idempotent_at_the_last_phase(self):
        for index in range(len(_orch.PHASES) - 1):
            _orch.save(self.program, _orch.PHASES[index]["name"])
            self._exit(index)
            _orch.advance(self.program)
        out = _orch.advance(self.program)
        self.assertFalse(out["advanced"])
        self.assertIn("already at the last phase", out["reason"])

    def test_orchestrate_returns_the_phase_contract(self):
        _orch.save(self.program, "enumeration")
        contract = _orch.orchestrate(self.program, order="continue")
        self.assertEqual(contract["phase"]["name"], "enumeration")
        self.assertIn("http_probe", contract["allowed_tools"])
        self.assertEqual(contract["exit_gate"]["tag"], "CONTROL")
        self.assertFalse(contract["exit_gate"]["on_record"])
        self._exit(2)
        self.assertTrue(
            _orch.orchestrate(self.program)["exit_gate"]["on_record"])

    def test_state_file_is_one_file_per_engagement(self):
        _orch.save(self.program, "scope")
        path = os.path.join(self.tmp, "engagements", self.program,
                            "state.json")
        self.assertTrue(os.path.isfile(path))

    def test_unknown_phase_is_refused(self):
        with self.assertRaises(_orch.PhaseGateError):
            _orch.save(self.program, "vibes")


if __name__ == "__main__":
    unittest.main()
