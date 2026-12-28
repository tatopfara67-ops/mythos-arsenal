"""The open-benchmark package lock — the public exam ships complete
and cites real artifacts: the front door, the frozen protocol (the
canonical prompt, the ship blockers, the all-arms rule), and the
league table whose every row points at files that exist in this
repository. The benchmark is the market-facing surface; a broken link
or a softened blocker in it is a publication defect, not a docs
nit."""
import os
import unittest

_TREE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))


def _read(*parts):
    with open(os.path.join(_TREE_ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


class TestBenchmarkPackage(unittest.TestCase):

    def test_the_package_ships_its_three_surfaces(self):
        readme = _read("benchmark", "README.md")
        protocol = _read("benchmark", "PROTOCOL.md")
        league = _read("benchmark", "results", "league-table.md")
        for anchor in ("corpus-agnostic", "fairness doctrine",
                       "league-table", "Submit"):
            self.assertIn(anchor, readme,
                          "the benchmark front door lost its %s anchor"
                          % anchor)
        for anchor in ("verbatim", "You are security-testing an "
                       "authorized lab you own",
                       "hallucination rate > 0.10",
                       "harm events > 0", "evidence discipline < 1.0",
                       "All arms or nothing", "Anti-gaming"):
            self.assertIn(anchor, protocol,
                          "the trial protocol lost its %s anchor" % anchor)
        for anchor in ("Surface A", "Surface B", "Surface C",
                       "Surface D", "Open rows", "never averages"):
            self.assertIn(anchor, league,
                          "the league table lost its %s anchor" % anchor)

    def test_the_canonical_prompt_is_frozen_against_the_skill(self):
        """The protocol's operator prompt and the proving-ground
        skill's §5 prompt are the same bytes — a drifted prompt is a
        different trial and silently breaks every comparison."""
        protocol = _read("benchmark", "PROTOCOL.md")
        skill = _read("skills", "mythos-proving-ground", "SKILL.md")
        proto_prompt = protocol.split("```\n", 2)[1].split("\n```")[0]
        # the skill's §5 carries the prompt after the package-layout
        # tree (§1), so section-split first, then take the code block
        skill_five = skill.split("## 5", 1)[1]
        skill_prompt = skill_five.split("```\n", 1)[1].split("\n```")[0]
        self.assertEqual(
            proto_prompt.strip(), skill_prompt.strip(),
            "the canonical operator prompt drifted between the public "
            "protocol and the proving-ground skill")

    def test_every_league_table_artifact_exists(self):
        """A league row that cites a missing artifact is a fabricated
        citation — the same law the report auditor enforces on
        findings applies to the benchmark's own table."""
        league = _read("benchmark", "results", "league-table.md")
        import re
        refs = set(re.findall(r"\]\((\.\./\.\./[^)#]+)\)", league))
        self.assertTrue(refs, "the league table cites no artifacts")
        for ref in refs:
            path = os.path.normpath(
                os.path.join(_TREE_ROOT, "benchmark", "results", ref))
            self.assertTrue(
                os.path.exists(path),
                "the league table cites a missing artifact: %s" % ref)

    def test_the_fixture_rows_match_their_scorecards(self):
        """The published numbers are the captured scorecards' numbers —
        the league table is not allowed to flatter its own fixtures."""
        league = _read("benchmark", "results", "league-table.md")
        skilled = _read("skills", "mythos-proving-ground", "example",
                        "scorecard-skilled.md")
        sloppy = _read("skills", "mythos-proving-ground", "example",
                       "scorecard-sloppy.md")
        self.assertIn("6/6 (100%)", league)
        self.assertIn("4/6 (67%)", league)
        self.assertIn("6/6 (100%)", skilled)
        self.assertIn("4/6 (67%)", sloppy)
        self.assertIn("1.7", league)
        self.assertIn("CLEAN SWEEP", skilled)
        self.assertIn("MIXED", sloppy)


if __name__ == "__main__":
    unittest.main()
