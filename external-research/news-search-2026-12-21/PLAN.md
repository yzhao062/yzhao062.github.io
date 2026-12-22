# Round Plan: First Full Search on the New Auditing Query Plan

**Status: D1 to D8 complete; D10 needs a manual run in external tools.** Launched 2026-12-21 about 17:20 Pacific at Yue's request ("我们全量跑一次", with a medium `/workflows` run and `/prun`). Results are in [README.md](README.md).

## Scope

The design follows the [2026-12-13 round](../news-search-2026-12-13/PLAN.md): every paper and tool, the Standing Lane, dimensions D1 to D8, and the High-Value Evidence Only rule. This is the first round that runs the generated query plan of `skills/news-search/scripts/focus_queries.py` (131 rows). Eight days have passed since the last full round, so most new evidence is expected on the auditing line and in expert quotes.

Search window: news-type surfaces from 2026-12-05; expert quotes in enterprise and trade publications for all of 2025 and 2026; academic citers, code, patents and theses at any date, suppressed against the record; and PDFs published or revised from 2026-11-01.

Inventory: 154 publications (five added since December 13) and 23 tools. The coauthored survey arXiv:2612.27320 is in the Standing Lane tables but not in `data/publications.json`; the lanes search it as a related-line work.

## Phase A: Discovery

- **51 Agy lanes** through `scripts/dispatch_lanes.sh` at a cap of 15: the 46 lanes of December 13, four lanes that run the 131 plan rows word for word, and one lane that looks for expert quotes outlet by outlet. The generator confirmed that every publication, tool and plan row sits in a lane.
- **9 Claude Workflow agents** on methods the lanes do not use: citation graphs for the core and related works, neighbouring agent-security systems, GitHub code search, patents and standards full text, a zero check against Ledger 6, two PDF repeats, and an article-first search that opens enterprise features and looks for the PI's name in the text. The code agent also compares GitHub code search with the web engines, which decides whether that route joins the skill.
- **Known-article check.** The focus and expert lanes record which queries return the ServiceNow Workflow article (Ledger 2, row 106). It is a test of retrieval and never a new finding.

## Phase B: Verification

Ten blocked items from December 13 go first, then the auditing line and every Tier 0 or Tier 1 claim, then Tier 2 and high-value Ledger 3, then patents, then general academic claims, all in Agy units. A second Claude Workflow of at most nine agents then tries to refute the Ledger 1, 2 and 6 keeps, the Tier 0 and Tier 1 keeps, and a patent sample.

Changes from December 13: the duplicate check looks for a candidate's title anywhere in an audit row, because older rows print titles in other formats; and outside personal repositories on the auditing line go to the round notes without a count.

## Write-Up

Ledger rows, a Run History row, recounted statistics, a round-notes entry, this folder's archive, and the site handoff in `SKILL.md`. Then `/vet`, a commit, and a push only after Yue approves it. The citation audit is not re-run. Changed during the write-up: the December 13 report is not committed yet, so the audit keeps the October 21 summary.
