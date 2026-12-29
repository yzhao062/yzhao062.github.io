# D2 Careers on December 28, 2026 (Pacific Time)

See the [subsequent browser checks](README.md) for Meta, xAI, DeepSeek, Kimi and MiniMax. The access limits below describe the initial pass.

No verified T0(b) job posting emerged from 22,201 descriptions. [OpenAI](https://openai.com/careers/search/) listed 874 job IDs and [Anthropic](https://www.anthropic.com/careers/jobs) listed 737. Each set matched its public employer feed in both directions. The scans covered all listed descriptions. [Google DeepMind](https://www.google.com/about/careers/applications/jobs/results?company=DeepMind) returned 117 jobs across six pages. All 117 individual pages exposed qualifications and responsibilities.

## Sources and Counts

- Employer feeds yielded 21,775 distinct job URLs with nonempty descriptions. Of 330 public endpoint probes, 129 resolved (68 Ashby, 56 Greenhouse, 5 Lever), 118 listed jobs and 201 returned HTTP 404. Some probes tested alternative slugs. These counts do not represent unique employers. The feed coverage includes OpenAI, Anthropic, Mistral AI (289), Perplexity (153), Cohere (141), Together AI (82), Runway ML (22) and Ai2 (21).
- Google Careers yielded 426 distinct job IDs. The 117 DeepMind roles and 347 targeted follow-up results shared 38 IDs. The extra 309 roles represent a sample of Google.
- The scan used 446 entries in [terms.txt](terms.txt), including publication titles, short names, arXiv IDs, software names, repository paths and qualified imports for ambiguous package names. The 34 matched descriptions used generic phrases such as “diffusion models”, the defense system Aegis or the words “from auditable”.
- Apple, Google and Amazon each received 23 native searches. Apple returned 28 distinct detail links on the first results page for Therapeutics Data Commons. Amazon returned four results for agent-audit. No exact use appeared on these two result surfaces. Both stay outside the description total. Google follow-up pages are included above.
- xAI returned HTTP 403 and the tested xAI feed slugs failed. Meta required client-side rendering. Perplexity blocked the direct careers request but its Ashby feed returned job descriptions. Web index searches for Microsoft, finance and other corporate careers sites were partial. None of these probes certifies a complete board scan.

## Evidence

[Inventory](inventory.tsv) reports every resolved feed and both Google groups. [Query log](../queries.jsonl) includes failures. For feed searches, n_results counts descriptions with raw term hits. For native searches, index checks and web queries it counts returned rows or links.

A web search for careers pages also returned a [Korean patent](https://patents.google.com/patent/KR102991035B1/en) and its [application](https://patents.google.com/patent/KR20250061604A/en). Count the family once. Description [0120] names PyOD kNN as an option for database anomaly detection. The claims omit PyOD. A separate personal blog uses PyOD and falls outside the requested source scope. Both decisions are in [candidates.jsonl](../candidates.jsonl).
