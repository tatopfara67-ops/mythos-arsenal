"""Lock tests for the cognitive-kernel inheritance mechanism and the
canonical verdict vocabulary (the authoring-excellence wave).

Lock 1 — kernel inheritance (P0): get_skill serves every tactical organ
with the §10 binding block appended, LIVE from mythos-meta-brain, so a
kernel edit propagates to every served organ without editing fifty-odd
bundle files; the kernel itself is never double-bound; a missing kernel
degrades to plain serving rather than crashing (kept visible by this
test instead of silently stripping gates).

Lock 2 — vocabulary (P1): one verdict vocabulary fleet-wide. Closure is
CONFIRMED / FALSIFIED / INCONCLUSIVE — exactly what arsenal.hypotheses
STATES accepts and the auditor enforces. DISPROVEN is retired (it meant
FALSIFIED) and may survive only inside the preserved v3 protocol's
vocabulary-adapter note.
"""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from arsenal import server  # noqa: E402
import arsenal.hypotheses as hyp  # noqa: E402

_TREE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
_SKILLS = os.path.join(_TREE_ROOT, "skills")


class KernelInheritanceTests(unittest.TestCase):
    def test_tactical_organs_inherit_the_kernel_binding(self):
        body = server.get_skill("subdomain-hunter")
        self.assertIn("MYTHOS META BRAIN — BOUND", body)
        self.assertIn("AUTHORITY: kernel gates", body)
        # the binding carries the canonical verdict tags
        self.assertIn("CONFIRMED / SUSPECTED / FALSIFIED", body)

    def test_kernel_is_not_double_bound(self):
        body = server.get_skill("mythos-meta-brain")
        with open(os.path.join(_SKILLS, "mythos-meta-brain", "SKILL.md"),
                  encoding="utf-8") as fh:
            raw = fh.read()
        # served verbatim — no second block appended to the kernel itself
        self.assertEqual(body, raw)
        # the §10 block body rides exactly once (the open/close markers
        # each carry the token, so a raw count would read 2 even unbound)
        self.assertEqual(body.count("AUTHORITY: kernel gates"), 1)

    def test_binding_is_served_live_from_the_kernel(self):
        block = server._cognitive_kernel_binding()
        self.assertTrue(block, "the kernel bundle carries no §10 binding block")
        kernel = server.get_skill("mythos-meta-brain")
        served = server.get_skill("js-recon")
        self.assertIn(block, kernel)   # the block lives in the kernel file
        self.assertIn(block, served)   # ...and rides on every served organ

    def test_missing_kernel_degrades_to_plain_serving(self):
        tmp = tempfile.mkdtemp()
        try:
            organ = os.path.join(tmp, "probe-organ")
            os.makedirs(organ)
            with open(os.path.join(organ, "SKILL.md"), "w",
                      encoding="utf-8") as fh:
                fh.write("---\nname: probe-organ\n---\nbody\n")
            os.environ["MYTHOS_ARSENAL_SKILLS"] = tmp
            try:
                body = server.get_skill("probe-organ")
            finally:
                os.environ.pop("MYTHOS_ARSENAL_SKILLS", None)
            self.assertIn("body", body)
            self.assertNotIn("MYTHOS META BRAIN — BOUND", body)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class VocabularyLockTests(unittest.TestCase):
    def test_hypothesis_states_are_the_canonical_trio(self):
        self.assertEqual(hyp.STATES,
                         ("CONFIRMED", "FALSIFIED", "INCONCLUSIVE"))

    def test_kernel_installs_the_canonical_vocabulary(self):
        with open(os.path.join(_SKILLS, "mythos-meta-brain", "SKILL.md"),
                  encoding="utf-8") as fh:
            text = fh.read()
        self.assertIn("CONFIRMED | SUSPECTED | FALSIFIED | INCONCLUSIVE", text)
        self.assertIn("FALSIFIED as loudly as CONFIRMED", text)
        self.assertIn("Closure states are exactly what the enforcement "
                      "machinery accepts", text)

    def test_disproven_is_retired_fleet_wide(self):
        allowed = os.path.join("mythos-bug-hunter", "references",
                               "v3-core-protocol.md")
        offenders = []
        for base, _dirs, files in os.walk(_SKILLS):
            for fn in files:
                if not fn.endswith((".md", ".py", ".json", ".txt")):
                    continue
                path = os.path.join(base, fn)
                rel = os.path.relpath(path, _SKILLS)
                if rel == allowed:
                    continue
                with open(path, encoding="utf-8", errors="replace") as fh:
                    if "DISPROVEN" in fh.read():
                        offenders.append(rel)
        self.assertEqual(offenders, [],
                         "retired verdict token resurfaced: %r" % offenders)


if __name__ == "__main__":
    unittest.main()
