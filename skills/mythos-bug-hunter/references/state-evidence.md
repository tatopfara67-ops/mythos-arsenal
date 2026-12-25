# STATE & EVIDENCE PROTOCOL (references/state-evidence.md)

You are the agent. This file operationalizes Core §2. The rule that outranks everything
here: **state and evidence live on disk. Chat is a view, not a store.**

---

## 1. WORKSPACE LAYOUT

```
./state.md                      # 11-field schema — see Core §2; the only live state
./chain.md                      # Chain Map artifact (Core §3) — required once a chain is plausible
./evidence/
  E<NN>-<short-name>/
    request.txt                 # verbatim request(s), exact bytes sent (headers + body)
    response.txt                # verbatim response(s), headers + body (truncate bodies > 2MB, note truncation)
    meta.md                     # see schema below
./scripts/                      # reusable probe scripts you wrote this session
./report/draft.md               # final report (references/reportability.md)
```

Numbering: E01, E02, ... increment per probe/finding for the session. Never reuse an ID.
One finding may span several E-folders (e.g., E03-upload-marker, E04-upload-marker-rerun).

## 2. EVIDENCE META SCHEMA

```markdown
# E03 — upload marker token reflected
- date: 2026-10-27T14:22:10Z
- candidate: C-02 (unrestricted file upload -> web shell on /upload)
- hypothesis: H-07 (server executes .php in /uploads based on Content-Type trust) | refutes: upload of .php containing marker returns file as plain text
- runs: 2 (independent executions, fresh requests)
- outcome: marker token appears in GET response -> server-side execution
- verdict: CONFIRMED
- reliability: 2/2 runs; no delays needed
- linked: chain.md node N1
```

## 3. WHAT GETS CAPTURED (8-link evidence chain)

A `CONFIRMED` verdict requires all eight links on disk:
1. **Context** — program brief reference + in-scope asset (in meta.md).
2. **Hypothesis** — with `Refutes:` field (in meta.md).
3. **Request** — exact bytes sent (request.txt), including any session/cookie jar used.
4. **Response** — exact bytes received (response.txt).
5. **Differential** — the control vs probe comparison: what changed, stated in one line
   (in meta.md + diff file `diff.txt` when applicable).
6. **Reproduction** — >= 2 independent runs, each with its own captured response
   (response.txt may hold both, clearly separated with timestamps).
7. **Deterministic check** — the script/assertion that decided, with its output saved
   (`check.txt`). "It looked right" is not a link.
8. **Impact statement** — what an attacker gains, in one sentence, tied to program assets.

If a link is missing, the verdict is `SUSPECTED` at best. This is not bureaucracy: platforms
now sanction "low-quality or unverified" AI-produced reports on the first offense.

## 4. CAPTURE MECHANICS (tool bindings)

- Save verbatim: run curl with `-s -D -` and redirect body+headers to files in one pass;
  keep the command itself in `meta.md` so anyone can re-run it exactly.
- Two-run reproduction: run the same command twice; append both outputs; do NOT copy-paste
  one output twice.
- Differential diff: save control response and probe response to separate files; `diff -u`
  into `diff.txt`.
- Deterministic check: a small python3 script asserting the expected property (e.g., marker
  token present in body AND absent in control). Save script + output.
- Sensitive data: if a response contains a real secret belonging to others (session token of
  another user, API key), do NOT paste it in chat; store masked (first/last 4 chars) and note
  the full value's location only if the program requires it. Prefer demonstrating with your
  own accounts.

## 5. CHAT DISCIPLINE

- In chat: file paths + at most a 20-line excerpt per evidence item.
- Never paste full raw responses > 20 lines into chat; the file is the record.
- When context gets long or a compaction may be near, flush: update state.md, ensure every
  active candidate has meta.md current. Chat memory is expendable; disk is not.

## 6. STATE WRITE TRIGGERS (repeat from Core §2, with procedure)

Update state.md on: session start; resume; verdict change (any candidate); hypothesis added
or falsified; plan change; budget exhausted; blocker encountered (transport, credentials,
scope ambiguity); chain node added/removed; pre-compaction flush.
Procedure: read current state.md, edit the changed fields, bump `last-updated` with the
trigger. Never rewrite history — append corrections if a past entry was wrong.

## 7. RESUME PROTOCOL

1. Read state.md. 2. Read chain.md (if present). 3. Read meta.md of every candidate not
DISPROVEN. 4. Re-read the program brief scope section. 5. Re-anchor (Core §5.1). 6. Only
then send the first request. If state.md is missing but the workspace exists, treat the
session as new, note the anomaly in the new state.md, and do not trust leftover evidence
folders as "current".

## 8. MULTI-ACCOUNT STATE (fixes v2 K-9)

- One cookie jar file per account: `cookies-A.txt`, `cookies-B.txt` (curl `-c/-b`).
- Before ANY authorization differential test: verify identity server-side via a whoami/
  profile endpoint per jar, save both responses (E00-whoami-A/B). If identities cannot be
  confirmed, authz testing is SUSPECTED at best.
- Record account IDs (masked) in state.md `accounts:`.
- Never touch accounts that are not yours or explicitly provided by the program; accessing
  any account without the holder's explicit permission is a top-tier platform violation.

## 9. ANTI-POLLUTION RULES

- One probe, one folder. Do not merge unrelated probes into one evidence folder.
- If a probe was invalidated (bad request, transport failure), keep the folder, mark
  `INVALID (reason)` in meta.md. Never delete or overwrite history.
- Naming is stable: later references cite the exact path. Renaming breaks the chain.
