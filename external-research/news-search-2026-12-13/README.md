# Full Coverage Search, December 13, 2026

This archive backs the 2026-12-13 round of `news-coverage-audit.md`. It was a full search weighted toward the agent-auditing line and its related lines, under the High-Value Evidence Only rule in `skills/news-search/SKILL.md`, with the audit as it stood after the 2026-11-27 refresh as the baseline. News-type surfaces were searched from 2026-11-15; academic citers, code, patents and theses at any date, suppressed against the record; and PDFs published or revised from 2026-09-15. The plan, including the changes made while the round ran, is in [PLAN.md](PLAN.md).

## Method

Discovery ran 46 Agy lanes and 9 Claude Workflow agents over every paper and tool, with the auditing line and its related lines weighted. Four works were added to the Standing Lane tables before the round: arXiv:2611.29290, arXiv:2611.26897, arXiv:2610.22668 and the OpenReview paper on auditing recursive self-improvement. The lanes logged 6,111 queries and the Claude agents ran 539 searches. The merged set holds 1,048 records over 848 documents, of which 246 records were already on file. It includes 23 items carried over from earlier rounds: six held US and WIPO patents, eight blocked pages, four citation leads, three November 27 holds and two leads for GRADE.

Verification ran 46 Agy units over 664 documents in four waves: the carryover, the auditing line and every Tier 0 or Tier 1 claim first, then Tier 2 and Tier 3, then patents with their Also Published As lists, then the rest. Eight Claude Workflow agents then tried to refute every Ledger 1, Ledger 2 and Ledger 6 keep and every Tier 0 or Tier 1 claim (63 records), plus a random sample of 20 of the 62 verified patents. Of those 83 records, 35 held, 44 changed ledger or status, 3 were refuted and 1 could not be re-read. The coordinator then checked the new Ledger 3 rows against existing rows from the same organizations and moved four preprints out of Ledger 7. A two-reviewer `/vet` pass (Codex and Agy) checked the written rows before commit.

## Findings Worth Surfacing

