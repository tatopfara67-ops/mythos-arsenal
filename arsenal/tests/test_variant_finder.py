"""Variant finder unit tests — variant_finder.py (the AI-native sweep).

The contract under test:
  * clones match by STRUCTURE, not names: an exact copy under a new
    function name scores 1.0 (renamed-clone), a same-skeleton edit
    scores in the modified band, and unrelated code stays below the
    threshold
  * lineage classes label the copy-paste tree (exact-copy /
    renamed-clone / modified-clone)
  * the sweep is parse-only (unparsable files counted, never fatal),
    deterministic, and excludes the finding's own location
  * the report carries its calibration surface: threshold, counts,
    the doctrine line (every clone a hypothesis, nothing confirmed)
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from arsenal.variant_finder import sweep  # noqa: E402

_FINDING = (
    "def check_header(request, allowed):\n"
    "    value = request.headers.get(\"X-Auth\")\n"
    "    if value == None:\n"
    "        return False\n"
    "    for name in allowed:\n"
    "        if value.startswith(name):\n"
    "            return True\n"
    "    return False\n"
)

_EXACT_RENAMED = (
    "def verify_token(request, allowed):\n"
    "    value = request.headers.get(\"X-Auth\")\n"
    "    if value == None:\n"
    "        return False\n"
    "    for name in allowed:\n"
    "        if value.startswith(name):\n"
    "            return True\n"
    "    return False\n"
)

_MODIFIED = (
    "def validate_key(request, allowed):\n"
    "    value = request.headers.get(\"X-Key\")\n"
    "    if value is None:\n"
    "        return False\n"
    "    for prefix in allowed:\n"
    "        if value.startswith(prefix) and len(prefix) > 0:\n"
    "            return True\n"
    "    return False\n"
)

_UNRELATED = (
    "def render(template, data):\n"
    "    out = template.format(**data)\n"
    "    return out.upper()\n"
)


class TestVariantFinder(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="variant-test-")
        self.finding = os.path.join(self.root, "finding.py")
        with open(self.finding, "w", encoding="utf-8") as fh:
            fh.write(_FINDING)

    def _write(self, name, text):
        path = os.path.join(self.root, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path

    def test_renamed_clone_scores_full_similarity(self):
        self._write("app_one.py", _EXACT_RENAMED)
        report = sweep(self.finding, self.root)
        self.assertEqual(len(report["clones"]), 1)
        clone = report["clones"][0]
        self.assertEqual(clone["file"], "app_one.py")
        self.assertEqual(clone["similarity"], 1.0)
        self.assertEqual(clone["lineage_class"], "renamed-clone")
        self.assertEqual(clone["matches_probe"], "check_header")
        self.assertTrue(clone["anchor"].startswith("app_one.py:"))

    def test_modified_clone_lands_in_the_modified_band(self):
        self._write("app_one.py", _MODIFIED)
        report = sweep(self.finding, self.root)
        self.assertEqual(len(report["clones"]), 1)
        clone = report["clones"][0]
        self.assertGreaterEqual(clone["similarity"], 0.72)
        self.assertLess(clone["similarity"], 0.90)
        self.assertEqual(clone["lineage_class"], "modified-clone")

    def test_unrelated_code_stays_below_threshold(self):
        self._write("other.py", _UNRELATED)
        report = sweep(self.finding, self.root)
        self.assertEqual(report["clones"], [])
        self.assertEqual(report["files_scanned"], 2)

    def test_lineage_histogram_and_counts(self):
        self._write("app_one.py", _EXACT_RENAMED)
        self._write("app_two.py", _MODIFIED)
        self._write("other.py", _UNRELATED)
        report = sweep(self.finding, self.root)
        self.assertEqual(report["clone_classes"],
                         {"renamed-clone": 1, "modified-clone": 1})
        self.assertEqual(report["files_scanned"], 4)
        self.assertEqual(report["functions_scanned"], 4)
        self.assertEqual(report["threshold"], 0.72)
        # the finding's own location is excluded from its own sweep
        self.assertNotIn("finding.py", {c["file"] for c in report["clones"]})

    def test_unparsable_files_are_counted_never_fatal(self):
        self._write("broken.py", "def incomplete(:\n    pass\n")
        self._write("app_one.py", _EXACT_RENAMED)
        report = sweep(self.finding, self.root)
        self.assertEqual(report["files_unparsable"], 1)
        self.assertEqual(len(report["clones"]), 1)

    def test_determinism_and_doctrine_line(self):
        self._write("app_one.py", _EXACT_RENAMED)
        first = sweep(self.finding, self.root)
        second = sweep(self.finding, self.root)
        self.assertEqual(first, second)
        self.assertIn("hypothesis", first["doctrine"])
        self.assertIn("finding_register", first["doctrine"])

    def test_invalid_finding_snippet_is_refused(self):
        bad = self._write("bad_finding.py", "def broken(:\n")
        with self.assertRaises(ValueError):
            sweep(bad, self.root)


if __name__ == "__main__":
    unittest.main()
