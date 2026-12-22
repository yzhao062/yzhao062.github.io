# Disambiguation Registry

Cumulative list of name collisions, false-positive patterns, and verified-negative leads that recur across audit rounds. New rounds should consult this list before counting any borderline match. Add entries when a new collision is discovered; do not remove entries — even after a collision is "common knowledge" it still needs to be recorded so future agents know to apply the disambiguator.

This file complements `search-strategy.md` ("Common false positives" table) by carrying the longer-form context, the resolution rule, and any specific URLs that have repeatedly surfaced as false positives.

## Tool-Name Collisions

### Aegis

**Real match**: USC `AEGIS: No Tool Call Left Unchecked, A Pre-Execution Firewall and Audit Layer for AI Agents` (arXiv:2603.12621). Authors: Justin Li (Justin0504), Aojie Yuan, ..., Yue Zhao.

**Required disambiguator**: at least one of "pre-execution firewall", "tool call", "Justin0504", "Aojie Yuan", arXiv:2603.12621.

**Known collisions** (do NOT count):

- **Forrester AEGIS Framework** (`forrester.com/technology/aegis-framework/`) — Forrester's enterprise framework, full name "Agentic AI Enterprise Guardrails For Information Security". Same acronym, different system, published 2026.
- **NVIDIA Aegis dataset** — generic security dataset, unrelated.
- **RedHat aegis-ai** (`github.com/RedHatProductSecurity/aegis-ai`) — CVE-analysis genAI agent.
- **aegis-protocol** (onchain accountability layer, e.g. JoelEmmanuelCloud's repo) — blockchain project.
- **aegisplatform.ai** — commercial "Aegis Agent Control Plane" product page; no link to USC paper.
- **MIT CSAIL Aegis (secure processor)** — Trusted Computing Group hardware project, predates LLMs.
- **AegisAI email-security startup** — surfaced under SecurityWeek search.
- **Help Net Security Asqav / Sage / Praetor** — competitor agent-firewall projects that mention AEGIS by USC as prior art *but do not always cite by full name*. Treat as topic-adjacent unless the paper title or arXiv ID is named.
- **TechFides AEGIS** (`techfides.com`, "AEGIS: Governing the Agentic Enterprise"): commercial six-layer enterprise AI-governance product ($15K-$400K+); no USC disambiguators present across two fetches. Verified 2026-05-28.
- **CloudMatos "Aegis" / "Aegis Gateway"** (`cloudmatos.ai`): the vendor's own Istio+OPA-for-agents runtime policy/observability gateway (full blog series plus a dedicated product page at `cloudmatos.ai/solution/aegis-gateway/`). The product and blog pages were fetchable on 2026-05-28 and confirm a CloudMatos commercial product, not a FORTIS AEGIS hit; some automated fetchers receive a catch-all 404 shell for non-JS clients. Verified 2026-05-28.
- **Authensor "Aegis" scanner** (`authensor.com`, npm `@authensor/aegis`): commercial prompt-injection / memory-poisoning detector. Verified 2026-05-28.
- **Beam AI "AEGIS framework"** (`beam.ai`): a generic threat-modeling framework paired with MAESTRO, not the FORTIS paper. Verified 2026-05-28.
- **Aegis (Kong et al., arXiv:2509.14295)**, "Automated error generation and attribution for multi-agent systems", by Fanqi Kong, Ruijie Zhang, Huaxiao Yin, Guibin Zhang, Xiaofei Zhang, Ziang Chen, Zhaowei Zhang, Xiaoyuan Zhang, Song-Chun Zhu, Xue Feng. **The most dangerous Aegis collision recorded so far**, because unlike the commercial products above it is an arXiv paper working on multi-agent failure attribution, which is adjacent to the FORTIS agenda. Discovered 2026-07-31 when a Semantic Scholar edge reported arXiv:2606.04990 as citing FORTIS work; coordinator PDF extraction found zero occurrences of "Auditable Agents", "2604.05485", "Yue Zhao", or "agent-audit", and the cited Aegis is Kong et al. Require arXiv:2603.12621 or the pre-execution-firewall framing before counting any Aegis match in an academic citation graph.
- **Aegis Authenticator** (`beemdevelopment/Aegis`) — an open-source Android 2FA app. Confirmed twice on 2026-08-09 in Help Net Security, once as a dedicated feature (2025-07-07) and once as the only Aegis in a 40-tool open-source security roundup (2025-12-11). Both predate arXiv:2603.12621.
- **NVIDIA AEGIS content-safety dataset, full form** — Ghosh, Varshney, Galinkin, Parisien, "AEGIS: Online adaptive AI content safety moderation with ensemble of LLM experts". All 11 Aegis matches in Mistral's Shieldstral technical report (arXiv:2607.25857) resolve to this line. Confirmed 2026-08-09.
- **Fictionalized "Aegis" company names in security write-ups** — a Salesforce agent-hacking article states outright that "company names have been replaced with fictional names," then runs a case study on "Aegis". Confirmed 2026-08-09.

**Volume note (2026-08-09)**: confirmed Aegis collisions now outnumber confirmed Aegis citations. Treat any bare "Aegis" hit as a collision until a disambiguator is found, rather than the reverse.

### "Implicit execution traces" (as a generic phrase)

**Real match**: the FORTIS paper *Implicit Execution Tracing* (arXiv:2603.17445), on recovering which agent produced a harmful output after logs are stripped.

**Required disambiguator**: arXiv:2603.17445, a FORTIS author name, or the title "When Only the Final Text Survives" (v1 subtitle "for Multi-Agent Attribution", later "for Multi-Agent Auditing").

**Known collisions** (do NOT count):

- **"implicit execution traces [Li et al., 2025b]"**, cited in FALAT (arXiv:2606.00765, Concordia SPEAR Lab and DePaul). A different 2025 work that happens to share the descriptive phrase. Discovered 2026-07-31: FALAT had been reported as the sole external citer of Implicit Execution Tracing, but its PDF contains zero occurrences of "2603.17445", "USC", "FORTIS", or the FORTIS author names. **Reversed 2026-10-17: FALAT is a citer, not a collision.** Its reference entry (PDF p.12) reads "Z. Li et al. When only the final text survives: Implicit execution tracing for multi-agent attribution. arXiv preprint, 2025b.", which is the exact v1 title of arXiv:2603.17445, and an arXiv title search returns no other work with it. The author and year are garbled, which is why the identifier and author-name checks found nothing. The paper's title is a disambiguator in its own right: grep the bibliography for it before calling a match a collision.

### ToolPrivBench vs the FORTIS over-privilege benchmark

**Real match**: FORTIS, the lab's benchmark for over-privilege in agent skills (arXiv:2605.09163).

**Known collision** (do NOT count): **Unite.AI, "Why Do AI Agents Favor Unnecessarily Powerful Tools?"** reads in search snippets like coverage of the FORTIS over-privilege benchmark. It actually covers **ToolPrivBench** (arXiv:2606.20023) from the Chinese Academy of Sciences, CUHK, and Peking University. Verified 2026-07-31. A pure topic collision that snippet-reading scores as a false positive.

### FORTIS (the name itself)

`FORTIS` is simultaneously the lab name, the over-privilege benchmark name, and an unrelated bank, utility, and hospital chain. Require USC or agent-skill context.

### TrustLLM

**Real match**: Sun et al., "Position: TrustLLM: Trustworthiness in Large Language Models" (ICML 2024 / arXiv:2401.05561). Authors: Lichao Sun, Yue Zhao, plus ~40 others.

**Required disambiguator**: arXiv:2401.05561, ICML 2024, Lichao Sun, or the project page `trustllmbenchmark.github.io`.

**Known collisions** (do NOT count):

- **`trustllm.eu`** — EU Horizon Europe project "Democratize Trustworthy and Efficient Large Language Model Technology for Europe", grant 101135671, an EuroHPC JU funded consortium. Different team, different paper, different institution mix. **Also hosted at `eurohpc-ju.europa.eu`**, and this is the most instructive collision in the registry: the EDPB's official *AI Privacy Risks & Mitigations: Large Language Models* PDF returns three TrustLLM term hits, which a snippet reader scores as a Tier 0 EU citation. All three are the EU project. Extended 2026-08-09.
- Other "trust LLM" projects spelled with a space — usually generic policy terminology, not the benchmark.

### TDC (Therapeutics Data Commons)

**Real match**: Huang et al., "Therapeutics Data Commons" (Yue Zhao, Marinka Zitnik, et al.). The full name "Therapeutics Data Commons" is the disambiguator; the bare 3-letter acronym is too short.

**Required disambiguator**: full name "Therapeutics Data Commons", or `tdcommons.ai`, or `tdc-team` GitHub org, or context naming Marinka Zitnik (Harvard).

**Known collisions** (do NOT count):

- **TDCJ** — Texas Department of Criminal Justice.
- **TDC Group Limited** — Caribbean telecom.
- **Travere Therapeutics (ticker TVTX)** — biopharma, not TDC.
- **J&J "Therapeutics Discovery (TD)"** — internal Johnson & Johnson R&D org. Surfaced repeatedly in Built In Boston listings (e.g. "Principal Data Scientist - R&D DSDH - Therapeutics Discovery (TD)"). Verified by full-page fetch on 2026-05-07.
- **`tdcommons.ORG`** — the Technical Disclosure Commons, a Google-backed defensive-publication and prior-art site. Note the `.org` against TDC's `.ai`; a one-character difference separates a patent-defense archive from the therapeutics benchmark. Added 2026-08-09.

### BOND (PyGOD benchmark)

**Real match**: Liu, Tang, Zhao et al., BOND graph anomaly-detection benchmark. Always paired with PyGOD.

**Required disambiguator**: PyGOD context, or "graph anomaly detection", or "node-level outlier".

**Known collisions** (do NOT count):

- "bonds", "bonded", "bonding" — English words. Scanner already filters via `FALSE_POSITIVE_CTX["BOND"]`.
- Biology / chemistry papers about molecular bonds.

### ECOD

**Real match**: Li et al., "ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions" (TKDE 2022). Yue Zhao is corresponding author.

**Required disambiguator**: word boundary regex (the scanner enforces this for short uppercase tools); plus context naming "outlier detection" / "anomaly detection" / cumulative distribution.

**Known collisions** (do NOT count):

- "decoder", "encoder", "decoding", "encoding" substrings. Scanner filters via `FALSE_POSITIVE_CTX["ECOD"]`.
- "LiveCodeBench" — substring `code` adjacent. Scanner filters this; D8 saw the false positive in Gemini 2.5 Flash Model Card (2026-05-07 round).
- Generic "code" / "codebase" mentions.

### MAMA (Topology Matters)

**Real match**: Liu et al., "Topology Matters: Measuring Memory Leakage in Multi-Agent Systems" (arXiv 2026). Sometimes referenced as MAMA in derivative work.

**Required disambiguator**: "Topology Matters" full title or arXiv ID.

**Known collisions** (do NOT count):

- "mammal", "Obama", "Mahama" (Ghanaian president John Mahama). Scanner filters via `FALSE_POSITIVE_CTX["MAMA"]`.

### SUOD

**Real match**: Zhao et al., "SUOD: Toward Scalable Unsupervised Outlier Detection" (MLSys 2021).

**Known collisions** (do NOT count):

- "pseudo" substring. Scanner filters via `FALSE_POSITIVE_CTX["SUOD"]`.

### agent-style

**Real match**: Yue Zhao's `yzhao062/agent-style` GitHub repo (writing rule pack for AI agents).

**Required disambiguator**: explicit GitHub URL, "yzhao062", or context naming the writing rule pack.

**Known collisions** (do NOT count):

- "agent-style workflows" as an English compound adjective ("workflows in the style of agents") — surfaced in OpenAI Security Engineer Detection & Response JD on 2026-05-07. Verified rejection.
- Any generic "X-style agent" phrasing without explicit repo/author reference.

### import pyod

**Real match**: `from pyod...` or `import pyod` Python imports.

**Required disambiguator**: actual `pyod.X` module reference; verify `from pyod` not `from pyodbc` / `from pyodide`.

**Known collisions** (do NOT count):

- **pyodbc** — Python ODBC driver. Frequent false positive in Apache Airflow / Apache Arrow / Apache Ignite-3 / aws/aws-sdk-pandas docs (2026-05-07 round).
- **Pyodide** — CPython on WebAssembly. Surfaced in The New Stack / VentureBeat searches. Also the entire content of CISA bulletin SB26-194's apparent PyOD hits (Open WebUI advisory CVE-2026-59214, "runs client-side Python with Pyodide"), and of an OWASP Securing Agentic Applications Guide hit (2026-08-09).
- **PYOD (TechCrunch, 2015)** — a consumer product covered by TechCrunch in 2015. It is the single result any `site:techcrunch.com` PyOD query returns, so a TechCrunch PyOD hit is this product until proven otherwise. Added 2026-08-09.

**Scanner fix (validated 2026-08-09)**: set `FALSE_POSITIVE_CTX['PyOD'] = ['Pyodide', 'pyodide', 'pyodbc']`. The word-boundary rule alone misses these because "PyOD" is four characters and mixed case, so it takes the case-insensitive substring path.

### combo

**Real match**: Zhao et al., `yzhao062/combo`, a toolbox for machine learning model combination.

**Required disambiguator**: the `yzhao062/combo` repo URL or the phrase "toolbox for machine learning model combination". Added 2026-08-09.

**Known collisions** (do NOT count):

- **COMBO: Compositional world models for embodied multi-agent cooperation** (Zhang et al.), cited in the LBNL ESnet Data and AI Workshop Report p128.
- The ordinary English word "combo" in any tooling discussion.

### TODS

**Real match**: `datamllab/tods`, the time-series outlier-detection toolbox.

**Required disambiguator**: "time series outlier detection" or the `datamllab/tods` repo URL. Added 2026-08-09.

**Known collisions** (do NOT count):

- **ACM Transactions on Database Systems (TODS)** — a routine bibliography token in any data-management paper. Confirmed 2026-08-09 in "Exploring the Landscape of Distributed Graph Sketching", where the sole match is the journal name in a reference line.

### auditable (the SDK)

**Real match**: `yzhao062/auditable`, the lab's system of record for agent decisions.

**Required disambiguator**: the repo URL, the phrase "system of record", or a FORTIS author name. Added 2026-08-09.

**Known collisions** (do NOT count):

- **The ordinary English adjective.** This is now the highest-volume false positive in the government-PDF lane. Confirmed 2026-08-09 in GAO-21-519SP, PNNL GridCoPilot (three matches, all describing SQL statements and pipelines), the LBNL ESnet workshop report, the OWASP GenAI LLM Top 10 2026 ("enforced in a deterministic and auditable manner"), and an authorization playbook where all nine matches were the adjective.
- **"Auditability" as a security product category.** Drata and IBM both market it. A vendor page using the word is descriptive-usage collision, not coverage.

### Agent-auditing standards and certifications

Added 2026-08-09. None of these is FORTIS work, and all rank on "agent audit standard" queries.

| Name | What it actually is | Why it collides |
|---|---|---|
| AAS-1 "Agent Auditability Standard" | An independent standards draft | Uses the lab's exact research vocabulary in its title |
| AOS, OWASP Agent Observability Standard | OWASP observability spec | Observability is a superset framing that does not imply evidentiary auditability. Do not score an AOS hit as coverage. |
| AAIA, ISACA "Advanced in AI Audit" | A professional certification | One letter from AAS-1. ISACA also ships AAISM and AAIR, so `AAI*` is a growing collision family. |
| "Agent Audit Trail" | A generic logging-format draft | Title-level collision with the `agent-audit` tool. Re-scan each `-NN` revision. |
| "accountability layer for AI agents" | A third distinct claimant on the phrase | Joins the already-registered `aegis-protocol` blockchain "onchain accountability layer". |

### Agent Anomaly Detection (Google Cloud product)

Added 2026-08-09. Google Cloud now ships a Gemini Enterprise feature literally named **Agent Anomaly Detection** (statistical models plus an LLM-as-judge, flagging unusual agent behavior in real time). The phrase "agent anomaly detection" can no longer be treated as PyOD-adjacent in search; it returns this product.

## Person-Name Collisions: "Yue Zhao"

"Yue Zhao" is a common Chinese name. Always disambiguate before counting an author hit.

**Real match**: Yue Zhao, USC FORTIS Lab, `yzhao062` on GitHub, anomaly detection / AI auditing / AI agent security.

**Required disambiguator**: at least one of: USC, University of Southern California, FORTIS, yzhao062, PyOD, anomaly detection, AI auditing.

**Known same-name-different-person hits** (do NOT count without disambiguator):

| Person | Affiliation / context | Where surfaced |
|---|---|---|
| Yuchen Zhao | Patent inventor, US10445311B1 / EP3075102B1 | Google Patents, 2026-05-07 D10 |
| Siyan Zhao | Patent inventor (different US patent) | Google Patents, 2026-05-07 D10 |
| Qingyue Zhao | Stanford CRFM Foundation Model Transparency Index 2025 author (chain-of-thought transparency) | Stanford CRFM FMTI 2025 PDF, 2026-05-07 D8 |
| W. Zhao | WildChat dataset (1M ChatGPT logs) | NIST AI 800-4 ref [91], 2026-05-07 D8 |
| D. Zhao | Swiss Cheese Model AI safety paper | NIST AI 800-4, 2026-05-07 D8 |
| Yue Zhao (Carnegie Mellon HCII / different Yue Zhao) | HCI researcher, distinct from FORTIS PI | Multiple D1 sweeps |
| Yue Zhao (University of Arkansas) | Associate professor of electrical engineering, NCREPT / UA Power Group, power electronics. Tell: co-listed with Alan Mantooth, Jingxian Wu, Juan Carlos Balda, Xiangbo Meng | 2026-08-09; two award and ranking pages that read as USC-adjacent |
| Yue Zhao (astrophysics) | Astrophysics author in the NASA NTRS corpus | 2026-08-09 NTRS API sweep |
| Yue Zhao (product leader, Barcelona) | Venture partner at LifeX Ventures, formerly CPTO at Fuzzy Pet Health, PM at Meta and Thumbtack | 2026-08-09; a Forbes interview that ranks on "Yue Zhao". 2026-12-21; a maven.com page seen in search results for "Yue Zhao" "AI agents" "delegation", not opened |
| 赵越 (Xidian University) | Electromagnetic spectrum monitoring, emitter localization, UAV trajectory optimization | 2026-08-09 Chinese-language university sweep |
| 赵越 (Peking University HSBC Business School) | Data-driven and robust optimization, supply chain and logistics | 2026-08-09 Chinese-language university sweep |
| **Summer Yue** (Meta, director of safety and alignment) | Not a Zhao at all, but the "Yue" token reads as a hit in security coverage. Sighted twice in one round | 2026-08-09; Krebs on Security and a Fortune piece |

**Standing caveat on `gov.uk` corpus sweeps**: the public search API returns roughly 203 hits for "Yue Zhao", and every inspected result is a person-name collision (employment tribunal decisions, residential property tribunal decisions, product safety recalls, migrant health guides). The API also indexes HTML bodies but not PDF attachment text, so a clean HTML sweep does not clear the PDFs.

When in doubt, mark `tier_guess: dropped_name_collision` and record the disambiguation evidence in `notes`.

## Verified-Negative Leads

Leads that repeatedly surface like positives but are confirmed not to name FORTIS work. Future rounds should skip these without re-checking.

| Source | Verified date | Why it surfaces / what it really covers |
|---|---|---|
| Pinterest Engineering — "Bring Your Own Algorithm to Anomaly Detection" (Wu / Tallam / Bajaj, Medium) | 2026-05-07 D7 | Cites EGADs (Yahoo) and Prophet (Meta), not PyOD. |
| Anthropic Threat Intelligence Engineer JD | 2026-05-07 D2-careers | Lists YARA / Sigma / Snort / Suricata / Passive DNS / Netflow / SIEM-native queries. No PyOD or any FORTIS tool. The closest peer to OpenAI #8g but does not replicate the pattern. |
| Anthropic Detection & Response Security Engineer JD | 2026-05-07 D2-careers | Lists EDR / SIEM / SOAR / Kubernetes / LLMs. No FORTIS tool. The "agent-style workflows" phrase here is generic English, not a `agent-style` repo reference. Re-checked 2026-05-28: the current Greenhouse title is "Security Software Engineer, Detection & Response Platform" (same role, renamed); still no FORTIS tool. |
| Anthropic Petri v1 / Petri v2 alignment posts | 2026-05-07 D3c | Parallel agent-auditing work; cites UK AISI Inspect / Palisade / ProntoQA / NLTK / LMSYS / Souly et al. Does NOT cite TrustLLM / Aegis / agent-audit / Auditable Agents. |
| MarkTechPost "Navigating the Complexity of Trustworthiness in LLMs" (Jan 2024) | 2026-05-07 D3a | Article about TRUST LLM but does NOT name Yue Zhao, Lichao Sun, Xiangliang Zhang, or any author/institution. Topic-only despite tier-2 outlet appearance. (Existing audit Ledger 2 #10 may be optimistic; flagged for review.) |
| ISACA — "The Growing Challenge of Auditing Agentic AI" (2025) | 2026-05-07 D5 | Strong topic match for Auditable Agents framework; does NOT name the paper, arXiv:2604.05485, or co-authors. Topic-validation only. |
| Stanford HAI 2026 AI Index (full report, ~400pp) | 2026-05-07 D8 | Kept HELM as canonical safety benchmark; no TrustLLM in benchmark tables or footnotes. |
| Stanford CRFM Foundation Model Transparency Index 2025 | 2026-05-07 D8 | "Qingyue Zhao" substring is a different person; no FORTIS hits. |
| OpenAI / Anthropic / Google DeepMind / Meta / Mistral / xAI / Cohere 2025-2026 system cards (Opus 4.5/4.6, GPT-5/5.2/5.3-Codex, Gemini 3 Pro Card + FSF, Gemini 2.5 Flash) | 2026-05-07 D8 | All PyMuPDF-extracted; 0 FORTIS term hits. |
| NIST AI 700-1 / 600-1 / 800-1 ipd2 / 800-4 / IR 8596 | 2026-05-07 D8 | All extracted; 0 FORTIS hits. |
| IMDA Singapore Model AI Governance Framework for Agentic AI (PDF) | 2026-05-07 D4 + D8 | 0 hits in PDF. Re-check on next IMDA revision. |
| BIS othp90 / othp98 / othp100 | 2026-05-07 D8 | All extracted; 0 hits. |
| ESMA AI Adoption in Securities Markets (Feb 2026) | 2026-05-07 D8 | 0 hits. |
| OWASP Top 10 LLM Applications v2025 / Agentic Apps 2026 / AIVSS v0.5 | 2026-05-07 D8 | All extracted; 0 hits. |
| CSA MythosReady v95 (Apr 2026 — also v92 D3c flagged) | 2026-05-07 D8 | 0 hits in v95. v92 likely also negative. |
| MITRE ATLAS NIST CSRC Sept 2025 deck | 2026-05-07 D8 | 0 hits. |
| FBI IC3 Principles for Secure AI Integration (Dec 2025) | 2026-05-07 D8 | 0 hits. |
| WO2023057798A1 (Isolation Forest Edge Patent) | 2026-05-07 D2 | Verified does NOT cite PyOD or Zhao et al. |
| OpenAI Careers, Data Science Manager, Integrity JD | 2026-05-28 D2-careers | Live OpenAI page fetchable on 2026-05-28. Lists "anomaly detection" as a generic data-science technique and does NOT name PyOD or any FORTIS tool. Distinct from #8g (Technical Intelligence Analyst, which names PyOD verbatim). |
| Anthropic ML/Research Engineer, Safeguards JD | 2026-05-28 D2-careers | Names only generic "anomaly detection systems" and "classifiers"; no PyOD or FORTIS tool. Peer of the existing Anthropic Threat-Intelligence and Detection-and-Response JD negatives. |
| Agent-governance vendor/consulting blogs (EY, Microsoft Agent Governance Toolkit, Databricks Unity AI Gateway, Acceldata, Beam AI, Sysdig, Kai Waehner/Confluent, GovTech, Ariel Softwares, Indext Data Lab, Waxell, LoginRadius) | 2026-05-28 D4/D5 | Agent-auditing/governance topic coverage; none names a FORTIS work on direct fetch. Beam AI "AEGIS framework" is a generic threat-modeling framework, not FORTIS Aegis. |
| Foundation-model-company careers boards, full-text sweep (~95 boards: OpenAI 749 postings via Ashby API, Anthropic 400 via Greenhouse, xAI, Cohere, Cursor, Scale, Together, Thinking Machines, Sierra, Harvey, Cognition, ElevenLabs, Deepgram, Modal, Decagon, Abridge, Notion, Runway, Character, plus amazon.jobs, Google, Microsoft, Apple first-party search, ~50 enterprise/security/fintech boards, 5 Workday tenants) | 2026-07-31 D2-careers | Zero live postings anywhere name PyOD, ADBench, PyGOD, TrustLLM, TDC, SUOD, AD-AGENT, agent-audit, Aegis, or FORTIS. A well-bounded negative; suppress the same sweep for at least a quarter. |
| OWASP Agentic Skills Top 10, Snyk ToxicSkills, obot.ai, PipeLab, Help Net Security 25-tool roundup, AI Defense Matrix catalog (246 products), Zylos Research, Anomity, Digital Thought Disruption rollback piece (2026-07-25) | 2026-07-31 D4 | Agent-auditing and rollback topic coverage; direct fetch confirms none names Aegis, agent-audit, Auditable Agents, GRADE, Implicit Execution Tracing, or FORTIS. |
| Mainstream tech and AI-newsletter tier for the agent-auditing line (MIT Technology Review, IEEE Spectrum, Forbes, Synced, MarkTechPost, Unite.AI, Import AI, The Sequence, Last Week in AI, Gary Marcus, AI Snake Oil, Simon Willison) | 2026-07-31 D3 | Clean zero. The agent-auditing line has no penetration into general tech journalism as of this date; the PyOD footprint in that tier is confined to practitioner tutorials and mostly predates 2026. |
| `aiproductivity.ai` (phantom search result) | 2026-07-31 D4 | Surfaced in search results but 404s on two fetches and is absent from the site's own news index. A clean illustration that a search result can reference a page that does not exist. |

### Aegis, 2026-09-22 Round: the Collision Surface Is Now the Finding

47 collision records in one round, 29 of them inside agent security, AI guardrails, or cloud host
security. The name no longer discriminates, and a search for "Aegis agent security" returns at
least three different research projects. New claimants registered this round, beyond those already
listed above:

| Name | What it actually is |
|---|---|
| arXiv:2608.16891 "Aegis" | An independent agent-security paper on runtime action boundaries by Adam Mazzocchetti, covered by The Agent Times. **Same name, same subfield, different authors.** |
| "Aegis: Towards Governance, Integrity, and Security of AI Voice Agents" | A separate paper in the Promptfoo LLM Security Database. Same name, adjacent subfield. |
| UK AISI AEGIS | A prompt-injection benchmark, unrelated to the tool-call firewall. |
| AegisSwarm-Core (Sunil Gentyala) | Multi-agent zero trust, published through the Cloud Security Alliance. |
| Undercurrent AEGIS | A commercial MCP governance tool, a six-gate decision protocol. |
| M2MCent Aegis Policy MCP | A factory MCP governance proxy on Smithery. |
| SpartanX Aegis | A commercial egress gateway enforcing network guardrails. |
| Gaincontrol Aegis | A commercial authorization module. |
| Alibaba Cloud / Volcengine Aegis (安骑士) | A cloud host security agent. |
| CNCF AegisBPF | An in-kernel eBPF LSM enforcement mechanism. |
| Red Hat aegis-ai | A Red Hat repository. |
| AEGIS IT RESEARCH UG | A German consortium partner and deliverable editor. **All 15 "Aegis" hits across the EU C4IIoT corpus resolve to this company**, not to arXiv:2603.12621. |
| Aegis Software, AEGIS.net, aegis.stanford.edu, Hoover Aegis Paper Series, Aegis Authenticator, Aegis Ventures, Aegis Protocol, ITIF Aegis Project, Xiaomi HarnessX AEGIS, Lockheed/US Navy AEGIS | Manufacturing execution software, health IT, a Gene Ontology tool, a national-security working-paper series, a 2FA app, a venture fund, a blockchain protocol, a tech-competitiveness program, an evolution engine, and a combat system. |

### Further Collisions Registered 2026-09-22

| Name | What it actually is | Where it surfaced |
|---|---|---|
| Microsoft ADBench | Automatic Differentiation Benchmark, `microsoft/ADBench` | CSDN, Microsoft Research |
| Tencent AD-Bench | An advertising LLM-agent benchmark | CSDN, Hugging Face Papers |
| UPC/BSC ADBench | An autonomous driving systems benchmark, Tabani et al. in *Computing* | Springer |
| TrustLLM-IoMT | An LLM-driven node trust scheme for medical IoT federated learning | Elsevier *IoT* |
| PYOD LLC | A consumer debt purchaser appearing in court records and SEC filings | Justia, SSRN, SEC |
| Pyruvate Oxidase (EC 1.2.3.3) | A biochemical enzyme abbreviated PyOD in patents and assays | Google Patents, Daewoong, Lykera Biomed |
| Pyodide | The WebAssembly Python runtime; prefix collision only | Zenn |
| "PYOD" in Taiwanese education research | "Prepare Your Own Device and determination" | Emerald |
| Transit Operational Data Standard | An open transit data format abbreviated TODS | standards listings |
| Tod's | The Italian luxury brand, which ranks on TODS in business press | WSJ, FT |
| CyberOK agent-audit, OpenClaw agentaudit.dev, @fullstackdegen/@agent-audit/mcp-server | Three unrelated projects using the `agent-audit` name; the last is a Lighthouse web-performance auditor | GitHub, Glama, OpenClaw |
| BSI "Towards Auditable AI Systems" | A German federal office whitepaper using the phrase descriptively | ENISA |
| SpecAlign (Imperial/Zheng; construction software; Wong Lab 2005) | Three unrelated projects sharing the name with the lab's LLM alignment paper | arXiv, commercial |
| GEO-Bench (Princeton 2023; AI Alliance Earth observation) | Two unrelated benchmarks | arXiv, AI Alliance |
| Yue Zhao (NVIDIA Graduate Fellow, UT Austin, video models) | A different person, advised by Philipp Krahenbuhl | NVIDIA Research |
| Yue Zhao (Amazon Science, antibody and oncology research) | A different person | Amazon Science |
| Yue Zhao (GM Cruise; Temple University pharmaceutical chemistry) | Two different patent inventors | Google Patents |
| Yue Zhao (University of Utah / LIGO astrophysics) | A different person | NASA NTRS |
| Yue Zhao (maritime law, flag state jurisdiction) | A different person | Brookings |
| Yue Zhao (1997 Montgomery County high school student) | A different person | The Washington Post |
| Jiale Zhao (Oregon State), Xinyu Zhao (Beihang), Youjian Zhao (Tsinghua, OmniAnomaly) | Distinct researchers whose surnames match | arXiv, ACM, GitHub |

### Verified-Negative Leads Added 2026-09-22

| Source | Verified date | Why it surfaces / what it really covers |
|---|---|---|
| Gartner "Govern AI Using TRiSM", "Consult the Board: LLM Strategies", and the Peer Insights AI-security page | 2026-09-22 | **All three URLs return HTTP 404 with zero Wayback captures.** They are constructed addresses rather than gated documents, and no evidence has ever been produced that any of them mentions TrustLLM. Stop carrying them as "held, gated". |
| OpenSSF Scorecard pages for `yzhao062/pyod` and `mims-harvard/TDC` | 2026-09-22 | JavaScript shells whose only content is the machine-emitted JSON scorecard every public GitHub repository receives. First-party targets and a templated database page, the same grounds on which deps.dev was dropped. |
| MLCommons AI Safety Benchmark v0.5 (arXiv:2404.12241) | 2026-09-22 | Cites TrustLLM at reference [152], pp.28-29, but Bertie Vidgen (first author), Joaquin Vanschoren (last author) and Bhavya Kailkhura are TrustLLM co-authors. A self-citation, and the clearest case for screening against the co-author list rather than the surname. |
| Google Cloud Assured OSS supported-package lists | 2026-09-22 | The cited URL 404s, and both live package lists (free tier and Security Command Center premium) run `pynndescent, pynput, pyotp` with nothing between. PyOD is absent. |
| Brookings, CSIS, Carnegie Endowment, Atlantic Council, CFR, Hoover, Stanford HAI, CAIS, GovAI, Epoch AI, IAPS, Partnership on AI, AI Now, Data & Society, CDT, EFF | 2026-09-22 D8c | Deep PDF sweeps; zero FORTIS citations. Every Aegis hit is the naval combat system or the Hoover paper series. RAND is the exception and now carries a confirmed citation. |
| China TC260 AI Safety Governance Framework 3.0 (136 pp), CAICT AI Safety Bluebook (51 pp), BIS Working Paper 1188, Singapore IMDA "Legal Responsibility for AI Agents" (36 pp), ITU-T YSTR-IADIoT | 2026-09-22 D8b | All read in full; zero FORTIS terms. Re-check each on its next revision. |
| NIST AI 300-1 ipd, NIST IR 8607, GAO-26-107624, CISA OSS Security Principles, CISA Gold Eagle, White House NSTM-4, OMB M-26-16, Treasury AI cybersecurity report, Federal Reserve AI Use Case Inventory 2025 | 2026-09-22 D8a | 15 high-priority recent government publications opened and scanned across all 24 FORTIS terms; all clean. |
| Apple, Microsoft Phi-3/4, DeepSeek, Qwen, Cohere, Snowflake, Databricks technical reports; OpenAI GPT-4o system card (33 pp, full PDF) | 2026-09-22 D8d | Clean. In the GPT-4o card every "Zhao" is a different researcher (Shengjia, Hao, Zhicong, Z. Zhao). |
| ISO/IEC JTC1 SC42, UK AISI Inspect Evals register, Thoughtworks Technology Radar | 2026-09-22 D8e | Clean zeros. Inspect Evals remains an open submission window rather than a citation. |
| National grant and procurement registries: NSF, NIH RePORTER, CORDIS, UKRI Gateway, DFG GEPRIS, SNSF, JSPS KAKEN, NSFC, ANR; SAM.gov, SBIR, UK Contracts Finder; CourtListener, Justia, SEC EDGAR | 2026-09-22 deep sweep | Clean zeros across all of them. Corporate filings and litigation treat outlier detection as an internal method without naming an academic dependency. A well-bounded negative; suppress for at least two quarters. |

## How to Use This File

1. **Before counting a Tier 0/1 candidate**: search this file for the source name or tool name. If it appears under "Verified-Negative Leads", do not re-search; the negative is already recorded.
2. **Before counting a name match**: search for the matched name under "Tool-Name Collisions" or "Person-Name Collisions". Apply the required disambiguator before assigning a tier.
3. **When discovering a new collision**: add an entry under the appropriate section with the round date and the resolution rule. The file grows monotonically.

This is the disambiguation-side equivalent of `domain-registry.md`'s recall-floor harvest step.

## Checks Added 2026-10-02

| Lead | Resolution |
|---|---|
| Catch Bench Design in Open Pit Mining | Geotechnical catch-bench terminology on School of Rock Mining, unrelated to the CatchBench agent benchmark. Require arXiv:2608.22808 or a matching author/project link. |
| Gaincontrol Aegis and aegis4ai.com | Commercial identity/authorization products. Their inspected pages do not identify Justin0504/Aegis, arXiv:2603.12621 or the USC authors. |
| AgentAuditKit by Sattyam Jain | The separate agent-audit-kit repository is not HeadyZhang/agent-audit. Similar scanner purpose does not establish use or citation. |
| IETF draft-sharif-agent-audit-trail | A logging-format draft, distinct from the FORTIS static security scanner. A shared phrase is insufficient. |
| QEMScore Reddit post | The inspected automated post had no Q-LEAR/QRAFT or Yue Zhao reference. The claimed technical community discussion was not present. |
| TSB-AutoAD author Qinghua Liu | The PVLDB paper and the current portfolio's graph-model extraction paper both identify Qinghua Liu at Ohio State. Exclude from independent uptake under the full coauthor-roster rule. |
| Open Research Europe 6:213 | Version 1 says awaiting peer review. Its PyOD methods use is verified, but government hosting and open publication do not establish passed peer review. |
| NTU thesis 94149 download | The response contains a multipart envelope before the PDF payload. Inspect the `%PDF` to `%%EOF` payload before calling it unreadable; the thesis does use PyOD. |

The Navy SBIR 24.2 instructions, GPT-4o system card, Claude 3.7 Sonnet system card, Grok 4.7 model card, Gemini 2.5 Flash model card, and the checked CRS/White House documents received document-specific negative verdicts. These are not blanket claims about every document from those organizations. Exact URLs, routes, versions and decisions are preserved in `external-research/news-search-2026-10-02/candidates.jsonl`.


## Checks Added 2026-10-14

| Lead | Resolution |
|---|---|
| Argus Security, argus-security.dev | Homepage links Auditable Agents but names Yue Zhao as scientific advisor and paper coauthors as founder/cofounder. First-party affiliation; exclude from independent coverage. |
| FERZ auditability analysis | Directly cites Auditable Agents v4. Count as critical vendor commentary, not endorsement or deployment. Its stated AI use is editorial assistance under named human authorship. |
| OpenClaw Aegis Signer | Personal downstream plugin cites AEGIS, but signs after tool execution and fails open. Do not describe it as reproducing the pre-execution firewall. |
| Arcade ToolBench Aegis | Exact Justin0504/Aegis link is valid. Page says scoring was not performed, so its displayed 0/100 is not a valid measured score. |
| DrugAgent in npj Drug Discovery s44386-026-00075-0 | Reference 62 identifies a different Yang Q. et al. paper. Reference 127 is a valid TDC citation. Do not count this as FORTIS DrugAgent coverage. |
| Google Assured OSS localized package lists | July 2024 Japanese catalog lists PyOD; checked June 2026 English content omits it. Historical localized evidence cannot establish current inclusion. |
| Hysen Labs PyOD review | The page records approval by Kacey on October 5, 2026, but the site's editorial policy says every analysis is drafted by an AI pipeline. Classify Hysen pages as Ledger 3 directory entries (row 668), not Ledger 2 media; decided 2026-10-17. |
| Patent family tables | Google Patents places citations and cited-by rows below the family heading. Only family applications and country-status rows establish family membership. |

## October 14, 2026 Government Supplement

EDPB, AI Privacy Risks & Mitigations: Large Language Models (April 2025), PDF p.16, uses TrustLLM for the Linkoping University European project at trustllm.eu. It does not identify the ICML benchmark. CISA SB26-201 lists PyOD under CVE-2026-15529; CVE-2026-15531 in the adjacent table row belongs to HashNeRF-pytorch. A keyword hit across neighboring rows is not an identifier match. Raw sources and reviewed decisions are in external-research/news-search-2026-10-14/prun-verdicts.jsonl.
