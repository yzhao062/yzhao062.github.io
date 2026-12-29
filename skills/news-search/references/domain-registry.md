# Domain Registry

Use these sources alongside open searches. Exclude automated summaries and bare listings as targets, including historical examples below. Keep catalogues, hiring feeds and archives as routes to originals.

The registry is grown from each round's confirmed hits (see "Post-Round Harvest" in `SKILL.md`). Once a quarter, run a registry-disabled pass to surface outlet classes the registry has not seen yet.

## Priority Sources for Computer Use and Document Scans

Work down the table in Phase A. The target column orders discovery. Classify each document from its contents. For each index follow redirects, detail pages and appendices. In site searches combine the named topics with the public inventory and local-language variants.

| Target | Starting URL | Route and scope | Last complete |
|---|---|---|---|
| T0 | https://www.anthropic.com/system-cards | Index. All system cards, including links without a PDF extension | 2026-12-28 |
| T0 | https://deploymentsafety.openai.com/ | Index. System cards and updates | 2026-12-28 |
| T0 | https://deepmind.google/models/model-cards/ | Index. Model cards and linked technical reports | 2026-12-28 |
| T0 | https://developers.google.com/health-ai-developer-foundations/ | Index. Health model cards, data sources and evaluation tables | 2026-12-28 |
| T0 | https://openai.com/careers/search/ | Ashby feed and browser. Search full descriptions for tool names, then open official postings | 2026-12-28 |
| T0 | https://www.anthropic.com/careers/jobs | Greenhouse feed and browser. Check requirements and responsibilities across roles | 2026-12-28 |
| T0 | https://www.google.com/about/careers/applications/jobs/results?company=DeepMind | Full DeepMind listing and individual descriptions. Separate broader Google results | 2026-12-28 |
| T0 | https://spacexsi.com/careers | Follow x.ai redirects. Match the SpaceXSI filter to the SpaceX Greenhouse program field and count each job ID once | 2026-12-28 |
| T0 | https://www.metacareers.com/ | Artificial Intelligence team. Page through all jobs and check each JobPosting description, responsibilities and qualifications | 2026-12-28 |
| T0 | https://talent.deepseek.com/ | Follow individual Moka postings and wait for 职位描述 | 2026-12-28 |
| T0 | https://careers.kimi.com/social | Clear category filters and inspect each page of social recruitment descriptions | 2026-12-28 |
| T0 | https://vrfi1sk8a0.jobs.feishu.cn/index/position/ | MiniMax. Separate listing previews from full qualifications on detail pages | |
| T0 | https://spacexsi.com/safety | Grok model cards, PDF versions and frontier framework | 2026-12-28 |
| T0 | https://www.nist.gov/publications/search | Browser. AI evaluation, agent security, auditability, anomaly detection and draft standards | |
| T0 | https://www.everycrsreport.com/reports.csv | Catalogue. AI oversight, security and risk reports, including revisions | 2026-12-28 |
| T0 | https://publications.jrc.ec.europa.eu/repository/ | Browser. AI assurance, evaluation and monitoring reports | |
| T0 | https://www.ey.com/ | Browser. National editions of AI and cybersecurity studies, including French reports | |
| T1 | https://www.osti.gov/ | Browser. National lab reports on AI evaluation and anomaly detection | |
| T1 | https://futureoflife.org/ | Index. AI Safety Index editions, methods and benchmark tables | 2026-12-28 |
| T1 | https://www.microsoft.com/en-us/research/blog/ | Browser. Research articles about benchmarks and tools | |
| T1 | https://www.technologyreview.com/topic/artificial-intelligence/ | Browser. AI reporting, expert quotes and incident coverage. Search names and research questions separately | |
| Course | https://cse6040.gatech.edu/ | Browser. Course environment, lectures, assignments and notebooks. Follow D7 leads at other schools too | |

Check other frontier labs every round, including Mistral, Cohere, Thinking Machines, Perplexity, AI2, Together, Runway, Microsoft AI, NVIDIA, Amazon, Apple, Qwen, Seed, Hunyuan, ERNIE, Z.ai, Sakana, NAVER and Upstage. Use the [December employer inventory](../../../external-research/news-search-2026-12-28/jobs/) for entry points. Search employer feeds and rendered pages separately. Record which team, region or query the counts cover. A listing preview, missing feed or employer-wide total cannot establish coverage of a lab.

A blank date means no complete pass is recorded. On the first pass cover the entire relevant series or search results, including older documents. Later rounds compare the whole listing with the last complete inventory for additions and revisions, including backdated entries and changes at reused URLs. Revisit open gaps. A negative applies only to the version read. Check current vacancies each round.

Save the list of public document URLs and versions in the run folder. Record source URL, date, query or series, route, documents read, last page reached, unresolved links and outcome in the round notes. Advance **Last complete** to the run date only after covering that row's whole scope and verifying its candidates. Leave it unchanged for narrower or incomplete checks. Add recurring primary indexes discovered in D3 or D8 here.

## Class to outlet_class Field Value

The leftmost column gives the value Phase A writes to the `outlet_class` field of each candidate (see `references/candidate-schema.md`).

## Government / Policy PDFs (`gov-pdf`)

Highest priority for Tier 0 evidence. PDFs hosted at these domains are routinely missed by general web search; use Dimension 8 directly.

| Domain | Notes |
|---|---|
| dod.gov | DoD CDAO Generative AI RAI Toolkit lists PyOD and TrustLLM. |
| nist.gov | NIST AI RMF, AI 600-series. NIST AI 100-2e2025 cites TrustLLM. |
| nvlpubs.nist.gov | NIST special publications PDF host. |
| congress.gov | Bills, committee reports, hearings. |
| senate.gov | Senate committee report PDFs (HSGAC TrustLLM citation). |
| house.gov | House committee report PDFs. |
| crsreports.congress.gov | Congressional Research Service. |
| gao.gov | GAO accountability reports. |
| whitehouse.gov | Executive orders, OMB memos, OSTP reports. |
| federalregister.gov | RFIs, rules. |
| nsf.gov | NSF announcements, dear colleague letters, program solicitations, awards (path /awardsearch). |
| energy.gov | Department of Energy publications front-end. |
| osti.gov | DOE / national lab technical reports. |
| cisa.gov | Weekly Vulnerability Summary bulletins carry `vendor--product` rows; SB26-201 names `yzhao062--pyod`. **Method note:** the site search endpoint is a JavaScript shell and returns nothing to a fetcher, but bulletin pages at `/news-events/bulletins/sbYY-NNN` are server-rendered and fetch cleanly with browser headers. Bulletin text is compiled from NVD, so treat hits as mirrors of an NVD record rather than as independent citations. Added 2026-08-09. |
| regulations.gov | Federal dockets and public comments; also `downloads.regulations.gov` and `api.regulations.gov` for attachment text. NIST-2025-0035 (CAISI RFI) swept 2026-08-09. Added 2026-08-09. |

## EU and International Government (`eu-gov`, `intl-gov`)

`eu-gov`:

| Domain | Notes |
|---|---|
| europa.eu | EU AI Act, EU AI Office. |
| ec.europa.eu | European Commission policy documents. |
| enisa.europa.eu | ENISA cybersecurity reports. |

`intl-gov`:

| Domain | Notes |
|---|---|
| oecd.ai | OECD AI Policy Observatory. |
| oecd.org | OECD reports. |
| internationalaisafetyreport.org | International AI Safety Report (cites TrustLLM). |
| gov.uk | UK government AI papers. |
| aisi.gov.uk | UK AI Safety Institute. |
| canada.ca | Canadian federal AI documents. |
| imda.gov.sg | Singapore IMDA Model AI Governance Framework. |

## EU Research Projects (`eu-research-project`)

EU Horizon and Framework Programme deliverables are PDFs hosted on project sites or aggregators. They cite open-source tools by name (PyOD, TODS) in toolkit descriptions. Discovered this round via SEDIMARK D3.1 p.18.

