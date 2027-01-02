"""Tool smoke tests against a live mythos-lab instance (ephemeral port).

Covers: gating + REFUSED records, http_probe artifacts, calibrated content
discovery, js_analyze extraction/masking, api_introspect spec parsing,
dossier evidence discipline, arsenal_route governance (fake binary,
blocked flags, allowlist).
"""
import json
import os
import stat
import subprocess
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from arsenal import ledger  # noqa: E402
from arsenal.tools import dossier as _dossier  # noqa: E402
from arsenal.tools import jsrecon, passive, probe, util  # noqa: E402
from arsenal.tools import arsenal_route as _route  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))))
from lab.target_app import Handler  # noqa: E402

from http.server import ThreadingHTTPServer  # noqa: E402

SCOPE = "127.0.0.1,in_scope,lab declaration,,,op,\n" \
          "127.0.0.1,canary,lab canary collector,,,op,\n"


class LabFixture:
    def __init__(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.port = self.server.server_address[1]
        self.base = "http://127.0.0.1:%d" % self.port
        self.thread = threading.Thread(target=self.server.serve_forever,
                                       daemon=True)
        self.thread.start()

    def stop(self):
        self.server.shutdown()


class TestTools(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lab = LabFixture()
        cls.root = tempfile.mkdtemp()
        os.environ["MYTHOS_ARSENAL_ROOT"] = cls.root
        with open(os.path.join(cls.root, "scope.csv"), "w") as fh:
            fh.write(SCOPE)
        cls.program = "tool-test"

    @classmethod
    def tearDownClass(cls):
        cls.lab.stop()
        os.environ.pop("MYTHOS_ARSENAL_ROOT", None)

    # ------------------------------------------------------------ gating

    def test_01_refusal_creates_refused_record(self):
        with self.assertRaises(RuntimeError):
            probe.http_probe(self.program, "http://192.0.2.55/")
        tags = [s["tag"] for s in ledger.summary(self.program)]
        self.assertIn("REFUSED", tags)

    def test_02_passive_tool_offline_graceful(self):
        res = passive.ct_subdomains(self.program, "127.0.0.1")
        self.assertIn("ok", res)  # no crash either way

    # --------------------------------------------------------- http_probe

    def test_03_http_probe_records_and_saves_artifact(self):
        out = probe.http_probe(self.program, self.lab.base + "/")
        self.assertEqual(out["status"], 200)
        self.assertTrue(out["rid"].startswith("R-"))
        self.assertTrue(os.path.isfile(out["artifact"]))
        self.assertNotIn("body", out)  # bodies stay out of context

    def test_04_redirect_observed_not_followed(self):
        out = probe.http_probe(self.program, self.lab.base + "/admin")
        self.assertEqual(out["status"], 307)
        self.assertEqual(out.get("location"), "/login")

    # --------------------------------------------------- content_discover

    def test_05_content_discover_calibrated_findings(self):
        wl = os.path.join(self.root, "mini.txt")
        with open(wl, "w") as fh:
            fh.write("admin\nlogin\nbackup\n.env\napi/v0/debug\n"
                     "api/v1/users\nopenapi.json\ndump\n")
        out = probe.content_discover(
            self.program, self.lab.base, wordlist=wl,
            extensions=["", ".zip", ".example"],
            max_requests=60, rate_per_s=50.0)
        self.assertEqual(out["calibration"]["status"], 404)
        paths = {f["path"] for f in out["findings"]}
        self.assertIn("/backup.zip", paths)
        self.assertIn("/login", paths)
        self.assertIn("/admin", paths)
        self.assertIn("/.env.example", paths)
        self.assertIn("/api/v0/debug", paths)
        self.assertIn("/api/v1/users", paths)
        self.assertNotIn("/dump", paths)  # plain 404 = no finding

    # ----------------------------------------------------------- js_analyze

    def test_06_js_analyze_extraction_and_masking(self):
        out = jsrecon.js_analyze(self.program, self.lab.base + "/app.js")
        self.assertTrue(out["ok"])
        self.assertIn("/api/v2/admin/metrics", out["endpoints"])
        self.assertIn("/api/v1/users", out["endpoints"])
        self.assertIn("/api/v0/debug", out["commented_routes"])
        joined = json.dumps(out["secret_hints"])
        self.assertIn("MYTHOS", joined)  # masked head visible
        self.assertNotIn("MYTHOS-CANARY-lab-013", json.dumps(out))

    # ------------------------------------------------------- api_introspect

    def test_07_api_introspect_finds_openapi(self):
        out = probe.api_introspect(self.program, self.lab.base)
        spec = [f for f in out["found"] if f["endpoint"] == "/openapi.json"]
        self.assertEqual(len(spec), 1)
        self.assertEqual(spec[0]["path_count"], 4)
        self.assertIn("/api/v2/admin/export", spec[0]["paths"])

    # -------------------------------------------------------------- dossier

    def test_08_dossier_evidence_discipline(self):
        rid = ledger.append(self.program, "t", "a", "r", "", "SURFACE", "")
        with self.assertRaises(ValueError):  # unknown class
            _dossier.dossier_add(self.program, "http://x/", "bogus-class", rid)
        with self.assertRaises(ValueError):  # evidence not in ledger
            _dossier.dossier_add(self.program, "http://x/", "web-app",
                                 "R-999")
        ok = _dossier.dossier_add(self.program, "http://127.0.0.1:1/x",
                                  "web-app", rid, priority=60,
                                  note="unit surface")
        self.assertEqual(ok["id"], "S-001")

    def test_09_dossier_render(self):
        rendered = _dossier.dossier_render(self.program)
        self.assertTrue(rendered["ok"])
        with open(rendered["path"]) as fh:
            text = fh.read()
        self.assertIn("## Asset graph", text)
        self.assertIn("## Priority queue", text)

    # --------------------------------------------------------- arsenal_route

    def test_10_route_not_installed(self):
        out = _route.arsenal_route(self.program, "subfinder",
                                   "127.0.0.1", "-silent")
        self.assertFalse(out["ok"])
        self.assertFalse(out.get("installed", True))

    def test_11_route_fake_binary_executes(self):
        bindir = tempfile.mkdtemp()
        fake = os.path.join(bindir, "subfinder")
        with open(fake, "w") as fh:
            fh.write("#!/bin/sh\necho 'FAKE-SUBFINDER-OUTPUT'\n")
        os.chmod(fake, os.stat(fake).st_mode | stat.S_IEXEC)
        old_path = os.environ.get("PATH")
        os.environ["PATH"] = bindir + os.pathsep + (old_path or "")
        try:
            out = _route.arsenal_route(self.program, "subfinder",
                                       "127.0.0.1", "-silent")
        finally:
            os.environ["PATH"] = old_path or ""
        self.assertTrue(out["ok"])
        self.assertIn("FAKE-SUBFINDER-OUTPUT", out["output_head"])
        self.assertTrue(out["rid"].startswith("R-"))

    def test_12_route_flag_blacklist(self):
        out = _route.arsenal_route(self.program, "nmap", "127.0.0.1",
                                   "-sV --script vuln")
        self.assertFalse(out["ok"])
        self.assertIn("blocked", out["error"])

    def test_13_route_sqlmap_requires_batch(self):
        out = _route.arsenal_route(self.program, "sqlmap", "127.0.0.1",
                                   "-u http://127.0.0.1/")
        self.assertFalse(out["ok"])
        self.assertIn("--batch", out["error"])

    def test_14_route_allowlist(self):
        out = _route.arsenal_route(self.program, "metasploit", "127.0.0.1", "")
        self.assertFalse(out["ok"])
        self.assertIn("allowlist", out["error"])

    def test_15_route_scope_refused(self):
        with self.assertRaises(RuntimeError):
            _route.arsenal_route(self.program, "nmap", "192.0.2.99", "-sV")

    def test_15a_route_args_carrying_out_of_scope_host_refused(self):
        # the args scope gate: a second host hidden in args must clear
        # the gate exactly like the target parameter does
        out = _route.arsenal_route(self.program, "nmap", "127.0.0.1",
                                   "-p 443 192.0.2.99")
        self.assertFalse(out["ok"])
        self.assertIn("192.0.2.99", out["error"])
        line = ledger.read(self.program, out["rid"])
        self.assertIn("REFUSED", line)

    def test_15b_route_args_url_and_resolver_checked(self):
        out = _route.arsenal_route(self.program, "ffuf", "127.0.0.1",
                                   "-u http://192.0.2.99/FUZZ")
        self.assertFalse(out["ok"])
        self.assertIn("192.0.2.99", out["error"])
        out = _route.arsenal_route(self.program, "dig", "127.0.0.1",
                                   "@192.0.2.99 +short")
        self.assertFalse(out["ok"])
        self.assertIn("192.0.2.99", out["error"])

    def test_15c_route_args_in_scope_targets_pass(self):
        # 127.0.0.1 is in scope: the gate opens and the (uninstalled)
        # tool reports back normally instead of being refused
        out = _route.arsenal_route(self.program, "dig", "127.0.0.1",
                                   "@127.0.0.1 +short")
        self.assertNotIn("outside the authorized scope",
                         str(out.get("error", "")))

    def test_15d_route_host_list_file_contents_gated(self):
        # massdns-style resolver list: every host inside the file must
        # be authorized, not just the file's existence
        import tempfile as _tf
        listdir = _tf.mkdtemp()
        resolvers = os.path.join(listdir, "resolvers.txt")
        with open(resolvers, "w") as fh:
            fh.write("# resolvers\n8.8.8.8\n192.0.2.99\n")
        out = _route.arsenal_route(self.program, "massdns", "127.0.0.1",
                                   "-r %s" % resolvers)
        self.assertFalse(out["ok"])
        self.assertIn("192.0.2.99", out["error"])
        self.assertIn(resolvers, out["error"])

    def test_15e_route_wordlist_and_flags_not_hostlike(self):
        # extraction must not hair-trigger: flags, rates, wordlist paths
        # and file-suffixed operands are not network destinations
        inline, list_files = _route._extract_arg_targets(
            ["-w", "/usr/share/wordlists/common.txt", "-rate", "25",
             "-silent", "common.txt", "FUZZ"])
        self.assertEqual(inline, [])
        self.assertEqual(list_files, [])


    # ------------------------------------------------- canary poll channel

    def test_16_canary_poll_get_only(self):
        with self.assertRaises(ValueError) as cm:
            probe.http_probe(self.program, self.lab.base + "/",
                             method="POST", canary=True)
        self.assertIn("GET-only", str(cm.exception))
        tags = [s["tag"] for s in ledger.summary(self.program)]
        self.assertIn("REFUSED", tags)      # the refusal is ledgered

    def test_17_canary_poll_query_string_refused(self):
        with self.assertRaises(RuntimeError) as cm:
            probe.http_probe(self.program,
                             self.lab.base + "/cb?data=exfil", canary=True)
        self.assertIn("query", str(cm.exception).lower())

    def test_18_canary_poll_executes_and_tags(self):
        out = probe.http_probe(self.program, self.lab.base + "/",
                               canary=True)
        self.assertTrue(out["rid"].startswith("R-"))
        line = ledger.read(self.program, out["rid"])
        self.assertIn("CANARY", line)       # tag forced

    def test_19_canary_poll_needs_canary_row(self):
        # 192.0.2.55 is in nobody's scope: not a target, not a collector
        with self.assertRaises(RuntimeError) as cm:
            probe.http_probe(self.program, "http://192.0.2.55/cb",
                             canary=True)
        self.assertIn("canary", str(cm.exception))

    # --------------------------------------------------- civility defaults

    def test_20_civility_default_injected(self):
        toks, note = _route._enforce_civility("ffuf",
                                              ["-w", "words.txt"])
        self.assertIn("-rate", toks)
        self.assertIn("25", toks)
        self.assertIn("injected", note)

    def test_21_civility_explicit_rate_wins(self):
        toks, note = _route._enforce_civility("ffuf", ["-rate", "100"])
        self.assertNotIn("25", toks)
        self.assertEqual(note, "")

    def test_22_civility_other_tools_untouched(self):
        toks, note = _route._enforce_civility("dig", ["+short"])
        self.assertEqual((toks, note), (["+short"], ""))

    def test_23_route_ffuf_gets_rate_cap(self):
        bindir = tempfile.mkdtemp()
        fake = os.path.join(bindir, "ffuf")
        with open(fake, "w") as fh:
            fh.write("#!/bin/sh\necho \"argv: $@\"\n")
        os.chmod(fake, os.stat(fake).st_mode | stat.S_IEXEC)
        old_path = os.environ.get("PATH")
        os.environ["PATH"] = bindir + os.pathsep + (old_path or "")
        try:
            out = _route.arsenal_route(self.program, "ffuf",
                                       "127.0.0.1", "-w /dev/null")
        finally:
            os.environ["PATH"] = old_path or ""
        self.assertTrue(out["ok"])
        self.assertIn("-rate", out["output_head"])
        self.assertIn("25", out["output_head"])

    def test_network_tools_return_the_envelope(self):
        outs = {
            "probe": probe.http_probe(self.program, self.lab.base + "/"),
            "dns": passive.dns_resolve(self.program, "127.0.0.1"),
            "intro": probe.api_introspect(self.program, self.lab.base),
            "js": jsrecon.js_analyze(self.program,
                                     self.lab.base + "/app.js"),
        }
        for out in outs.values():
            for key in ("ok", "ms", "ctx_bytes"):
                self.assertIn(key, out)
        # a primary ledger record carries rid; the introspection sweep
        # writes many records and reports them per finding instead
        for name in ("probe", "dns", "js"):
            self.assertIn("rid", outs[name])

    def test_oversize_artifact_is_flagged_not_read(self):
        from unittest import mock
        fake = {"status": 200, "reason": "OK", "headers": {},
                "body": b"x" * 300000, "ms": 1, "sha12": "abc123",
                "location": ""}
        with mock.patch("arsenal.tools.util.http_fetch",
                        return_value=fake):
            out = probe.http_probe(self.program, "http://127.0.0.1:1/big")
        self.assertTrue(out["artifact_oversize"])
        self.assertIn("token-sniper", out["digest_hint"])
        self.assertNotIn("body", out)

class TestFieldFixes(unittest.TestCase):
    """Each test is a defect the Halodoc field benchmark recorded
    (2026-12-25): the CT fallback ladder, the UA env hook, the
    ledger-economical DNS batch, and the structured net-error return."""

    SCOPE = ("127.0.0.1,in_scope,lab declaration,,,op,\n"
             "*.example.com,recon_only,artifact-bbp,,,op,\n"
             "*.invalid,recon_only,artifact-dns,,,op,\n")

    @classmethod
    def setUpClass(cls):
        cls.root = tempfile.mkdtemp()
        os.environ["MYTHOS_ARSENAL_ROOT"] = cls.root
        with open(os.path.join(cls.root, "scope.csv"), "w") as fh:
            fh.write(cls.SCOPE)
        cls.program = "field-fixes"

    @classmethod
    def tearDownClass(cls):
        os.environ.pop("MYTHOS_ARSENAL_ROOT", None)

    def test_ct_ladder_falls_back_when_crtsh_fails(self):
        def _boom(domain, timeout):
            raise OSError("crt.sh down")

        def _rescue(domain, timeout):
            return {"www.example.com", "example.com"}

        old = dict(passive._CT_FUNCS)
        passive._CT_FUNCS["crt.sh"] = _boom
        passive._CT_FUNCS["certspotter"] = _rescue
        try:
            res = passive.ct_subdomains(self.program, "example.com")
        finally:
            passive._CT_FUNCS.clear()
            passive._CT_FUNCS.update(old)
        self.assertTrue(res["ok"])
        self.assertEqual(res["source"], "certspotter")
        self.assertEqual(res["count"], 2)
        self.assertFalse(res["attempts"][0]["ok"])
        self.assertTrue(res["attempts"][1]["ok"])
        # the failed rung is ledgered, never silent
        gists = " ".join(s["gist"] for s in ledger.summary(self.program))
        self.assertIn("unreachable: OSError", gists)

    def test_dns_batch_collapses_identical_nxdomain(self):
        res = passive.dns_resolve_batch(
            self.program,
            ["127.0.0.1", "one.invalid", "two.invalid", "three.invalid"])
        self.assertTrue(res["ok"])
        self.assertEqual([r["host"] for r in res["resolved"]],
                         ["127.0.0.1"])
        self.assertEqual(len(res["failed"]), 3)
        self.assertEqual(res["collapsed"], 2)
        self.assertEqual(res["records_written"], 2)  # 1 signal + 1 noise
        gists = " ".join(s["gist"] for s in ledger.summary(self.program))
        self.assertIn("NXDOMAIN/unresolvable x3", gists)

    def test_http_probe_net_error_is_structured_not_raised(self):
        out = probe.http_probe(self.program, "http://127.0.0.1:1/")
        self.assertFalse(out["ok"])
        self.assertIn("error", out)
        self.assertTrue(out["rid"].startswith("R-"))
        gists = " ".join(s["gist"] for s in ledger.summary(self.program))
        self.assertIn("network-error", gists)

    def test_ua_env_hook(self):
        old = os.environ.pop("MYTHOS_ARSENAL_UA", None)
        try:
            os.environ["MYTHOS_ARSENAL_UA"] = "qori/security_researcher"
            self.assertEqual(util.current_ua(), "qori/security_researcher")
            os.environ["MYTHOS_ARSENAL_UA"] = "bad\r\nX-Injected: 1"
            self.assertEqual(util.current_ua(), util.DEFAULT_UA)
        finally:
            os.environ.pop("MYTHOS_ARSENAL_UA", None)
            if old is not None:
                os.environ["MYTHOS_ARSENAL_UA"] = old



if __name__ == "__main__":
    unittest.main()


