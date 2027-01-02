# Installing the Mythos Arsenal — the MCP distribution guide

The corpus is two things: **skill bundles** (Markdown doctrine, loaded
by any agent) and **the arsenal** (a FastMCP server, 48 scope-gated
tools). This guide installs the server and wires it into an MCP
client. The skills ride along — the server serves them.

## The one-line story (from a checkout)

```bash
git clone https://github.com/tatopfara67-ops/mythos-arsenal
cd mythos-arsenal && pip install -e .
mythos-arsenal --doctor      # corpus, scope, ledger, registry — one screen
mythos-arsenal --selftest    # must print: registered MCP tools (48)
```

The editable install (`-e`) keeps the checkout's `skills/` tree live —
pull the repo and the corpus updates; the server reads it at runtime.

## The non-editable story (pip install .)

A regular `pip install .` puts the server into the environment but the
skill corpus stays wherever your checkout is — point the server at it:

```bash
pip install /path/to/mythos-arsenal
export MYTHOS_ARSENAL_ROOT=/path/to/mythos-arsenal
mythos-arsenal --selftest
```

Without `MYTHOS_ARSENAL_ROOT` (and without an editable install) the
server refuses to start with exit code 2 and the message that says
exactly what to set — a hand with no arm is not a quiet empty surface.

## Wiring an MCP client

The server speaks stdio. Any MCP client config is the same three
facts: the command, no arguments, and (for non-editable installs) the
environment variable.

**Claude Desktop** (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "mythos-arsenal": {
      "command": "mythos-arsenal",
      "env": { "MYTHOS_ARSENAL_ROOT": "/absolute/path/to/mythos-arsenal" }
    }
  }
}
```

**Any stdio MCP client** (Z.ai, Cursor, mcp-inspector, custom):

```json
{
  "mcpServers": {
    "mythos-arsenal": {
      "command": "mythos-arsenal"
    }
  }
}
```

For an editable install the `env` block is unnecessary. To try the
server without any client: `npx @modelcontextprotocol/inspector
mythos-arsenal` (set `MYTHOS_ARSENAL_ROOT` first for non-editable
installs).

**Without pip at all** — run from the checkout:

```bash
cd mythos-arsenal && python3 -m arsenal.server --selftest
```

## The environment contract

| Variable | Meaning | Default |
| --- | --- | --- |
| `MYTHOS_ARSENAL_ROOT` | the corpus root (skills/, scope.csv) | the package's repo layout (editable installs and checkouts) |
| `MYTHOS_ARSENAL_SCOPE` | the authorization registry (deny-by-default) | `<root>/scope.csv` |
| `MYTHOS_ARSENAL_ENGAGEMENTS` | where engagement state lives (gitignored by design) | `<root>/engagements` |
| `MYTHOS_ARSENAL_SKILLS` | the skills tree the server serves | `<root>/skills` |
| `MYTHOS_ARSENAL_UA` | the User-Agent every arsenal request carries (program rules often mandate a researcher UA; CR/LF values are refused) | `MythosArsenal/1.0 (authorized-research; scope-gated)` |
| `LAB_PORT` / `LAB_EVENTS` | the proving-ground lab's port and event log | `3101` / lab-local |

## The two contracts that ride every install

1. **Deny-by-default scope.** Every network tool checks `scope.csv`
   before any byte leaves the machine; refusals are ledgered as
   REFUSED records, not errors to work around. An empty scope file
   means every target is refused — that is the shipped posture.
2. **The evidence ledger.** Claims without ledger records do not
   exist; the report auditor enforces it on every deliverable.

## Verifying an install

```bash
mythos-arsenal --version     # mythos-arsenal 1.0.0 (48 tools; charter v1.32.0)
mythos-arsenal --doctor     # RESULT: PASS (corpus, scope, ledger, registry)
mythos-arsenal --selftest    # registered MCP tools (48) ... import OK
```

Then from the checkout, the full gate chain (validator, unit tests,
selftest, auditors):

```bash
python3 scripts/validate_skill.py --all
python3 -m unittest discover -s arsenal/tests
```

## Python version

3.9+ for the package; the repository's CI gates run 3.11. Dependencies
are pinned in `requirements.txt` (the CI authority) and mirrored in
`pyproject.toml` — a lock test keeps them identical. The Ed25519
signing layer (veritas signatures) is the optional extra:
`pip install 'mythos-arsenal[sign]'` — the veritas core stays
stdlib-only, and the signing module refuses with the exact install
hint when the extra is absent.