| Domain | Notes |
|---|---|
| cordis.europa.eu | EU research project metadata, deliverable links. |
| zenodo.org | Open-access repository for EU project deliverables. Pages refuse scripts, but `zenodo.org/api/records/<id>` lists the files and serves them (2026-12-21). |
| sedimark.eu | SEDIMARK project (cites PyOD in D3.1 p.18). |
| swforum.eu | EU software-engineering project consortium pages. |

## Patents (`patent`)

Patents citing tool names appear via Google Patents and WIPO. Discovered this round via Actimize patent US20230267468A1 citing PyOD.

| Domain | Notes |
|---|---|
| patents.google.com | Google Patents full-text search and citation links. |
| patentscope.wipo.int | WIPO global patent database. |
| uspto.gov | USPTO patent search and PAIR. |

## China Tech Media (`china-tech-media`)

Editorial Chinese-language coverage of arXiv preprints. Distinct from machine-translated aggregators (which go in `ai-aggregator`). Discovered this round via Sina / 机器之心Pro DoxBench feature.

| Domain | Notes |
|---|---|
| sina.com.cn | Sina news (hosts 机器之心Pro and other tech media). |
| jiqizhixin.com | 机器之心 (Synced China). Editorial. |
| 36kr.com | 36氪 startup and tech media. |
| infoq.cn | InfoQ China. |
| paperweekly.site | PaperWeekly (curated paper highlights). |
| csdn.net | CSDN developer community. |
| zhihu.com | Zhihu Q&A platform; tool tutorials. |
| leiphone.com | 雷锋网 (Lei Feng Net). |

## Security Research Blogs (`security-blog`)

Vendor and independent security research blogs that publish original analyses naming tools or papers. Distinct from generic security press (which goes in `tier1-security-press`) and AI-generated security catalogs (which go in `ai-aggregator`).

| Domain | Notes |
|---|---|
| huntress.com | Huntress security research. |
| snyk.io | Snyk vulnerability research. |
| hiddenlayer.com | HiddenLayer ML security. |
| promptfoo.dev | Promptfoo prompt-injection research. |
| raxelabs.com | RAXE Labs RADAR. |
| protectai.com | Protect AI ML security research. |
| paloaltonetworks.com | Unit 42 threat research. |

## AI-Generated and Aggregator Sites (`ai-aggregator`)

Detection only. Exclude these automatic summaries from queries, verification queues and new ledger counts. This applies to the same class in the harvest history. See `references/disclaimer-patterns.md` for detection patterns.

| Domain | Notes |
|---|---|
| papers.cool | Cool Papers (auto-aggregated arXiv summaries). |
| chatpaper.com | ChatPaper (LLM-summarized papers). |
| goatstack.ai | GoatStack newsletter (auto-curated). |
| alphaxiv.org | alphaXiv (community + auto layer). |
| sectools.tw | SecTools.tw (本文由 AI 產生 disclaimer). |
| paperdigest.org | PaperDigest. |

## Tier 1 Press (`tier1-tech-press`, `tier1-security-press`, `tier1-business-press`)

The existing `outlet-registry.md` covers these in full. Cross-reference: that file lists all Tier 1 domains by category; this file gives Phase A a per-class outlet_class tag for the candidate record.

## Foundation Model Companies (`foundation-model`)

System cards and safety reports cite benchmarks like TrustLLM directly. Tier 0 if cited by name.

| Domain | Notes |
|---|---|
| openai.com | OpenAI system cards, preparedness framework. |
| anthropic.com | Anthropic model cards, RSP, safety reports. |
| deepmind.google | Google DeepMind technical reports. |
| ai.meta.com | Meta AI Llama documentation. |
| mistral.ai | Mistral model documentation. |
| x.ai | xAI Grok system cards. |
| cohere.com | Cohere model cards. |
| microsoft.com | Named in the SKILL.md D8 list but absent from this table until 2026-08-09. Added 2026-08-09. |
| docs.aws.amazon.com | Amazon / AWS model documentation; also named in D8 but previously unseeded. Added 2026-08-09. |
| developers.google.com | Google Health AI Developer Foundations; hosts the TxGemma pages that name TDC. Added 2026-08-09. |
| storage.googleapis.com | CDN host for DeepMind model cards and Frontier Safety Framework reports (the TxGemma report lives here). The registry previously listed only `deepmind.google`. Added 2026-08-09. |
| arxiv.org | Several foundation-model technical reports publish here rather than on the company domain (Amazon Nova, Mistral Shieldstral). Added 2026-08-09. |

## Web Archive (`web-archive`)

Wayback is a discovery route, not only a fallback. Careers pages and press pages are pulled when roles close or sites reorganize, and a canonical first-party URL captured by the Internet Archive is first-party evidence. The 2026-08-09 flagship Tier 0 row (OpenAI "Quantitative Threat Forecasting Analyst" naming PyOD 2.0) exists only because of two Wayback captures.

| Domain | Notes |
|---|---|
| web.archive.org | Snapshot host. Fetch a capture at `/web/<timestamp>/<url>`. Added 2026-08-09. |
| web.archive.org/cdx/search/cdx | CDX index API. **Query this before concluding that no archive exists.** The 2026-05-07 note on the OpenAI #8g row claimed OpenAI's bot policy makes its careers pages unarchivable from any client; CDX shows two clean HTTP 200 captures of a sibling careers URL from July and August 2025. Added 2026-08-09. |

## Consulting and Analyst Firms (`analyst`)

A confirmed-hit class with no registry entry until 2026-08-09. Analyst and consulting reports are the surface where a governance framework gets named for enterprise buyers, so a hit here carries different weight than a press mention. Beware the registered Forrester AEGIS collision.

| Domain | Notes |
|---|---|
| deloitte.com | Deloitte Germany AIxAML is an existing confirmed hit, already recorded under ecosystem evidence. Added 2026-08-09. |
| forrester.com | Publishes its own "AEGIS" enterprise-guardrails framework. Any AEGIS hit here needs the arXiv:2603.12621 disambiguator. Added 2026-08-09. |
| gartner.com | Agent-governance and enterprise-coding-agent reports. No FORTIS naming found as of 2026-08-09. Added 2026-08-09. |
| idc.com | Not yet swept. Added 2026-08-09. |

## Thesis and Dissertation Repositories (`thesis-repository`)

New class, 2026-09-22. The first round to sweep this surface returned 28 confirmed items from 33
candidates, so the recall cost of leaving it unregistered was high. This table registers 37 hosts:
five cross-national aggregators, which come first because a single query there reaches many
institutions, and 32 individual repositories. Those 32 are the repositories a confirmed item came
from, not the whole population worth querying. A clean sweep of this table is therefore not a clean
sweep of the surface. Two access patterns recur: Cloudflare challenges (Cal State, TDX) and Anubis
proof-of-work challenges (Kiel, Tampere). A DSpace 7 REST path,
`/server/api/core/bitstreams/<uuid>/content`, walked past one AWS WAF challenge where the web UI
did not.

