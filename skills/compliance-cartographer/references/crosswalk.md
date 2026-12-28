# crosswalk.md — the mapping tables, the design rationale, the hollows

Load when a matrix is being assembled or a mapping is questioned: the
full organ and finding-class tables live here in readable form (the
machine-readable map is references/crosswalk.json, served by the
compliance_map tool). The SKILL.md carries the discipline; this module
carries the map.

## 1. Design decisions (why the map looks like this)

* **Category-level, never sub-item.** The shipped map resolves to WSTG
  categories (WSTG-INFO ... WSTG-APIT), ASVS chapters (V1 ... V14),
  and PTES phases. Sub-item citations (e.g. a specific WSTG-ATHZ-04
  row) are added per engagement only when the operator has read the
  framework text the buyer provided — an invented sub-item id is a
  fabricated citation, and fabricated citations are the failure mode
  this corpus exists to refuse.
* **Version-pinned.** WSTG v4.2, ASVS v4.0.3, PTES as published. The
  live frameworks move; the matrix states the version it was mapped
  against, so the buyer's auditor can reproduce the mapping.
* **Two sides, one vocabulary.** The organ side maps the corpus's
  routing vocabulary (organs); the finding side maps the triage
  vocabulary (the vrt_classify classes). Both resolve through
  compliance_map; the matrix cites whichever side the row came from.
* **Engine tier excluded.** glm-self-model, token-sniper, token-thrift,
  mythos-cortex, mythos-meta-brain, council-convener are the operator's
  own cognition — they cover no buyer surface and appear in no matrix.

## 2. The organ side (engagement-surface organs -> framework rows)

| Organ | WSTG 4.2 | ASVS 4.0.3 | PTES | The note that rides the row |
| --- | --- | --- | --- | --- |
| surface-cartographer | INFO | — | intelligence-gathering | the asset graph is the WSTG-INFO product |
| subdomain-hunter | INFO | — | intelligence-gathering | CT-log census; passive |
| content-discovery | INFO | — | intelligence-gathering | hidden paths with a 404-baseline control |
| js-recon | INFO, CLNT | — | intelligence-gathering | shipped client code; secrets surface -> V8 partial |
| api-surface-mapper | INFO, APIT | V13 | intelligence-gathering | spec-vs-reality |
| ghost-crawler | INFO | — | intelligence-gathering | passive indexes first |
| aas-catalog | INFO, ATHN | V2 | intelligence-gathering | the auth attack-surface census |
| auth-boundary-mapper | ATHN, ATHZ | V2, V4 | vulnerability-analysis | the role-x-resource matrix from probes |
| oauth-flow-auditor | ATHN, SESS | V2, V3 | vulnerability-analysis | RFC-cited checks with falsifiers |
| business-logic-hunter | BUSL | V11 | vulnerability-analysis | the rules between the rules |
| injection-lab | INPV | V5 | exploitation | differential oracles |
| ssrf-playbook | INPV | V5 | exploitation | canary callback, one demonstration, then stop |
| xss-playbook | INPV, CLNT | V5 | exploitation | context is the vulnerability |
| cloud-config-auditor | CONF | V14 | vulnerability-analysis | object storage, CORS, DNS edge |
| mobile-hunter | — | — | vulnerability-analysis | MASVS is the mobile home; evidence-mapped only |
| cache-playbook | CONF | V14 | exploitation | the second silent parser |
| prototype-playbook | CLNT | V5 | exploitation | pollution, clobbering, message confusion |
| supply-chain-hunter | — | V10 | vulnerability-analysis | dependency trust has no WSTG 4.2 row; read-only always |
| quantum-horizon | CRYP | V6, V9 | vulnerability-analysis | the crypto inventory vs the sunset |
| mirror-hunter | — | — | exploitation | LLM surfaces: no row in either framework — the honest hollow |
| threat-cartographer | — | V1 | threat-modeling | priced attack trees |
| seam-hunter | CONF, INPV | V1 | exploitation | cross-layer seams span categories |
| correlation-hunter | — | — | intelligence-gathering | public-record joins |
| disclosure-steward | — | — | reporting | the ladder, not the leap |
| chain-architect | — | — | exploitation | the compound kill chain |
| desync-hunter | INPV | V5 | exploitation | smuggling: category-level only, no 4.2 sub-row |
| deep-teardown | CLNT | — | vulnerability-analysis | artifact dissection before network flow |
| signal-smith | INPV | V5 | exploitation | precision payload craft |
| threshold-hunter | — | — | — | physical access control: outside all three frameworks |
| interior-cartographer | — | V4 | post-exploitation | the local attack-surface census |
| harness-smith | — | — | vulnerability-analysis | the oracle is declared before the run |
| probe-smith | — | — | — | hardware: outside web-framework scope |
| scan-economist | — | — | vulnerability-analysis | liveness before depth |
| module-smith | — | — | exploitation | access and impact proofs separate |
| pipeline-smith | — | — | intelligence-gathering | small tools, stdout |
| feedback-fuzzer | — | — | vulnerability-analysis | bucketed novelty, a stopping rule |
| template-scanner | — | — | vulnerability-analysis | matchers pre-registered |
| packet-orchestrator | — | — | exploitation | state-backed automation |
| protocol-forensics | — | V9 | vulnerability-analysis | the class is the target |
| opsec-discipline | — | — | — | operator discipline maps to no row and claims none |
| adversary-tracker | — | — | — | incident response is defender-side |
| killswitch-hunter | — | — | — | incident interdiction is defender-side |
| aof-hunter | — | — | — | defender census; detection rows only |
| php2shell-forensics | — | — | — | live-incident forensics is defender-side |
| lineage-smith | — | — | — | forge tier: never in a matrix |
| rival-playbook | — | — | — | forge tier: never in a matrix |

