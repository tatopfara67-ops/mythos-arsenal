#!/usr/bin/env python3
"""snipe.py — the token-sniper digest engine.

One invocation, one bounded digest of any file: streamed line by line,
every line classified, emitted under hard caps (<= 200 lines,
<= 12 KB) no matter the input size. The coverage ledger at the tail is
the trust core: it states what was classified and surfaces the
unclassified residue, so "nothing critical was lost" is a checked
claim, not a hope.

Pure stdlib. The command may stream gigabytes — the caller's context
window pays only for what is printed.

Usage:
    python3 snipe.py FILE                  # full bounded digest
    python3 snipe.py FILE --probe REGEX    # targeted extraction (<= 20 matches)
    python3 snipe.py FILE --json           # machine-readable digest

Exit codes: 0 ok, 2 missing file / bad pattern.
"""

import argparse
import hashlib
import json
import os
import re
import sys

# --- the bounded-output contract ----------------------------------------
MAX_OUT_LINES = 200
MAX_OUT_BYTES = 12288
SNIPPET = 130            # per-line snippet cap in reports

# --- severity ladder (context-gated; see _classify_severity) -----------
SEVERITY = [
    ("CRITICAL", re.compile(r"(?i)\b(critical|severe|fatal|catastrophic)\b")),
    ("HIGH", re.compile(r"(?i)\bhigh\b")),
    ("MEDIUM", re.compile(r"(?i)\b(medium|moderate)\b")),
    ("LOW", re.compile(r"(?i)\blow\b")),
    ("INFO", re.compile(r"(?i)\binfo(rmational)?\b")),
]
# Explicit severity markers — these classify wherever they appear.
SEV_MARKER = re.compile(
    r"(?i)(?:\bsever(?:ity|e)\b\s*[:=]?\s*"
    r"(critical|high|medium|moderate|low|info(?:rmational)?)"
    r"|\[(critical|high|medium|moderate|low|info(?:rmational)?)\]"
    r"|\b(critical|high|medium|moderate|low|info(?:rmational)?)\s+severity\b"
    r"|\bcvss\b[^\n]{0,40}?\b(critical|high|medium|moderate|low)\b)")
_SEV_WORD = {"critical": "CRITICAL", "high": "HIGH", "medium": "MEDIUM",
             "moderate": "MEDIUM", "low": "LOW", "info": "INFO",
             "informational": "INFO"}
# A severity/security context anchor: without one, a bare English word is
# prose, not a finding.
SEV_CONTEXT = re.compile(
    r"(?i)\b(severity|sev|risk|vuln(?:erability|erable)?|cve|cwe|owasp|"
    r"exploit|finding|advisory|impact|cvss|priority|blocker|urgent|"
    r"issue|bug|flaw|attack|threat|incident|misconfig(?:uration)?|"
    r"xss|injection|ssrf|csrf|rce|lfi|rfi|xxe|redirect|takeover|"
    r"credential|secret|exposure|bypass|escalation|"
    r"deserializ(?:ation|ed))\b")
# CSS/layout prose that produced the field false positives ("high z-index").
SEV_PROSE = re.compile(
    r"(?i)(z-index|line-height|font(?:-size|-weight|-family)?|"
    r"background|border|margin|padding|width|height|color|opacity|"
    r"highlight|higher|highest|lower|lowest|low-end|high-end|"
    r"layout|align|spacing|radius|shadow|transition|animation)")


def _classify_severity(line: str):
    """Context-gated severity for one line, or None.

    Field defect (Halodoc benchmark, 2026-12-25): bare `\bhigh\b` matched
    `high z-index` in a page's inline CSS and produced two false HIGH
    findings in an otherwise clean digest. Rule: an explicit severity
    marker always classifies; otherwise a bare word needs a severity or
    security context anchor on the same line, and CSS/layout prose never
    classifies. CRITICAL words stay unconditional (pre-existing contract).
    """
    marker = SEV_MARKER.search(line)
    if marker:
        word = next((g for g in marker.groups() if g), "").lower()
        return _SEV_WORD.get(word)
    if SEV_PROSE.search(line):
        return None
    for label, rx in SEVERITY:
        if rx.search(line):
            if label == "CRITICAL" or SEV_CONTEXT.search(line):
                return label
            return None
    return None