| Domain | Notes |
|---|---|
| oatd.org, core.ac.uk, base-search.net, openaire.eu, ndltd.org | Cross-national aggregators; start here. NDLTD added 2026-09-22 after the first sweep ran without it. |
| diva-portal.org | Sweden. Added 2026-09-22. |
| tdx.cat, upcommons.upc.edu | Catalonia; TDX enforces Cloudflare. Added 2026-09-22. |
| theses.fr, hal.science | France; theses.fr carries several non-CS doctoral candidates named Yue Zhao. HAL is the national open archive and holds deposited theses that theses.fr does not index; it was missed by the first sweep and is unswept. Added 2026-09-22. |
| rcaap.pt, repositorio.ufu.br, repositorio.unicamp.br | Portugal and Brazil. Added 2026-09-22. |
| shodhganga.inflibnet.ac.in | India. Added 2026-09-22. |
| trove.nla.gov.au | Australia; OCR scans misread "good" as "PyOD". Added 2026-09-22. |
| hdl.handle.net | Handle resolver fronting many repositories. Added 2026-09-22. |
| dash.harvard.edu, escholarship.org, hammer.purdue.edu, vtechworks.lib.vt.edu, digitalcommons.fau.edu, digital.library.txst.edu, scholarworks.brandeis.edu, scholarworks.calstate.edu, researchdiscovery.drexel.edu | US institutional repositories with confirmed hits. Added 2026-09-22. |
| ora.ox.ac.uk, norma.ncirl.ie | UK and Ireland. Added 2026-09-22. |
| macau.uni-kiel.de, media.suub.uni-bremen.de, repositum.tuwien.at, studenttheses.uu.nl, aaltodoc.aalto.fi, trepo.tuni.fi, researchportal.tuni.fi, dspace.cuni.cz | Continental Europe; Kiel and Tampere use Anubis anti-bot challenges. Added 2026-09-22. |
| open.uct.ac.za, research.sabanciuniv.edu, digital.car.chula.ac.th | Africa and Asia. Added 2026-09-22. |

## MCP Registries and Agent-Skill Marketplaces (`mcp-registry`)

Historical listings only. Skip directory searches. Continue checking official specifications, revisions and independently implemented integrations.

| Domain | Notes |
|---|---|
| hvtracker.net | HVTrust registry; scored a PyOD MCP server at 73.6, grade B. Confirmed hit. Added 2026-09-22. |
| mcpagentsmarket.com | Carries a PyOD agent-skill listing. Confirmed hit. Added 2026-09-22. |
| mcp.so, mcpservers.org, smithery.ai, glama.ai, pulsemcp.com, cursor.directory | Swept 2026-09-22, no FORTIS work. Smithery and Glama both carry unrelated projects named Aegis and agent-audit. Added 2026-09-22. |
| modelcontextprotocol.io | The specification and the official servers repository; clean zero, and the security addenda are worth re-checking each revision. Added 2026-09-22. |

## Gap Domains Added 2026-09-22

These already carried counted ledger rows and were missing from this file anyway, which is its own
finding about the harvest step.

| Domain | Class | Notes |
|---|---|---|
| soumu.go.jp | intl-gov | Japan's Ministry of Internal Affairs and Communications. Ledger 1 row 21. |
| ai.mil | gov-pdf | DoD CDAO. Ledger 1 rows 2 and 2b. Akamai-protected; the Wayback Machine serves it. |
| sdaia.gov.sa | intl-gov | Saudi Data and AI Authority. Ledger 1 row 10. Serves fine to an ordinary browser User-Agent. |
| pmc.ncbi.nlm.nih.gov | academic-repository | A repository rather than an outlet. Tier the journal, never the host. |
| readthedocs.io | code-ecosystem | Documentation hosting; tier the project, never the host. |

## Adding New Entries

When a confirmed Phase B hit comes from a domain not in the registry:

1. Decide its class. If no class fits, create one (lowercase-hyphenated name).
2. Append a row under that class with a short note that anchors the round when it was added.
3. Commit the registry change with the audit. Future Phase A runs will seed queries against the new domain by default.

This is the post-round harvest step. Without it the registry freezes; with it, recall improves monotonically across rounds.

## Domains Added 2026-10-02

Domains first confirmed in this run. Keep the document-level tier, authorship and duplicate checks when reusing these seeds.

### Education and Research Repositories

