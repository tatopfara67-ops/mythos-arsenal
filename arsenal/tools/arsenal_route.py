"""arsenal_route — governed execution of locally-installed recon CLIs.

This is the L4 hook from the Mythos architecture: when the environment has
Kali-style tools (subfinder, httpx, ffuf, nmap, nuclei, sqlmap...), route
to them instead of reimplementing them. When it does not, say so and point
at the fallback ladder — never pretend a tool ran.

Governance (mechanical, not stylistic):
  * allowlist  : only the named tools execute
  * blacklist  : destructive/intrusive flag tokens are refused outright —
                 --dump/--os-shell/--script style flags belong to manual
                 operator sessions, not to an agent loop
  * civility   : high-volume scanners (ffuf, nuclei) get a default request
                 rate injected when the caller set none — authorized is not
                 unlimited, whether the agent remembered a -rate flag or not
  * scope gate : active=True — the target must be in_scope BEFORE exec,
                 and so must every host-like token inside `args` (URLs,
                 IPs, host:port, bare domains, @resolvers) plus the
                 contents of host-list files passed to -l/--list or
                 -r/--resolvers. No request leaves the machine through a
                 side door the `target` parameter never opened.
  * ledger     : exit code + output head recorded for every execution
  * timeout    : hard 180s ceiling; partial output is still evidence
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess

from .. import ledger
from ..scope_gate import check_target
from . import util

ALLOWED_TOOLS = (
    "subfinder", "amass", "httpx", "ffuf", "gobuster", "massdns",
    "nmap", "nuclei", "sqlmap", "dig",
)

_BLOCKED_TOKENS = {
    "--os-shell", "--os-pwn", "--os-cmd", "--os-smbany",
    "--dump", "--dump-all", "--dump-format", "--priv-esc",
    "--msf", "--msf-path", "--batch-smart", "--smoke-test",
    "-T5", "-T4", "-A", "-sS", "-sA", "-sN", "-sF", "-sX",
    "--script", "-exec", "--interactive", "-iL",
}
_BLOCKED_SUBSTRINGS = ("--script=", "--os-", "--tamper=", "aggressive")

# default request-rate caps per high-volume tool: (flag, default value).
# Overridable: an explicit flag in args always wins.
_CIVILITY = {
    "ffuf": ("-rate", "25"),    # requests/second ceiling
    "nuclei": ("-rl", "15"),    # rate limit, requests/second
}


def _blocked(args: list[str]) -> list[str]:
    bad = [t for t in args if t in _BLOCKED_TOKENS]
    bad += [t for t in args if any(sub in t for sub in _BLOCKED_SUBSTRINGS)]
    return sorted(set(bad))


def _enforce_civility(tool: str,
                      tokens: list[str]) -> tuple[list[str], str]:
    """Inject a default rate cap for high-volume scanners when the caller
    set none. Explicit rates pass through untouched; the injection is
    returned as a note so the ledger records the courtesy was applied."""
    spec = _CIVILITY.get(tool)
    if spec is None:
        return tokens, ""
    flag, default = spec
    if any(t == flag or t.startswith(flag + "=") for t in tokens):
        return tokens, ""
    return tokens + [flag, default], "default %s %s injected (no explicit " \
        "rate given — authorized is not unlimited)" % (flag, default)


# ---------------------------------------------------------------- targets
#
# The audit finding (P0, arsenal_route scope bypass): the `target`
# parameter was scope-gated, but `args` is a free-form string that can
# carry additional hosts (an ffuf -u URL, a dig @resolver, a second nmap
# host, a massdns resolver list). Those are network destinations too —
# every one must clear the gate before exec. Extraction errs toward
# over-capturing (fail-closed): anything shaped like a URL, IPv4/CIDR,
# host:port, or internet domain is checked, unless it is provably a
# local operand (flag, path that exists, known file extension).

_URL_SHAPED = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.\-]*://")
_IPV4 = re.compile(r"^(?:\d{1,3}\.){3}\d{1,3}(?:/\d{1,2})?$")
_HOSTLIKE = re.compile(
    r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9\-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$")
_FILE_SUFFIX = (".txt", ".lst", ".list", ".json", ".yaml", ".yml", ".xml",
                ".csv", ".db", ".log", ".md", ".pcap", ".conf", ".cfg",
                ".ini", ".tpl", ".map", ".js", ".css", ".html", ".htm")
# flags whose operand is a FILE OF TARGETS/RESOLVERS (not paths, not
# wordlists — templates and wordlists carry no network destinations)
_HOST_LIST_FLAGS = {"-l", "--list", "-r", "--resolvers"}


def _token_is_hostlike(tok: str) -> bool:
    """One token: does it name a network destination?"""
    tok = tok.strip().strip(",;.\"'")
    if not tok or tok.startswith("-"):
        return False
    if _URL_SHAPED.match(tok):
        return True
    if "/" in tok:            # path operand (wordlist, template dir, /dev/null)
        return _IPV4.match(tok) is not None     # CIDR ranges excepted
    if os.path.exists(tok):   # a local file the tool would read
        return False
    if ":" in tok:            # host:port / ip:port
        host = tok.rsplit(":", 1)[0]
        return _IPV4.match(host) is not None or _HOSTLIKE.match(host) is not None
    if _IPV4.match(tok):
        return True
    if _HOSTLIKE.match(tok) and not tok.lower().endswith(_FILE_SUFFIX):
        return True
    return False


def _extract_arg_targets(tokens: list[str]) -> tuple[list[str], list[str]]:
    """Return (inline host-like tokens, host-list file paths)."""
    inline: list[str] = []
    list_files: list[str] = []
    for i, raw in enumerate(tokens):
        tok = raw.lstrip("@")     # dig @resolver — the resolver is a target
        if _token_is_hostlike(tok):
            if tok not in inline:
                inline.append(tok)
        prev = tokens[i - 1] if i else ""
        if prev in _HOST_LIST_FLAGS and os.path.isfile(raw):
            if raw not in list_files:
                list_files.append(raw)
    return inline, list_files


def _refuse_out_of_scope(program: str, tool: str, target: str,
                         offenders: list[str]) -> dict:
    rid = ledger.append(program, "arsenal_route", "%s %s" % (tool, target),
                        "out-of-scope target(s) in args: %s" % offenders,
                        "", "REFUSED", "args scope gate")
    return {"ok": False, "rid": rid,
            "error": "args carry target(s) outside the authorized scope: "
                     "%s — no request leaves the machine through args; "
                     "extend scope.csv or drop the token(s)" % offenders}


def _check_args_scope(program: str, tool: str, target: str,
                      tokens: list[str]) -> dict | None:
    """Gate every host-like destination inside `args`. Returns a refusal
    dict (already ledgered) or None when everything is authorized."""
    inline, list_files = _extract_arg_targets(tokens)
    offenders: list[str] = []
    for tok in inline:
        if not check_target(tok, active=True).authorized:
            offenders.append(tok)
    for path in list_files:
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                lines = [ln.strip() for ln in fh
                         if ln.strip() and not ln.startswith("#")][:100]
        except OSError:
            offenders.append(path + " (unreadable)")
            continue
        for ln in lines:
            for part in ln.split():
                if _token_is_hostlike(part) and \
                        not check_target(part, active=True).authorized:
                    offenders.append("%s (%s)" % (path, part))
    return _refuse_out_of_scope(program, tool, target, offenders) \
        if offenders else None


def arsenal_route(program: str, tool: str, target: str,
                  args: str = "", timeout: int = 180) -> dict:
    """Run one allowed CLI against one scope-authorized target.

    `args` is a single space-separated string (tokens are never re-parsed
    by a shell — subprocess list form only, quoting accidents impossible).
    """
    if tool not in ALLOWED_TOOLS:
        return {"ok": False,
                "error": "tool %r is not on the allowlist: %s. The fallback "
                         "ladder (rich CLI -> curl -> python3) applies; do not "
                         "route around the gate." % (tool, ", ".join(ALLOWED_TOOLS))}
    util.require_scope(program, target, active=True)

    tokens = [t for t in (args or "").split() if t]
    refused = _check_args_scope(program, tool, target, tokens)
    if refused is not None:
        return refused
    if tool == "sqlmap" and "--batch" not in tokens:
        return {"ok": False,
                "error": "sqlmap runs in this arsenal only as a differential "
                         "oracle: --batch is mandatory (spine doctrine: no "
                         "interactive shells from an agent loop)"}
    bad = _blocked(tokens)
    if bad:
        rid = ledger.append(program, "arsenal_route", "%s %s" % (tool, target),
                            "refused blocked flags %s" % bad, "", "REFUSED",
                            "flag blacklist")
        return {"ok": False, "rid": rid,
                "error": "blocked flag tokens refused: %s — destructive modes "
                         "belong to manual operator sessions" % bad}

    tokens, civility = _enforce_civility(tool, tokens)

    binary = shutil.which(tool)
    if binary is None:
        rid = ledger.append(program, "arsenal_route", "%s %s" % (tool, target),
                            "tool-not-installed", "", "FACT",
                            "fallback ladder: curl/python3 equivalents")
        return {"ok": False, "rid": rid, "installed": False,
                "error": "%s is not installed in this environment — use the "
                         "stdlib tools (http_probe, content_discover) instead" % tool}

    argv = [binary] + tokens + ([target] if target and target not in tokens else [])
    try:
        proc = subprocess.run(argv, capture_output=True, timeout=timeout,
                              env={**os.environ, "LC_ALL": "C"})
    except subprocess.TimeoutExpired:
        rid = ledger.append(program, "arsenal_route", " ".join(argv[:12]),
                            "timeout after %ds" % timeout, "", "FACT", "")
        return {"ok": False, "rid": rid, "error": "timeout after %ds" % timeout}
    out = (proc.stdout or b"") + (proc.stderr or b"")
    head = out[:8192].decode("utf-8", "replace")
    rid = ledger.append(program, "arsenal_route", " ".join(argv[:12]),
                        "exit=%d output=%dB" % (proc.returncode, len(out)),
                        "%dB" % len(out), "FACT",
                        (civility + "; " if civility else "")
                        + "head saved to artifact")
    artifact = util.save_artifact(program, "%s_%s.out" % (tool, rid), out) if out else ""
    return {"ok": proc.returncode == 0, "rid": rid, "tool": tool,
            "exit": proc.returncode, "artifact": artifact,
            "output_head": head[:2000]}
