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
        self.assertIn("48 tools", buf.getvalue())
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            code2 = server.main(["--selftest"])
        self.assertEqual(code2, 0)
        self.assertIn("registered MCP tools (48)", buf2.getvalue())

    def test_missing_corpus_fails_loudly_with_the_fix(self):
        """A server installed without its corpus refuses to serve: it
        exits 2 with the message that says exactly what to set — the
        empty-surface failure mode (48 tools that all resolve to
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

    def test_doctor_passes_on_a_complete_install(self):
        import tempfile
        import subprocess
        import sys
        root = tempfile.mkdtemp()
        os.makedirs(os.path.join(root, "skills", "organ-a"), exist_ok=True)
        with open(os.path.join(root, "scope.csv"), "w") as fh:
            fh.write("127.0.0.1,in_scope,lab,,,op,\n")
        env = dict(os.environ, MYTHOS_ARSENAL_ROOT=root)
        out = subprocess.run(
            [sys.executable, "-m", "arsenal.server", "--doctor"],
            capture_output=True, text=True, env=env, timeout=120)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("RESULT: PASS", out.stdout)

    def test_doctor_fails_when_the_corpus_is_missing(self):
        import tempfile
        import subprocess
        import sys
        root = tempfile.mkdtemp()
        env = dict(os.environ, MYTHOS_ARSENAL_ROOT=root)
        out = subprocess.run(
            [sys.executable, "-m", "arsenal.server", "--doctor"],
            capture_output=True, text=True, env=env, timeout=120)
        self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
        self.assertIn("RESULT: FAIL", out.stdout)
        self.assertIn("skill corpus", out.stdout)

    def test_readme_counts_are_locked_to_reality(self):
        import re
        readme = _read("README.md")
        skills_dir = os.path.join(_TREE_ROOT, "skills")
        bundles = len([n for n in os.listdir(skills_dir)
                       if os.path.isdir(os.path.join(skills_dir, n))])
        server = _read("arsenal", "server.py")
        tools = len(re.findall(r"@mcp\.tool\(\)", server))
        tests = 0
        for name in os.listdir(os.path.join(_TREE_ROOT, "arsenal", "tests")):
            if name.startswith("test_") and name.endswith(".py"):
                with open(os.path.join(_TREE_ROOT, "arsenal", "tests",
                                       name), encoding="utf-8") as fh:
                    tests += len(re.findall(r"^\s*def test_", fh.read(),
                                            re.M))
        self.assertIn("skill_bundles-%d" % bundles, readme)
        self.assertIn("MCP_tools-%d" % tools, readme)
        self.assertIn("tests-%d_passing" % tests, readme)


if __name__ == "__main__":
    unittest.main()

