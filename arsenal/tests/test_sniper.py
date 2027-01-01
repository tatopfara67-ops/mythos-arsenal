"""test_sniper.py — the token-sniper digest engine under test.

Runs skills/token-sniper/scripts/snipe.py exactly the way a host agent
would: as a subprocess against fixture files written to a temp dir.
Asserts the bounded-output contract, severity-first classification,
global entity harvest, repetition collapse, and the coverage ledger —
residue surfaced when present, CLEAN when every line is classified.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

_TREE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
SNIPE = os.path.join(_TREE_ROOT, "skills", "token-sniper",
                     "scripts", "snipe.py")

# A nuclei-cli style dump, hand-counted:
#   findings  = 7 (L1 info, L2 low, L3 high, L4-L5 critical, L6 medium,
#                 L7 credential-shaped)
#   noise     = 1 (L8 rule line)   empty = 1 (L9)
#   residue   = 6 (L10-L14 repeated health-check rows, L15 server banner)
#   entities  = ips 2, cves 2, urls 6 (harvested from finding lines too)
SCAN = "\n".join([
    "[tech-detect] [info] http://10.0.0.5:8080",
    "[redirect] [low] http://10.0.0.6/go?url=https://evil.example/path",
    "[xss-reflected] [high] http://10.0.0.5/search?q=marker",
    "[cve-2021-44228] [critical] http://10.0.0.5:8443/ldap",
    "[cve-2017-5638] [critical] http://10.0.0.5/upload",
    "[mixed-content] [medium] http://10.0.0.6/static",
    'api_key = "sk-live-1234567890abcdef"',
    "-----",
    "",
    "[2025-01-02T03:04:05Z] GET /health 200",
    "[2025-01-02T03:04:05Z] GET /health 200",
    "[2025-01-02T03:04:05Z] GET /health 200",
    "[2025-01-02T03:04:05Z] GET /health 200",
    "[2025-01-02T03:04:05Z] GET /health 200",
    "Server: Apache/2.4.49 (Unix)",
]) + "\n"

CODE = "\n".join([
    "import os",
    "",
    "def alpha():",
    "    pass",
    "",
    "class Beta:",
    "    def gamma(self):",
    "        return 1",
]) + "\n"

NMAP = "\n".join([
    "Starting Nmap 7.94 ( https://nmap.org )",
    "Nmap scan report for 10.0.0.9",
    "Host is up (0.0011s latency).",
    "PORT     STATE SERVICE",
    "22/tcp   open  ssh",
    "80/tcp   open  http",
    "443/tcp  closed https",
    "Nmap done: 1 IP address (1 host up) scanned in 0.5 seconds",
]) + "\n"

CLEAN = "\n".join([
    "[info] baseline probe",
    "",
    "------",
]) + "\n"


class SniperEngineTests(unittest.TestCase):
    """The engine contract: bounded, classified, ledger-bearing."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="snipe-test-")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def write(self, name, text):
        path = os.path.join(self.tmp, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path

    def snipe(self, path, *args):
        return subprocess.run(
            [sys.executable, SNIPE, path] + list(args),
            capture_output=True, text=True, timeout=60)

    def test_scan_cli_digest_counts_entities_repetition_ledger(self):
        out = self.snipe(self.write("scan.txt", SCAN))
        self.assertEqual(out.returncode, 0, out.stderr)
        body = out.stdout
        self.assertIn("format=scan-cli", body)
        self.assertIn("lines=15", body)
        # severity-first doctrine: counts with critical detail lines
        self.assertIn(
            "findings  : CRITICAL=2 HIGH=1 MEDIUM=1 LOW=1 INFO=1", body)
        self.assertIn("CRITICAL [cve-2021-44228]", body)
        self.assertIn("CRITICAL [cve-2017-5638]", body)
        # credential shape counted as a finding, sampled not dumped
        self.assertIn("secrets   : 1 credential-shaped hit(s)", body)
        # global entity harvest (severity lines contribute too)
        self.assertIn("entities  : ips=2 cves=2 urls=6 open_ports=0", body)
        self.assertIn("10.0.0.5", body)
        self.assertIn("CVE-2021-44228", body)
        # repetition collapse: five identical rows become one counter
        self.assertIn("repetition: 1 shape(s) repeat >= 5x", body)
        self.assertIn("5x [2025-01-02T03:04:05Z] GET /health 200", body)
        # the coverage ledger: exact class census, residue surfaced
        self.assertIn(
            "coverage  : total=15 finding=7 entity=0 noise=1 empty=1 "
            "structure=0 unclassified=6 (40.0%)", body)
        self.assertIn("residue   : 6 unclassified", body)
        self.assertIn("Server: Apache/2.4.49", body)   # residue sample
        self.assertIn("RESIDUE", body)

    def test_clean_digest_when_every_line_classifies(self):
        out = self.snipe(self.write("clean.txt", CLEAN))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("unclassified=0 (0.0%)", out.stdout)
        self.assertIn("verdict   : CLEAN — every line classified",
                      out.stdout)

    def test_python_code_indexed_without_wholesale_read(self):
        out = self.snipe(self.write("app.py", CODE))
        self.assertEqual(out.returncode, 0, out.stderr)
        body = out.stdout
        self.assertIn("format=code-python", body)
        self.assertIn("def alpha", body)
        self.assertIn("class Beta", body)
        self.assertIn("def gamma", body)
        self.assertIn("structure=3", body)

    def test_nmap_fingerprint_and_open_ports(self):
        out = self.snipe(self.write("nmap.txt", NMAP))
        self.assertEqual(out.returncode, 0, out.stderr)
        body = out.stdout
        self.assertIn("format=nmap", body)
        self.assertIn("open_ports=2", body)
        self.assertIn("10.0.0.9", body)

    def test_probe_mode_extracts_without_digesting(self):
        out = self.snipe(self.write("scan.txt", SCAN),
                         "--probe", r"(?i)cve-[0-9]{4}-[0-9]{4,7}")
        self.assertEqual(out.returncode, 0, out.stderr)
        body = out.stdout
        self.assertIn("probe    : 2 match(es), showing 2", body)
        self.assertIn("L4", body)
        self.assertNotIn("coverage  :", body)   # probe is not a digest

    def test_json_mode_is_machine_readable(self):
        out = self.snipe(self.write("scan.txt", SCAN), "--json")
        self.assertEqual(out.returncode, 0, out.stderr)
        payload = json.loads(out.stdout)
        self.assertEqual(payload["lines"], 15)
        self.assertEqual(payload["format"], "scan-cli")
        self.assertEqual(payload["severity"]["CRITICAL"], 2)
        self.assertEqual(payload["verdict"], "RESIDUE")
        self.assertEqual(payload["coverage"]["unclassified"], 6)
        self.assertIn("10.0.0.5", payload["entities"]["ips"])
        self.assertIn("CVE-2017-5638", payload["entities"]["cves"])

    def test_bounded_output_contract_on_a_huge_file(self):
        big = "\n".join("unique-payload-line-%05d-walker" % i
                        for i in range(8000)) + "\n"
        out = self.snipe(self.write("big.txt", big))
        self.assertEqual(out.returncode, 0, out.stderr)
        body = out.stdout
        # the output stays bounded no matter the input size
        self.assertLessEqual(len(body.splitlines()), 210)
        m = re.search(r"emitted (\d+) bytes", body)
        self.assertIsNotNone(m, body[:400])
        self.assertLessEqual(int(m.group(1)), 12448)
        # and the ledger still accounts for every input line
        self.assertIn("total=8000", body)
        self.assertIn("unclassified=8000 (100.0%)", body)

    def test_missing_file_exits_two(self):
        out = self.snipe(os.path.join(self.tmp, "nope.txt"))
        self.assertEqual(out.returncode, 2)
        self.assertIn("not found", out.stderr)

    def test_severity_context_gate_kills_css_prose_fp(self):
        """Field defect (Halodoc benchmark): `high z-index` in inline CSS
        produced two false HIGH findings. Bare severity words now need a
        severity/security context; explicit markers always classify."""
        scan = "\n".join([
            "div.modal { z-index: 9999; }",
            "high z-index on the overlay layer",
            "medium confidence, needs a second run",
            "severity: high on /api/admin",
            "[high] reflected XSS in /search",
            "the vulnerability risk is high",
        ]) + "\n"
        out = self.snipe(self.write("css.txt", scan))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("HIGH=3", out.stdout)     # marker + bracket + context
        self.assertIn("MEDIUM=0", out.stdout)   # prose confidence is not a sev
        self.assertNotIn("z-index: 9999; }", out.stdout.split("coverage")[0])


if __name__ == "__main__":
    unittest.main()