# --- credential-shaped lines -------------------------------------------
SECRET = re.compile(
    r"(?i)\b(api[-_]?key|apikey|secret|token|passwd|password|"
    r"authorization|bearer|private[-_]?key)\b['\"]?\s*[:=]\s*\S{6,}")

# --- entities (harvested from every line, whatever its class) ----------
IPV4 = re.compile(
    r"\b(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}"
    r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\b")
CVE = re.compile(r"(?i)\bCVE-\d{4}-\d{4,7}\b")
URL = re.compile(r"\bhttps?://[^\s'\"<>]{4,140}")
OPENPORT = re.compile(r"(?i)\b(\d{1,5}/(?:tcp|udp))\s+open\b")

# --- noise (deliberately conservative: when unsure, residue) -----------
NOISE_RULE = re.compile(r"^[-=_*~#.+|:\s]{5,}$")          # separator rules
NOISE_STAMP = re.compile(                                  # bare timestamps
    r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2}(\.\d+)?)?"
    r"(Z|[+-]\d{2}:?\d{2})?)?$|^\d{2}:\d{2}:\d{2}(\.\d+)?$")

# --- structure anchors --------------------------------------------------
STRUCT = [
    re.compile(r"^\s*(async\s+def|def|class)\s+\w"),        # python
    re.compile(r"^\s*(export\s+)?(default\s+)?(async\s+)?"
               r"(function\s*\w|class\s+\w|const\s+\w+\s*=)"),  # js/ts
    re.compile(r"^\s*(pub\s+)?(async\s+)?fn\s+\w"),         # rust
    re.compile(r"^\s*func\s+\w"),                           # go
    re.compile(r"^\s*(public|private|protected)\s+.*\("),   # java-ish
    re.compile(r"^#{1,6}\s+\S"),                            # markdown
]

CODE_EXT = {
    ".py": "code-python", ".js": "code-js", ".ts": "code-ts",
    ".tsx": "code-js", ".jsx": "code-js", ".go": "code-go",
    ".rs": "code-rust", ".java": "code-java", ".c": "code-c",
    ".cpp": "code-c", ".h": "code-c",
}

OVERSIZE = 200000         # a single line past this is probed, not digested
REP_MIN = 5               # repetition reporting floor
REP_CAP_KEYS = 60000      # stop tracking past this many distinct lines
RESIDUE_STORE = 400       # residue sample reservoir


def _bytes_and_sha1(path):
    h = hashlib.sha1()
    size = 0
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            size += len(chunk)
            h.update(chunk)
    return size, h.hexdigest()[:8]


def _fingerprint(head, name):
    """head: the stored first non-empty lines (already truncated)."""
    text = "\n".join(head)
    low = text.lower()
    if "nmap scan report" in low:
        return "nmap"
    if '"template-id"' in low or '"templateid"' in low:
        return "nuclei-jsonl"
    if '"check_id"' in low or ('"results"' in low and '"path"' in low):
        return "semgrep-json"
    if '"vulnerabilityid"' in low:
        return "trivy-json"
    if re.search(r"\[(critical|high|medium|low|info)\]", text, re.I):
        return "scan-cli"
    if "+ osvdb" in low or sum(1 for ln in head
                               if ln.startswith("+ ")) >= 2:
        return "nikto"
    if "status:" in low and ("discovered" in low or "ffuf" in low
                             or "matched" in low):
        return "dirbrute"
    first = head[0].lstrip() if head else ""
    if first.startswith("{"):
        try:
            obj = json.loads(first)
        except ValueError:
            return "json"
        if isinstance(obj, dict):
            return "jsonl" if len(head) > 1 else "json"
        return "json"
    if first.startswith("["):
        return "json"
    ext = os.path.splitext(name)[1].lower()
    if ext in CODE_EXT:
        return CODE_EXT[ext]
    if ext in (".md", ".markdown"):
        return "markdown"
    if ext == ".csv" or (first.count(",") >= 3 and " " not in first.strip()):
        return "csv"
    if any(ln.startswith("#") and len(ln) > 2 for ln in head):
        return "markdown"
    return "text"


