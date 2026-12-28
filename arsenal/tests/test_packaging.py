"""The packaging lock — the distribution surface cannot drift: the
console script resolves, the dependencies mirror requirements.txt (the
CI authority), the install doc carries the three install stories and
the env contract, and a missing corpus fails loudly with the
actionable message instead of a silent empty tool surface."""
import io
import os
import unittest
from contextlib import redirect_stdout

_TREE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))


def _read(*parts):
    with open(os.path.join(_TREE_ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


class TestPackaging(unittest.TestCase):

    def setUp(self):
        try:
            import tomllib
        except ImportError:  # pragma: no cover — CI runs 3.11+
            raise unittest.SkipTest("tomllib needs python >= 3.11")
        with open(os.path.join(_TREE_ROOT, "pyproject.toml"),
                  "rb") as fh:
            self.pp = tomllib.load(fh)

    def test_the_console_script_and_packages_resolve(self):
        self.assertEqual(self.pp["project"]["name"], "mythos-arsenal")
        self.assertEqual(
            self.pp["project"]["scripts"]["mythos-arsenal"],
            "arsenal.server:main")
        self.assertEqual(self.pp["tool"]["setuptools"]["packages"],
                         ["arsenal", "arsenal.tools"])
        # the wordlists ride as package data (wordlists_dir resolves
        # inside the installed package)
        data = self.pp["tool"]["setuptools"]["package-data"]["arsenal"]
        self.assertIn("wordlists/*.txt", data)

    def test_dependencies_mirror_requirements_txt(self):
        """requirements.txt is the CI authority; pyproject mirrors it.
        The rule: every hard dependency of the package is in
        requirements.txt, and everything else requirements.txt carries
        is mirrored as a named optional extra (signing is optional on
        purpose — the veritas core stays stdlib-only). The first
        Actions run taught this repo the cost of unpinned dependencies
        (mcp 2.x renamed its module and CI died) — this lock keeps the
        two surfaces from drifting apart."""
        reqs = []
        for line in _read("requirements.txt").splitlines():
            line = line.split("#")[0].strip()
            if line:
                reqs.append(line)
        deps = self.pp["project"]["dependencies"]
        extras = [spec for group in
                  self.pp["project"]["optional-dependencies"].values()
                  for spec in group]
        # hard deps: exactly mirrored in requirements.txt
        self.assertEqual(sorted(deps),
                         sorted(r for r in reqs if r in deps))
        for dep in deps:
            self.assertIn(dep, reqs,
                          "%s is a hard dependency but requirements.txt "
                          "(the CI authority) does not install it" % dep)
        # extras: optional, but CI still exercises them
        for extra in extras:
            self.assertIn(extra, reqs,
                          "%s is an optional extra but requirements.txt "
                          "does not install it — CI would never run it"
                          % extra)
        joined = " ".join(reqs)
        self.assertIn("mcp>=1.2.0,<2", joined)
        self.assertIn("pyyaml>=6,<7", joined)

    def test_main_serves_selftest_and_version(self):
        from arsenal import server
        self.assertTrue(callable(server.main))
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = server.main(["--version"])
        self.assertEqual(code, 0)
        self.assertIn("mythos-arsenal", buf.getvalue())
        self.assertIn("37 tools", buf.getvalue())
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            code2 = server.main(["--selftest"])
        self.assertEqual(code2, 0)
        self.assertIn("registered MCP tools (37)", buf2.getvalue())

    def test_missing_corpus_fails_loudly_with_the_fix(self):
        """A server installed without its corpus refuses to serve: it
        exits 2 with the message that says exactly what to set — the
        empty-surface failure mode (37 tools that all resolve to
        nothing) is the one this prevents."""
        from arsenal import server
        env = dict(os.environ)
        env["MYTHOS_ARSENAL_SKILLS"] = os.path.join(
            _TREE_ROOT, "definitely-not-here")
        try:
            os.environ["MYTHOS_ARSENAL_SKILLS"] = env[
                "MYTHOS_ARSENAL_SKILLS"]
            with self.assertRaises(SystemExit) as ctx:
                server._require_corpus()
            self.assertEqual(ctx.exception.code, 2)
        finally:
            os.environ.pop("MYTHOS_ARSENAL_SKILLS", None)
            for key, value in env.items():
                if key == "MYTHOS_ARSENAL_SKILLS":
                    continue
                os.environ[key] = value

    def test_the_install_doc_carries_the_stories_and_the_contract(self):
        doc = _read("INSTALL.md")
        for anchor in ("pip install -e .", "MYTHOS_ARSENAL_ROOT",
                       "mcpServers", "mythos-arsenal", "--selftest",
                       "MYTHOS_ARSENAL_SCOPE", "MYTHOS_ARSENAL_SKILLS",
                       "deny-by-default", "requirements.txt"):
            self.assertIn(anchor, doc,
                          "the install doc lost its %s story" % anchor)


if __name__ == "__main__":
    unittest.main()
