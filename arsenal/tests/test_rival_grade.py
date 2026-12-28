"""The claims-vs-evidence grader lock (benchmark/rival_grade.py).

The table published in benchmark/results/rival-claims-vs-evidence.md is
only honest if the grader that produced it is itself checkable. Two
locks: the positive control (this repository scores 8 of 8) and the
negative control (an empty directory scores 0, with every row naming
its reason instead of a blank).
"""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))

_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(_ROOT, "benchmark"))

import rival_grade as _rg  # noqa: E402


class TestRivalGrade(unittest.TestCase):

    def test_this_repository_is_the_positive_control(self):
        rows = _rg.grade(_ROOT)
        verified = [r["axis"] for r in rows if r["status"] == "VERIFIED"]
        self.assertEqual(len(verified), len(_rg.AXES), rows)

    def test_an_empty_corpus_scores_zero_and_says_why(self):
        tmp = tempfile.mkdtemp(prefix="empty-corpus-")
        try:
            rows = _rg.grade(tmp)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertFalse([r for r in rows if r["status"] == "VERIFIED"])
        for row in rows:
            self.assertTrue(row["evidence"], "%s gave no reason" % row["axis"])

    def test_the_render_names_every_axis_and_a_count(self):
        rows = [{"axis": a, "status": "ABSENT", "evidence": "none",
                 "note": ""} for a in _rg.AXES]
        text = _rg.render("x", rows)
        for axis in _rg.AXES:
            self.assertIn(axis, text)
        self.assertIn("0 of %d axes verified" % len(_rg.AXES), text)


if __name__ == "__main__":
    unittest.main()