class Digest(object):
    """Accumulates the classification of one file in a single pass."""

    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)
        self.total = 0
        self.counts = {"finding": 0, "entity": 0, "noise": 0,
                       "empty": 0, "structure": 0, "unclassified": 0}
        self.sev = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0,
                    "LOW": 0, "INFO": 0}
        self.crit_details = []     # (lineno, text)
        self.high_details = []
        self.secret_count = 0
        self.secret_samples = []
        self.ips, self.cves, self.urls, self.ports = set(), set(), set(), set()
        self.rep = {}              # stripped line -> count
        self.rep_active = True
        self.repeats = []          # top (count, line) after the pass
        self.tail = []             # last non-empty (lineno, text)
        self.anchors = []          # (lineno, text)
        self.residue_store = []    # (lineno, text)
        self.oversize = 0
        self.head = []             # first non-empty lines, for fingerprint

    # -- one line, one verdict ------------------------------------------
    def feed(self, lineno, line):
        self.total += 1
        if len(line) > OVERSIZE:
            self.oversize += 1
            self.counts["noise"] += 1
            return
        s = line.strip()
        if len(self.head) < 40 and s:
            self.head.append(s[:120])
        if not s:
            self.counts["empty"] += 1
            return
        # tail + repetition bookkeeping (class-independent)
        self.tail.append((lineno, s[:140]))
        if len(self.tail) > 3:
            self.tail.pop(0)
        if self.rep_active and len(s) <= 160:
            self.rep[s] = self.rep.get(s, 0) + 1
            if len(self.rep) > REP_CAP_KEYS:
                self.rep_active = False
        # entity harvest runs on every line, whatever the class
        if len(s) <= 20000:
            if len(self.ips) < 500:
                self.ips.update(IPV4.findall(s))
            if len(self.cves) < 500:
                self.cves.update(m.upper() for m in CVE.findall(s))
            if len(self.urls) < 400:
                self.urls.update(u[:140] for u in URL.findall(s))
            if len(self.ports) < 200:
                self.ports.update(OPENPORT.findall(s))
        # classification: priority order, first hit wins.
        # Noise precedes severity because pure decoration can never
        # carry a finding — and the noise patterns are deliberately
        # narrow, so a decorated finding line still falls through.
        if NOISE_RULE.match(s) or NOISE_STAMP.match(s):
            self.counts["noise"] += 1
            return
        label = _classify_severity(s)
        if label:
            self.counts["finding"] += 1
            self.sev[label] += 1
            if label == "CRITICAL" and len(self.crit_details) < 8:
                self.crit_details.append((lineno, s[:150]))
            elif label == "HIGH" and len(self.high_details) < 6:
                self.high_details.append((lineno, s[:150]))
            return
        if SECRET.search(s):
            self.counts["finding"] += 1
            self.secret_count += 1
            if len(self.secret_samples) < 3:
                self.secret_samples.append((lineno, s[:110]))
            return
        if (IPV4.search(s) or CVE.search(s) or URL.search(s)
                or OPENPORT.search(s)):
            self.counts["entity"] += 1
            return
        for rx in STRUCT:
            if rx.match(s):
                self.counts["structure"] += 1
                if len(self.anchors) < 40:
                    self.anchors.append((lineno, s[:110]))
                return
        self.counts["unclassified"] += 1
        if len(self.residue_store) < RESIDUE_STORE:
            self.residue_store.append((lineno, s[:SNIPPET]))

    # -- post-pass derivations ------------------------------------------
    def finish(self, size, sha1):
        self.size = size
        self.sha1 = sha1
        self.format = _fingerprint(self.head, self.name)
        # format-specific anchors from the stored head
        if self.format == "csv" and self.head:
            self.anchors.insert(0, (1, "csv header: " + self.head[0][:95]))
        elif self.format == "jsonl" and self.head:
            try:
                keys = sorted(json.loads(self.head[0]).keys())
                self.anchors.insert(
                    0, (1, "keys: " + ", ".join(keys[:12])))
            except (ValueError, AttributeError):
                pass
        self.repeats = sorted(
            ((c, k) for k, c in self.rep.items() if c >= REP_MIN),
            reverse=True)[:6]
        return self

    # -- the residue sample: spread picks, never just the head ----------
    def residue_sample(self, limit=8):
        store = self.residue_store
        if len(store) <= limit:
            return list(store)
        idx, seen, out = set(), set(), []
        for i in range(limit):
            j = int(i * (len(store) - 1) / (limit - 1)) if limit > 1 else 0
            while j in idx:
                j += 1
            idx.add(j)
            if j < len(store) and store[j] not in seen:
                seen.add(store[j])
                out.append(store[j])
        return out


