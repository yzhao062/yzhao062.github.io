# Browser Follow-Up, December 28–29, 2026

This pass added one T0 report, no T1 documents and no courses to the [December 28 search](../README.md). The full round now has two new T0 documents, two T1 documents and three courses. The [audit](../../../news-coverage-audit.md) records seven additional rows from this pass.

## New Evidence

| Ledger | Discovery | Evidence |
|---|---|---|
| 1 #46, T0 | G28, split ID search and EU Publications Office | The European Commission Joint Research Centre cites [DrugAgent](https://arxiv.org/abs/2411.15692) in [JRC143482](https://data.europa.eu/doi/10.2760/7217497), printed p. 102, PDF p. 105. The reference gives the full title and arXiv ID. More than one Liu paper could match the author-year references in the text. |
| 3 #1438, T3 | D159 and D184, IBM product manuals | [IBM Maximo Monitor](https://www.ibm.com/docs/en/masv-and-l/maximo-monitor/cd?topic=anomalies-unsupervised-anomaly-detectors) uses COPOD to score sliding windows of streaming data. Its [built-in function table](https://www.ibm.com/docs/en/masv-and-l/maximo-monitor/cd?topic=calculations-built-in-functions) lists the same function, COPODAnomalyScoreJava. Both English pages rendered in the browser. |
| 2 #113, T2 | D17, original technology desk article | Sun Media in Taiwan covers the USC agent auditing tools and names Yue Zhao in paragraph 2. PChome carried the same story. |
| 7 S419–S422 | D166, D160, D9 and G9 | Research teams used [TDC](https://doi.org/10.1038/s41467-026-79240-y), [PyOD](https://arxiv.org/pdf/2403.07321#page=4), [MultiOOD](https://doi.org/10.1007/978-3-032-37196-6_4) and [COPOD](https://arxiv.org/pdf/2111.01822#page=5). The last paper compares two planning methods that use COPOD. |

Brookhaven's Chimbuko slides confirm Ledger 1b G4. The [Caltrans contractor report](https://dot.ca.gov/-/media/dot-media/programs/research-innovation-system-information/documents/final-reports/task-id-4353-final-report-a11y.pdf#page=13) lists COPOD in a review table. Its reference 21 points to Sklar (1959). The report provides no test result for COPOD. A public comment submitted to the SEC already appears in Ledger 3 #1135. The χ-Bench competition rules confirm Ledger 4 #76. D13 reports the same experiment as Ledger 3 #1423. D10 remains anonymous.

## Recruiting

The four official sites yielded 786 descriptions in this pass. Some overlap the initial employer scan. We did not add them to its total. No description screened named a tracked tool as expected tooling.

| Site | Listing coverage | Descriptions checked |
|---|---|---:|
| [Tongyi](https://careers-tongyi.alibaba.com/off-campus/home?lang=zh) | The official link opened Token Foundry. Eight pages, 72 distinct positions. | 72 |
| [MiniMax](https://vrfi1sk8a0.jobs.feishu.cn/index/position/) | 21 pages, 210 positions including 12 previously checked. Legal internship 7696350107280722202 had empty responsibilities and requirements. | 209 |
| [Zhipu](https://app.mokahr.com/social-recruitment/zphz/148983#/jobs) | Five pages, 131 positions. Seven short cards opened to detail pages marked 暂无. | 124 |
| [ByteDance](https://jobs.bytedance.com/experienced/position?keywords=Seed) | 79 pages, 788 listings, 696 distinct IDs. We read every Seed-titled posting (280), 94 more for safety, evaluation and risk, and seven more for Doubao and Volcano Engine Ark. We checked only titles for the other 315. | 381 |

We matched visible text against project names and identifiers, including PyOD, PyGOD, COPOD, ECOD, ADBench, TrustLLM, Agent Audit, AEGIS and FORTIS. The [supplementary board checks](boards.tsv), [external listings](inventory.tsv) and [recruiting queries](queries.jsonl) are separate from these first-party checks.

## Source Coverage

The [numbered return log](../log.tsv) covers all 234 items in the [original handoff](../CUA-HANDOFF.md). Of 215 initially open items, 26 still have a not-run marker. The [remaining work](remaining.tsv) lists 16 document gaps, five site scopes and five Google queries. Explicit refusals and previously known records stay in the return log under skipped. A skipped item does not establish absence.

- Google reached G27 and stopped on a challenge at G28. G4 was already complete. [Alternative searches](route.tsv) covered G28–G32 and split their 42 identifiers by domain. This recovered the DrugAgent reference while the JRC publication index was under maintenance.
- NIST reached page 137. We recovered 17 additional documents from the catalogue screen. Some NIST and OSTI records still lack full text. Metadata and abstracts alone did not qualify. ROSA P and NOAA searches led to 37 full PDFs previously reviewed on December 21. AFIT refused 11 downloads. Calhoun had a TLS error and Congress.gov presented a bot check. GAO returned no results for the three site terms.
- Meta’s 160-page Muse Spark report and both McKinsey sources were checked through public text readers. These captures omit embedded link targets. The [Microsoft Research inventory](msr.tsv) covers 3,091 articles, posts, podcasts and stories. A separate query covered 2,278 news and award entries. EY France returned 252 distinct content cards across 26 pages. MIT Technology Review stopped at 12 cards. The [parallel searches](parallel-queries.jsonl) and [HTTP probes](searches.tsv) supplement these checks.
- The [document scan](../documents-scanned.tsv) records URLs, file names and matches. The local [file inventory](files.tsv) identifies 205 distinct captures by hash and name. The scanner read 204. We manually checked the short D37 PDF, which contains only a link to the Dioptra documentation. The scanner reflows text and HTML, so the audit gives the original page or section when available.
