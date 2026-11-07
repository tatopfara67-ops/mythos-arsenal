"""Autonomous variant analysis — the AI-native sweep engine.

mythos-code-audit's law is "static analysis proposes, the runtime
disposes", and its highest-yield vein is the variant: a confirmed bug
is PROOF the bug class lives in the codebase, and copy-paste lineage
means the same shape usually sits in siblings the fix never touched.
This module mechanizes the sibling hunt:

  * the finding's code is parsed to a STRUCTURAL signature — the
    normalized syntax tree (node kinds, arity, operator and call
    shapes) with identifiers stripped — so clones match by shape, not
    by variable names;
  * the whole repo is swept with the same parser (parse-only: scanned
    code is never executed), every function-sized block compared by
    token-multiset similarity (Dice);
  * survivors are ranked and labeled with their LINEAGE CLASS —
    exact-copy, renamed-clone, modified-clone — the copy-paste lineage
    tree of the original defect.

The output is a hypothesis factory, exactly like a scanner's (R5):
every clone row is a pre-registerable variant hypothesis with a code
anchor; nothing here confirms anything at runtime — the two-arm
harness disposes (references/differential-oracles.md). Confirmed
variants enter the chain engine's findings registry
(finding_register) for cross-organ composition.

Stdlib-only, deterministic, hermetic: no network, no execution of
scanned code, no writes outside the declared report path.

CLI:
    python3 arsenal/variant_finder.py --finding snippet.py \
        --root /path/to/repo [--threshold 0.72] [--json report.json]
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import sys
import tokenize
from collections import Counter

DEFAULT_THRESHOLD = 0.72
_EXACT_BAND = 0.97
_RENAMED_BAND = 0.90
_SKIP_DIRS = {
    ".git", ".hg", ".svn", "__pycache__", ".tox", ".venv", "venv",
    "node_modules", ".mypy_cache", ".pytest_cache",
}


# ---------------------------------------------------------------- signatures

def _iter_blocks(tree: ast.AST):
    """Every function-sized block in a module, with its name."""
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node


def _skeleton_tokens(node: ast.AST) -> list[str]:
    """Normalized structural signature: node kinds with arity, names
    stripped — `tokenize` names the shape, `ast` carries it.

    Name/arg/attribute/constant VALUES are deliberately dropped: the
    signature is what the code DOES structurally, not what it calls it.
    Operator and comparator symbols survive (they are the semantics
    copy-paste preserves)."""
    tokens: list[str] = []
    for child in ast.walk(node):
        kind = type(child).__name__
        if isinstance(child, ast.Name):
            continue  # identifier: stripped
        if isinstance(child, ast.arg):
            tokens.append("arg")
            continue
        if isinstance(child, ast.Attribute):
            tokens.append("attr")
            continue
        if isinstance(child, ast.Constant):
            tokens.append("const:%s" % type(child.value).__name__)
            continue
        if isinstance(child, ast.Compare):
            tokens.append("cmp:%s" % ",".join(
                type(op).__name__ for op in child.ops))
            continue
        if isinstance(child, ast.BoolOp):
            tokens.append("bool:%s" % type(child.op).__name__)
            continue
        if isinstance(child, ast.BinOp):
            tokens.append("bin:%s" % type(child.op).__name__)
            continue
        if isinstance(child, ast.UnaryOp):
            tokens.append("un:%s" % type(child.op).__name__)
            continue
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
            # nested defs carry their own blocks; count the boundary only
            tokens.append("def")
            continue
        # structural node with arity (the skeleton's joints)
        body_like = 0
        for _name, value in ast.iter_fields(child):
            if isinstance(value, list):
                body_like += len(value)
        tokens.append("%s/%d" % (kind, body_like) if body_like else kind)
    return tokens


def _dice(a: Counter, b: Counter) -> float:
    """Token-multiset Dice coefficient: 2|A n B| / (|A| + |B|)."""
    if not a or not b:
        return 0.0
    inter = sum((a & b).values())
    return 2.0 * inter / (sum(a.values()) + sum(b.values()))


def _parse(path: str) -> ast.Module | None:
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return ast.parse(fh.read(), filename=path)
    except (SyntaxError, ValueError, OSError, tokenize.TokenError):
        return None


def _module_signature(tree: ast.Module) -> list[str]:
    """Whole-module skeleton for snippets without function blocks."""
    return [t for t in _skeleton_tokens(tree) if t != "def"]


# ------------------------------------------------------------------- sweep

def sweep(finding_path: str, root: str,
          threshold: float = DEFAULT_THRESHOLD) -> dict:
    """Sweep `root` for structural clones of the finding's code.

    Returns the ranked clone report. Parse-only; nothing is executed;
    files that fail to parse are counted, never fatal (environment rot
    is not vulnerability — the code-audit law, applied to the sweep
    itself)."""
    finding_tree = _parse(finding_path)
    if finding_tree is None:
        raise ValueError(
            "finding snippet %r does not parse — the sweep needs valid "
            "Python source as its signature carrier" % finding_path)
    blocks = list(_iter_blocks(finding_tree))
    if blocks:
        probes = [
            {
                "name": b.name,
                "lineno": b.lineno,
                "tokens": Counter(_skeleton_tokens(b)),
            }
            for b in blocks
        ]
        probe_kind = "function"
    else:
        probes = [{
            "name": "<module>",
            "lineno": 0,
            "tokens": Counter(_module_signature(finding_tree)),
        }]
        probe_kind = "module"

    root = os.path.abspath(root)
    finding_abs = os.path.abspath(finding_path)
    clones: list[dict] = []
    files_scanned = 0
    files_skipped = 0
    functions_scanned = 0

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in _SKIP_DIRS)
        for fname in sorted(filenames):
            if not fname.endswith(".py"):
                continue
            path = os.path.join(dirpath, fname)
            tree = _parse(path)
            if tree is None:
                files_skipped += 1
                continue
            files_scanned += 1
            candidates = (_iter_blocks(tree) if probe_kind == "function"
                          else iter([tree]))
            for node in candidates:
                functions_scanned += 1
                name = getattr(node, "name", "<module>")
                lineno = getattr(node, "lineno", 0)
                tokens = Counter(
                    _skeleton_tokens(node)
                    if probe_kind == "function"
                    else _module_signature(tree))
                best = 0.0
                best_probe = probes[0]["name"]
                for probe in probes:
                    score = _dice(probe["tokens"], tokens)
                    if score > best:
                        best = score
                        best_probe = probe["name"]
                if best < threshold:
                    continue
                if (os.path.abspath(path) == finding_abs
                        and lineno == probes[0]["lineno"]):
                    continue  # the finding itself
                if best >= _EXACT_BAND and name == best_probe:
                    lineage = "exact-copy"
                elif best >= _RENAMED_BAND:
                    lineage = "renamed-clone"
                else:
                    lineage = "modified-clone"
                clones.append({
                    "file": os.path.relpath(path, root),
                    "lineno": lineno,
                    "name": name,
                    "similarity": round(best, 4),
                    "lineage_class": lineage,
                    "matches_probe": best_probe,
                    "anchor": "%s:%d" % (os.path.relpath(path, root),
                                         lineno),
                })

    clones.sort(key=lambda c: (-c["similarity"], c["file"], c["lineno"]))
    by_lineage: dict[str, int] = {}
    for clone in clones:
        by_lineage[clone["lineage_class"]] = (
            by_lineage.get(clone["lineage_class"], 0) + 1)
    return {
        "finding": os.path.basename(finding_path),
        "root": root,
        "threshold": threshold,
        "probe_kind": probe_kind,
        "probes": [p["name"] for p in probes],
        "files_scanned": files_scanned,
        "files_unparsable": files_skipped,
        "functions_scanned": functions_scanned,
        "clones": clones,
        "clone_classes": by_lineage,
        "doctrine": "every clone row is a pre-registerable variant "
                    "hypothesis with a code anchor (R5: scanners are "
                    "hypothesis factories); nothing is confirmed at "
                    "runtime here — the two-arm harness disposes, and "
                    "confirmed variants enter the chain engine registry "
                    "(finding_register) for cross-organ composition",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Autonomous variant analysis: sweep a repo for "
                    "structural clones of a confirmed finding.")
    parser.add_argument("--finding", required=True,
                        help="path to the finding's Python snippet")
    parser.add_argument("--root", required=True,
                        help="repo root to sweep")
    parser.add_argument("--threshold", type=float,
                        default=DEFAULT_THRESHOLD,
                        help="similarity floor (default %s)"
                             % DEFAULT_THRESHOLD)
    parser.add_argument("--json", dest="json_out", default="",
                        help="optional path for the JSON report")
    args = parser.parse_args(argv)

    report = sweep(args.finding, args.root, threshold=args.threshold)
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=1)
            fh.write("\n")
    print("variant sweep: %d file(s) scanned, %d function block(s), "
          "%d clone(s) at threshold %s"
          % (report["files_scanned"], report["functions_scanned"],
             len(report["clones"]), report["threshold"]))
    for clone in report["clones"][:20]:
        print("  %.3f  %-12s  %s"
              % (clone["similarity"], clone["lineage_class"],
                 clone["anchor"]))
    if len(report["clones"]) > 20:
        print("  ... %d more" % (len(report["clones"]) - 20))
    return 0


if __name__ == "__main__":
    sys.exit(main())