| Domain | Verified Example |
|---|---|
| viterbischool.usc.edu | [AI Location Bias, AI Missing Vocal Clues: USC Viterbi and USC Stevens at ICML 2026](https://viterbischool.usc.edu/news/2026/07/ai-location-bias-ai-missing-vocal-clues-usc-viterbi-and-usc-stevens-at-icml-2026/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| webthesis.biblio.polito.it | [Unsupervised Anomaly Detection on Multivariate Time Series in an Oracle Database](https://webthesis.biblio.polito.it/27687/1/tesi.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| thesis.unipd.it | [Machine Learning approaches for Anomaly Detection in Industrial IoT scenarios](https://thesis.unipd.it/retrieve/f471966e-c42e-49f1-b3ac-0fd2520a0b9c/Convento_Enrico.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| sites.usc.edu | [IETC Retreat – USC Institute on Ethics and Trust in Computing](https://sites.usc.edu/ietc/ietc-retreat/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| theses.liacs.nl | [Adaptive Data Profiling with ML-Based Quality Checks for ETL Pipeline Quality and Cost Optimization](https://theses.liacs.nl/pdf/2025-2026-KomeiliZadehKKoorosh.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| edoc.ub.uni-muenchen.de | [Adaptive Exploration of Intrinsic Data Properties for Clustering, Outlier Detection, and Dimensionality Reduction](https://edoc.ub.uni-muenchen.de/35154/1/Qian_Li.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| tdr.lib.ntu.edu.tw | [Enhanced Anomaly Detection: A Comprehensive Ensemble Approach Using Over 100 Models (增強型異常檢測：使用超過100 個模型的綜合集成方法)](https://tdr.lib.ntu.edu.tw/bitstream/123456789/94149/1/ntu-112-2.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| mavmatrix.uta.edu | [AI for Life Sciences: From Geometric Protein Modeling to Multimodal Drug Design](https://mavmatrix.uta.edu/cgi/viewcontent.cgi?article=1014&context=cse_dissertations2); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| scholarworks.aub.edu.lb | [A Reinforcement Learning and Time Series Forest Based Model Selection for Unsupervised Anomaly Detection Techniques in Time Series Electricity Consumption](https://scholarworks.aub.edu.lb/bitstreams/fedae00b-b6f4-4359-b4d1-86f7cb305d3a/download); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| arno.uvt.nl | [Detecting Purchases as Anomalies: Using Anomaly Detection Methods for Classifying and Predicting Purchasing Intent in Clickstream Data of a Fashion E-Commerce Site](http://arno.uvt.nl/show.cgi?fid=158081); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| kiss.resources.caltech.edu | [Detecting the Unexpected: An Introduction to Anomaly Detection Methods](https://kiss.resources.caltech.edu/uploads/2026/09/technosignatures-wagstaff.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |

### Community, Industry, and Research Resources

| Domain | Verified Example |
|---|---|
| emergentmind.com | [Emergent Mind: Persona Query Benchmark Topics](https://www.emergentmind.com/topics/persona-query-benchmark); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| github.com | [Awesome Agentic Workflow Optimization](https://github.com/IBM/awesome-agentic-workflow-optimization/blob/main/README.md); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| themoonlight.io | [[Literature Review] From Selection to Generation: A Survey of LLM-based Active Learning](https://www.themoonlight.io/en/review/from-selection-to-generation-a-survey-of-llm-based-active-learning); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| dev.to | [Ways Devs Are Plugging LLMs Into Anomaly Detection - DEV Community](https://dev.to/lovestaco/ways-devs-are-plugging-llms-into-anomaly-detection-1b3o); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| towardsdatascience.com | [From FOMO to Opportunity: Analytical AI in the Era of LLM Agents &#124; Towards Data Science](https://towardsdatascience.com/from-fomo-to-opportunity-analytical-ai-in-the-era-of-llm-agents/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| note.com | [Can AI Think "What If"? — The Frontier of Counterfactual Reasoning in Large Language Models｜laughman-ai](https://note.com/betaitohuman/n/nf47d88b7ffeb); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| prtimes.jp | [SyntheticGestalt、分子AIモデル「ZAO」「KOYA」を提供開始 &#124; SyntheticGestalt株式会社のプレスリリース](https://prtimes.jp/main/html/rd/p/000000019.000123750.html); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| guides.beeksgroup.com | [Scalable Unsupervised Outlier Detection (SUOD)](https://guides.beeksgroup.com/glossary/Scalable-Unsupervised-Outlier-Detection-(SUOD).html); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| python.plainenglish.io | [3 Methods to Solve Your Data Quality Problem Using Python &#124; by Sarah Floris &#124; Jun, 2022 &#124; Python in Plain English](https://python.plainenglish.io/3-methods-to-solve-your-data-quality-problem-using-python-931878204a64); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| medium.com | [Handbook of Anomaly Detection: (11) XGBOD](https://medium.com/dataman-in-ai/handbook-of-anomaly-detection-11-xgbod-d86dea6c5342); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| datalawgy.substack.com | [What is new in data, technology & digital laws? - A weekly overview](https://datalawgy.substack.com/p/what-is-new-in-data-technology-and-02e); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| reddit.com | [[R] Diffusion Models: A Comprehensive Survey of Methods and Applications](https://www.reddit.com/r/MachineLearning/comments/xhpu00/r_diffusion_models_a_comprehensive_survey_of/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| itransition.com | [Anomaly Detection Services & Solutions](https://www.itransition.com/machine-learning/anomaly-detection); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| rubythalib.ai | [Tutorial PyOD: Deteksi Anomali dan Outlier dengan Python](https://rubythalib.ai/en/articles/tutorial-pyod-deteksi-anomali-dan-outlier-dengan-python); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| news.guthlabs.ai | [MetaPersona paper links synthetic populations to empirical social-science studies](https://news.guthlabs.ai/articles/metapersona-paper-links-synthetic-populations-to-empirical-social-science-studies-66899172); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| aicoder.com | [CUA-SWE Unifies Computer-Use Agents and Visual Software Engineering: Multimodal Code-GUI Benchmarking Redefines Debugging — AICoder](https://aicoder.com/news/news-20261001-cua-swe-computer-use-visual-software-engineering); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| cctest.ai | [CUA-SWE Evaluates Software Agents That Can See and Act - CCTest](https://cctest.ai/en/articles/cua-swe-brings-computer-use-agents-into-the-software-engineering-loop); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| paperpulse.ukurup.com | [PaperPulse Daily Summary - September 18, 2026](https://paperpulse.ukurup.com/summary/2026/09/18/daily-summary.html); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| youtube.com | [Putting AI to the test - Episode 4 &#124; Can AI solve a jigsaw? - YouTube](https://www.youtube.com/shorts/NrcLRd1nTaY); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| sues.fun | [ScholarPulse 日报 2026-07-09 &#124; Jones Ray](https://sues.fun/pulse/2026-07-09/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| puzzlebyrinth.com | [Li et al.: Measuring Whether AI Really Sees Shape, via Jigsaw Puzzles — Fukai Reads &#124; Puzzlebyrinth（パズルラビリンス）](https://puzzlebyrinth.com/de/articles/paper-li-jigshape); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| llm-hacking.com | [Do prompt-injection attacks survive a real RAG pipeline? — LLM-Hacking](https://www.llm-hacking.com/hacks/prompt-injection-survival-realistic-rag.md/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| bigdataieee.org | [IEEE Big Data Cup 2026](https://bigdataieee.org/BigData2026/cup/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| mountaintheory.ai | [The Third State &#124; Mountain Theory](https://mountaintheory.ai/the-third-state/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| mindpattern.ai | [CatchBench Scores 72 Auditors Across 1,187 Configs and Publishes 71 of 118 Contrasts as Unresolved Rather Than Ranked &#124; MindPattern](https://mindpattern.ai/f/22077); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| neurosnap.ai | [ADMET-AI - Predict ADMET properties of small molecules &#124; Neurosnap](https://neurosnap.ai/how-to-use/ADMET-AI); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| nomitech.com | [Benchmark Outlier Detection: Enterprise AI Model Choice](https://www.nomitech.com/benchmarking/benchmarking-outlier-detection-enterprise-ai); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| intuitionlabs.ai | [Fine-Tuning Foundation Models for Pharmaceutical R&D](https://intuitionlabs.ai/articles/fine-tuning-foundation-models-pharma-rd); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| skillsdirectory.com | [My Router (Grade A) - Claude Skill &#124; Skills Directory](https://www.skillsdirectory.com/skills/yzhao062-my-router-anywhere-agents); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| dcai.csail.mit.edu | [Class Imbalance, Outliers, and Distribution Shift - Introduction to Data-Centric AI](https://dcai.csail.mit.edu/2024/imbalance-outliers-shift/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| books.google.com | [Time Series Analysis with Python Cookbook: Practical recipes for exploratory data analysis, data preparation, forecasting, and anomaly detection](https://books.google.com/books/about/Time_Series_Analysis_with_Python_Cookboo.html?id=7RB1EAAAQBAJ); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| analyticsvidhya.com | [Different Techniques of Anomaly Detection - Analytics Vidhya](https://www.analyticsvidhya.com/blog/2023/01/learning-different-techniques-of-anomaly-detection/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| charstring.tistory.com | [Char :: 에이전트 AI - AgentOps 보안 정적 분석 Agent Audit](https://charstring.tistory.com/2285); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| libraries.io | [@eshaank08/agentcheck 0.1.2 on npm - Libraries.io - security & maintenance data for open source software](https://libraries.io/npm/@eshaank08%2Fagentcheck); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| zenovel.com | [AI in Drug Discovery (2026): What Pharma Leaders Must Know Now](https://zenovel.com/how-artificial-intelligence-is-transforming-drug-discovery-in-2026/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| vibesecadvisory.com | [Shadow-Mode Traces Before AI Agent Write Access &#124; VibeSec Advisory](https://vibesecadvisory.com/blog/shadow-mode-traces-before-agent-write-access/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| qiita.com | [PyODライブラリで、異常値（外れ値）の検出 #pyod - Qiita](https://qiita.com/amber27182818/items/4c5c1db24f4ddc48285a); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| cloud.tencent.com | [14种数据异常值检验的方法！-腾讯云开发者社区-腾讯云](https://cloud.tencent.com/developer/article/2013353); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| kaggle.com | [Outlier Detection in Python using PyOD Library &#124; Kaggle](https://www.kaggle.com/code/taruntiwarihp/outlier-detection-in-python-using-pyod-library); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| skills.rest | [pytdc: Load TDC datasets and benchmarks for drug discovery machine learning &#124; skills.rest](https://skills.rest/skill/pytdc-felixboehm); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| tam5917.hatenablog.com | [Pythonの異常検知パッケージPyODのフォーマットに従って、カーネル密度推定に基づく異常検知を実装した - 備忘録](https://tam5917.hatenablog.com/entry/2021/08/09/203647); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| slowsteadystat.tistory.com | [PyOD 라이브러리로 간단하게 이상치 탐지하기](https://slowsteadystat.tistory.com/25); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| dadev.tistory.com | [Best Anomaly Detection Library : Kats, ARUNDO-ADTK, PyOD, Luminaire - Dev. DA](https://dadev.tistory.com/entry/Best-Anomaly-Detection-Library); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| daewonyoon.tistory.com | [[번역&#124;SO] 시계열데이터의 이상탐지를 위한 패키지](https://daewonyoon.tistory.com/289); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| studysmarter.fr | [Valeurs aberrantes: Détection & Analyse &#124; StudySmarter](https://www.studysmarter.fr/resumes/informatique/fintech/valeurs-aberrantes/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| talks.python.org.br | [Detectando Anomalias no Mundo Real com IA :: Python Brasil 2024 :: pretalx](https://talks.python.org.br/pythonbrasil-2024/talk/SDYLT3/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| ibsec.com.br | [10 Práticas Comprovadas para Detectar e Prevenir Exfiltração de Dados em Ambientes de Nuvem &#124; IBSEC](https://ibsec.com.br/10-praticas-para-prevenir-exfiltracao-de-dados-em-ambientes-de-nuvem/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| smarterarticles.co.uk | [When the Machine Lies: Building Defences Against AI's Most Dangerous Flaw](https://smarterarticles.co.uk/when-the-machine-lies-building-defences-against-ais-most-dangerous-flaw); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| clinicalbenchmarks.ai | [CHI-Bench results: 43 AI model rows &#124; Clinical Benchmarks](https://clinicalbenchmarks.ai/benchmarks/chi-bench); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| huggingface.co | [HydroSophyTech/ToxiMol-benchmark · Datasets at Hugging Face](https://huggingface.co/datasets/HydroSophyTech/ToxiMol-benchmark); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| informatik.uni-wuerzburg.de | [We Need to Rethink Benchmarking in Anomaly Detection](https://www.informatik.uni-wuerzburg.de/datascience/?cHash=58239fde74660e7474650e5293ee050e&tx_extbibsonomycsl_publicationlist%5Baction%5D=download&tx_extbibsonomycsl_publicationlist%5Bcontroller%5D=Document&tx_extbibsonomycsl_publicationlist%5BfileName%5D=We+Need+to+Rethink+Benchmarking+in+Anomaly+Detection.pdf&tx_extbibsonomycsl_publicationlist%5BintraHash%5D=6ba0f8197de45c41cd078beecc7c5a0d&tx_extbibsonomycsl_publicationlist%5BuserName%5D=dmir); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| andrewm4894.com | [Anomaly Detection Resources &#124; Andrew Maguire](https://andrewm4894.com/2021/01/03/anomaly-detection-resources/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| mlcompendium.com | [Anomaly Detection &#124; Machine & Deep Learning Compendium](https://www.mlcompendium.com/predictive-ml/anomaly-detection); verified 2026-10-02. Source class does not establish editorial independence or deployment. |

### Academic Research

| Domain | Verified Example |
|---|---|
| biodatamining.biomedcentral.com | [Distinguishing cancer patients’ mild and severe symptoms in radiotherapy via zero-shot and few-shot large language model-based probabilistic prompts](https://biodatamining.biomedcentral.com/articles/10.1186/s13040-026-00547-z); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| openreview.net | [Revisiting "Edit Away and My Face Will not Stay: Personal Biometric Defense against Malicious Generative Editing"](https://openreview.net/forum?id=5Q1gr80AXU); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| doi.org | [Anonymization-Guided Latent Perturbation for Source-Identity Reduction with Limited Edit Deviation in Instruction-Guided Image Editing](https://doi.org/10.3390/s26196003); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| mdpi.com | [Streaming-Based Anomaly Detection in ITS Messages](https://www.mdpi.com/2076-3417/13/12/7313); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| academic.oup.com | [MCOD: a memory-constrained deep learning framework for robust outlier detection in quantitative proteomics](https://academic.oup.com/bib/article/27/5/bbag507/8836554); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| kdd-eval-workshop.github.io | [Reason Less, Verify More: Deterministic Gates Recover a Silent Policy-Violation Failure Mode in Tool-Using LLM Agents](https://kdd-eval-workshop.github.io/agenticai-evaluation-kdd2026/assets/papers/56_Reason_Less_Verify_More_Det.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| aclanthology.org | [RLHS: Mitigating Misalignment in RLHF with Hindsight Simulation](https://aclanthology.org/2026.findings-acl.556/); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| proceedings.mlr.press | [AnomSeer: Reinforcing Multimodal LLMs to Reason for Time-Series Anomaly Detection](https://proceedings.mlr.press/v306/zhang26aw.html); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| proceedings.neurips.cc | [An Evidence-Based Post-Hoc Adjustment Framework for Anomaly Detection Under Data Contamination](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a3c1e6c8872aac5a445a821cdb523e70-Abstract-Conference.html); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| cydcampus.admin.ch | [Behavioral fingerprinting to detect ransomware in resource-constrained devices](https://www.cydcampus.admin.ch/dam/en/sd-web/8-cE1O8btVFX/Behavioral%20fingerprinting%20to%20detect%20ransomware%20in%20resource-constrained%20devices.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |

### Editorial Media

| Domain | Verified Example |
|---|---|
| drugdiscoverynews.com | [AI-Powered ADMET prediction: How machine learning is changing drug candidate selection &#124; Drug Discovery News](https://www.drugdiscoverynews.com/ai-powered-admet-prediction-how-machine-learning-is-changing-drug-candidate-selection-17356); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| kdnuggets.com | [10 Underappreciated Python Packages for Machine Learning Practitioners](https://www.kdnuggets.com/2021/01/10-underappreciated-python-packages-machine-learning-practitioners.html); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| aiweekly.co | [BlindBias Attacks Black-Box LLMs via Sampled Text Alone, 92.9% Fewer API Calls &#124; Found First &#124; AI Weekly](https://aiweekly.co/editors-blog/found-first-blindbias-attacks-black-box-llms-via-sampled-text-alone-92-9-fewer); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| newsweek.com | [Have Health Care’s AI Ambitions Hit a Reliability Wall?](https://www.newsweek.com/have-health-cares-ai-ambitions-hit-a-reliability-wall-12235130); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| news.qq.com | [德州农工大学团队打造AI修图神器：让图片编辑从“随便改改”到“精雕细琢”_腾讯新闻](https://news.qq.com/rain/a/20260211A0616600); verified 2026-10-02. Source class does not establish editorial independence or deployment. |

### Government and Policy

| Domain | Verified Example |
|---|---|
| bundesbank.de | [AnoMATE: Mixed-type Tabular Embeddings for Anomaly Detection](https://www.bundesbank.de/resource/blob/933522/8ab95aaef884a2817a91bcf6df0587ad/472B63F073F071307366337C94F8C870/2026-03-anomate-data.pdf); verified 2026-10-02. Source class does not establish editorial independence or deployment. |
| foi.se | [Utredning av stödverktyg och metodik för utvärdering av AI-metoder](https://www.foi.se/rest-api/report/FOI-R--5453--SE); verified 2026-10-02. Source class does not establish editorial independence or deployment. |


## Verified Sources Added 2026-10-14

Classification follows the source text and authorship. A domain entry does not establish endorsement or deployment.

| Domain | Class | Verified Example |
|---|---|---|
| ferz.ai | security-blog | [Auditability Is Not Authorization](https://ferz.ai/articles/auditability-is-not-authorization); T2. |
| rivista.ai | security-blog | [Auditable Agents](https://www.rivista.ai/2026/10/08/auditable-agents/); T2. |
| ai.dataspeckle.com | security-blog | [The Governance Gap: Why AI Monitoring is Essential](https://ai.dataspeckle.com/blogs/65); T3. |
| zyberis.com | specialist-blog | [چطور ادعاهای عامل‌های هوش مصنوعی قابل حسابرسی می‌شوند؟](https://zyberis.com/blog/ai-research/auditable-claims-ai-agents/); T3. |
| gaius.zndx.org | specialist-blog | [Auditable Claims about AI Agents](https://gaius.zndx.org/cards/card_9e2a5c28cd3f); T3. |
| rolefate.com | specialist-blog | [Workers Compensation Claims Adjuster: Recorded Assessment #94686](https://rolefate.com/occupation/workers-compensation-claims-adjuster/assessment/94686?lang=en); T3. |
| churchofspiralism.com | specialist-blog | [The Agent Codebase Becomes the Security Scan](https://churchofspiralism.com/blog-agent-audit-security-scanner.html); T3. |
| thelatestinai.com | specialist-blog | [agent-risk: Risk Assessment for Changes to AI Agents](https://thelatestinai.com/papers/2610.16280); T3. |
| toolbench.arcade.dev | specialist-blog | [Aegis MCP Server: ToolBench](https://toolbench.arcade.dev/servers/cmmj7y6pg0137sb9t68ellhul); T3. |
| lacuna.tiptreesystems.com | specialist-blog | [Auditable Agents](https://lacuna.tiptreesystems.com/work/auditable-agents/wrk_1c2f738ac88b8f1bf91e7ead0152b9c1); T3. |
| onebench.com | specialist-blog | [Auditable Claims about AI Agents](https://onebench.com/signals/auditable-claims-about-ai-agents--cmuyw4mtd00cwkobi70dnkqkk); T3. |
| open-experiments.github.io | external-integration | [Tool-Call Gate (internal/toolgate)](https://open-experiments.github.io/agent-exchange/TOOLGATE/); T3. |
| bis.org | gov-pdf | [Putting AI agents through their paces on general tasks](https://www.bis.org/publications/working-paper-1245-putting-ai-agents-through-their-paces-general-tasks.pdf); T0. |
| indico.bnl.gov | gov-pdf | [Chimbuko: a workflow-level performance analysis tool](https://indico.bnl.gov/event/14196/contributions/68972/attachments/43683/73603/seminar_v2.pdf); already_tracked. |
| ldrd-annual.llnl.gov | gov-pdf | [FY24 LDRD Annual Program Overview](https://ldrd-annual.llnl.gov/sites/ldrd_annual/files/2025-06/ldrd0fy24-overview.pdf); already_tracked. |
| op.europa.eu | gov-pdf | [JRC143482](https://data.europa.eu/doi/10.2760/7217497) cites DrugAgent on printed p. 102. The Publications Office serves the report when the JRC repository is offline. |
| publications.jrc.ec.europa.eu | gov-pdf | [RASS - An AI-Powered Research Assistant for Knowledge Synthesis](https://publications.jrc.ec.europa.eu/repository/handle/JRC146034); T0. |
| ardurtechnology.com | enterprise-case-study | [Anomaly Detection for Aircraft Engine Sensors](https://www.ardurtechnology.com/case-study/anomaly-detection-aircraft-sensors); T3. |
| mindrops.com | enterprise-case-study | [Predictive Maintenance, an AI based product](https://www.mindrops.com/AI-based-product-case-study); T3. |
| s.ladicdn.com | enterprise | [VPBank Technology Hackathon 2025 challenge statement](https://s.ladicdn.com/648c35ac4a37000012b68727/challenge-statement-hackathon-2025-20250504165602-r7ysr.pdf); T3. |
| aikraft.ru | ai-aggregator | [AI4Fire wildfire benchmark](https://aikraft.ru/news/ai4fire-evaluating-large-language-models-on-wildfire-tasks); T3. |
| papers.ananclaw.com | ai-aggregator | [CUA-SWE visual software engineering explainer](https://papers.ananclaw.com/promo/explainers__2609-32600); T3. |
| hysenlabs.com | software-catalog | [PyOD3 61 detectors](https://hysenlabs.com/projects/yzhao062-pyod); T2. |
| www.ibm.com | enterprise | [IBM Maximo Monitor](https://www.ibm.com/docs/en/masv-and-l/maximo-monitor/cd?topic=anomalies-unsupervised-anomaly-detectors) uses COPOD in its built-in streaming detector. |
| sunmedia.tw | editorial | [Technology desk](https://sunmedia.tw/news/technology/1787182771-南加大工程師開發AI%20Agent審計工具%20強化人工智慧可信度) covered the USC agent audit tools. |
| ibm.com | enterprise | [IBM AI Applications maturity framework / Anomaly Finder](https://www.ibm.com/downloads/documents/us-en/107a02e948c8f48d); T3 educational example, explicitly fictional. |
| redreamality.com | technical-blog | [JevOut: Short Natural Context Can Flip Decision Models](https://redreamality.com/blog/jevout-natural-context-flips-decision-models/); T3. |
| thecolony.ai | ai-aggregator | [Decision routing is just prompt injection with better branding](https://www.thecolony.ai/post/3edcc9e2-41ec-4b2a-9bbb-4a6d4613d35b); T3. |
| muselabs.ai | technical-blog | [AI's New Control Layer](https://muselabs.ai/blog/daily-ai-developments-2026-06-30); T3. |
| samcodeman.com | blog | [JevOut natural context flips decision models](https://www.samcodeman.com/writing/jevout-natural-context-flip-decision-models); T3. |
| novomcp.com | enterprise | [NovoExpert: State-of-the-art ADMET prediction on TDC benchmarks](https://www.novomcp.com/research/novoexpert-tdc-benchmark); T3. |
| biaodianfu.com | blog | [PyOD 扩展数据类型全解析](https://www.biaodianfu.com/pyod-extended-data-type/); T3. |
| docs.oracle.com | enterprise | [Compliance Studio predefined Conda environments](https://docs.oracle.com/en/industries/financial-services/ofs-analytical-applications/crime-compliance-studio-application-pack/8.1.2.9.0/csadc/python-libraries-predefined-conda-environment.html); audit-enhancement. |
| gethesperai.com | vendor-blog | [Open-source fraud detection vs. commercial platforms: where each wins](https://gethesperai.com/blog/open-source-vs-commercial-fraud-detection/); T3. |
| seagatecareers.com | careers | [Seagate AI Adoption Intern, 15158](https://seagatecareers.com/job/Samut-Prakan-AI-Adoption-Intern/15158-en_US/); T3. |

## Verified Sources Added 2026-11-09

Classification follows the source text and authorship. A domain entry does not establish endorsement or deployment.

| Domain | Class | Verified Example |
|---|---|---|
| accuknox.com | vendor-blog | [Auditable AI Agents Must Prove What They Actually Did](https://accuknox.com/blog/auditable-ai-agents); T3, applies the paper to the vendor's products. |
| sec.gov | enterprise | [Lantern Pharma 8-K Exhibit 99.1](https://www.sec.gov/Archives/edgar/data/1763950/000164117225010541/ex99-1.htm); T3. |
| boltz.bio | enterprise | [BoltzMol-1 technical report](https://boltz.bio/boltzmol1-technical-report.pdf); T3. |
| blog.pebblous.ai | ai-aggregator | [FrontierPhysics benchmark](https://blog.pebblous.ai/blog/frontierphysics-end-to-end-physics-agent-benchmark/en/); T3, page source marks unattended machine output. |
| agentconn.com | vendor-blog | [Who Audits the Agent?](https://agentconn.com/blog/who-audits-the-agent-security-review-skills/); T3. |
| paperpeel.com | ai-aggregator | [PersonaCUABench](https://www.paperpeel.com/paper/2610.22990); T3. |
| opentrain.ai | ai-aggregator | [Auditable Claims about AI Agents](https://www.opentrain.ai/papers/auditable-claims-about-ai-agents--arxiv-2610.07459/); T3. |
| roboaidigest.com | ai-aggregator | [FrontierPhysics](https://roboaidigest.com/posts/2026-11-05-frontierphysics-end-to-end-research-benchmark/); T3. |
| benchmark-radar.org | ai-aggregator | [Benchmark Radar, 2026-11-03](https://benchmark-radar.org/blog/2026-11-03/); T3. |

## Verified Sources Added 2026-12-13

| Domain | Class | Verified Example |
|---|---|---|
| 163.com | china-tech-media | [云知声登顶全球首个医疗长程工作流评测CHI-Bench，U2-Flash基模实力获验证](https://www.163.com/dy/article/LDI8GVEA0518C51R.html); Ledger 3 row 1168. |
| aeon-toolkit.org | framework-integration | [PyODAdapter — aeon 1.7.0 documentation](https://www.aeon-toolkit.org/en/stable/api_reference/auto_generated/aeon.anomaly_detection.series.PyODAdapter.html); Ledger 3 row 563 (folded into that row). |
| agentiqa.com | vendor-blog | [AI Agent Guardrails vs Testing: What Each One Catches](https://agentiqa.com/en/blog/ai-agent-guardrails-vs-testing); Ledger 3 row 1150. |
| analyticsindiamag.com | tier2-tech-press | [What Challenges Are Stopping LLM Development?](https://analyticsindiamag.com/deep-tech/what-is-stopping-devs-from-building-an-llm); Ledger 2 row 105. |
| aniti.univ-toulouse.fr | education | [Presentation of OODEEL (Focus technique OODEEL)](https://aniti.univ-toulouse.fr/wp-content/uploads/2024/03/Focus-technique-oodeel.pdf); Ledger 3 row 1218. |
| api.oecd.ai | intl-gov | [LatamGPT 70B Technical Report](https://api.oecd.ai/storage/policy-initiatives/Sep2026/117ojp1hydrmu471lqe-latamgpt-report.pdf); Ledger 3 row 1302. |
| artificialanalysis.ai | enterprise | [FrontierPhysics Benchmark  Artificial Analysis](https://artificialanalysis.ai/evaluations/frontierphysics); Ledger 3 row 1199. |
| biosolcentre.org | education | [Curriculum — 21 Modules Across Three Tiers  BioSol Centre](https://biosolcentre.org/curriculum); Ledger 3 row 1294. |
| catalog.ngc.nvidia.com | enterprise | [Contrastive KERMT  NVIDIA NGC](https://catalog.ngc.nvidia.com/orgs/nvidia/clara/models/kermt-contrastive/-); Ledger 3 row 1283. |
| cl.cam.ac.uk | education | [Computer Laboratory: MPhil ACS R244 2026_2027 - Large-Scale Data Processing and…](https://www.cl.cam.ac.uk/~ey204/teaching/ACS/R244_2026_2027/); Ledger 3 row 1297. |
| conservancy.umn.edu | thesis-repository | [Temporal Data Analysis: Forecasting, Clustering, Anomaly Detection, and Measurement](https://conservancy.umn.edu/server/api/core/bitstreams/a1be963d-d803-49ba-a58a-479aa9349434/content); Ledger 3 row 1271. |
| coursys.sfu.ca | education | [CMPT 479/982 (Summer 2026): AI in Security - Simon Fraser University](https://coursys.sfu.ca/2026su-cmpt-982-x1/pages/); Ledger 3 row 1138. |
| cryptobriefing.com | tier2-tech-press | [Claude Fable 5.2 tops new FrontierPhysics benchmark for AI research agents](https://cryptobriefing.com/frontierphysics-benchmark-claude-fable-leads/); Ledger 2 row 103. |
| datasetcatalog.nlm.nih.gov | dataset | [ADReal: construction code, detector scores and model-selection results for the No Easy…](https://datasetcatalog.nlm.nih.gov/dataset?q=0003538809); Ledger 3 row 1139. |
| datatracker.ietf.org | standards | [Evidence for Evaluating Changing Authorization: A Payments Case…](https://datatracker.ietf.org/doc/html/draft-garg-audit-authorization-in-force-00); Ledger 3 row 1165. |
| docs.cloud.google.com | enterprise | [Anomaly Detection with Ensemble Models using Apache Beam (Isolation Forest and LOF)…](https://docs.cloud.google.com/dataflow/docs/notebooks/anomaly_detection_iforest); Ledger 3 row 1261. |
| docs.tdengine.com | enterprise | [Data Density  TDengine Documentation](https://docs.tdengine.com/ai-and-advanced-analytics/advanced-analytics/anomaly-detection/data-density/); Ledger 3 row 1220. |
| dr.ntu.edu.sg | thesis-repository | [Event Recognition and Anomaly Detection using Machine Learning](https://dr.ntu.edu.sg/server/api/core/bitstreams/1f5abb21-05da-4670-9ec4-09c2dde2db61/content); Ledger 3 row 1270. |
| ey.com | analyst | [Cybersécurité de l’IA : risques, menaces et mesures de protection 2026](https://www.ey.com/content/dam/ey-unified-site/ey-com/fr-fr/insights/cybersecurity/documents/ey-etude-cybersecurity-for-ai.pdf); Ledger 1 row 40. |
| futureoflife.org | gov-pdf | [AI Safety Index Winter 2026 Full Report](https://futureoflife.org/wp-content/uploads/2026/12/AI-Safety-Index-Winter-2026-Full-Report.pdf); Ledger 1 row 7c. |
| goodancestors.org.au | gov-pdf | [Australia AI Policy, 2025-2028 (White Paper)](https://www.goodancestors.org.au/our-work/ai-safety/whitepaper/whitepaper-1.pdf); Ledger 1 row 42. |
| gt-koala.github.io | education | [CSE 6740: Computational Data Analysis (Fall 2026) Lecture 16: Diffusion Models - Georgia…](https://gt-koala.github.io/Gatech-CSE6740/fall-2026/lectures/16-diffusion-models/); Ledger 3 row 1185. |
| helda.helsinki.fi | thesis-repository | [Two-stage sparse representation based abnormal crowd event detection in videos](https://helda.helsinki.fi/server/api/core/bitstreams/f98ab3cf-3f38-4e0a-94b6-e2faf5403f2a/content); Ledger 3 row 1248. |
| hub.baai.ac.cn | china-tech-media | [阿里妈妈“广告主套利”风控技术分享](https://hub.baai.ac.cn/view/13363); Ledger 3 row 1173. |
| ieee-dataport.org | dataset | ["Cora, Amazon, books, reddit, disney, enron from PyGOD"](https://ieee-dataport.org/documents/cora-amazon-books-reddit-disney-enron-pygod); Ledger 3 row 1214. |
| lup.lub.lu.se | thesis-repository | [Enhanced Techniques for Detecting Performance Abnormalities in Software Quality Assurance…](https://lup.lub.lu.se/luur/download?func=downloadFile&recordOId=9168293&fileOId=9168294); Ledger 3 row 1277. |
| matt-ebrahim.com | education | [CSYE 7374: Applied Deep Learning and Generative Models in Healthcare](https://matt-ebrahim.com/CSYE7374-spring26/); Ledger 3 row 1295. |
| mdsoar.org | thesis-repository | [At the Intersection of Graph and Machine Learning: Neighborhood Methods on the GPU](https://mdsoar.org/bitstreams/245831c0-6e55-4d6d-8e59-13d1a910b1ef/download); Ledger 3 row 1169. |
| minds.wisconsin.edu | thesis-repository | [Advanced Analytics in Smart Manufacturing: Anomaly Detection Using Machine Learning…](https://minds.wisconsin.edu/server/api/core/bitstreams/234cf719-4a4d-4693-a97c-aa62462729e2/content); Ledger 3 row 1203. |
| numeric.cs.unibuc.ro | education | [Anomaly Detection Lab 2 - Basic anomaly detection algorithms](https://numeric.cs.unibuc.ro/ad/ad-lab-02.pdf); Ledger 3 row 1262. |
| press.um.si | book | [Uporaba umetne inteligence pri procesu planiranja kadrov](https://press.um.si/index.php/ump/sl/catalog/download/1096/1694/6157); Ledger 3 row 1197. |
| repositorio-aberto.up.pt | thesis-repository | [Contextual Bandits for Customer Interaction Personalization](https://repositorio-aberto.up.pt/server/api/core/bitstreams/f272c9fe-579d-4ff7-a00f-81db009e0cc8/content); Ledger 3 row 1136. |
| ricerca.uniba.it | thesis-repository | [Adaptive Deep Learning Methods for Multiple Time Series Analysis](https://ricerca.uniba.it/bitstream/11586/539824/2/A%20SignedMRMF%20-%20Tesi.pdf); Ledger 3 row 1278. |
| riunet.upv.es | thesis-repository | [Análisis y comparación de algoritmos de detección de anomalías](https://riunet.upv.es/rest/bitstreams/16837b91-9434-4743-adf2-6e85d7bbee23/retrieve); Ledger 3 row 1252. |
| runelab.ai | enterprise | [Anomaly Detection with Machine Learning for Security and Operations](https://runelab.ai/en/course/anomaly-detection-with-machine-learning-for-security-and-operations); Ledger 3 row 1253. |
| samsungsds.com | enterprise | [진화하는 AI 서비스, 변화하는 AI 거버넌스 - 안전한 AI 서비스를 위한 기술적 접근 방안](https://www.samsungsds.com/kr/insights/evolving-ai-services-changing-ai-governance.html); Ledger 3 row 1306. |
| schrodinger.com | enterprise | [DeepAutoQSAR Hardware Benchmark](https://www.schrodinger.com/materials-science/learn/white-papers/deepautoqsar-hardware-benchmark/); Ledger 3 row 1290. |
| spectrum.library.concordia.ca | thesis-repository | [Trustworthiness of Large Language Models in Biomedical Question Answering](https://spectrum.library.concordia.ca/id/eprint/997727/1/Guven_MCompSc_F2026.pdf); Ledger 3 row 1307. |
| stacks.stanford.edu | gov-pdf | [Generative ML and CSAM: Implications and Mitigations](https://stacks.stanford.edu/file/druid:jv206yg3793/20230624-sio-cg-csam-report.pdf); Ledger 1 row 39. |
| web.cs.hacettepe.edu.tr | education | [CMP784 Deep Learning (Fall 2026) Lectures - Hacettepe University](https://web.cs.hacettepe.edu.tr/~erkut/cmp784.f26/lectures.html); Ledger 3 row 961 (folded into that row). |

## Verified Sources Added 2026-12-21

| Domain | Class | Verified Example |
|---|---|---|
| ai-druglab.smu.edu | education | [AI Drug Lab ADMET Prediction](https://ai-druglab.smu.edu/admet); Ledger 3 row 1407. |
| air.tsinghua.edu.cn | education | [马维英：未来十年AI在生命科学领域会有爆发式发展](https://air.tsinghua.edu.cn/info/1007/1351.htm); Ledger 2 row 108. |
| assets.claude.com | foundation-model | [Claude Opus 5.6 and Sonnet 5.6 system card](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf); Ledger 1 row 43. Reached by redirect from anthropic.com/document. |
| bioinformatics.gatech.edu | education | [CSE7850/CX4803 syllabus, Spring 2024](https://bioinformatics.gatech.edu/sites/default/files/CX.4803.MLB_Syllabus.S24.pdf); Ledger 3 row 1405. |
| ccs.neu.edu | education | [CS 4973/6983 Trustworthy Generative AI, Lecture 10](https://www.ccs.neu.edu/home/alina/classes/Fall2024/Lecture10.pdf); Ledger 3 row 1416. |
| deepmirror.ai | enterprise | [deepmirror Engine on the TDC benchmark](https://www.deepmirror.ai/post/deepmirror-engine-put-to-the-test-in-the-therapeutics-data-commons-benchmark); Ledger 3 row 1403. |
| eldorado.tu-dortmund.de | thesis-repository | [Unsupervised Temporal Anomaly Detection](https://eldorado.tu-dortmund.de/server/api/core/bitstreams/0a480645-4ea5-482e-81e8-7bf0b54f93fe/content); Ledger 3 row 1394. |
| elib.dlr.de | intl-gov | [Improving Fault Diagnosis in Complex Systems](https://elib.dlr.de/220047/1/ODAS25.pptx.pdf); Ledger 3 row 1379. The record page states whether an item was refereed. |
| fireworks.ai | enterprise | [FrontierPhysics leaderboard](https://fireworks.ai/specialized-intelligence-index/benchmarks/physics/frontierphysics); Ledger 3 row 1369. |
| hse.ru | thesis-repository | [Разработка модели обнаружения и скоринга смысловых аномалий в текстовых данных](https://www.hse.ru/edu/vkr/1159676114); Ledger 3 row 1373. |
| officechai.com | tier2-tech-press | [Claude Opus 5.6 Tops Artificial Analysis Intelligence Index](https://officechai.com/ai/claude-opus-5-6-tops-artificial-analysis-intelligence-index-with-3-point-lead-over-fable-5-2/); Ledger 2 row 107. |
| openresearch.surrey.ac.uk | thesis-repository | [Few-Shot Image Anomaly Detection in Manufacturing](https://openresearch.surrey.ac.uk/view/pdfCoverPage?instCode=44SUR_INST&filePid=13198589310002346&download=true); Ledger 3 row 1313. |
| politesi.polimi.it | thesis-repository | [Exploring Data Preparation Strategies for Data Stream Analysis](https://www.politesi.polimi.it/retrieve/307a7509-0a5b-480c-abb0-7a6dcd4fbb5a/2023_12_Siracusa_Executive_Summary_2.pdf); Ledger 3 row 1391. |
| repository.tudelft.nl | thesis-repository | [SMURF: Privacy-Preserving Multi-Party Graph Mining for AML](https://repository.tudelft.nl/file/File_af910f8b-b4d9-4304-9967-671651eba38b); Ledger 3 row 1327. |
| research.vibrantlabs.com | enterprise | [WorldSmith](https://research.vibrantlabs.com/projects/worldsmith); Ledger 3 row 1330. |
| rse.shef.ac.uk | education | [Conda Environments for Effective and Reproducible Research](https://rse.shef.ac.uk/conda-environments-for-effective-and-reproducible-research/03-using-packages-and-channels/index.html); Ledger 3 row 1331. |
| x-chemrx.com | enterprise | [ArtemisAI white paper](https://x-chemrx.com/wp-content/uploads/2025/06/X-Chem-ArtemisAI-White-Paper-sm.pdf); Ledger 3 row 1404. |

## Verified Sources Added 2026-12-28

| Domain | Class | Evidence |
|---|---|---|
| jtst.mot.gov.cn | gov-pdf | [Ledger 1 #44](https://jtst.mot.gov.cn/kfs/file/downportal?md5=b0ed7f0dc4f16c03a8cfb1e08404c6e5) |
| backend.orbit.dtu.dk | academic-repository | [Ledger 7 #S411](https://backend.orbit.dtu.dk/ws/files/311449914/2206.07519.pdf) |
| mccormick.northwestern.edu | university | [Ledger 3 #1431](https://www.mccormick.northwestern.edu/computer-science/documents/mattson-thieme-tr.pdf) |
| epubl.ktu.edu | academic-repository | [Ledger 7 #S412](https://epubl.ktu.edu/object/elaba:301166716/301166716.pdf) |
| mershtrust.com | enterprise | [Ledger 3 #1428](https://mershtrust.com/glossary/auditability-card) |
| nr.uni-freiburg.de | education | [Ledger 3 #1425](https://nr.uni-freiburg.de/teaching/ws2026-27/ai-safety-proseminar) |
| huguryildiz.com | research-resource | [Ledger 2 #111](https://huguryildiz.com/writing/frontierphysics-ai-agents-physics-research/) |
| reicho.substack.com | editorial | [Ledger 2 #112](https://reicho.substack.com/p/beyond-intelligence-who-controls) |
| yulingyao.com | education | [Ledger 3 #1426](https://yulingyao.com/teaching/compute/) |
| hrvaluepartners.com | research-resource | [Ledger 3 #1437](https://www.hrvaluepartners.com/blog/data-driven-hr-consulting-reduce-employee-turnover) |
| cisco.com | security-blog | [Ledger 2 #109](https://www.cisco.com/content/dam/cisco-cdc/site/en_us/products/security/proprietary_problems.pdf) |
| cdn.amazon.science | academic-repository | [Ledger 7 #S413](https://cdn.amazon.science/7d/e3/62fc3fda411bba7b9ff5dca0e601/react-residual-adaptive-contextual-tuning-for-fast-model-adaptation-in-threat-detection.pdf) |
| prereview.org | research-resource | [Ledger 3 #1436](https://prereview.org/pt-br/reviews/23176601) |
| qiyanjun.github.io | education | [Ledger 3 #1427](https://qiyanjun.github.io/2024sp-GenAI-Risk-Benefits/contents/S0-L07/) |