| Source | Verified Evidence | Ledger |
|---|---|---|
| [FLI AI Safety Index, Winter 2026](https://futureoflife.org/wp-content/uploads/2026/12/AI-Safety-Index-Winter-2026-Full-Report.pdf) | The fifth edition scores companies on TrustLLM, as every edition has; the 175-page report names it on PDF pp. 7, 12, 14 and 96 | Ledger 1 row 7c |
| [EY France, AI cybersecurity study](https://www.ey.com/content/dam/ey-unified-site/ey-com/fr-fr/insights/cybersecurity/documents/ey-etude-cybersecurity-for-ai.pdf) | Lists PyOD among the tools for detecting adversarial inputs and anomalous behavior (PDF pp. 21 and 22) | Ledger 1 row 40 |
| [Google MedGemma 2 model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card) | Cites TDC among the model's data sources | Ledger 1 row 41 |
| NOAA, Stanford Internet Observatory, Good Ancestors | A NOAA office note on machine-learning RTMA and a 2023 report on generative ML and CSAM cite the diffusion-models survey; an Australian AI policy white paper points deployers to TrustLLM | Ledger 1 rows 38, 39, 42 |
| [IETF draft-garg-audit-authorization-in-force-00](https://datatracker.ietf.org/doc/html/draft-garg-audit-authorization-in-force-00) | An individual Internet-Draft on evidence for changing authorizations builds its argument on Lemma 1 of Auditable Claims about AI Agents. It is an individual submission, not a working-group document | Ledger 3 row 1165 |
| 云知声 (Unisound) | A company article reports its U2-Flash model at the top of CHI-Bench | Ledger 3 row 1168 |
| 17 external papers on the agent-auditing and related lines | CHI-Bench (5, including HealthOpsBench, LingSante and InclusionMed), MemoHarness (3), Auditable Agents (2), Agent Audit (2), CatchBench (2, one a numeric comparison), FORTIS (a Peking University permission-control evaluation), GRADE (EDGAR) and the intervention-repair paper (1 each) | Ledger 6 rows A111 to A127 |
| Patents | 12 new inventions, including four Hartford Steam Boiler patents that cite DCSO, and the six November 17 holds cleared the family check, so the distinct-invention count moves from 233 to 251 | Ledger 3 |
| Peer-reviewed methods use | 48 articles run PyOD, COPOD, ECOD, ADBench, PyGOD, BOND, TDC and related tools in their methods | Ledger 7 |

## Corrections and Limits

The refute pass kept 3 of 23 Ledger 2 candidates. Twelve were self-media posts, aggregator copies or articles that name a work once, six were already on file, one rewrote a USC Viterbi feature, and one was a Stanford Online course feature, which belongs to a TrustLLM co-author institution. In Ledger 1 it moved the NVIDIA KERMT model card to Ledger 3, because NVIDIA is not on the foundation-model company list, and found the TxGemma card sentence already counted in row 8f. Of the 31 Ledger 6 candidates, 6 were already on file under other addresses, 6 cited a work only inside a grouped citation or never named it in prose, and 2 shared an author with the cited work. SkillSieve (row A111) counts at arXiv v1 only, because v2 and v3 drop the Agent Audit sentence.

The ICT Express survey by Dang et al. (DOI 10.1016/j.icte.2026.10.014) stays out: its reference list cites AEGIS, but ScienceDirect returned 403 and the body was not read. The identity index matches addresses, so it missed documents filed under another address (a journal's download and view pages, a Wayback copy, a GitHub LaTeX source of an arXiv paper). Refute agents caught three such cases in Ledger 6, and the coordinator's same-organization check caught 18 more in Ledger 3. The review before commit found four more in Ledger 3 and 13 in Ledger 7, where older rows print titles in a format the title check did not parse; it also removed S311, a November 17 duplicate of S95. It removed three self-citation or co-author rows (a TDC paper by two TDC authors, and two repositories an earlier round had archived as first-party), folded five second files of a repository, project or course into the row that holds it, and moved Ledger 3 row 1028 to Ledger 7 as S353, its PMLR version. Later review rounds folded eleven more copies, companion files and second versions into rows on file, moved a JSAI domestic-session paper from Ledger 7 to Ledger 3, and moved two peer-reviewed MDPI articles from Ledger 3 to Ledger 7. The Run History row reports net change: Ledger 3 adds 154 rows and loses row 1028 to Ledger 7, and Ledger 7 adds 48 rows and loses the duplicate S311.

The patent filter first left DCSO and outlier-model-selection works outside the detection basis; they are anomaly-detection work, so they count. A 20-patent sample found nine patents already on file as family members or the same publication, and all nine had been set aside before the pass ran. Three new patent rows cite work outside the detection basis (TDC twice, SynC once). Eighteen topic-only documents (agent-audit vocabulary in IETF drafts, NCSC and NIST pages, and trade press) were logged and not verified.

## External Deep Research (D10)

The D10 prompt is `external-research/PROMPT-2026-12-13.md`. It has to be run by hand in external deep-research tools, and their output has not been collected or reconciled yet, so D10 is pending for this round.

## Citation Audit

The citation audit ran alongside. A Claude discovery agent used the day's OpenAlex credit before the audit script ran, so the OpenAlex leg is carried over from 2026-10-21 and labeled that way in the report; Dimensions is fresh. Semantic Scholar was added as a third source for the works dated from December 2025, which the October OpenAlex run predates. Six parallel Agy units hit its rate limit, so the unfinished works are being rerun one unit at a time; the results go into the separate citation-audit commit.

## Files

- `PLAN.md`: the round plan and the decisions made while it ran.
- `candidates.jsonl`: every Phase A record with its verification status, verdict fields, ledger row and the coordinator's notes.
- `queries.jsonl`: every logged Agy discovery query with its lane.
- `manifest.json`: counts, the coordinator's adjustments and run status.

Workers did not commit or push.