An empty cell is a stated hollow, not an omission: the row ships with
its note, and the matrix reports it as evidence-mapped or not-mapped
— never as covered.

## 3. The finding side (vrt_classify classes -> framework rows)

Every class in the vrt_classify vocabulary carries a row:

| Finding class | WSTG 4.2 | ASVS 4.0.3 | PTES |
| --- | --- | --- | --- |
| sql_injection, command_injection, ssti, ssrf, request_smuggling, rce | INPV | V5 | exploitation |
| xss_reflected, xss_stored | INPV, CLNT | V5 | exploitation |
| xssi, clickjacking, open_redirect | CLNT | — (xssi/clickjacking/open_redirect: stated hollow) | exploitation |
| ai_output_xss | CLNT | V5 | exploitation — the class postdates 4.2; nearest row named |
| lfi, path_traversal, xxe | INPV | V12 | exploitation |
| idor | ATHZ | V4 | exploitation |
| auth_bypass, default_credentials, two_fa_bypass | ATHN | V2 | exploitation |
| username_enumeration | IDNT | V2 | vulnerability-analysis |
| oauth_account_takeover | ATHN, SESS | V2, V3 | exploitation |
| session_fixation, session_invalid_persist, csrf, jwt_disclosure | SESS | V3 | — (jwt_disclosure: exploitation side) |
| cors_misconfiguration, directory_listing, exposed_debug_portal, subdomain_takeover | CONF | V14 | — (takeover: exploitation) |
| verbose_error, internal_ip_disclosure | ERRH | V7 | vulnerability-analysis |
| secrets_exposure | CONF | V8 | vulnerability-analysis |
| rate_limit_bypass, race_condition | BUSL | V11 | — (race_condition: exploitation) |
| graphql_introspection | APIT | V13 | vulnerability-analysis |
| ai_key_leak | — | V8 | vulnerability-analysis — AI-surface class, gap stated |
| ai_prompt_injection | — | — | exploitation — no row in either framework; evidence-mapped only |

(The compressed rows above are the readable form; crosswalk.json holds
the authoritative per-class rows the tool serves.)

## 4. The honest-hollow register (stated, never papered)

1. **AI-surface classes** (ai_prompt_injection, ai_key_leak,
   ai_output_xss): both frameworks predate embedded-AI surfaces. The
   matrix reports them as evidence-mapped with the gap named; the
   nearest existing row is named as nearest, never as covered.
2. **Physical-layer organs** (threshold-hunter, probe-smith): WSTG,
   ASVS, and PTES carry no physical-access rows; deliverables map to
   evidence rows only.
3. **Dependency trust** (supply-chain-hunter): no WSTG 4.2 row; V10 is
   the nearest ASVS chapter and is labeled partial.
4. **Mobile** (mobile-hunter): MASVS is the honest home; WSTG/ASVS rows
   apply only where the app serves web content.
5. **Defender-side organs** (adversary-tracker, killswitch-hunter,
   aof-hunter, php2shell-forensics): incident response is outside
   pentest-framework scope; the deliverable is the evidence record.

## 5. Per-buyer overlays (added, never assumed)

ISO 27001 Annex A, NIST SP 800-115, PCI DSS, CSA CCM columns are added
only when the buyer's contract names the framework. The overlay
procedure is the same discipline: pin the version, map at the level
the buyer's texts support, cite the evidence, state the hollows. The
shipped crosswalk never carries an overlay the corpus has not mapped.
