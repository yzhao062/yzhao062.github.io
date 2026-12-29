# Foundation Model Cards and Reports, December 28, 2026

The four priority indexes yielded no new Tier 0 coverage. I rechecked all linked entry points during this round, including earlier negative records. One additional third-party dataset met the Tier 3 review criteria.

| Index | Entries | Distinct starting URLs | Material inspected |
|---|---:|---:|---|
| [Anthropic](https://www.anthropic.com/system-cards) | 24 | 24 | 24 PDFs, including the December Opus and Sonnet card |
| [OpenAI](https://deploymentsafety.openai.com/) | 41 | 41 | 41 published HTML cards and updates, plus 62 PDF links to reports and related papers |
| [Google DeepMind](https://deepmind.google/models/model-cards/) | 68 | 63 | 47 HTML pages and 16 PDFs from the index, with linked model cards, safety reports and technical papers |
| [Google Health](https://developers.google.com/health-ai-developer-foundations/) | 10 | 10 | Overview and nine model hubs, 11 model cards and 10 PDF reports or related papers |

I read full extracted text and links with the repository scanner, including PDF appendices, plus extra terms for TDC, FrontierPhysics and agent auditing. I also ran the repository intake over 209 PDF URLs covering 8,471 pages, including versions and companion papers. These totals include the supplementary search. They count URLs and pages, not independent works. Text in images without a text layer can escape this check. I followed card and report links without crawling every bibliographic reference.

Of 506 distinct URLs in the inventory, 496 yielded readable text across 490 distinct file hashes. The 496 comprise 209 PDFs, 217 HTML documents and 70 Markdown files. The supplementary search sampled Meta, Mistral, xAI, Cohere, Amazon and Microsoft and checked two Trillion Labs aliases and a dataset. The publisher field identifies the discovery route and can include a linked reference by another author.

## Findings

- [Anthropic's Opus and Sonnet 5.6 card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card), p. 221, lists FrontierPhysics within the Artificial Analysis index. Ledger 1 #43 already records this component.
- [MedGemma 2](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card), [TxGemma](https://developers.google.com/health-ai-developer-foundations/txgemma/model-card) and [Tx-LLM](https://arxiv.org/pdf/2406.06316) refer to TDC. Ledger 1 #41, #8f and #15 cover those releases.
- [TxGravity](https://huggingface.co/trillionlabs/TxGravity-30B-A5B-Open) matches Ledger 3 #1090. The A6B address redirects to A5B and both files have the same SHA-256 hash.
- [DILI Xu](https://huggingface.co/datasets/liuganghuggingface/moldata-dili_xu) supplies a table with 475 rows according to its card, with the full observations in a separate file. The author credits TDC and cites the paper. This is a Tier 3 dataset candidate. The repository file list confirms both data files, and I did not independently recount the rows.
- Eighteen documents contained unrelated names or substrings, including CADBench in Grok, Pyoderma in a MedGemma report, CritPt in Claude Fable 5, and the Trojan Detection Challenge in Gemini 1.5.

## Limits

Seven supplementary resources account for ten failed HTTP routes. Meta returned 400 for Muse Spark and three responsible-use guides. Mistral Small 4 and Large Instruct 2407 returned 401 for the Hugging Face README routes, though I read both Mistral documentation pages. Microsoft's former Image 2.5 PDF returned 404 under both suffix variants. These remain outside the full local text scan. The inventory identifies exact URLs. Browser work belongs to the coordinating agent.

I checked the web reader as a second route. Searches within the four Meta PDFs and the Mistral Large page found no matches for FrontierPhysics, TrustLLM, agent-audit, ADBench or Therapeutics Data Commons. The web reader could not access the other two resources.

The query log gives matched terms including repeats for document scans, listing counts for indexes and result counts for searches. The candidate file retains nine known evidence URLs and one new dataset. The inventory and full verdicts include the other checks.
