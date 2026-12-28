"""The v0.2 suite - canonical serialization, Ed25519 signatures,
multi-chain bundles, and the curl adapter, each locked by its positive
AND negative control (the house rule: no phase is 'done' until both
exist)."""
import json
import os
import tempfile
import unittest

from mythos_veritas import __version__
from mythos_veritas.adapters import (chain_from_curl_transcript,
                                     parse_curl_transcript)
from mythos_veritas.bundles import BUNDLE_SCHEMA, build_bundle, verify_bundle
from mythos_veritas.canonical import canonical_bytes, canonical_digest
from mythos_veritas.signing import (SigningUnavailable, generate_keypair,
                                    sign_canonical, verify_signature)
from mythos_veritas.cli import main as cli_main
from mythos_veritas.verify import sha256_of, verify_chain

_EXAMPLES = os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "examples")


def _load(name):
    with open(os.path.join(_EXAMPLES, name), encoding="utf-8") as fh:
        return json.load(fh)


class TestCanonicalSerialization(unittest.TestCase):

    def test_key_order_and_whitespace_do_not_change_the_bytes(self):
        a = {"b": 1, "a": {"y": [1, 2], "x": "z"}, "c": None}
        b = {"c": None, "a": {"x": "z", "y": [1, 2]}, "b": 1}
        self.assertEqual(canonical_bytes(a), canonical_bytes(b))
        self.assertEqual(canonical_digest(a), canonical_digest(b))

    def test_non_ascii_is_escaped_and_nan_is_refused(self):
        # non-ASCII escapes to \\uXXXX: the canonical bytes are pure
        # ASCII, so a signer and a verifier agree across encodings
        raw = canonical_bytes({"k": "caf\u00e9"})
        self.assertTrue(raw.isascii())
        self.assertIn("caf\\u00e9".encode("ascii"), raw)
        with self.assertRaises(ValueError):
            canonical_bytes({"bad": float("nan")})

    def test_distinct_documents_have_distinct_digests(self):
        self.assertNotEqual(canonical_digest({"a": 1}),
                            canonical_digest({"a": 2}))


