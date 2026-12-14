# Round Plan: Full Search, Auditing-Weighted, High-Value Evidence Only

**Status: automated news search complete. D10 awaits external results. The citation audit reused October OpenAlex data and its Semantic Scholar leg is pending.** Launched 2026-12-13 about 20:10 Pacific at Yue's request ("按照规则 做", with `/workflows` and `/prun`); ledgers written 2026-12-13 about 22:00. Results are in `README.md` in this folder. In-round changes to this plan: the refute pass covered 63 high-value keeps and a 20-patent sample with 8 Claude Workflow agents; the coordinator added a same-organization check of the new Ledger 3 rows and moved four preprints out of Ledger 7; the OpenAlex leg of the citation audit is carried over from 2026-10-21 because a discovery agent spent the day's credit.

## Scope

The same design as the [2026-11-17 round](../news-search-2026-11-17/PLAN.md): every paper and tool, the Standing Lane, dimensions D1 to D8, and a D10 prompt, under the High-Value Evidence Only rule. The baseline is the audit as of the 2026-11-27 government-first refresh.

Search window: items dated from 2026-11-15 for news-type surfaces; all dates for academic citers, code, patents and theses, suppressed against the record; and documents published or revised from 2026-09-15 for PDF deep search.

Inventory changes since the last full round: 149 publications (15 added or renamed) and 23 tools. The Standing Lane tables in `skills/news-search/SKILL.md` gain arXiv:2611.29290 and the Auditing Recursive Self-Improvement workshop paper on the auditing line, ProbeAgent (arXiv:2611.26897) and From Relevant Memories to Sufficient Evidence (arXiv:2610.22668) on the related lines, and the code repository of arXiv:2611.17639. Good Papers (arXiv:2612.04552, WSDM 2027 demo track per its arXiv comment) is not in `data/publications.json`; the lanes search it, and adding it is an open decision.

Citation-audit hook: `citation-affiliation-audit.md` dated from 2026-10-22, more than 30 days old. Yue asked for `/citation-audit` to run alongside this round, so the hook will summarize the regenerated file. That run has three parts: the repository script with `--source both` (OpenAlex and Dimensions); six Agy units that collect Semantic Scholar citers of the 74 works dated from 2025-12, which OpenAlex indexes late, with affiliations read from the citing papers and classified by the same Tier 0 and Tier 1 banks; and a Claude Workflow check of each new Tier 0 row. The report script gains `semanticscholar` as a third source so `--from-raw` can merge that leg.

## Phase A: Discovery

- **46 Agy lanes** through `scripts/dispatch_lanes.sh` at a cap of 15: ten auditing and related-line lanes, thirteen paper lanes, three tool lanes, five outlet lanes, four PDF lanes and eleven ecosystem lanes. The prompts carry their own inventory and no repository path; the generator confirmed that every publication and tool sits in exactly one lane.
- **9 Claude Workflow agents** on methods the lanes do not use: citation-graph triangulation for the core and related works, reverse search from neighbouring agent-security systems, `gh` code search, patents and standards full text, a zero check against Ledger 6, and second-engine repeats of the three Tier 0 PDF scopes. They run on the registry's Claude `worker` row.
- **Public leads seeded into the citation lanes:** EDGAR (arXiv:2612.05065) and arXiv:2611.35443, both reported to cite GRADE.

## Carryover Queue

Twenty-three records held by earlier rounds go straight to verification: the four US and two WIPO patents held from the count until a family check; eight pages that were blocked on 2026-11-17; four academic leads left unfinished on 2026-11-17 (an ICT Express survey, SSRN 7349818 and two OpenReview submissions); the three 2026-11-27 holds (a European Commission deliverable, an ETRI article and an SKK Migas journal article); and the two GRADE leads above.

## Phase B: Verification

Agy verification units, generated with their rules, co-author list and records inline, dispatched through `dispatch_lanes.sh` in priority order: carryover, the auditing line and every Tier 0 or Tier 1 claim first; then general Tier 2 and high-value Ledger 3; then patents; then general academic claims. A Claude Workflow refute pass then challenges the high-value keeps (Ledger 1, Ledger 2, Ledger 6 and Tier 0 or Tier 1).

Integration carries the fixes the 2026-11-17 review asked for: a normalized-title duplicate check across the new rows, no field truncated mid-word, the publication venue in Ledger 6 and Ledger 7 venue cells, every ledger in the manifest, and counts taken from the final files.

## Write-Up and Propagation

Ledger rows, a Run History row and recounted Summary Statistics; the stale citation-affiliation summary; a round-notes entry; this folder's `README.md`, `candidates.jsonl`, `queries.jsonl` and `manifest.json`; and the site handoff in `SKILL.md`. Then `/vet`, a commit, and a push only after Yue approves it.
