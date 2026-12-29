---
name: news-search
description: Search for verified external impact of FORTIS Lab research. Use web search, Computer Use and document scans for T0/T1 reports, press, teaching, ecosystem adoption and academic use.
---

# News & Media Coverage Search

Systematically search for external coverage of Yue Zhao / FORTIS Lab work across all outlet types: tech press, security press, business press, government/policy, industry analysts, science press, editorial newsletters, and universities.

## When to Use

- Periodic audit of media coverage (quarterly recommended)
- Before tenure/promotion materials
- Before grant applications requiring "broader impact" evidence
- After major paper acceptances or tool releases
- When updating the website news section

## Inputs

Read these files before starting:

1. `data/publications.json` — all papers (titles, venues, years, links)
2. `data/open-source.json` — all tools/libraries (names, stars, URLs)
3. `news-coverage-audit.md` — previous audit results (skip known items, update stale entries)
4. The weekly impact records and event log in the private `research-impact` hub, when its checkout is on this machine. Between rounds they record the auditing line's releases, new papers, publication of record, talk listings, awesome-list merges and Audit Commons refreshes. Read every record dated after the last round. Treat the lab's own items as first-party and the rest as leads to verify. Copy a fact into a lane prompt only with its public identifier, and leave out private email leads and unreleased manuscripts. Never write a path into the hub in this repository.
5. `git status`: another session may have left uncommitted edits to the audit file. Phase B writes that file, so settle them before Phase B starts.

## Execution Model

If parallel workers and web search are available, run dimensions in parallel; otherwise process dimensions sequentially. Batch queries conservatively to stay within tool rate limits.

**Before building any launcher, read `references/fan-out-reliability.md` and use `scripts/dispatch_lanes.sh`.** A full round dispatches thirty to forty lanes. The 2026-08-30 round lost lanes four separate times, and the dispatcher reported success on every one. A CRLF in a unit list silently no-opped twelve lanes at exit 0. Editing a launcher mid-flight killed three supervising shells. `setsid` is absent from Git Bash, so a fire-and-forget rewrite launched nothing while printing success. Truncated stdout from a killed shell was then read as a complete record of what it had dispatched. The one rule that covers all four: an exit code is not evidence that work happened, a result file is. Reconcile every dispatched unit against a complete result before reporting a wave finished or integrating anything from it. Complete means present, non-empty, not headed by a dispatcher's `FALLBACK` header, and, where the launcher recorded the lane's dispatcher exit, an exit of 0. Non-empty alone reports a timed-out lane as a success.

