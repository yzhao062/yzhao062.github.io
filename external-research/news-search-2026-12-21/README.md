# Full Coverage Search, December 21, 2026

This archive backs the 2026-12-21 full round of `news-coverage-audit.md`. It is the first round to run the auditing query plan that `skills/news-search/scripts/focus_queries.py` generates, under the High-Value Evidence Only rule, with the audit as it stood that morning as the baseline. News-type surfaces were searched from 2026-12-05, expert quotes for 2025 and 2026, PDFs published or revised from 2026-11-01, and academic citers, code, patents and theses at any date. The plan is in [PLAN.md](PLAN.md).

## Method

Discovery ran 51 Agy lanes and 9 Claude Workflow agents over 154 papers and 23 tools, with the auditing line weighted. The lanes logged 6,828 queries, including all 131 rows of the query plan, and the Claude agents ran about 657 searches. After deduplication 815 documents remained.

Verification ran 34 Agy units over 453 documents. Eight Claude Workflow agents then tried to refute every Ledger 1, Ledger 2 and Ledger 6 keep, every Tier 0 or Tier 1 claim and four patents: of 46 records, 21 held, 24 changed ledger or status and 1 could not be read. The coordinator checked the new Ledger 3 rows against rows from the same organizations and every patent against the families on file. Eighteen papers from the last citation agent, or first marked as blocked, were read in full and challenged by two more Agy units; all 18 held, and 15 of them became rows.

A second check then covered the rows that had one verifier. Seven Codex units challenged 135 new Ledger 3 and Ledger 7 records: 85 held, 46 came back with a suggested correction (36 applied, ten declined), 1 was removed and 3 could not be confirmed. An eighth recounted patent claims, and a Grok unit looked for open copies of 12 blocked documents. The outcome of each challenged record is in the `second_check` field of `candidates.jsonl`. Three of the 12 blocked documents (an SSRN paper, an IEEE ICOCO paper and the Table.Briefings op-ed) are described only in the round notes. Of the ten new patents only the Korean one was challenged; the others were checked for families and claims.

## Findings Worth Surfacing

| Source | Verified Evidence | Ledger |
|---|---|---|
| [Anthropic system card, Claude Opus 5.6 and Sonnet 5.6](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) | Names FrontierPhysics once (PDF p.221), as a component of the Artificial Analysis Intelligence Index v5.1. The benchmark paper has many authors, Yue Zhao among them | Ledger 1 row 43 |
| [IEEE Access 14, Otsuki](https://ieeexplore.ieee.org/document/11841796/) | A peer-reviewed method for tool selection takes its edge weights from GRADE's observed, declared and inferred grades | Ledger 6 row A153 |
| 32 external papers on the agent-auditing and related lines | 21 name Auditable Agents or Auditable Claims. 27 are self-deposited on Zenodo and two are peer-reviewed; about a third rest on one sentence about the work | Ledger 6 rows A128 to A159 |
| [UK AISI Inspect documentation](https://github.com/UKGovernmentBEIS/inspect_ai) | Lists CHI-Bench among the evaluations it can run, through a package by Meridian Labs | Ledger 3 row 1329 |
| [Hamilton Health Sciences, traq-ct](https://github.com/hamilton-health-sciences/traq-ct) | A hospital organization's CT quality tool runs MetaOD as a service | Ledger 3 row 1328 |
| Patents | One new Korean patent and seven recovered from a November 17 error, so the distinct-invention count moves from 251 to 259. A claims recount moves the claim-level figure from 27 to 51 | Ledger 3 |
| Peer-reviewed methods use | 34 articles, among them papers at NeurIPS, ICML, ICLR, KDD and CVPR that evaluate on ADBench or TDC | Ledger 7 |

No government, standards or international body was found newly naming a lab work.

## Corrections and Limits

The November 17 error, the two script fixes, the held items and the personal repositories are in the [round notes](../news-coverage-rounds.md). Twenty-five of the 26 new book rows rest on the publisher's Crossref reference deposit, and open copies confirm four of them in the chapter text. The Korean patent and its family list were read on Patsnap alone, where the rule asks for Google Patents; no second open source was found. One older media item was kept: the Tsinghua AIR recap (Ledger 2 row 108) dates from May 2021. Thirteen topic-only documents were logged and not verified. D10, the external deep-research dimension, was not run, and its refreshed prompt is `external-research/PROMPT-2026-12-21.md`; the citation audit was not re-run.

## Files

- `PLAN.md`: the round plan.
- `candidates.jsonl`: every discovery record with its verification status, verdict fields, ledger row and the coordinator's notes. The four records with a `R1117-` id are the November 17 patents that the search did not find again.
- `queries.jsonl`: every logged Agy query with its lane.
- `focus.tsv`: the auditing query plan as it ran.
- `manifest.json`: counts and the coordinator's adjustments.
- `CUA-HANDOFF.md`: the download list for a browser session, built from `download-queue.tsv` and the blocked candidates.
- `download-queue.tsv`: public documents whose hosts refused a script, with 17 papers, theses, news articles and a manual still blocked from earlier rounds.
- `documents-scanned.tsv`: the 81 reports searched on December 21, with the scanner's hits before any check. The Senate submission is the only confirmed one; BOND in the NASA report is an ordinary word.

Workers did not commit or push.
