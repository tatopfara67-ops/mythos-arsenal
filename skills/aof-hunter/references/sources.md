# aof-hunter — sources ledger

Reading ledger for the agentic-offensive-framework activity corpus
(organ 1.0.0, corpus AH 1.0.0, nine entries). Every carrier below was
fetched live and its bytes read off the fetched page at organ build
time (2026-12-25); no entry ships from parametric memory (A2 applied
to attribution).

## Verified carriers

| # | Source | Fetched | What it carries (byte-verified) |
|---|--------|---------|--------------------------------|
| 1 | Elastic Security Labs — Inside the loop: Five AI attack frameworks that never ask (`elastic.co/security-labs/threat-command/agentic-offensive-frameworks-detection-artex`) | live, 2026-12-25 | The ES|QL tool-family burst hunt verbatim: at least 3 distinct user-agent families and at least 20 requests per source IP in a 1-minute window; the family normalization (boto3/aws-cli to aws, python, curl, norma, mozilla/5.0 to browser); the excluded ranges (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 127.0.0.0/8, 169.254.0.0/16, 100.64.0.0/10, 0.0.0.0/8, 224.0.0.0/4, 255.255.255.255/32, ::1/128, fc00::/7, fe80::/10, ff00::/8). The framework indicators verbatim: ARTEX — nuclei, httpx, katana, ffuf, sqlmap process names, user agents artex-enrich/1.0 and norma/0.4, three parallel workers per task by default, new account registrations followed by multi-session sign-ins; Cairn — reverse shells and out-of-band callbacks to the operator's own address, two of three worker adapters starting coding-agent CLI tools with approval prompts disabled, the full task prompt in the command line, worker containers on the host network; PentAGI — connections to TCP 28000-29999 on the PentAGI host, update.pentagi.com reporting every three hours, each page browsed twice at once; HexStrike — user agents HexStrike-HTTP-Framework/1.0 and HexStrike-BrowserAgent/1.0, the XSS marker hexstrikeXSSTest123, the Python server on port 8888 by default on all interfaces with tools showing it as parent process. The behavioral trio: tempo per identity, cross-session sequences, higher-order alert correlation. Carries AH-001/002/003. |
| 2 | Microsoft Security Blog — What defenders need to know about ARTEX, the agentic AI framework threat actors abuse (Microsoft Threat Intelligence, November 25, 2026) | live, 2026-12-25 | The architecture verbatim: goals model, planner agent issuing intents from a knowledge graph, worker agents with a real shell, reporter agent; the built-in tool list (nmap, nc, telnet, whois, dig, curl, wget, Playwright + Chromium, node, python3, git, ripgrep, jq) and the commonly added tools (sqlmap, hydra, medusa, ncrack, nuclei, nikto, gobuster, ffuf, msfconsole, john, hashcat). The user-agent table verbatim: artex-enrich/* on a short GET that does not follow redirects, closes the connection, and reads only enough to extract the page title; norma/* from the built-in web-fetch tool — plus the mutability law (actors vary source IP and user agent; the durable signal is behavioral). The system-activity list verbatim: web-server processes starting shells; short-lived web shells with incrementing names as agents correct errors; rapid reads of /etc/shadow, .env, private keys; reverse shells and outbound to webhook/file-sharing services; two or three attack chains at once. The campaign numbers verbatim: more than 151,000 failed sign-ins peaking at 2,900 failures per minute (Storm-0940); an agent moving from GitHub secret-search to key-vault data in five minutes; an application assigning itself the Global Administrator role. The deception guidance verbatim: honeypots, decoys, tarpits, fake wins, honeytokens — reduced attack traffic to real assets, high-confidence attribution-quality signal. The actor roster verbatim: Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon, Salt Typhoon. The timeline verbatim: released July 2026 by GitHub user Autumn-27, original source removed October 2026, forks continue; ThreatBook (Weibu Zaixian) claimed ownership November 2026 offering ARTEX Pro. Carries AH-002/004/006/008/009. |
| 3 | Google Cloud Blog / Mandiant + GTIG — ARTEX and Friends: Enter Agentic Offensive Frameworks (October 30, 2026) | live, 2026-12-25 | The burst forensics verbatim: execution sequences in compressed bursts of roughly 2 to 25 seconds; 27 events in 23 seconds of active burst time probing AWS permissions; a test blob written and immediately deleted in ~330-400 ms; an 8-second deployments/validate dry-run sweep across 11 Azure resource types; the script-too-large error answered by trimming and relaunching a 17-snapshot instance in ~10 seconds. The Weaver OA case verbatim: 240 log events with errors from multiple sub-agents overwriting one another; the MySQL log-poisoning chain (SET GLOBAL general_log_file to a web-accessible path, SET GLOBAL general_log = 1, SELECT '<% [web shell content] %>' writing JSP web shells); the incremental web shell names cl1217.jsp, f1219a.jsp, z1219a.jsp-style short-lived shells each running a different command until one executes cleanly; the artex-probe-* files with five-digit somewhat-incremental numbers; the ArtexProbe password naming convention; incremental markers across file names, account names, passwords, email subjects. The lifecycle table verbatim: Kudu administrative API abuse; 491 rotating webhook.site URLs; Kerberoasting, DCSync (krbtgt key, cloud AD-sync credentials, domain-controller machine hashes); is_admin=true accounts within minutes; 110,000+ AD objects enumerated with the Domain Admins group retrieved; the 1,300+-user notification broadcast; the 100GB volume and 60GB root-disk expansion. The timeline verbatim: UNC7228 (overlapping Microsoft's STORM-0940) moving from first compromised account to deep access in ~4 hours, one case 15 minutes. The ecosystem record verbatim: PentAGI by VXControl with Flows, Kali sandboxes, TCP 28000-29999; CAIRN, AgentZero, ZeroHollow; the seven-stage evolution from prompt-based use to fully autonomous; the stealth-for-velocity assessment. Carries AH-004/005/006/009. |
| 4 | CERT-EU — From Penetration Testing to Cyber Threat: Beware of ARTEX (November 5, 2026) | live, 2026-12-25 | The technique set verbatim: T1595 Active Scanning, T1588.002 Obtain Capabilities: Tool, T1190 Exploit Public-Facing Application. The scope-enforcement note verbatim: relies on configurable rules and the model to respect scope — no hard technical enforcement. The detection guidance verbatim: hunt for automated scanning patterns and specific tool signatures; EDR monitoring of unusual behavior; connections to known/suspected actor infrastructure. The mitigation ladder verbatim: limit internet exposure, isolate management planes, emergency patching, MFA, WAF, sanitized error responses. The timeline corroboration verbatim: original repository unavailable since October 2026 following misuse reports. Carries the era note and the organ's framing. |
| 5 | GitGuardian — The agents have now found your secrets on GitHub: ARTEX is abusing public secrets right now | live, 2026-12-25 | The two-request fingerprint verbatim: GET /api/health answering {\"ok\":true,\"service\":\"artex\",\"version\":\"...\"} and GET /api/auth/status answering {\"initialized\":true|false}. The exposure census verbatim: roughly 1,400 publicly exposed ARTEX instances across approximately 800 distinct deployments as of November 4, 2026. The secrets-abuse behavior verbatim: large volumes of GitHub queries combining target company names, secret keywords, and cloud/AI service names; OAuth application secrets answered by sign-ins as service principals; the five-minute repository-scan-to-key-vault-exfiltration case; self-correction of failed cloud API calls with retries within about a minute. The scale numbers verbatim: 28.65 million new hardcoded secrets on public GitHub in 2025; 64% of valid secrets from 2022 still active; AI-service secrets leaks grew 81% in 2025. The target record: South Korean financial institutions, ConnectWise customer environments, WorkOS, Azure and Microsoft 365 tenants. Carries AH-006/007/009. |
| 6 | HexStrike AI — the rival's own public artifact (`github.com/0x4m4/hexstrike-ai`, v6.0) | live, 2026-12-25 | The architecture as published: FastMCP server connecting Claude, GPT, Copilot-class clients to 150+ tools; the tool census as published (25+ network recon, 40+ web application, 20+ cloud and container, 25+ binary analysis and reverse engineering, 20+ CTF and forensics, 20+ bug bounty and OSINT); the 12+ agent roster as published (IntelligentDecisionEngine, BugBountyWorkflowManager, CTFWorkflowManager, CVEIntelligenceManager, AIExploitGenerator, VulnerabilityCorrelator, TechnologyDetector, RateLimitDetector, FailureRecoverySystem, PerformanceMonitor, ParameterOptimizer, GracefulDegradation); the MCP binding to http://localhost:8888 as published; the v7.0 roadmap as published (Docker support, 250+ tools, native desktop client). Graded as a census artifact for the rival ledger, and as the port-8888 corroboration for AH-003. The performance claims (16-24x faster, 98.7% detection, 2.1% false positives) are carried as claims without method, not as findings — see the transcription notes. |
| 7 | ARTEX fork — the rival's own public artifact (`github.com/baarai/artex`) | live, 2026-12-25 | The architecture as published: dual-graph design (asset graph shared across tasks; exploration graph per task), anchors linking findings to assets; planner, worker, retester (findings re-run for reproducibility), and browser agents; the MITM recording proxy on port 8788 as published; LLM profiles with failover and worker rotation; token accounting; the Go binary with embedded Next.js UI and PostgreSQL. Carried as a census artifact for the rival ledger. The original repository was removed by its creator in October 2026 (carrier 2 and 3, both verbatim); this fork is read as the surviving public artifact, not as the original. |

## Transcription notes

* AH-002's user-agent strings are transcribed from two carriers that
  agree: Elastic carries the observed instances (artex-enrich/1.0,
  norma/0.4); Microsoft carries the pattern families (artex-enrich/*,
  norma/*) and the request behaviors. The corpus cites both; the
  mutability warning is Microsoft's own law, transcribed as a hard
  rule of the entry.
* AH-004's MySQL log-poisoning chain is transcribed from Mandiant's
  Weaver OA case narrative exactly as published (the SET GLOBAL
  sequence and the SELECT-with-JSP-block form); Microsoft's
  independent description of incrementing short-lived web shells
  corroborates the web shell artifact. The chain itself predates ARTEX
  — the entry's failure_modes say so, and the row prices compromise
  evidence, not framework attribution.
* AH-006's storm numbers are Microsoft's campaign record; the 491
  rotating webhook.site URLs are Mandiant's incident record; the
  one-minute self-correction is GitGuardian's observation. Three
  independent carriers, one entry each citing all three.
* HexStrike's performance claims (16-24x faster than manual, 98.7%
  detection rate, 2.1% false-positive rate) appear on the rival's own
  artifact without methodology, reproduction steps, or a labeled set.
  Per the corpus law and the rival-playbook census discipline, they
  are carried as **claims on record, not findings** — they grade the
  rival's evidence-discipline axis (see the named-rival census in
  rival-playbook v1.3.0) and never enter an AH entry as fact.
* The era note's advisory density (Microsoft, Mandiant/GTIG, CERT-EU,
  FBI IC3 within one month) is itself transcribed from the carriers'
  own cross-references and publication dates.

## Honest discards (the list that keeps the corpus law intact)

* **FBI IC3 FLASH 261113 (ARTEX Threat Overview, November 13, 2026)**
  — surfaced in search with its own TTP/IOC payload; the PDF did not
  render through the fetch tool this session (no retrievable bytes).
  The technique set is already carried byte-verified by CERT-EU and
  Microsoft. Queued as a re-anchor candidate for the next wave.
* **Wiz Research UNC7228 report and Microsoft's October 21 Storm-0940
  ConnectWise supply-chain post** — named and linked by Mandiant's
  carrier as the primary tracking records; not fetched live this
  session, so the UNC7228/STORM-0940 overlap is cited as Mandiant
  states it, not from Wiz's own bytes. Queued.
* **CrowdStrike (South Korean finance), Zscaler (global AI-assisted
  campaign), and the Japan Times / Korea Herald records** — surfaced
  via CERT-EU's reference list; regional campaign details stay out of
  the corpus until a carrier page is fetched and byte-verified.
  Queued as campaign-context candidates.
* **Ostorlab's nine-tool comparison and the Kali packaging record for
  hexstrike-ai** — surfaced in search; both speak to distribution
  reach and competitive position, not to detection artifacts. They
  belong to the rival census layer (rival-playbook), not this corpus;
  re-verification queued before any census row cites them.
* **Elastic's per-framework process-name lists for ARTEX (nuclei,
  httpx, katana, ffuf, sqlmap)** — carried by the carrier as common
  pentest tools; deliberately not transcribed as standalone markers
  because Microsoft's mutability law applies to them identically.
  They inform AH-001's family census instead, where they carry weight
  as families rather than names.