Read [Computer Use and document scans](#computer-use-and-document-scans) and the [browser rules](references/cua-handoff.md) before assigning discovery work. The coordinator operates the browser.

Read these reference files before starting:

1. `references/search-queries.md`: query bank (not exhaustive; see triage rules below)
2. `references/outlet-registry.md`: outlet classification and `site:` domain lists
3. `references/search-strategy.md`: techniques for finding indirect coverage, when to persist vs. stop, name disambiguation, Cloudflare/SSR-shell fetch tactics, and the Phase B "snippet alone is not verified" rule
4. `references/candidate-schema.md`: Phase A and Phase B candidate record contract
5. `references/disclaimer-patterns.md`: AI-generated, aggregator, translation, templated-database, and blocked-page detection
6. `references/domain-registry.md`: seed domains by source class and `outlet_class` values for Phase A
7. `references/disambiguation-registry.md`: cumulative tool-name and person-name collision rules + verified-negative leads from prior rounds (consult before counting any borderline match)
8. `scripts/pdf_term_scan.py`: PyMuPDF-based FORTIS-term scanner with built-in false-positive filters; canonical Phase B PDF-deep-search tool. Run as `python -I skills/news-search/scripts/pdf_term_scan.py <pdf_path>`.
9. `scripts/focus_queries.py`: generate and check the Standing Lane queries as described below.
10. `references/fan-out-reliability.md`: the four ways a lane fan-out has silently lost work, and the checklist that prevents each. Required reading before building a launcher.
11. `scripts/dispatch_lanes.sh`: hardened lane dispatcher implementing that checklist. It strips CR from unit ids, verifies each launch by polling for `STATE-DIR`, uses `nohup` rather than the absent `setsid`, and exits non-zero when any dispatched unit has no complete result. Run as `bash skills/news-search/scripts/dispatch_lanes.sh --prompts <dir> --results <dir> --cap 4 <unit> ...`, and re-check a detached wave later with `--reconcile-only`.

    **Lanes go to Agy (Gemini through the Antigravity CLI) by default.** Codex stays reachable behind `--backend codex` or `NEWS_SEARCH_LANE_BACKEND=codex`, and Grok stays reachable behind `--backend grok` or `NEWS_SEARCH_LANE_BACKEND=grok` through `dispatch-task-grok.py`. Both are for a round the user names them for, which is the `prun` skill's own rule. The script names no model or effort: they come from the `prun-worker` row of the model registry (`user/agent-models.json`), the Agy lane stays pinned to that model so the dispatcher does not move a web-heavy lane to its second quota group, and the Codex and Grok dispatchers resolve their rows themselves. Two things depend on which backend is chosen, both paid for by the 2026-08-30 round, and two more hold for every backend:

    - The FALLBACK header differs by backend: `worker wrote no result file` for Codex, `Agy wrote no final result` for Agy, and `Grok wrote no final result` for Grok. The completeness test therefore matches the shape `^# <unit> result (FALLBACK, ` rather than any single literal. A literal match on one backend grades another backend's failure as a success.
    - The wall-clock knob differs by backend: `CODEX_DISPATCH_TIMEOUT` for Codex, `ANTIGRAVITY_DISPATCH_TIMEOUT_SECONDS` for Agy, and `GROK_DISPATCH_TIMEOUT_SECONDS` for Grok. The script sets whichever the chosen backend reads. That hard cap is what stops a lane that keeps writing and so never goes idle. All three dispatchers also reap a lane whose output stops growing for `PRUN_STALL_THRESHOLD` seconds (default 600). The script raises that threshold to 1800 on every backend, unless the variable is already set, so a slow web fetch is not reaped as idle.
    - Retrying a lane needs a path move, not just a re-dispatch. All three dispatchers refuse any pre-existing result path, so an incomplete result is moved aside to `<state>/<unit>.previous-result.*` before relaunch. The file is kept rather than deleted, because checklist item 10 requires reading a FALLBACK tail before spending tokens again.
    - A FALLBACK header marks only a lane whose worker wrote nothing. A dispatcher that fails after its worker wrote the result path keeps that file without a header and reports the failure through its exit code alone, so the script records each lane's dispatcher exit in `<state>/<unit>.exit`. A recorded exit other than 0, or a lane still marked `running`, is incomplete whatever the file says. A rerun leaves a lane whose record names a live wrapper alone and prints `STILL-RUNNING` for it, so two dispatchers never share one result path. A result from an older round that has no such record is graded on the file alone.

    An Agy or Grok lane gets its dispatcher's own scratch directory and never sees the checkout. Neither `--mode plan` nor the sandbox stops a headless write. The boundary is that the lane has no workspace and its prompt names no repository path, so the lane's inventory travels in the prompt body instead. An inherited `PRUN_SCRATCH_CWD` is therefore unset rather than merely left unexported for both backends, since both dispatchers reject a caller-supplied workspace that arrives without an explicit `--mode`.

    `agy --version` and `agy models` run as a preflight before any launch, each bounded by `timeout --kill-after=5s` at `ANTIGRAVITY_PREFLIGHT_TIMEOUT_SECONDS` (default 60, validated as a positive integer to match the dispatcher, which rejects zero). Where neither `timeout` nor Homebrew's `gtimeout` exists, as on stock macOS, a shell watchdog applies the same TERM-then-KILL escalation and exit codes. The kill escalation is what makes the bound real: plain `timeout` sends TERM and keeps waiting, so a CLI that ignores TERM runs to completion regardless. An expired login or a hung CLI therefore fails the run immediately, rather than as a wave of `FAILED-START` lines after the launch deadline. The diagnostic distinguishes 124 (expired), 137 (killed after ignoring TERM), and 125 through 127 (`timeout` could not run the command) from an ordinary failure, so an auth problem is not reported as a hang. For Grok, the preflight runs `dispatch-task-grok.py`'s own checks through the resolved Python interpreter, without calling a model: the registry row (or both `GROK_DISPATCH_MODEL` and `GROK_DISPATCH_EFFORT`), the `grok` binary, and the credential the worker will receive (`XAI_API_KEY` only when `PRUN_KEEP_ENV` allows it, else `GROK_AUTH_PATH`, else `<GROK_HOME or ~/.grok>/auth.json`); set `NEWS_SEARCH_GROK_PREFLIGHT=off` (like `NEWS_SEARCH_AGY_PREFLIGHT=off` for Agy) to skip it. **Lane prompts must carry their own inventory.** Because the worker never sees the checkout, a prompt that names `data/publications.json` or `references/domain-registry.md` by relative path gives the worker nothing; inline the rows the lane needs, and run `scripts/pdf_term_scan.py` on the coordinator side rather than asking a lane to call it.

Run the two-phase pipeline described below. Phase A gathers candidates into `news-search-candidates.jsonl` and does not edit `news-coverage-audit.md`. Phase B verifies each candidate, classifies the survivors, records dropped candidates in the candidate file, and writes only kept rows to `news-coverage-audit.md` using the tier structure in the Output section. The round's method notes, held items and corrections go to `external-research/news-coverage-rounds.md`, not to the audit file. If `news-coverage-audit.md` does not yet exist, Phase B creates it with the full tier structure and negative-results table as a fresh audit.

### High-Value Evidence Only

A full audit covers every work. Search and verify T0 and T1 first. Keep T2, the agent-auditing and scientific-use ledgers, awards, and evidence of adoption in courses, books, theses, patents, enterprise documents, code, specifications, datasets and comparisons. A single named entry in a system card or a course environment qualifies for review. Describe exactly what the source shows, distinguishing preinstallation from a classroom exercise and an index component from a direct evaluation.

**Apply this exclusion to every worker prompt, open search, browser task, registry sweep and D10 request.** Skip automated digests, generated paper summaries, unedited machine translations, automatic reposts and bare directory entries. Ignore incidental hits and drop any that reach verification. Retain editorial coverage, independently selected benchmarks and implementations. Search thesis catalogues, employer feeds, report repositories and archives to locate original evidence. Count the underlying document once. Keep historical counts intact. Continue to skip generic tutorials, link dumps, personal posts and forum chatter.

One exception applies to the auditing line. Lanes also report a public personal repository, owned by someone outside the lab and its co-authors, that imports, runs, configures, benchmarks or cites a lab tool. Record its owner, path and commit in the round notes. It gets no ledger row and enters no count, so a later `[notes]` match on it is not an unwritten promotion. Forks and link lists do not qualify.

### Query Bank Triage Rules

The query bank in `references/search-queries.md` is curated, not exhaustive. It covers high-adoption tools and papers with known media hooks.

**Full audit mode: search EVERY paper and tool.** Read `data/publications.json` and `data/open-source.json` and generate at least one smart-keyword search (Dimension 5) for every single entry. Do not skip any paper or tool. Use distinctive claims or method names, not exact titles. This is critical because coverage can appear for any paper, not just high-profile ones (e.g., COPOD has a dedicated book chapter, GLIP-OOD has a tech blog feature, the computing resources paper influenced CVPR policy).

For items not in the query bank, generate queries at runtime:

- **Tools with 500+ GitHub stars**: add dedicated Dimension 2 queries
- **All papers at top venues from the current or prior year**: add Dimension 5 smart-keyword entries
- **Older papers and low-star tools**: still search with at least one Dimension 5 smart-keyword query each
- **Preprints**: search with distinctive claim keywords

---

## Pipeline: Two-Phase Output

Each audit runs in two phases. Phase A discovers candidates without classifying them. Phase B reads each candidate, runs verification checks, and assigns a tier. Splitting the two lets the candidate list be reviewed before any classification work commits to a row in the audit ledger.

### Phase A: Candidate Gathering

Start the priority sources below and build the [Standing Lane plan](#standing-lane-query-plan) before dispatch. Check both for gaps before closing Phase A.

Run the dimensions selected by [Run Modes](#run-modes) and emit candidates as JSON-Lines records to `news-search-candidates.jsonl` at the project root. Handle citation-affiliation evidence through the freshness-gated [[citation-audit]] hook (see "Cross-skill: citation-audit integration" below), not as a Phase A candidate dimension. Leave tier decisions and edits to `news-coverage-audit.md` for Phase B.

Each candidate carries the schema in `references/candidate-schema.md`: URL, title, snippet, surfacing query, outlet class, fetch timestamp, plus empty placeholders for the Phase B fields (flags, direct-mention, tier, notes).

When Phase A completes, present the candidate count grouped by dimension and outlet class to the user. The user (or a reviewer such as Codex) can scan the candidate list and flag wrong query routing or wrong outlet-class tagging before Phase B starts. This is the cheap, parallelizable stage; treat it as re-runnable.

Add `news-search-candidates.jsonl` to `.git/info/exclude` (local, untracked) before the first run so `git add -A` does not stage scratch output.

### Computer Use and Document Scans

1. **Start with the [priority sources](references/domain-registry.md#priority-sources-for-computer-use-and-document-scans).** Full and Quick cover the table in order. Targeted, Topic, Ecosystem and PDF modes use the rows relevant to their scope. Download intake, standalone affiliation audits and D10-only prompts skip this pass. Keep the selected dimensions and Standing Lane. In a bounded run report unfinished sources.
2. **Enumerate releases even when search finds nothing.** Scan every in-scope report and supplement on the first pass, then new, changed and unresolved documents. Use scripts for public indexes, full employer feeds and bulk text scans. Search all inventory terms inside documents. Follow benchmark suites to their components and check the exact edition. A source may link to a PDF through a redirect or a detail page.
3. **Search with Computer Use.** Open the built-in browser for the interactive rows, including site search, filters, pagination, expanded tables, lecture materials and official job pages. Inspect the visible results after each action. Use the [browser rules](references/cua-handoff.md#rules) for access and privacy. If a script returns a shell, open the original in the browser. When PDF export fails, try the public PDF address shown by the browser. For example, following a [system card link](https://www.anthropic.com/system-cards) to its final PDF recovers FrontierPhysics on page 221 of the Opus 5.6 and Sonnet 5.6 card (Ledger 1 row 43).
4. **Bring the evidence back in this round.** Save public PDFs or rendered HTML in a dedicated local folder. Run [intake](#browser-download-handoff) on these files with an empty `item` in each log row, before generating the numbered handoff. Keep a public URL for the original and its version. Record the discovery route in `lane` and the actual query or index path in `surfacing_query`. Send hits through the same candidate and verification steps as web results.
5. **Account for gaps.** Mark each source complete, partial, blocked or not run in the round notes. If the browser is unavailable or a search remains unfinished, queue its starting URL and remaining scope (including the search terms, page and public identifiers needed without a checkout) in the run folder’s `pending-sites.tsv` (tab-separated header `url`, `scope`) for a separate computer-use agent. Queue individual documents in `download-queue.tsv`. An unfinished source cannot support a negative result. Revisit gaps on the next pass.

### Phase B: Verify and Classify

**Run the ledger check before spending any fetch budget, and run it with
`scripts/build_identity_index.py`.** Measured 2026-09-12: of the nine candidates a round selected for
verification on the strength of their apparent value, four turned out to be already-counted items
reached by a new URL, and a later sweep of the same round put the rate at 5 of 12 on one class.
Verification that checks a candidate against its source but never against the ledger cannot tell new
coverage from a new URL. The check is local and cheap, so it runs first, over every candidate.

    python skills/news-search/scripts/build_identity_index.py build --out "$ROUND/identity-index.jsonl"
    python skills/news-search/scripts/build_identity_index.py check --index "$ROUND/identity-index.jsonl" --stdin

With no `--audit`, the index reads the audit, the citation-affiliation audit and the round notes; every run archive's `candidates.jsonl` is always added.

**Match on document identity, not on URL string.** The script extracts every identifier a recorded
document carries: normalized URL, arXiv ID, DOI, patent number (without its kind code), OSTI
accession, ISBN, YouTube video ID, and podcast episode. One round lost to the same defect five times
in a day because the index held URL strings only; the write-up in `references/fan-out-reliability.md`
Failure 14 names all five.

A row that carries no identifier is invisible to the check, so **every ledger row needs a URL or an
identifier**. Two book rows named their titles only, and the O'Reilly reader URLs for those same books
read as new candidates until their ISBNs were backfilled.

**`status` and `tier_guess` are independent fields.** `tier_guess` names how authoritative the outlet
is; `status` names what was found there. A NIST publication read cover to cover that mentions nothing
is `tier_guess: T0` with `status: verified-negative`. Reading only the tier caused a reader of the
2026-09-12 round to count eleven such documents as Tier 0 coverage, overstating new Tier 0 by a
factor of six. Report outcome from `status`, always.

**Every verdict record carries `tier_was`.** It holds the Phase A tier the candidate arrived with,
copied verbatim even when the tier does not change, and `tier_guess` holds the tier after
verification. The field is what makes Phase A measurable, and it is the only route to the
calibration figures this file quotes. On 2026-09-22 it was written on 70 of 481 records, which cost
that round its tier-movement measurement entirely and nearly bought a rule change on a number
nobody could reproduce. A record missing `tier_was` is a defective record, not a record with a
missing optional field.

**Screen self-citations against the co-author list, not against the surname.** One round excluded
seven co-author works before candidacy and found three apparent per-work zeros were entirely
explained by cross-citation inside the PI's own portfolio. Keep the frequent-co-author list to hand
and check the citing paper's author block, because a co-author citing the work is not external
coverage.

**A blocked fetch is a fact about the route, not about the claim.** Measured 2026-09-12: 21 of 29
items recorded as paywalled or blocked yielded to a free, legitimate alternate route. Before setting
`status: paywall_or_blocked`, try the identifier-based API (`api.crossref.org/works/<doi>` returns the
publisher's full deposited reference list, which answers "does this paper cite X" through a 403 on the
paper), `zenodo.org/api/records/<id>` for a Zenodo page that refuses scripts, the companion code
repository for a book, `api.stackexchange.com` for a forum thread, and a real
browser User-Agent for a 403 that is bot detection rather than a paywall. Record which routes were tried.
Never bypass access control: no credential sharing, no cookie injection, no paywall-removal mirrors. A
`still_blocked` that names four failed routes is a usable finding; a bare "blocked" is not.

**A match in round prose is not a ledger row.** On 2026-10-17 a sweep of the archived round notes found 17 groups of findings, about 45 documents, that a round had confirmed in prose and no ledger held. Three had later been skipped as "already in the prior audit" because the dedup check matched the prose. Before marking a candidate already recorded, confirm the match is a ledger row; a prose-only match is an unwritten promotion to finish now. The check tags each match `[ledger]`, `[notes]` or `[archive:<status>]`, and its closing count treats only a ledger row or a recorded archive status as on file.

**Check a zero against the record before reporting it.** The suppression index exists so lanes do not
re-report known coverage, and it is only ever applied to candidates. One round published GRADE as having
no external citer while this record already held two, at Ledger 6 row A19 and Ledger 3 row 77. Run the
same lookup in the other direction on every per-work zero.

**A Phase A tier is a ceiling, not an estimate.** Measured over 420 candidates on 2026-09-12: 310
tiers held, **110 moved down, and none moved up**. A one-directional 26.2% error rate means Phase A
is optimistic rather than imprecise. The bias is worst at the top, where six Tier 0 candidates
yielded one Tier 0 row. Report Phase A high-tier counts as claims, and use tier language only for
verified rows.

*On 2026-09-22 this rule was rewritten to say a tier is a ceiling on a calibrated surface and a
floor on a new one. The rewrite rested on a reported 110 down and 20 up over 378 candidates, and
was reverted the same day. What reverted it is worth more than the rule change: the claim could
not be reproduced. Only 70 of that round's 481 verdict records carried `tier_was`, and only 56
carried both `tier_was` and a final tier, which left no basis for a movement count over 378
candidates. Two reviewers challenged the rewrite as too thin, and the recount showed the evidence
was not thin but absent. A rule change needs the field that measures it to be mandatory in the verdict schema first.*

**Decide first-party by authorship, not by host.** A domain regex covering the lab's own accounts
passed 47 first-party records in one round, every one of which Phase B dropped: the lab's own papers
on Hugging Face Papers, alphaXiv and ACL Anthology, its own packages on PyPI, its own Spaces under a
co-author's account, and a fork of a lab repository under a third-party org. Preprint aggregators and
package indexes are first-party surfaces for the lab's own artifacts, and a fork is first-party
wherever it sits.

**Check the version history, not the indexed date.** A survey whose indexed publication date precedes
every work in a line can still cite one in a later revision. arXiv:2510.06445 carries a
`publicationDate` of 2025-10-07 and cites Agent Audit only in v3, submitted 2026-06-12. Any sweep
filtered on the indexed date drops it silently. Cite the version that carries the reference.

For each candidate in `news-search-candidates.jsonl`, fetch the page and apply five checks in order:

1. **Pre-tier filter: first-party / already-tracked / disambiguation drops**. Before running the citation rule, drop the candidate if it falls into any of these patterns (each was stepped into during the 2026-05-07 round):
   - First-party hosting on the PI's current or prior institution (e.g., the PI's CMU PhD-era profile, an NSF PAR record of the PI's own grant output, a journal mirror of the PI's own paper).
   - Already-tracked award URL — the canonical landing page for an award already recorded in Ledger 5.
   - A bare research-listing page on a coauthor institution's site (Microsoft Research, Adobe Research, etc.) with no independent editorial material.
   - Name-collision drop — the match is on a different person ("Yue Zhao" → Yuchen / Siyan / Qingyue / W. / D. Zhao) or a different project ("Aegis" → Forrester AEGIS / NVIDIA Aegis / RedHat aegis-ai; "TrustLLM" → trustllm.eu; "TDC" → TDCJ / J&J Therapeutics Discovery). Consult `references/disambiguation-registry.md`.
2. **Direct-mention / topic-validation routing** (the citation verification rule in the Output section). If the page names the work, person, lab, co-author, institution, or direct URL per one of clauses 1 to 6, fill `direct_mention` and continue as coverage. If it does not pass direct mention but clearly covers the same topic area, set `tier: "topic-validation"` and keep it for the Topic Validation appendix, not a coverage ledger. If it is neither direct coverage nor topic validation, set `tier: "dropped"` and record the drop reason in `notes`.

   **Neither a snippet nor a summarizing fetch is verified evidence** for Tier 0 / Tier 1 candidates, and reference-list checks are grepped from raw PDF text and raw HTML at every tier. A summarizing fetch on 2026-09-12 reported a bibliography entry absent from a 557 KB page where it exists, and on another paper re-rendered an author-year bibliography as a numbered list and returned a printed reference number that the document does not contain. Record the format with every locator, and expect author-year bibliographies carrying no printed numbers at all. WebSearch summaries can synthesize content that does not appear in the source (the 2026-05-07 round caught this with GAO-26-108695: snippet claimed TrustLLM citation; manual PDF extraction confirmed the PDF says nothing of the sort). For T0 and T1, verify the original PDF with `pdf_term_scan.py` or read the original HTML directly. A rendered page saved through Computer Use and scanned by intake also qualifies. Check the passage in the original. Include the quote and the PDF page or HTML heading. Hold unreadable sources for follow-up.
3. **Check the source** against [disclaimer patterns](references/disclaimer-patterns.md). Confirm that any disclaimer describes the page itself. Flags alone cannot exclude a source. Drop automated summaries, catalog listings and translations without editorial review with `status: dropped` and the reason. Retain original curated data and editorial translations. Hold blocked originals with `status: paywall_or_blocked`.
4. **Tier assignment** per the tier structure in the Output section. Assign coverage tiers (Tier 0 through Tier 5) only to candidates that pass direct mention; topic-only candidates keep `tier: topic-validation` from step 1.
5. **Registry harvest status**. For each kept coverage row, set `registry_status` to `existing` or `new` after checking the page's registered domain against `references/domain-registry.md`. Leave `registry_status` empty on dropped and topic-validation rows.

Phase B writes direct-coverage rows (Tier 0 through Tier 5) to the coverage ledgers, topic-only rows (`tier == 'topic-validation'`) to the Topic Validation appendix, and keeps dropped rows (`tier == 'dropped'`) in `news-search-candidates.jsonl` for auditability. The full candidates file stays at the project root through the audit so a reviewer can audit drop decisions, not only the kept rows.

### Domain Registry and Post-Round Harvest

`references/domain-registry.md` lists known high-value source classes (gov / policy PDFs, EU research projects, patents, China tech media, security research blogs, editorial research publications and others) with seed domains. Search eligible domains alongside open searches. Use the automatic aggregator list only to identify exclusions.

After each audit, harvest the domains of every confirmed Phase B hit and append new ones to the registry under the appropriate class. If no class fits, create one (lowercase-hyphenated name). This is the only way the registry stays current as new outlet types appear; without it, the registry freezes and re-discovery cost recurs.

Once a quarter, run a registry-disabled pass (open dragnet only) to surface new outlet classes the registry has not seen yet. This is what catches the next surprise category.

---

## Standing Lane: Auditable AI and Agent Auditability (Mandatory Every Round)

This lane runs in **every** run mode, including Quick check and Targeted, and it runs in addition to whatever dimensions that mode selects. It never replaces a dimension. If a run is so narrow that only one lane fits, this is the lane. A round that finds nothing here must say so explicitly in the output rather than omit the lane, so the absence stays visible across rounds.

**Why it is mandatory.** The agent-auditability line is the lab's current research frontier and the axis the public positioning rests on, so coverage there moves fastest and matters most to catch early. It is also the material the dimension sweep is worst at finding. The artifacts are new, several live under co-author GitHub accounts rather than `yzhao062`, and much of the relevant writing names a concept such as "agent auditability" rather than a tool name that a keyword sweep would match.

### Standing Lane Query Plan

Before Phase A, compare both tables below with the [homepage ecosystem](../../index.html#ecosystem), the public inventories and public releases in the hub's weekly records since the last round. Resolve omissions before generating the plan. Keep private correspondence, unreleased work and hub paths out of queries, worker prompts and public archives.

From the site root, set `ROUND` to the current run directory. Save the plan alongside the query log. The planner prints queries and makes no network calls.

```bash
python skills/news-search/scripts/focus_queries.py > "$ROUND/focus.tsv"
python skills/news-search/scripts/focus_queries.py --check "$ROUND/queries.jsonl" --plan "$ROUND/focus.tsv"
```

Run the first command before discovery and the second after merging logs. Assign each TSV row once, copying the actual query into the worker prompt. Workers may have no checkout. Share results across dimensions. Keep the other query-bank searches, citation graphs, PDF searches and the full inventory sweep. Start with the research-question blocks and the homepage's lead works. In a bounded run, report any unfinished rows.

Pair public identifiers with practitioner language and searches for downstream evidence. Follow a promising topic match through its references and linked implementations. Verify each destination separately. Track expert commentary, citations, baseline comparisons and independent use separately in the round notes. A topic match alone earns no credit. A coauthored survey or a PI submission hosted by a government agency is a lead, not independent uptake. Check later reports, responses to comments and third-party implementations for direct attribution.

Log the exact query, engine and integer `n_results` for each attempt, including zero. Use `status: blocked` or `status: error` for failed searches. The checker reports exact logged searches only. Retry missing, incomplete or blocked rows where possible and report unresolved gaps. Track blocked document fetches separately in Phase B. A result count measures retrieval only. Record verified new documents per research question, with duplicates removed across queries.

### Artifacts to Search Every Round

| Work | Identifier |
|---|---|
| Auditable Agents (position paper: five auditability dimensions, three mechanism classes; ACM AI Leadership Summit 2026 proceedings) | arXiv:2604.05485, DOI 10.1145/3806096.3844816, companion site `auditable-agents.github.io` |
| Auditable Claims about AI Agents | arXiv:2610.07459, `github.com/yzhao062/auditable-claims` |
| Insurable Agents (deployment pricing, evidence and loss attribution) | SSRN:7797978, DOI 10.2139/ssrn.7797978, `github.com/yzhao062/insurable-agents` |
| agent-risk (risk assessment for changes to AI agents) | arXiv:2610.16280, `github.com/yzhao062/agent-risk`, `pypi.org/project/ai-agent-risk`, `huggingface.co/datasets/yzhao062/agent-risk-logs` |
| Aegis (pre-execution firewall for tool calls) | arXiv:2603.12621, `github.com/Justin0504/Aegis` |
| agent-audit (static security and over-privilege scanner) | arXiv:2603.22853, `github.com/HeadyZhang/agent-audit`, `pypi.org/project/agent-audit` |
| Implicit Execution Tracing (post-hoc attribution after logs are stripped) | arXiv:2603.17445 |
| GRADE (typed two-layer execution and dependency graph) | arXiv:2606.22741, `github.com/yzhao062/grade` |
| FORTIS (over-privilege benchmark for agent skills) | arXiv:2605.09163 |
| WeClawArena (auditable sandbox and benchmark for cross-user agent collaboration and security) | arXiv:2608.03499 |
| CatchBench (benchmark for when an agent failure can be caught: declared config, trace prefix, finished trace) | arXiv:2608.22808, `github.com/yzhao062/catchbench`, `pypi.org/project/catchbench` |
| AuditTraceBench (evidence needed to audit an agent trace) | arXiv:2612.32716, `github.com/yucheng-du/AuditTraceBench` |
| Auditing LLM-as-a-Judge Biases in Decision Models | arXiv:2612.41429 |
| Which Failure Does an Intervention Repair? (when agent interventions help, and where self-evolving skills stall) | arXiv:2611.29290 |
| Auditing Recursive Self-Improvement from Its Own Records (AgenticSE and Trust4RSI-Agent workshops at AAAI 2027) | `openreview.net/forum?id=rPgWlvf9X7` |
| `auditable` (open-source system of record for agent decisions; its `auditable.bench` module reruns CatchBench board tables) | `github.com/yzhao062/auditable`, `pypi.org/project/auditable`, `auditable-ai.readthedocs.io` |
| agentpile (reads public agent trajectory datasets and live runs into ATIF records) | `github.com/yzhao062/agentpile`, `pypi.org/project/agentpile` |
| agent-defs (public rule sets and risk corpora for agent security tools) | `github.com/yzhao062/agent-defs` |
| awesome-auditable-ai (curated knowledge base) | `github.com/yzhao062/awesome-auditable-ai` |
| Audit Commons (bilingual field portal for AI auditing: news briefs, evidence worksheets, resource catalog) | `auditcommons.org`, `github.com/yzhao062/audit-commons` |
| Auditability Card (machine-checkable disclosure artifact) | named inside Auditable Agents |

### Related Lines: Agent Behavior at the Moment of Action, Agent Safety and Security

These works sit next to the auditing line, and Ledger 6 already counts external citers for five of them. Search them in the same lane with the same rules.

| Work | Identifier |
|---|---|
| From Assistants to Coworkers: AI Agents in the Enterprise (coauthored survey, section 10.3) | arXiv:2612.27320 |
| What LLM Agents See and What Users Say (when an agent may act on a presupposed claim) | arXiv:2611.17639, `github.com/yzhao062/agents-see-users-say` |
| ProbeAgent (principled diagnosis of agent failures in verifiable environments) | arXiv:2611.26897 |
| From Relevant Memories to Sufficient Evidence (memory utilization in LLM agents) | arXiv:2610.22668 |
| No Attacker Needed (unintentional cross-user contamination in shared-state agents) | arXiv:2604.01350 |
| The Autonomy Tax (defense training breaks LLM agents) | arXiv:2603.19423 |
| Agent Safety Is Action Alignment | arXiv:2606.28739 |
| MemoHarness (agent harnesses that learn from experience) | arXiv:2607.14159 |
| SkillCenter (source-grounded skill library for agents) | arXiv:2607.07676, `github.com/LabRAI/SkillCenter` |
| CHI-Bench (long-horizon, policy-rich healthcare agent workflows) | arXiv:2605.16679 |
| Topology Matters (memory leakage in multi-agent LLMs) | arXiv:2512.04668 |
| Defenses Against Prompt Attacks Learn Surface Heuristics | arXiv:2601.07185 |

Check earlier titles and verified destinations in prior records and `data/publication-aliases.json` when a paper moves. Search both versions and deduplicate coverage by source. A referral or click alone does not establish coverage or adoption.

Keep both tables current. When a new work ships on either line, add it here in the same commit that adds it to `data/publications.json` or `data/open-source.json`. Before each round, also diff the tables against those two files, the Ledger 6 "Cites" column and the hub's weekly records (Inputs item 4). Works shipped between rounds have been missed twice: agentpile in October, and in November arXiv:2611.17639, the ACM version of Auditable Agents, Audit Commons and the companion site.

### Concept Vocabulary to Search Every Round

Coverage on this line often names the idea rather than the artifact, so search the vocabulary alongside the tool names: "auditable AI systems", "agent auditability", "accountability layer" for AI agents, "system of record" for agent decisions, decision replay against live state, rollback and compensation for agent actions, tamper-evident agent audit trails, pre-execution mediation, and post-run attribution in multi-agent systems. For the related lines, add agents acting on a false presupposition or asking before an irreversible act, cross-user contamination in shared agent memory, benign-task failure after agent defense training, and memory leakage between agents.

Apply the citation verification rule without softening it. Most vocabulary matches will be other people writing about the same idea, which is topic-validation. This lane earns its place by catching the minority that name the work.

### Standing Watch Items

- **Baseline and prior-art citations.** Other agent-firewall or agent-auditing projects that use Aegis or Auditable Agents as a comparison baseline. Praetor (arXiv:2604.26274) is the precedent and is already tracked; it reports 12.8% attack success for Aegis against 2.2% for its own method. Search recent agent-security preprints for the same pattern, since a baseline citation is durable evidence that the work is the reference point in its subfield.
- **Standards and regulation.** The Agent Auditability Standard (`aas-1.org`), EU AI Act Article 12 logging and traceability, NIST work on agent security, OWASP agentic releases, and any ISO/IEC JTC1 SC42 agent-audit item. These are the surfaces where a term turns into a requirement.
- **Name collisions specific to this line.** `Auditable AI` is already in descriptive use by FICO, Fraunhofer HHI, IBM, Rezolve AI, Numbers Protocol, and an unrelated company at `auditableai.com`. `AuditBench` is Anthropic's alignment-auditing benchmark and is a separate project. `FORTIS` is the lab name, the benchmark name, and also a bank, a utility, and a hospital chain. Check these before counting any match and record new collisions in `references/disambiguation-registry.md`.
- **Company surface.** `auditable.run` is the PI's own company site, so it is first-party and never counts as coverage. External writing *about* the company does count.
- **Lab-run surfaces.** The following are first-party: both homepage mirrors (`yzhao062.github.io` and `viterbi-web.usc.edu/~yzhao010`), Audit Commons, the companion site, the lab's GitHub and PyPI pages, and the ACM Digital Library page of the lab's own paper. An external project merged into awesome-auditable-ai is list participation, not adoption, and it is not coverage of the lab's work. A merged project's own repository or paper that names a lab work is judged on its own as a candidate.

---

## Dimension 1: Person & Lab

Find coverage that names the PI or lab, regardless of which paper or tool.

Search for: name + university + research area + various contexts (news, interview, podcast, keynote, expert quote, award, fellowship, grant). Also search for lab name and industry partner names (Amazon, NVIDIA, Google, Meta, Anthropic, NSF).

See `references/search-queries.md` § Dimension 1 for the base queries and the known article used as a retrieval check. Include the rows that name Yue Zhao in its research-question blocks in every D1 assignment, even when the search focuses on a paper. Search enterprise editorial publications for quotes attributed to Yue Zhao by name. Pair the name with plain-language topics without requiring paper titles, project names, or words like "interview". Run both open-web and outlet-specific searches. Log each query, engine and result count in `queries.jsonl`, including zero hits. Check the known article before filtering out previous coverage and record the result in the round notes.

## Dimension 2: Tools in Non-Academic Contexts

Major tools (PyOD, TrustLLM, agent-audit, Aegis, ADBench) may appear in industry deployments, government reports, textbooks, or enterprise case studies without naming the PI.

Search for: each tool name + context keywords (enterprise, deployment, production, fraud detection, cybersecurity, government, NIST, federal, textbook, course, patent, Walmart, NASA, Tesla).

See `references/search-queries.md` § Dimension 2 for the full query list.

## Dimension 3: Outlet Sweep

Systematically check each outlet category using `site:` filters. This is the most important dimension for finding coverage the other dimensions miss.

**Categories:** security press, business press, top tech press, editorial AI newsletters, science press, government/policy, industry analysts, university/institutional press and original engineering articles.

**Generation rule:** `references/search-queries.md` § Dimension 3 provides base queries for the highest-priority outlets. For any eligible outlet domain listed in `references/outlet-registry.md` that does not have an explicit query in the query bank, generate one at runtime using this template: `site:{domain} "anomaly detection" OR "AI auditing" OR "AI agent security" OR PyOD OR TrustLLM`. This ensures every eligible outlet is checked without requiring the query bank to enumerate all 70+ domains.

## Dimension 4: Topic Proximity

Search for the broader trending topic and check if the work appears within coverage. This catches indirect coverage where the paper is relevant but not cited by name.

Examples: ChatGPT geolocation trend (connects to DoxBench), OpenClaw security crisis (connects to agent-audit), OWASP agentic AI landscape (connects to agent-audit/Aegis), anomaly detection open-source landscape (connects to PyOD).

See `references/search-queries.md` § Dimension 4 for the full query list.

## Dimension 5: Smart Paper Search

For papers where exact title search fails (most papers), use distinctive result keywords or striking claims from the paper instead.

Examples: "surpassed human performance 95.33% CLADDER" for the causal reasoning paper, "defense training breaks LLM agents 47-77% benign task failure" for The Autonomy Tax.

See `references/search-queries.md` § Dimension 5 for the full mapping table.

## Dimension 6: Citation & Downstream Impact

Track high-level citation metrics, appearances in high-impact journals (Nature, Science), enterprise adoption evidence, and downstream tools built on the work.

See `references/search-queries.md` § Dimension 6 for the full query list.

## Dimension 7: Education, Ecosystem & Global

Search the surfaces where widely-adopted tools spread beyond academic papers and news: education platforms, code ecosystems, non-English press, and developer communities.

**Education & courses:** Kaggle notebooks, Google Colab examples, Coursera/edX/Udemy course materials, university syllabi, YouTube/Bilibili tutorials, O'Reilly/Manning learning paths
**Code ecosystem:** GitHub code dependents (repos that import PyOD), PyPI/conda-forge download stats pages, Hugging Face Spaces built on your tools
**Dissertations & theses:** ProQuest, Google Scholar thesis search, university repository searches
**Non-English coverage:** Chinese tech press (InfoQ CN, CSDN, Zhihu, WeChat public accounts), Japanese (Qiita, Zenn), Korean (Tistory, Velog), European (Heise, Le Monde Informatique, etc.)

See `references/search-queries.md` § Dimension 7 Education/Ecosystem for queries.

## Dimension 8: PDF Deep Search (Government, Think Tank, Industry Reports)

**This is critical and cannot be skipped.** Web search does not index the text inside PDFs from government reports, congressional testimony, think tank whitepapers, and industry reports. Citations of your work inside these documents are the highest-impact coverage (Tier 0) and are routinely missed by Dimensions 1-6.

### Strategy

1. **Identify candidate PDFs** — search for government/think tank reports on topics your work addresses (AI agent security, anomaly detection, LLM trustworthiness, AI auditing). Collect the PDF URLs.
2. **Fetch and search inside each PDF.** Download the PDFs into one folder, write its `log.tsv`, and run the intake command in "Browser Download Handoff" below. It searches the text and the addresses behind link text for every tool name, paper title, arXiv ID, DOI, OpenReview ID, and repository. Do not search by author name: the author position varies, so most citations of a lab paper never print "Zhao". When a host refuses the script, try Computer Use and queue unresolved addresses. GAO, NSA, `media.defense.gov`, the Transportation and NOAA repositories, McKinsey, BCG, and PwC refused scripts on 2026-12-21. Congressional Research Service reports are open to scripts through the catalogue at `https://www.everycrsreport.com/reports.csv`.
3. **Verify and classify** — if found, note the exact page, footnote number, and surrounding context.

### High-priority PDF sources to search

**U.S. Government (highest priority):**
- **U.S. Senate committee reports** — HSGAC, Commerce, Judiciary, Armed Services (AI-related)
- **U.S. House committee reports** — Science, Homeland Security, Financial Services
- **NIST special publications** — AI RMF updates, AI agent security, AI 100-series
- **GAO reports** — AI technology assessments, Science & Tech Spotlight series
- **CRS reports** — Congressional Research Service AI analyses
- **Federal agency AI strategies** — DOD (JAIC/CDAO), DOE national labs, HHS, Treasury/OCC, SEC, CFTC, Federal Reserve
- **White House** — AI executive orders, OMB memoranda, OSTP reports, CEA reports
- **NSF** — program solicitations, dear colleague letters mentioning anomaly detection or AI safety

**International Government (high priority):**
- **EU** — AI Act impact assessments, ENISA reports, EU AI Office publications
- **UK** — AI Safety Institute reports, DSIT AI regulation papers, Alan Turing Institute policy briefs
- **Canada** — ISED AI strategy, Canadian Centre for Cyber Security
- **Australia** — Department of Industry AI reports, eSafety Commissioner
- **Singapore** — IMDA Model AI Governance Framework
- **OECD** — AI Policy Observatory reports, OECD AI Principles implementation documents
- **UN** — UNESCO AI ethics recommendations, ITU AI reports
- **G7/G20** — Hiroshima AI Process documents, AI governance communiques

**Think tanks & policy institutes:**
- Brookings, RAND, CSET Georgetown, Stanford HAI, FLI, CAIS, Partnership on AI
- Center for Data Innovation, Information Technology and Innovation Foundation (ITIF)
- Centre for International Governance Innovation (CIGI)

**Foundation model companies (Tier 0 if they cite your work):**
- **OpenAI** — system cards (GPT-4, GPT-5, o1, o3), safety reports, preparedness framework documents, red teaming reports
- **Anthropic** — model cards, responsible scaling policy documents, safety research reports
- **Google DeepMind** — technical reports, Gemini system cards, safety evaluations
- **Meta AI** — Llama model cards, system cards, responsible use guides
- **Mistral** — model documentation, technical reports
- **xAI** — Grok system cards and technical reports
- **Cohere** — model cards, safety documentation
- **Microsoft** — Phi model cards, responsible AI reports, Azure AI safety documentation
- **Amazon** — Titan model documentation, AWS AI safety reports

These companies publish system cards and safety evaluations as PDFs or long-form web pages that reference academic benchmarks (TrustLLM, HELM, etc.) and tools. They also publish blog posts with embedded citations. Search both the HTML pages and any linked PDFs.

**Standards bodies:**
- ISO/IEC (AI standards series), IEEE SA, OWASP (agentic AI PDFs)
- MITRE ATLAS documentation

**Industry whitepapers & analyst reports (Tier 0 if they cite your work by name):**
- McKinsey, Deloitte, PwC, Accenture, EY, KPMG, BCG, Bain
- Gartner, Forrester, IDC research reports

### Known citations found via this dimension

- **U.S. Senate HSGAC** — "Hedge Fund Use of Artificial Intelligence" (Jun 2024), footnote 119 cites TrustLLM on page 25
- **FLI AI Safety Index** — Winter 2025 PDF uses TrustLLM as an official benchmark

### Why web search misses these

Government PDFs are hosted as static files (e.g., `.senate.gov/wp-content/uploads/...pdf`), and the search tools available to scripts rarely reach the text inside them. Google in a browser does better. On 2026-12-21 the first results page for ten arXiv IDs held six government or European Commission documents that cite a lab work, among them a NIST special publication; five were already on file and the sixth, on `gear.doe.gov`, was a new lead. Use both routes: collect candidate documents by topic and search inside them, and send the identifier queries to the browser session (see "Browser Download Handoff").

---

## Output

Write all results to `news-coverage-audit.md` at the project root.

### Citation Verification Rule

**An item only counts as coverage if the article names or cites at least one of:**

1. A specific paper title or tool name (PyOD, TrustLLM, Aegis, agent-audit, etc.)
2. The PI by name ("Yue Zhao")
3. The lab ("FORTIS")
4. A co-author by name in the context of the specific paper/tool
5. An institutional attribution ("researchers from USC", "a USC team") in the context of the specific paper/tool
6. A direct link to the project URL, repo, or arXiv paper

**Verify attribution in the original body or PDF.** Use snippets for discovery only. Hold blocked pages for follow-up. Items attributed to co-authors or institutions should note this in the entry (e.g., "names: first author X, USC affiliation — Yue Zhao is co-author").

Items that only cover the same **topic** your work addresses (e.g., "AI agent security is important" without naming your tools) are **not coverage**. These may be useful as context for grant narratives but must be placed in a separate **"Topic Validation (Not Direct Coverage)"** appendix, clearly marked as not naming your work.

### Tier Structure

All tiers below require the citation verification rule above. If a result does not name or cite your work, it does not belong in any tier.

| Tier | Definition | Examples |
|------|-----------|----------|
| **Tier 0** | (a) Government reports (U.S. or international: legislative, executive, federal/national agency), international body reports (OECD, UN, EU), or official standards documents; (b) Technical reports, system cards, safety reports, or model cards from major foundation model companies (OpenAI, Anthropic, Google DeepMind, Meta AI, Mistral, xAI, Cohere, etc.); (c) Major consulting/analyst firm reports (McKinsey, Gartner, Forrester, Deloitte, etc.) — all that cite your work by name | U.S. Senate report citing TrustLLM, OpenAI system card citing TrustLLM, Anthropic safety report citing anomaly detection benchmark, Gartner report citing PyOD |
| **Tier 1** | Mainstream tech/business/security press, major research institutions (national labs, Hoover, Microsoft Research), or high-impact policy reports that name your work | FLI AI Safety Index using TrustLLM, LLNL article naming TrustLLM, Nature Biotechnology citing DrugAgent |
| **Tier 2** | Industry press, institutional PR, or dedicated features that name your work | "DrugAgent" in MarkTechPost, "Yue Zhao" in USC Viterbi News, Databricks blog naming PyOD |
| **Tier 3** | Dedicated blog posts, tutorials, or platform integrations naming your tool | KDnuggets PyOD tutorial, Databricks Kakapo built on PyOD, DEV Community Aegis post |
| **Tier 4** | Awards, recognitions, encyclopedia entries | Amazon RA, NVIDIA Grant, Grokipedia entry |
| **Tier 5** | Academic community only (Hugging Face, alphaXiv, etc.) | Paper pages, GitHub stars, Moonlight reviews |

Separate appendix (not a tier):
- **Topic Validation** — articles covering the same topic area without naming your work. Useful for grant narratives ("our research addresses concerns raised in McKinsey's 2026 report on agentic AI security") but not website news items.

#### Tier 0(b) extension: foundation-model-company careers pages

A first-party foundation-model-company job posting that names a FORTIS tool as expected operational tooling (e.g., the OpenAI "Technical Intelligence Analyst" Qualifications block naming PyOD as anomaly-detection tooling) qualifies as Tier 0(b)-equivalent **only when all of the following hold**:

1. **First-party host.** The canonical URL is the company's own careers domain (`openai.com/careers/...`, `anthropic.com/jobs/...`, `deepmind.google/careers/...`, `ai.meta.com/careers/...`, etc.), not a Greenhouse / Lever / Ashby / DFJ Growth / Glassdoor / LinkedIn / Indeed mirror. ATS mirrors are kept under `mirrors[]` in the candidate record but never count as the load-bearing citation.
2. **Tool named as operational tooling, not background literature.** The mention sits in Qualifications, Responsibilities, or Tech Stack as a tool the hire is expected to use, not in a "see also" or "related work" footnote.
3. **Durable snapshot exists.** A Wayback Machine archive URL OR a committed local sidecar pair (HTML + PDF in `news-snapshots/<slug>-<YYYY-MM-DD>.{html,pdf}`) is in the repo, with a Markdown index file documenting the live URL, capture date, verification method, and verbatim quote. Save public sidecars from the browser. A public posting needs no login. Verify the PDF with `python -I skills/news-search/scripts/pdf_term_scan.py <pdf_path>`.

When all three hold, the candidate goes into Ledger 1 (Government/Policy citations) under Tier 0(b) with a Source URLs row that includes the live URL, mirror URLs, and the snapshot index path. The #8g precedent (`news-snapshots/openai-careers-technical-intelligence-analyst-2026-05-07.md`) is the reference shape; new entries follow that index format.

If the live URL is reachable but no snapshot exists yet, set `tier_guess: phase_b_priority` and `status: paywall_or_blocked` (or `candidate` with a snapshot-pending note in `notes`). Do not promote to Ledger 1 from a snippet alone — careers pages go stale within weeks of the role being filled, so an unsnapshotted Tier 0(b) claim becomes unverifiable as soon as OpenAI / Anthropic rotates the URL.

Non-FM-co careers pages (Wells Fargo, Capital One, JPMC, Pfizer, Goldman, etc.) follow the same snapshot-or-hold rule but classify under Ledger 3 (ecosystem adoption — enterprise operational adoption evidence), not Ledger 1 / Tier 0(b). Only foundation-model companies get the Tier 0(b) lift; the rationale is that FM-co operational tooling decisions are themselves treated as authoritative signal in the way GAO / NIST PDFs are. A non-FM enterprise JD naming a tool is operational adoption evidence comparable to a code import or vendor whitepaper, which is Ledger 3 territory; it is not third-party media (Ledger 2) and it is not a government / FM-co citation (Ledger 1).

### Required Sections in Output File

`news-coverage-audit.md` holds evidence, not process. Keep it to these sections, in this order:

1. **Summary Statistics**: rows and counted items per ledger, each with its counting basis, plus the patent line. No combined total, because the ledgers measure different things and overlap. The patent line counts distinct inventions. Before a new patent row counts, intersect its Google Patents "Also Published As" and priority lists with the numbers already on file; merge a family member into the older row. Only a number in the verdict's `family` field makes two patents one family. A number in the notes may name a different invention, and reading the notes as family lists dropped seven patents on 2026-11-17. On 2026-10-17 two of 13 new patent rows were family members of existing rows, and an earlier round had counted a US continuation twice.
2. **Run History**: one table row per round (method, net new by ledger, headline result).
3. **Coverage ledgers**, each ending in a count line computed from its own table:
   - **Ledger 1, Government/Policy citations** (Tier 0) and **Ledger 1b, Government technical reports**
   - **Ledger 2, External media** (Tier 1-2)
   - **Ledger 3, Ecosystem adoption** (Tier 3). High-value types get one row each: patents, theses, courses, preprints with in-body use, enterprise documents, organization-owned code, framework integrations, documentation, specifications, podcasts and datasets. Retain older cluster rows and their archived examples without adding automated listings.
   - **Ledger 4, First-party/community** (not external coverage)
   - **Ledger 5, Awards and recognitions** (Tier 4)
   - **Ledger 6, Agent-auditing line, external academic citations**, and **Ledger 7, Scientific uptake**
4. **Upcoming Visibility Opportunities**: open consultations and calls, each confirmed on its official page with its closing date.
5. **Negative Results**: outlet classes searched with no hit, each with the date last checked. A class with a counted hit is not a negative.
6. **Topic Validation**: sources on the same topic that name no work.
7. **Citation Affiliation Evidence**: the summary from the citation-audit hook.

Everything else a round produces goes to `external-research/news-coverage-rounds.md` (newest round first) or to its run folder under `external-research/`. That covers the method write-up, held and unverified items, corrections, the registry harvest summary, the propagation note, and the old-to-new row map when rows move between ledgers. The per-item coverage matrix lives in `news-coverage-matrix.csv` or the run folder. `build_identity_index.py` reads the round notes as well as the audit, so moving text there keeps it in the dedup index.

### Incremental Updates

A targeted run follows the same split: counted rows into the ledgers, one Run History row, and its notes into the round-notes file. Never overwrite an earlier round's notes.

### Downstream Handoff: Propagate Confirmed Findings to the Public Site

`news-coverage-audit.md` is an internal evidence ledger. It is not what anyone outside the project reads. Every round must therefore end with an explicit decision about which confirmed findings belong on the public site, because a Tier 0 discovery that never reaches `opensource.html` produces no external value.

Run this step after the audit file is written, never before, so that only verified rows propagate.

1. **Select.** From this round's newly confirmed rows, take the ones that change the public impact story: Tier 0 government, international-body, standards, or foundation-model-company citations; Tier 1 items from national labs and major research institutions; and any third-party use of a lab artifact as a baseline or as adopted tooling. Skip Tier 3 through Tier 5 unless a card's headline count is now stale.
2. **Map to the impact cards.** `opensource.html` carries one `impact-card` per project family (PyOD, Agent Auditability Line, ADBench, TrustLLM, Recent Institutional Visibility, TDC, DoxBench). Add each finding as a row in the matching card, using the existing `Type | Evidence | Source` column shape and the established `impact-type` badge classes. Create a new card only when a project family has enough confirmed evidence to stand on its own.
3. **Refresh the derived numbers on every surface, then prove it.** This step has been skipped or half-done in more than one round, so it is now a table and a gate rather than a reminder. The patent count once read 12 in the audit and 15 on the site at the same time. The bio's geography list stayed at "Europe, Asia, and the Middle East" for a full round after Brazil was already counted in Ledger 1.

   `news-coverage-audit.md` is the source of truth. Every surface below quotes it, so a finding that changes a figure changes all of them in the same commit.

   | Surface | What it carries | Check before closing the round |
   |---|---|---|
   | `opensource.html` | Impact cards per project family, the External-adoption blurb, the patent row, book and course counts | Does a new Tier 0 or Tier 1 row belong in a card? Do the quoted counts still match the audit? |
   | `files/bio.txt` | The adoption sentence: institution classes, geography, patent count, foundation-model-company naming | Does the geography list cover every country now in Ledger 1? Is a newly named institution class present? |
   | `index.html` | The PyOD one-line summary, plus a `PRERENDER:bio` block generated from `files/bio.txt` | Edit `files/bio.txt`, then run `python scripts/prerender_pages.py` to regenerate the block. Never hand-edit inside the markers. |
   | `llms.txt` | The Institutional Adoption section, which is what a model reads when asked about the lab | Does it name the new Tier 0? This surface is easy to forget because no human reads it. |
   | `cv/cv-full.tex`, `cv/cv-1page.tex` | Award source links and grant rows | Do the linked pages still name the PI? Dead or non-naming award links are defects, see below. |
   | `citation-affiliation-audit.md` | The bibliometric half | Freshness-gated hook, see the citation-audit integration section. |

   **The gate.** `scripts/ci_check_site.py` carries `check_impact_claims_agree`, which reads each figure from `news-coverage-audit.md` and fails the build when a surface disagrees. When this round introduces a figure that will appear on more than one surface, add it to that function's `CLAIMS` table in the same commit. A number quoted by only one surface needs no row. A number quoted by two surfaces does, because that is where drift starts.

   **Check the award links while you are here.** A link that returns HTTP 200 is not evidence: fetch each award URL on the public surfaces and confirm the page actually names the PI. The 2026-08-13 round found two dead NortonLifeLock links redirecting to a generic corporate blog, and a Capital One Research Award cited to a USC Viterbi news page that returns 200 and contains no occurrence of "Zhao".
4. **Keep the wording calibrated to the evidence.** Carry the audit's caveats onto the site rather than dropping them. Attribution that names only a tool and not the PI stays described that way. A co-authored project stays described as co-authored. Adverse coverage, such as a CVE advisory, is evidence of reach and does not belong in a card that reads as endorsement.
5. **Record what was propagated.** Add a short "Propagated to site" note to the round's entry in `external-research/news-coverage-rounds.md` listing which rows reached which cards. A later reader can then tell a finding that was never surfaced from one that was deliberately held back.

The reverse direction also holds: when a public claim on the site cannot be traced to a row in the audit, treat that as a defect in the site, not as evidence the audit is incomplete.

### Browser Download Handoff

Full, Quick and PDF runs use the numbered handoff once for the remaining downloads, Google queries and site searches. Other modes with outstanding sites or files use `make --pending-only`. The coordinator runs the list with Computer Use in this session when available. Limit the browser task to reading and saving files. Handle repository edits separately. Leave only unresolved work for a separate browser session. Keep the numbered log and saved files together so the next session resumes them.

Run these commands from the repository root. The run folder is `external-research/news-search-<date>/`.

1. **During the round**, add each unresolved public document to `download-queue.tsv` in the run folder (tab-separated, header `url` and `why`), and create the file even when it holds only the header. Candidates with `status: paywall_or_blocked` join the list on their own. Queue reports, papers, theses, and news articles; exclude automatic summaries and duplicate links.
2. **After the first verification pass**, write the list once. Save the round's candidates as `candidates.jsonl` in the run folder first. Use the live browser before the site handoff and include the path to any unfinished list in the final report:

   ```
   python skills/news-search/scripts/cua_handoff.py make external-research/news-search-<date>
   ```

   Keep item numbers stable once the session starts. Reuse the existing `CUA-HANDOFF.md` and `log.tsv` on resume. Archive the list with the run. See `references/cua-handoff.md` for the fixed rules and searches.
3. **For early captures and again when the numbered session finishes**, scan what it saved:

   ```
   python -I skills/news-search/scripts/cua_handoff.py intake external-research/news-search-<date> ~/Downloads/news-search-<date>
   ```

   For early captures, substitute the separate capture folder for the Downloads path. Use the [same log header](references/cua-handoff.md#return-log) with a leading tab for the empty item. The command prints each hit with its page and context, and names every item without a log line, file without an address, and file without readable text. It records all documents in `documents-scanned.tsv`. Treat a hit as a candidate: open the document, apply the citation verification rule and the author-overlap check, and merge verified rows before updating the site. If the round has closed, file later returns as a separate batch with their own Run History row. Short names such as BOND also match ordinary words.
4. **The next full handoff** carries forward unresolved downloads except those explicitly skipped. Log early browser captures and scripted files with a blank `item`. Carry unfinished site scopes forward from the round notes.

**File each return in its own round.** While a round is active, merge browser results into its working candidate file and update resolved blocks. At filing, set `status: counted`, `ledger` and the verified `final_tier` for each counted row. Leave the tier empty for untiered ledgers. Save the full set of final records to the run folder's `candidates.jsonl`. For late returns after closure, update matching records or append new ones directly in the original run folder's `candidates.jsonl`. Preserve all other records and leave the current round's working file alone.

**Report verified gains first.** Report new T0 and T1 documents separately, then new courses. Name each new high-tier source, work, quote locator, ledger row and discovery route. Deduplicate by document identity across routes, including T0(b) in T0. Use the filed `final_tier` for these totals. Exclude previously counted documents, provisional labels, held candidates and uncounted rows. If either tier has no new evidence, specify the completed searches and any gaps. Report the other ledgers as usual.

---

## Run Modes

| Mode | When | Dimensions to run |
|------|------|-------------------|
| **Full audit** | Once per semester, before portfolio updates | Priority sources, D1-D8 and D10, the [[citation-audit]] freshness check and browser handoff |
| **Targeted** | After a specific paper acceptance or tool release | Dims 1, 3, 4, 5 scoped to that item, plus D8 when policy or PDF evidence is plausible |
| **Quick check** | Before grant submissions | Priority sources and dimensions 1, 6, 8, 10 (citations, impact, government PDFs, external deep research) |
| **Topic monitor** | When a trending topic connects to your work | Dim 4 only, focused on that topic |
| **Ecosystem check** | Before broader-impact statements | Dim 7 (education, code ecosystem, global) |
| **PDF deep search** | Before tenure materials or when a specific gov report is suspected | Dim 8 only, with candidate PDF list |
| **Download intake** | When the browser session has filled the save folder | No search: step 3 of "Browser Download Handoff" |
| **Affiliation audit** | Before tenure / promotion, after major citation milestones | Invoke the standalone `/citation-audit` skill (was D9 here before; split out as its own skill at `skills/citation-audit/SKILL.md`) |
| **External deep research** | After automated audit, as a complement pass | Dim 10 (external LLM deep research) |

**Every mode above except the download intake also runs the Standing Lane** (Auditable AI and agent auditability), on top of the dimensions listed for that mode. The Dimensions column says what varies by mode; the Standing Lane does not vary. See "Standing Lane: Auditable AI and Agent Auditability" above for the artifact table, the concept vocabulary, and the watch items.

---

## Dimension 10: External LLM Deep Research

**Purpose:** Use external deep research tools (ChatGPT Deep Research, Gemini Deep Research, Claude on claude.ai, or similar) as a complement to the automated Dimensions 1-8. These tools have browsing capabilities, PDF reading, and search strategies that differ from Claude Code's WebSearch, and consistently find items the automated audit misses.

**Why this matters:** In practice, external deep research tools found the NIST AI 100-2e2025 citation, a third FLI AI Safety Index edition, 5 additional patents, and non-English coverage in Korean/German/Spanish that the automated audit missed entirely. These tools are not a substitute for the structured audit (they lack the systematic coverage and verification discipline), but they are a strong complement.

### How to run

1. After completing Dimensions 1-8 and reading the freshness state of the standalone citation-audit hook, generate a self-contained prompt for external deep research tools. Include the automatic aggregation exclusions. The prompt should include the full tool/paper inventory, what to search for, and the citation verification rule. See `references/search-queries.md` for the base query bank, and allow searches beyond it.
2. Run the prompt in 1-3 external tools. Different tools have different search indices and browsing capabilities; running multiple increases coverage.
3. Save the raw output to `external-research/` in the project root. Name each file by source and date: `{source}-{YYYY-MM}.md` (e.g., `chatgpt-deep-research-2026-04.md`, `gemini-2026-04.md`, `claude-2026-04.md`). Date the files so future runs know what was already searched and when. Running once per quarter is sufficient; monthly if a major release or conference just happened.
4. Diff the external findings against the existing audit. Use an agent to extract only genuinely new items (not already in `news-coverage-audit.md`).
5. For any Tier 0 claims (government, NIST, foundation model system cards), **manually verify** by opening the source PDF and searching for the tool name. External deep research tools hallucinate citations at a non-trivial rate.

### What external tools find that automated search misses

- **Government PDFs:** NIST publications, congressional reports, agency toolkits. These tools can browse and read PDFs that WebSearch cannot index.
- **Patents:** Google Patents searches with natural language are more effective through browsing tools than through API queries.
- **Non-English coverage:** Deep research tools handle multilingual searches better and find content on platforms (Bilibili, Tistory, ichi.pro) that site:-scoped web search misses.
- **Older coverage:** Blog posts and tutorials from 2018-2020 that have fallen out of search engine rankings but are still live.

### What they get wrong

- **Hallucinated citations:** A deep research tool may claim a PDF contains your tool name when it does not. Always verify Tier 0 claims manually.
- **Name collisions:** "Aegis" matches many unrelated projects. "BOND" matches biology papers. Verification is mandatory.
- **Stale or broken links:** Some URLs returned may be dead. Check before adding to the audit.

---

## Cross-skill: citation-audit integration

Bibliometric citation-affiliation audit (formerly Dimension 9 inside this skill) now lives in its own skill at `skills/citation-audit/SKILL.md` (slash command: `/citation-audit`). The two skills divide the external-impact landscape:

- **news-search** (this skill): editorial coverage. Press, blogs, government PDFs, ecosystem, deep-research-tool output. Output: `news-coverage-audit.md`.
- **[[citation-audit]]**: bibliometric coverage. Citing-paper author affiliations via OpenAlex and Dimensions Analytics. Output: `citation-affiliation-audit.md`.

The "Full audit" mode of this skill hooks citation-audit results into the editorial report so the final `news-coverage-audit.md` captures both sides of impact evidence. The hook is freshness-gated, not always-on, because a full citation audit takes 30-80 minutes and may not be appropriate every time news-search runs.

### Hook procedure

When running the "Full audit" Run Mode, perform the following before writing `news-coverage-audit.md`:

1. Check whether `citation-affiliation-audit.md` exists at the project root.
2. If **missing**: tell the user "Citation affiliation audit has never run on this project; recommend running `/citation-audit --source both` (or `--source openalex` if no Dimensions credentials) before the news-search full audit." Do not auto-invoke the long citation audit without confirmation.
3. If **fresh** (mtime within the last 30 days): write a summary under `## Citation Affiliation Evidence` in `news-coverage-audit.md`. It gives the generation date and run status per source, the Tier 0 and Tier 1 row, citing-paper and organization counts, every Tier 0 organization by name, and the Tier 1 organizations by category with counts. It links to `citation-affiliation-audit.md`, which stays the only copy of the tables.
4. If **stale** (mtime older than 30 days): write the same summary under `## Citation Affiliation Evidence (stale, regenerate via /citation-audit)` and surface the staleness to the user.

The hook never re-runs the citation audit silently; that decision belongs to the user.

### Why a summary, not the full tables

Until 2026-10-17 this hook embedded the full tables verbatim, on the reasoning that a reader of the audit should not have to follow a link. The embedded copy became a second source of truth that drifted. A May copy sat under a September canonical file until the 2026-10-02 round replaced it, and the copy added about 200 lines to the audit. Naming every Tier 0 organization keeps the audit self-contained for a reader, and the tables live in one file that the citation-audit script regenerates.

### Why the hook is one-way

The hook is news-search reading citation-audit's output, not citation-audit calling into news-search. This keeps the two skills independent: the citation-audit pipeline (OpenAlex / Dimensions DSL, Tier 0 / Tier 1 regex patterns, per-source coverage merging) does not need to know anything about editorial-coverage discovery. The single integration surface is the `citation-affiliation-audit.md` file, which both skills agree on as the contract.
