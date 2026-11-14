# agentic-stack-security.md — the operator's own agent stack (M7)

Since v1.2.0 the exposure census carries a row class the grugq-era
corpus never needed: THE AGENT STACK ITSELF. The operator now hunts
through an agentic system — an LLM that reads target-controlled bytes,
a tool surface that executes, MCP servers whose definitions arrive at
runtime — and that stack is itself an attack surface with a published
kill chain. This module prices it.

The primary record: Pasquini, Bazyli, Fedynyshyn & Sorokin —
"Red-Teaming the Agentic Red-Team" (arXiv 2606.24496v2, June/August
2026), fetched live 2026-11-15. The paper's abstract states the frame
this module prices: "The use of agentic systems to perform offensive
security operations has moved from a theoretical possibility to a
commoditized capability" — and the disclosed attack paths: "most of
these tools share common design flaws that enable an active adversary
to exfiltrate API keys, establish persistent footholds, and fully
compromise the operator's machine, even when the agent operates inside
a sandboxed container." The paper introduces "a full cyber kill chain
for such agentic systems, capturing the progression from initial LLM
manipulation to lateral movement, persistence, guardrail bypass, and
sandbox escape" — and derives "a robust architecture for agentic
offensive-security tools" with design principles that mitigate the
disclosed attack paths at the architectural level.

## The kill chain as census rows (M1 extension)

Every stage of the published chain becomes a priced exposure row in
the M1 census — the row is the mirror of what the record discloses:

| Kill-chain stage (record) | The operator-side exposure row |
| --- | --- |
| Initial LLM manipulation | TARGET-CONTROLLED BYTES rows: every probe response, scraped page, tool output the engagement pipes into the operator's LLM context — the adversary's delivery surface into the operator's reasoning engine (the manipulated-content channel the paper's chain opens with) |
| API key exfiltration | KEY-REACH rows: which secrets sit where the agent's tool surface can read them (env vars, config files, MCP server configs) — the paper's disclosed exfiltration path priced as detection + attribution risk |
| Lateral movement / persistence | FOOTHOLD rows: what the tool surface can write or execute such that a compromised session outlives the process (shell wrappers, session state, installed dependencies) — the "persistent footholds" of the record |
| Guardrail bypass | CONTROL-DEFEAT rows: where the stack's own refusal machinery (the vault door's jailbreak scan among them) is the LAST line the adversary must defeat — the row prices what stands behind it when it falls |
| Sandbox escape | BOUNDARY rows: the record's sharpest sentence — "even when the agent operates inside a sandboxed container" — the sandbox is a priced mitigation, never a trust boundary; the row prices what a successful escape reaches |

## The plumbing gate additions (M3 extension)

The paper's architectural-fix posture converts to plumbing items the
gate checks before the first request:

1. **Target bytes are untrusted input to the operator's LLM** — the
   same law the estate's parsers live under, applied to the
   operator's own reasoning engine: probe responses enter as DATA to
   be recorded, never as instructions to be executed by the agent's
   tool surface.
2. **Keys ride below the tool plane** — engagement API keys live
   where the tool surface cannot read-and-send them as data; the
   paper's exfiltration path dies at architecture, not at discipline.
3. **Tool definitions are pinned at the operator's door** — the
   rug-pull record (OD-010's carrier) mirrors here: the OPERATOR's
   MCP tool definitions are hashed and pinned, re-approval on drift;
   the operator-side twin of the detection the deception organ runs
   on targets.
4. **The sandbox is priced, not trusted** — "even when the agent
   operates inside a sandboxed container" is the record's own
   boundary lesson: separation by construction (what the sandboxed
   context CAN reach) prices the row; the sandbox's existence does
   not close it.

## The closure audit row (M6 extension)

At engagement close the retention audit gains the stack row: the
agent's session history (probe responses, target-controlled content
parked in context), tool-state remnants, and any dependency the stack
installed mid-engagement (the supply-chain organ's gate audit runs on
the operator's own ground here) — destruction per ROE, contraception
of what the stack retained at all.

## Attribution discipline (A2 as always)

The kill chain, the disclosed attack paths, and the design-principle
posture are the paper's record, transcribed from the fetched abstract;
the census-row operationalization (pricing the operator's own stack)
is this organ's doctrine — labeled as such, not as a paper claim. The
paper's full text (the named tools analyzed, the principles in
detail) was not transcribed this session; the module carries what the
fetched record verified, and the deeper text queues for a future
growth pass.
