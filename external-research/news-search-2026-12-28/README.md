# Impact Search, December 28, 2026

Two T0 documents and two T1 documents were new to the [audit](../../news-coverage-audit.md). Each was available before this week. The date here records when we verified it.

| Tier | Primary evidence | What the source establishes |
|---|---|---|
| T0 | [China’s Ministry of Transport, Table D.6, row 2](https://jtst.mot.gov.cn/kfs/file/downportal?md5=b0ed7f0dc4f16c03a8cfb1e08404c6e5#page=28) | A consultation draft recommends PyOD for detecting possible data poisoning. Deployment and adoption of a final standard remain unverified. |
| T0 | [European Commission, JRC143482, printed p. 102](https://data.europa.eu/doi/10.2760/7217497) | The 2025 science policy report cites DrugAgent by title and arXiv ID. The [follow-up](followup/README.md) recovered the PDF through the EU Publications Office. |
| T1 | [Ai2, Olmo 3, Tables 52–55](https://arxiv.org/pdf/2512.13961v2#page=115) | Ai2 reports scores for four models on the 400-prompt TrustLLM JailbreakTrigger subset. The report differs from the earlier Tülu 3 results. |
| T1 | [Cisco, Proprietary Problems, p. 5](https://www.cisco.com/content/dam/cisco-cdc/site/en_us/products/security/proprietary_problems.pdf#page=5) | Cisco’s security researchers discuss the limits of single-turn tests. We classify the original study as institutional research. It offers no evidence of running TrustLLM. SC World covered this work separately. |

[UVA](https://qiyanjun.github.io/2024sp-GenAI-Risk-Benefits/contents/S0-L07/) required TrustLLM, [Freiburg](https://nr.uni-freiburg.de/teaching/ws2026-27/ai-safety-proseminar) assigned Agent Safety Is Action Alignment as a counterpoint and [UT Austin](https://yulingyao.com/teaching/compute/) listed the diffusion survey. [MershTrust](https://mershtrust.com/docs/auditability) documents a five-dimension auditability card and a worked example with CatchBench results. [POSTECH](https://patents.google.com/patent/KR102991035B1/en) names PyOD in the patent description. The application and grant count once.

[IBM Maximo Monitor](https://www.ibm.com/docs/en/masv-and-l/maximo-monitor/cd?topic=anomalies-unsupervised-anomaly-detectors) uses COPOD to score streaming time series. The [browser follow-up](followup/README.md) also added one technology article and four research papers.

## Coverage

- [Recruitment](jobs/README.md). Employer feeds, team filters and browser checks covered 22,855 descriptions across all employers. No new qualifying job ad emerged.
- [Model cards](models/scope.md) and [additional publishers](models/expansion/scope.md). The four priority indexes included 24 Anthropic entries, 41 OpenAI entries, 68 DeepMind entries and 10 Google Health entry points. Across both passes 872 of 929 URLs yielded readable material in scope. The Claude 5.6 mention of FrontierPhysics was already recorded. No new T0 card emerged.
- [Government documents](reports/scope.md). The targeted CRS screen covered 110 versions across 61 report families. NIST and OSTI yielded 75 and 194 PDFs. The 379 records had 359 distinct hashes. [Additional policy and research sources](reports/expansion/scope.md) included Ai2 and Cisco. Sandia’s XGBOD results and the 2026 International AI Safety Report’s discussion of TrustLLM strengthen existing entries.
- [Discovery](discovery.jsonl) and [decisions](candidates.jsonl). Of 438 records after follow-up, 179 matched earlier evidence, 34 received ledger rows, 17 lacked full text, 10 covered the topic only, 3 were verified negatives and 195 were excluded. See [identity matches](duplicate-identities.tsv) and [source checks](source-checks.tsv). Ledgers overlap.
- [Search log](queries.jsonl). The 4,767 entries include queries, feed probes and document checks. The [136 standing searches](focus.tsv) and [184 work targets](works.tsv) each had a completed search. The work inventory covers 160 publication records, 23 tools and AuditTraceBench. The [dispatch log](dispatch.tsv) separates completed reports from failed attempts. We used Claude CLI web search for [independent discovery](claude-t1-2026-12.md) with the [research brief](deep-research.md). A separate T0 search timed out after 45 minutes. We excluded that attempt and ran a [narrower government search](claude-gov-2026-12.md).
- [Unresolved redirects](unresolved-leads.jsonl). 258 redirect links failed. These are leads, some duplicated elsewhere. No source was promoted on a snippet alone. We excluded automatic digests and checked apparent author and project name matches.

Initial candidate records by search dimension were D1 (10), D10 (4), D2 (9), D2-careers (2), D3 (57), D4 (90), D5 (126), D6 (41), D7 (29), D8 (66).

Initial candidate records by source class were research-resource (151), academic-repository (82), gov-pdf (51), editorial (41), patent (28), foundation-model (17), github-dependents (16), tier1-tech-press (15), education (13), enterprise (9), research-institute (3), course-training (2), analyst (1), eu-research-project (1), university (1), personal-blog (1), dataset (1), security-blog (1).

## Browser Follow-Up

Direct retries recovered 15 OSTI PDFs and the [EEG study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13862153/). Two unrelated Zhao references and a background mention of LSCP added no methods use. The corrected NIST agent identity post named none of the tracked works. The original queue contained 167 pending downloads, 31 Google searches and 17 site scopes.

The [follow-up report](followup/README.md) describes what we recovered. The [open items](followup/remaining.tsv) keep the IDs from the [original handoff](CUA-HANDOFF.md). See the [intake log](documents-scanned.tsv) for the sources, including explicit refusals and duplicate records. The [source checks](source-checks.tsv) include the initial award verification under site0 through site23.
