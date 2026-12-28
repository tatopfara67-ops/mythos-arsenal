"""Ed25519 detached signatures over canonical documents (v0.2).

The core of veritas stays stdlib-only; signing is the optional layer
and says so loudly when the cryptography package is absent - the
refusal is the contract, not an apology.

The signature block (detached - it never lives inside the document it
signs, so the signed bytes are exactly the document's canonical form):

  {
    "schema": "veritas-signature/0.1",
    "algorithm": "ed25519",
    "canonical_digest": "<64 hex - sha256 over canonical_bytes(doc)>",
    "signature": "<base64 - over canonical_bytes(doc)>",
    "public_key": "<PEM>",
    "signed_at": "<ISO 8601>"
  }

Verification is two independent checks:
  1. the recorded canonical_digest matches the recomputed digest -
     catches tampering even before any cryptography runs;
  2. the Ed25519 signature verifies against the embedded public key
     over the canonical bytes - proves the holder of the private key
     signed THIS document.
"""
from __future__ import annotations

import base64
import datetime

from .canonical import canonical_bytes, canonical_digest

SCHEMA = "veritas-signature/0.1"
ALGORITHM = "ed25519"


class SigningUnavailable(RuntimeError):
    """Raised when the optional cryptography package is not installed."""


def _crypto():
    try:
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.ed25519 import (
            Ed25519PrivateKey,
        )
    except ImportError as exc:  # pragma: no cover - depends on env
        raise SigningUnavailable(
            "Ed25519 signing needs the optional 'cryptography' package: "
            "pip install 'mythos-arsenal[sign]' (or: pip install "
            "cryptography). The veritas core stays stdlib-only; signing "
            "is the optional layer and this is its stated price."
        ) from exc
    return Ed25519PrivateKey, serialization


def generate_keypair() -> tuple:
    """Generate a fresh Ed25519 keypair. Returns (private_pem, public_pem)
    as PEM strings. NEVER commit a private key; this exists so an
    engagement seals its chains with a key that lives in the
    engagement's local (gitignored) state."""
    Ed25519PrivateKey, serialization = _crypto()
    key = Ed25519PrivateKey.generate()
    private_pem = key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    ).decode("ascii")
    public_pem = key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    ).decode("ascii")
    return private_pem, public_pem


def sign_canonical(document: dict, private_pem: str) -> dict:
    """Sign a document's canonical bytes. Returns the detached
    signature block (never writes into the document)."""
    Ed25519PrivateKey, serialization = _crypto()
    key = serialization.load_pem_private_key(
        private_pem.encode("ascii"), password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise ValueError(
            "not an Ed25519 private key (got %s)" % type(key).__name__)
    payload = canonical_bytes(document)
    signature = key.sign(payload)
    return {
        "schema": SCHEMA,
        "algorithm": ALGORITHM,
        "canonical_digest": hashlib_hex(payload),
        "signature": base64.b64encode(signature).decode("ascii"),
        "public_key": key.public_key().public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("ascii"),
        "signed_at": datetime.datetime.now(datetime.timezone.utc)
                             .strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def hashlib_hex(payload: bytes) -> str:
    import hashlib
    return hashlib.sha256(payload).hexdigest()


def verify_signature(document: dict, signature_block: dict) -> list:
    """Verify a detached signature block against a document.

    Returns a list of problems; an empty list means the signature is
    verified: the digest matches AND the Ed25519 signature checks out
    against the embedded public key.
    """
    problems = []
    if not isinstance(signature_block, dict):
        return ["signature: not a JSON object"]
    if signature_block.get("schema") != SCHEMA:
        problems.append(
            "signature.schema: %r != %r" % (
                signature_block.get("schema"), SCHEMA))
    if signature_block.get("algorithm") != ALGORITHM:
        problems.append(
            "signature.algorithm: %r != %r (only ed25519 is supported)"
            % (signature_block.get("algorithm"), ALGORITHM))

    digest = signature_block.get("canonical_digest")
    computed = canonical_digest(document)
    if digest != computed:
        problems.append(
            "signature.canonical_digest: MISMATCH - the document changed "
            "after signing (declared %s, computed %s)"
            % (digest, computed))

    public_pem = signature_block.get("public_key") or ""
    b64 = signature_block.get("signature") or ""
    try:
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.ed25519 import (
            Ed25519PublicKey,
        )
    except ImportError:  # pragma: no cover - depends on env
        problems.append(
            "signature.crypto-check: SKIPPED - the optional "
            "'cryptography' package is not installed; only the digest "
            "cross-check ran (install: pip install cryptography)")
        return problems
    try:
        public_key = serialization.load_pem_public_key(
            public_pem.encode("ascii"))
        if not isinstance(public_key, Ed25519PublicKey):
            raise ValueError("not an Ed25519 public key")
        public_key.verify(base64.b64decode(b64), canonical_bytes(document))
    except Exception as exc:
        problems.append(
            "signature.crypto-check: FAILED - %s (wrong key, forged "
            "signature, or tampered document)" % exc)
    return problems