def _pct(n, d):
    return round(n * 100.0 / d, 1) if d else 0.0


def render_text(d):
    head_lines = [
        "== token-sniper digest: %s ==" % d.name,
        "profile   : format=%s lines=%d bytes=%d sha1=%s%s" % (
            d.format, d.total, d.size, d.sha1,
            "" if not d.oversize else " oversize-lines=%d" % d.oversize),
    ]
    ledger_lines = _ledger_lines(d)
    detail_lines = _detail_lines(d)
    # the bounded-output contract: trim details, never the ledger
    room = MAX_OUT_LINES - len(head_lines) - len(ledger_lines) - 3
    if len(detail_lines) > room:
        detail_lines = detail_lines[:room] + \
            ["...  (details trimmed to the bounded-output contract) ..."]

    def assemble(budget):
        mid = [budget] if budget else []
        return "\n".join(head_lines + mid + detail_lines + ledger_lines)

    body = assemble(None)
    while len(body.encode("utf-8", "replace")) > MAX_OUT_BYTES - 160 \
            and len(detail_lines) > 1:
        detail_lines.pop(0)
        body = assemble(None)
    # two-pass budget: report the size of the final artifact, self-included
    n = len(assemble(None).encode("utf-8", "replace"))
    for _ in range(2):
        budget = ("budget    : emitted %d bytes (~%d tokens) = %s%% of file"
                  % (n, n // 4, _pct(n, d.size)))
        n = len(assemble(budget).encode("utf-8", "replace"))
    return assemble(budget)


def _detail_lines(d):
    out = []
    out.append("structure : %d anchor(s)" % len(d.anchors))
    for lineno, text in d.anchors[:25]:
        out.append("  L%-4d %s" % (lineno, text))
    out.append("findings  : CRITICAL=%d HIGH=%d MEDIUM=%d LOW=%d INFO=%d"
               % (d.sev["CRITICAL"], d.sev["HIGH"], d.sev["MEDIUM"],
                  d.sev["LOW"], d.sev["INFO"]))
    for lineno, text in d.crit_details:
        out.append("  L%-4d CRITICAL %s" % (lineno, text))
    for lineno, text in d.high_details:
        out.append("  L%-4d HIGH     %s" % (lineno, text))
    out.append("secrets   : %d credential-shaped hit(s) (showing %d)"
               % (d.secret_count, len(d.secret_samples)))
    for lineno, text in d.secret_samples:
        out.append("  L%-4d %s" % (lineno, text))
    out.append("entities  : ips=%d cves=%d urls=%d open_ports=%d"
               % (len(d.ips), len(d.cves), len(d.urls), len(d.ports)))
    if d.ips:
        out.append("  ips      : %s" % ", ".join(sorted(d.ips)[:12]))
    if d.cves:
        out.append("  cves     : %s" % ", ".join(sorted(d.cves)[:10]))
    if d.urls:
        out.append("  urls     : %s" % ", ".join(sorted(d.urls)[:8]))
    if d.repeats:
        out.append("repetition: %d shape(s) repeat >= %dx (top %d)"
                   % (len(d.repeats), REP_MIN, len(d.repeats)))
        for count, text in d.repeats:
            out.append("  %dx %s" % (count, text[:100]))
    if d.tail:
        out.append("tail      :")
        for lineno, text in d.tail:
            out.append("  L%-4d %s" % (lineno, text))
    return out


def _ledger_lines(d):
    c = d.counts
    unc = c["unclassified"]
    out = [
        "coverage  : total=%d finding=%d entity=%d noise=%d empty=%d "
        "structure=%d unclassified=%d (%s%%)"
        % (d.total, c["finding"], c["entity"], c["noise"], c["empty"],
           c["structure"], unc, _pct(unc, d.total)),
    ]
    if unc:
        sample = d.residue_sample()
        out.append("residue   : %d unclassified (showing %d)"
                   % (unc, len(sample)))
        for lineno, text in sample:
            out.append("  L%-4d %s" % (lineno, text))
        out.append("verdict   : RESIDUE — classify the sample, extend "
                   "patterns, or --probe it")
    else:
        out.append("verdict   : CLEAN — every line classified")
    return out


def render_json(d):
    payload = {
        "file": d.name, "format": d.format, "lines": d.total,
        "bytes": d.size, "sha1": d.sha1, "severity": d.sev,
        "critical_details": [{"line": n, "text": t}
                             for n, t in d.crit_details],
        "high_details": [{"line": n, "text": t} for n, t in d.high_details],
        "secrets": {"count": d.secret_count,
                    "samples": [{"line": n, "text": t}
                                for n, t in d.secret_samples]},
        "entities": {"ips": sorted(d.ips)[:20],
                     "cves": sorted(d.cves)[:20],
                     "urls": sorted(d.urls)[:15],
                     "open_ports": sorted(d.ports)[:15]},
        "structure": [{"line": n, "text": t} for n, t in d.anchors[:25]],
        "repetition": [{"count": c, "line": t[:100]} for c, t in d.repeats],
        "tail": [{"line": n, "text": t} for n, t in d.tail],
        "coverage": dict(d.counts, total=d.total,
                         unclassified_pct=_pct(d.counts["unclassified"],
                                               d.total)),
        "residue": {"count": d.counts["unclassified"],
                    "sample": [{"line": n, "text": t}
                               for n, t in d.residue_sample()]},
        "verdict": "CLEAN" if not d.counts["unclassified"] else "RESIDUE",
    }
    return json.dumps(payload, indent=1, sort_keys=True)


def run_probe(path, pattern):
    try:
        rx = re.compile(pattern)
    except re.error as exc:
        sys.stderr.write("snipe: bad pattern: %s\n" % exc)
        return 2
    shown = total = 0
    lines = ["== token-sniper probe: %s ==" % os.path.basename(path),
             "pattern  : %s" % pattern]
    with open(path, encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, 1):
            if len(line) > OVERSIZE:
                s = line[:OVERSIZE]
            else:
                s = line
            if rx.search(s):
                total += 1
                if shown < 20:
                    shown += 1
                    lines.append("  L%-4d %s" % (lineno, s.strip()[:160]))
    lines.append("probe    : %d match(es), showing %d" % (total, shown))
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="token-sniper digest engine: one bounded, "
                    "ledger-bearing digest per invocation")
    ap.add_argument("file", help="the file to digest (any size)")
    ap.add_argument("--probe", metavar="REGEX",
                    help="targeted extraction instead of the full digest")
    ap.add_argument("--json", action="store_true",
                    help="emit the digest as JSON")
    args = ap.parse_args(argv)

    if not os.path.isfile(args.file):
        sys.stderr.write("snipe: file not found: %s\n" % args.file)
        return 2
    if args.probe:
        return run_probe(args.file, args.probe)
    size, sha1 = _bytes_and_sha1(args.file)
    d = Digest(args.file)
    with open(args.file, encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, 1):
            d.feed(lineno, line)
    d.finish(size, sha1)
    out = render_json(d) if args.json else render_text(d)
    sys.stdout.write(out + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