class TestEd25519Signatures(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        try:
            import cryptography  # noqa: F401
        except ImportError:
            raise unittest.SkipTest(
                "cryptography not installed - the signing layer is the "
                "optional extra; the core suite covers the rest")
        cls.private_pem, cls.public_pem = generate_keypair()

    def test_sign_and_verify_roundtrip(self):
        doc = _load("confirmed-xss.chain.json")
        block = sign_canonical(doc, self.private_pem)
        self.assertEqual(block["algorithm"], "ed25519")
        self.assertEqual(block["canonical_digest"], canonical_digest(doc))
        self.assertEqual(verify_signature(doc, block), [])

    def test_tampered_document_fails_both_checks(self):
        doc = _load("confirmed-xss.chain.json")
        block = sign_canonical(doc, self.private_pem)
        doc["hypothesis"] = "tampered after signing"
        problems = verify_signature(doc, block)
        self.assertTrue(any("MISMATCH" in p for p in problems))
        self.assertTrue(any("FAILED" in p for p in problems))

    def test_forged_signature_fails(self):
        doc = _load("confirmed-xss.chain.json")
        block = sign_canonical(doc, self.private_pem)
        # a different document's signature over this document
        other = sign_canonical({"not": "this doc"}, self.private_pem)
        block["signature"] = other["signature"]
        problems = verify_signature(doc, block)
        self.assertTrue(any("FAILED" in p for p in problems))

    def test_wrong_key_fails(self):
        doc = _load("confirmed-xss.chain.json")
        block = sign_canonical(doc, self.private_pem)
        _, stranger_pem = generate_keypair()
        block["public_key"] = stranger_pem
        problems = verify_signature(doc, block)
        self.assertTrue(any("FAILED" in p for p in problems))

    def test_the_refusal_is_the_contract_when_crypto_is_absent(self):
        # the message must name the fix; the core stays stdlib-only
        try:
            from mythos_veritas import signing
        except Exception:
            raise unittest.SkipTest("signing module unavailable")
        saved = signing._crypto
        def _boom():
            raise SigningUnavailable("no cryptography here")
        signing._crypto = _boom
        try:
            with self.assertRaises(SigningUnavailable) as ctx:
                signing.generate_keypair()
        finally:
            signing._crypto = saved
        self.assertIn("cryptography", str(ctx.exception))


class TestBundles(unittest.TestCase):

    def test_assemble_and_verify_roundtrip(self):
        chains = [_load("confirmed-xss.chain.json")]
        bundle = build_bundle(chains, engagement="worked-example")
        self.assertEqual(bundle["schema_version"], BUNDLE_SCHEMA)
        self.assertTrue(bundle["bundle_id"].startswith("MVB-"))
        self.assertEqual(verify_bundle(bundle), [])

    def test_bundle_refuses_invalid_chains_with_reasons(self):
        hallucinated = _load("hallucinated.chain.json")
        self.assertNotEqual(verify_chain(hallucinated), [],
                            "fixture must be invalid for the refusal test")
        with self.assertRaises(ValueError) as ctx:
            build_bundle([_load("confirmed-xss.chain.json"), hallucinated])
        self.assertIn("refuses to include invalid chains", str(ctx.exception))

    def test_broken_envelope_is_reported(self):
        problems = verify_bundle({"schema_version": "wrong", "chains": []})
        self.assertTrue(any("schema_version" in p for p in problems))

    def test_one_signature_covers_the_whole_bundle(self):
        import cryptography  # noqa: F401
        bundle = build_bundle([_load("confirmed-xss.chain.json")],
                              engagement="signed-engagement")
        private_pem, _ = generate_keypair()
        block = sign_canonical(bundle, private_pem)
        self.assertEqual(verify_signature(bundle, block), [])
        bundle["chains"][0]["verdict"] = "confirmed-but-tampered"
        self.assertNotEqual(verify_signature(bundle, block), [])


class TestCurlAdapter(unittest.TestCase):

    TRANSCRIPT = (
        "$ curl -sS 'http://127.0.0.1:3101/search?q=%3Ch1%3Evx%3C/h1%3E'\n"
        "HTTP/1.1 200 OK\n"
        "<html><body>You searched for: <h1>vx</h1></body></html>\n"
        "$ curl -sS 'http://127.0.0.1:3101/login'\n"
        "HTTP/1.1 200 OK\n"
        "<html><body>login page</body></html>\n"
    )

    def test_parse_splits_captures_correctly(self):
        captures = parse_curl_transcript(self.TRANSCRIPT)
        self.assertEqual(len(captures), 2)
        self.assertTrue(captures[0][0].startswith("$ curl -sS"))
        self.assertIn("<h1>vx</h1>", captures[0][1])
        self.assertIn("login page", captures[1][1])

    def test_chain_skeleton_is_structurally_valid_and_sealed(self):
        chain = chain_from_curl_transcript(
            self.TRANSCRIPT, target_name="taskboard-lite",
            hypothesis="The search term is reflected unescaped")
        self.assertEqual(chain["verdict"], "suspected")
        self.assertEqual(verify_chain(chain), [])
        req = chain["evidence"]["request"]
        resp = chain["evidence"]["response"]
        self.assertEqual(req["sha256"], sha256_of(req["raw"]))
        self.assertEqual(resp["sha256"], sha256_of(resp["raw"]))
        # the absent slots stay ABSENT (presence is the gate's concern)
        self.assertNotIn("state_before", chain["evidence"])

    def test_the_adapter_never_confects_a_verdict(self):
        chain = chain_from_curl_transcript(
            self.TRANSCRIPT, target_name="t", hypothesis="h")
        self.assertEqual(chain["verdict"], "suspected")
        self.assertNotIn("falsification", chain)
        self.assertNotIn("reproductions", chain)

    def test_transcript_without_captures_is_refused(self):
        with self.assertRaises(ValueError):
            chain_from_curl_transcript("just prose, no captures",
                                       target_name="t", hypothesis="h")
        with self.assertRaises(ValueError):
            chain_from_curl_transcript(
                "$ curl -sS 'http://x/'\n",  # request, no response
                target_name="t", hypothesis="h")


class TestCliV02(unittest.TestCase):

    def test_sign_and_verify_via_files(self):
        import cryptography  # noqa: F401
        with tempfile.TemporaryDirectory() as tmp:
            doc_path = os.path.join(_EXAMPLES, "confirmed-xss.chain.json")
            key = os.path.join(tmp, "k.pem")
            sig = os.path.join(tmp, "sig.json")
            priv, _ = generate_keypair()
            with open(key, "w", encoding="ascii") as fh:
                fh.write(priv)
            self.assertEqual(cli_main(["sign", doc_path, "--key", key,
                                       "-o", sig]), 0)
            self.assertEqual(cli_main(["verify", doc_path, "--sig", sig]), 0)

    def test_bundle_and_import_curl_via_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            chain_a = os.path.join(_EXAMPLES, "confirmed-xss.chain.json")
            bundle_out = os.path.join(tmp, "bundle.json")
            self.assertEqual(
                cli_main(["bundle", chain_a, "-o", bundle_out,
                          "--engagement", "cli-test"]), 0)
            self.assertEqual(cli_main(["verify", bundle_out]), 0)
            transcript = os.path.join(tmp, "t.txt")
            chain_out = os.path.join(tmp, "c.json")
            with open(transcript, "w", encoding="utf-8") as fh:
                fh.write("$ curl -sS 'http://127.0.0.1:3101/x'\n"
                         "HTTP/1.1 200 OK\nbody\n")
            self.assertEqual(
                cli_main(["import-curl", transcript, "-o", chain_out,
                          "--target", "taskboard-lite",
                          "--hypothesis", "h"]), 0)
            self.assertEqual(cli_main(["verify", chain_out]), 0)


class TestVersionBumped(unittest.TestCase):

    def test_v02_is_the_shipped_version(self):
        self.assertEqual(__version__, "0.2.0")


if __name__ == "__main__":
    unittest.main()
