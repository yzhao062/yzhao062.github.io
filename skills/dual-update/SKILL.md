---
name: dual-update
description: Keep the website, CV, GitHub, ORCID, MyViterbi, Google Scholar, Hugging Face and OpenReview consistent. Use for papers, awards, grants, appointments, service, teaching, students, software, biographies, research interests, lab names, impact figures, author identity links and other content these profiles share.
---

# Dual Update: Website, CV, and GitHub Profile

When the user adds or updates content that exists on more than one surface, **update every affected surface in the same pass**. Never update one and forget another.

Use the website and CV in this repository to check the corresponding public profiles.

| Surface | Location | Kind |
|---|---|---|
| Website | this repo | HTML and JSON |
| CV | `cv/` in this repo | LaTeX, compiled to a distributed PDF |
| GitHub profile README | `../yzhao062/README.md`, repo `yzhao062/yzhao062` | Markdown, rendered at <https://github.com/yzhao062> |
| USC-FORTIS organization page | the organization description, and `profile/README.md` in repo `USC-FORTIS/.github`, cloned at `../USC-FORTIS.github` | Organization metadata and Markdown, rendered at <https://github.com/USC-FORTIS> |
| ORCID | 0000-0003-3401-4921 | Biography and keywords |
| USC Viterbi faculty directory | MyViterbi | Professional Biography and Research Summary |
| Google Scholar, Hugging Face and OpenReview | Public profile URLs in `index.html` under `sameAs` | Research interests and expertise |

The file mapping covers the website and CV. See the profile sections below for which external records to check and when to publish.

## Content Type → File Mapping

| Content type | Website file(s) | CV file(s) | Notes |
|---|---|---|---|
| **Publication** (peer-reviewed) | `data/publications.json`, `files/yue-zhao.bib` | `cv/cv-full.tex` (Publications section) | Website JSON uses structured fields; CV uses `\item` in `benumerate`. Match venue, year, authors, and title format. Also sync the public BibTeX `files/yue-zhao.bib` (linked from `publications.html`, fetched by `bib-viewer.html`): use the accepted venue's BibTeX type and venue field, for example `@inproceedings` with `booktitle` for conference or workshop papers and `@article` with `journal` for journal papers. Also check `data/lab-members.json` for co-authors. |
| **Preprint / under submission** | `data/publications.json` (section `"preprint"`), `files/yue-zhao.bib` | `cv/cv-full.tex` (Preprints section) | Add to all three. Website preprints render on `publications.html` via the JSON `section: "preprint"` entries. In `files/yue-zhao.bib` a preprint is an `@article` with `journal={arXiv preprint arXiv:...}`; on acceptance, switch that entry to the accepted venue's BibTeX type and venue field, year, and final venue text. |
| **Award / Grant** | `index.html` (Awards section) | `cv/cv-full.tex` (Awards section) | Both use chronological order, newest first. |
| **Service role** (reviewer, AC, editor, organizer) | `services.html` | `cv/cv-full.tex` (Services section) | Match the sub-category (organizing, editorial, AC/reviewer, journal reviewer). |
| **Institutional leadership appointment** (institute/center director, associate director, or similar named USC role) | `services.html` (Institutional Leadership); optionally `files/bio.txt` as a current-profile surface | `cv/cv-full.tex` (Services → Institutional Leadership) | Use the exact title from the offer letter, and a finite term (`2026-2027` in HTML, `2026--2027` in LaTeX). Never write `Present` and never infer months the letter does not state. The dated CV and services records stay accurate after the term. If `files/bio.txt` says the appointee currently serves in the role, revise or remove that clause after the term. Keep it out of Professional Experience, which holds employment and external advisory roles. Link the institute's home page, not its leadership page, which may not list the appointee yet. |
| **Teaching course** | `teaching.html` | `cv/cv-full.tex` (Teaching section) | Include semester, course number, title, enrollment if known. |
| **PhD student** | `data/lab-current-phd.json`; alumni in `data/lab-phd-alumni.json` | `cv/cv-full.tex` (PhD Students section; alumni subgroup) | Update the Ph.D. roster and links on the USC-FORTIS GitHub profile. After a defense, move the record to the alumni file, which uses the same card renderer. |
| **Open-source project** | `data/open-source.json` | `cv/open-source.tex` (**auto-generated**) | Edit JSON only, then run `python scripts/generate_cv_open_source.py`. Do NOT edit `cv/open-source.tex` directly. |
| **Research direction / keywords** | `index.html` (Research section), `includes/sidebar.html` (Research Interests), `files/bio.txt`, `llms.txt` | `cv/research.tex` (shared slogan and questions), `cv/cv-full.tex` and `cv/cv-1page.tex` (Research Summary section) | Use Learning from Data (Anomaly Detection), Acting for Us (Auditable AI Systems, current focus) and Living with Us (The Social Development of AI Agents), in that order. Keep titles and questions in cv/research.tex aligned with the homepage and llms.txt. The social development of AI agents is a new research direction. Anomaly detection is an established program. Only Auditable AI and Anomaly Detection are open-source ecosystems. Preserve AI for Science as an interest. Match the three directions in the full CV and in the personal and lab READMEs. Keep the bio concise and rerun scripts/prerender_pages.py after sidebar or bio edits. |
| **Lab name, expansion, or lab-level description** | `lab.html` | `cv/cv-full.tex` (Professional Experience, FORTIS item) | Also the USC-FORTIS organization page (see that section). The expansion of FORTIS reads the same, word for word, on every surface. |
| **News item** | `index.html` (News section) | — | Website only. |
| **Lab member** (non-PhD) | `data/lab-members.json` | N/A | Check the student credits on the USC-FORTIS GitHub profile. When adding a new member, check `data/publications.json` for their published papers and populate the `publications` field. |
| **Talks** | — | `cv/cv-full.tex` (Talks section) | CV only (not on website currently). |
| **Student committee** | — | `cv/cv-full.tex` (Student Committee section) | CV only. |

Editing a `data/*.json` file is not the whole change. The section below is a required follow-up
step for most rows of this table.

## Paper Identity and Publication Changes

Use this checklist for each paper, including a venue decision, title correction, new DOI or replacement URL.

1. **Identify the work.** Check the current records and `data/publication-aliases.json` for earlier IDs and URLs. Verify the paper against author order, the original paper and persistent identifiers. A similar title alone cannot justify merging records. Give a distinct work its own unused ID. Keep the ID of an existing work, even when it starts with `preprint-`. The `section` field controls where it appears.
2. **Update in place.** Move the CV entry, update the JSON section, title, venue, year, authors, links and sort date, and reconcile the entry in `files/yue-zhao.bib`. Retain the original BibTeX key when possible. Check the public paper and code destinations, existing announcements, lab references and the current project page. Keep its slug and passage anchors. For a curated page, run the [paper-page workflow](../paper-page/SKILL.md) on that page, including visible status and byline, before the checks below.
3. **Preserve links.** If an ID must change, add the old ID under `aliases`, pointing directly to the current ID. Retarget every earlier alias and URL for the same work in that change. Keep the retired ID's published citation files intact. Preserve old local PDF paths. When a paper destination changes, keep the old link in the record or map its verified public HTTPS URL to the current ID under `urls`. Retain query-dependent destinations such as OpenReview forums in the publication links with their original parameters. A stripped URL cannot identify the work. Check the external citation tracker's ID mapping before its next sync. Leave generated citation counts to their owner.
4. **Check discovery and reporting.** For a new work in a tracked line, update the applicable [news-search tables](../news-search/SKILL.md). When an ID, paper destination or project page changes, verify the old and new forms in the private `research-impact` checkout if available. Otherwise report the mapping for follow-up. Preserve the fixed weekly cohort unless Yue asks to revise it. Keep this site independently buildable.
5. **Check the staged update.** Regenerate as below. Inspect `git status --short -uall` and stage only intended paths, including new files. Run `python scripts/check_publication_history.py` after staging and the site checks against a clean export of the index. Verify the old viewer URL, static links without JavaScript and the current viewer's copy result. After an authorized release, check the same URLs on GitHub Pages and USC. For a genuine withdrawal or incorrect alias, expect the history check to flag the lost identity. Report the affected links and confirm how to handle them with Yue before changing the policy. Never invent a successor.

## Regenerating Prerendered HTML

`publications.html`, `lab.html`, and `index.html` carry static regions delimited by
`<!-- PRERENDER:<name> START -->` and `<!-- PRERENDER:<name> END -->`. The script
`scripts/prerender_pages.py` generates those regions from the data files, and they are what a
crawler or a reader without JavaScript sees. Those pages also render the same data client side,
so a stale region still looks right in a browser while serving old facts to everyone else. The
`site-checks` workflow reruns the script and fails if those three pages differ, so the omission
costs a red run after the push rather than a bad ship.

After editing `data/publications.json`, `data/publication-aliases.json`, `files/yue-zhao.bib`, `data/lab-current-phd.json`,
`data/lab-phd-alumni.json`, `data/lab-members.json`, or `files/bio.txt`, run the following checks. Review each reported path before staging it.

```bash
python scripts/prerender_pages.py
python scripts/citation_exports.py --check
python skills/paper-page/scripts/page.py check-all
```

Prerendering writes the HTML regions on three pages, `sitemap.xml`, the generated alias block in `bib-viewer.html` and matched `files/citations/<id>.bib` and `.json` pairs. A missing match needs a title and year check. The script is
idempotent, so a second run on an unchanged tree reports `Unchanged` for every target; that is
also how to confirm the first run landed.

`sitemap.xml` trails the commit it describes, and that is expected. `refresh_sitemap` reads each
page's `git log -1 --format=%cs`, so the date a page edit implies does not exist until that edit
is committed. The commit rewriting `lab.html` therefore cannot carry the matching sitemap entry.
`site-checks` excludes `sitemap.xml` from the assertion above for that reason and prints a notice
instead, and the next run of the script picks the bump up. Chasing it with an extra commit is
wasted work, and a hand-edited `lastmod` value is discarded by the next run.

Do not hand-edit text inside a PRERENDER region, because the next run overwrites it. Prose
outside those regions is hand-edited as usual, the News section of `index.html` included.

Caught by an Agy review on 2026-09-24: a six-paper NeurIPS acceptance updated the three
publication surfaces and stopped there. `publications.html` still listed all six as `preprint-*`
entries with venue `arXiv preprint`, and `lab.html` still omitted a member's new paper.

## GitHub Profile README

The profile README renders at <https://github.com/yzhao062> and is the first thing a
recruiter, collaborator, or investor sees. It lives in a **separate repository**,
`yzhao062/yzhao062`, cloned at `../yzhao062` beside this one. Because it is a different
repo, it survives every `git status` run here, which is exactly why it goes stale.

### The README follows the website

**Use the website for research, roles and project figures.** Check Google Scholar totals in meta-finder as described below. GitHub and Pepy badges update from their source services. Verify each static figure against its source before publishing.

| README element | Authoritative source | Notes |
|---|---|---|
| Google Scholar badge | Latest observed total in meta-finder | See Verify the Google Scholar Badge below. |
| Opening research statement | `index.html` Research section | Follow the slogan’s order from data to actions to interaction. Keep anomaly detection as an independent line of work. |
| Profile summary and impact | `files/bio.txt` | The single densest cluster of stale numbers. Check every figure in it against the bio, one at a time. |
| Aggregate stars and downloads | `files/bio.txt`, the sentence beginning "The open-source projects he leads or co-develops" | It gives the figures and their scope. Copy both; the same total under a different scope is a different claim. |
| PyOD's own download figure | `data/open-source.json` | **Not the same number as the aggregate.** The site says PyOD alone has 65M+ downloads and all projects together reach 70 million. Mixing them misstates both. Both figures were last re-derived on 2026-12-17: PyOD alone is 69,155,987 lifetime on pepy.tech, and the aggregate is 75,896,883 across pyod, combo, suod, pygod and pytod (on 2026-09-12 they were 59,377,536 and 65,936,276). Download counts are additive across distinct packages; dependent-repository counts are not, because one repository appears under several siblings. |
| PyOD adopters | `files/bio.txt`; the "Who builds on it" callout in `opensource.html` | The bio says OpenAI **lists** PyOD among job qualifications and Genentech **integrated** ADBench; the callout separates **named by** OpenAI from **used by** the others. Keep each verb. Collapsing them into one verb claims endorsements nobody gave. |
| Per-project star counts | `data/open-source.json` | Prefer a shields.io badge, which stays current on its own. |
| Research structure | the three section headings under Research in `index.html` | Use the site’s names and order. Keep all three headings at the same level. The one-page CV uses short field names beside the same questions. |
| Venture and advisory roles | `index.html` About, the Advisory Role card | Copy the site's description of each role, and give it the same weight the site gives it. |
| Paper count, appointments, policy citations | `files/bio.txt` | Count peer-reviewed workshop papers. Keep “over 100 peer-reviewed papers” in the bio unless Yue asks to change it. |
| Open-source table rows | `data/open-source.json` | |

### Verify the Google Scholar Badge

Use the latest dated observation with a citation total in `meta-finder` at `citation-tracker/citations.csv`. Check the current upstream branch and any newer local observation. Confirm the date and total against the matching snapshot in `citation-tracker/report.md` and the profile ID against the Scholar link. Keep the badge static. Round down to the displayed precision for a lower bound and update any repeated figure. Report the source date to the user.

The website's `data/citations.json` and the tracker's per-paper files measure Semantic Scholar citations. Do not substitute per-paper sums or forecasts for the observed Google Scholar total. Keep private repository links out of the public profile.

### Match the Site's Facts and Emphasis

Two surfaces can agree on every fact and still disagree, because a topic given one sentence
on the site can occupy a callout box at the top of the README. Prominence is a claim about
importance, so a mismatch in prominence is a mismatch in substance.

After the facts line up, compare weight. For each topic, ask how much room and how high a
position the site gives it, then give it comparable room and position in the README:

| Site treatment | README treatment |
|---|---|
| The site hero or opening About summary | The opening profile summary |
| A heading with its own section | A `##` section |
| One card among peers, or one clause in the bio | One sentence in the profile; never a standalone alert |
| A line in a table or list | A row or bullet |
| Absent | Absent |

Use a standalone `> [!IMPORTANT]` only when the same topic appears in the site hero or
another top-of-page lead. Otherwise follow the table above, and move any contact action to
`## Contact`. This has already gone wrong once. The venture held its own `> [!IMPORTANT]`
block while the site had reduced it to one sentence in one of three equal cards. As a
result, the README read as a company page with a professor attached.

Emphasis drifts silently, because nothing about a stale callout looks wrong when you read
it. Check emphasis on every pass, including passes where the underlying facts stay the
same.

Keep full publication, award, service, teaching, student and news lists on the website. The personal profile can link to selected work and the INFORMS award. Feature students on the lab profile.

### Rules

1. **Refresh before editing.** Run `git -C ../yzhao062 status --short --branch` first.
   If the worktree is dirty, stop and ask how to preserve those changes. If it is clean,
   run `git -C ../yzhao062 pull --ff-only`, and stop rather than merging or rebasing if
   Git reports divergence. A bare `git pull` is wrong here: this machine has
   `pull.rebase=false`, so a divergent history produces a merge commit, which is a commit
   nobody approved. The repo is edited through the GitHub web UI as well, so the local
   clone is often behind, and editing a stale copy silently reverts what was changed there.
2. **Diff the facts before you finish, do not eyeball them.** Pull every figure and every
   named list out of both files and compare them as sets, so a divergence is reported
   rather than noticed. The cheap version:

   ```bash
   grep -ohE "[0-9][0-9,.]*[KkMm]?\+? (million )?(GitHub stars|downloads|peer-reviewed papers)" \
     files/bio.txt ../yzhao062/README.md | sort -u
   grep -iohE "named by[^.]*\.|used by[^.]*\.|listed PyOD[^.]*\." files/bio.txt opensource.html ../yzhao062/README.md | sort -u
   ```

   Each command should print one line per distinct claim. Two lines that say the same
   thing differently is the signal to reconcile them against `files/bio.txt`.
3. **Match the value, not the typography.** `30,000` in the bio and `30k+` in the README
   are the same claim, and each suits its own surface. What must never differ is the
   number itself or its precision. Do not turn `over 80` into `83`, or `59M+` into
   `59.4M`, and do not carry the aggregate figure into a sentence about one project.
4. **The README is a separate commit and a separate push,** and both need explicit
   approval like any other. Say plainly that two repositories are being changed.
5. **If `../yzhao062` is missing,** clone it with
   `git clone https://github.com/yzhao062/yzhao062.git ../yzhao062` rather than editing
   through the web UI, so the change goes through the same review as everything else.

## USC-FORTIS Organization Page

The description on <https://github.com/USC-FORTIS> gives the full lab name. Its profile README in `USC-FORTIS/.github` features students, their research, the lab's repositories and separate application routes.

Check Ph.D. students and co-advising against `data/lab-current-phd.json`, Ph.D. alumni against `data/lab-phd-alumni.json` and other current and former researchers against `data/lab-members.json`. Match student profiles and photos to the public lab page. Confirm first authors and equal contributions in `data/publications.json`. Distinguish paper authorship from repository ownership. Recheck credits when membership changes. Link to the full roster and the separate Ph.D. and research assistant instructions in `lab.html`.

1. **The website is the source of truth.** The expansion of FORTIS matches `lab.html` and `cv/cv-full.tex` word for word, and the research directions use the homepage's wording.
2. **Edit the description through the API.** Read it with `gh api orgs/USC-FORTIS --jq .description` and change it with `gh api -X PATCH orgs/USC-FORTIS -f description='...'`. The change is public at once, so it needs explicit approval, like a push.
3. **Treat the profile README like the personal one.** Refresh `../USC-FORTIS.github` before editing (if it is missing, clone it with `git clone https://github.com/USC-FORTIS/.github.git ../USC-FORTIS.github`), and commit and push it separately, with explicit approval.
4. **Keep the repository table current.** When a public repository is added to the organization or removed from it, update the README's table.

## ORCID and MyViterbi

When the biography, research areas, appointments or impact figures change, compare the public [ORCID record](https://orcid.org/0000-0003-3401-4921) and [USC faculty directory](https://viterbi.usc.edu/directory/faculty/Zhao/Yue) with `files/bio.txt` and the Research section of `index.html`. Check the personal GitHub bio as well as the README. Report differences before any unrequested publication. A site push updates neither directory.

For an authorized profile edit, use the built-in browser. Confirm Yue Zhao and the target record before saving. Let Yue handle sign-in. On ORCID, compare the biography and keywords against the visible research interests, preserve relevant specialized terms and keep existing visibility settings. Leave works and identifiers untouched.

For the official USC introduction, open [MyViterbi](https://myviterbi.usc.edu/) and choose Common Viterbi → Web Profile and Faculty Information Tool → Web Profile. Verify “Web Profile for Yue Zhao”. Check Professional Biography and Research Summary separately. Keep official roles, subject-specific examples and links intact. Academic Unit Research Areas is a separate tool. Leave institutional classifications and unrelated fields alone unless requested. Review the changed fields before Save Web Profile, then reopen the editor and check the public faculty directory separately. Report a pending public refresh separately from a confirmed save.

## Research Interests and Author Identity

When a research direction changes, use the homepage questions and visible Research Interests as the source. Open the public profiles linked in the homepage's `ProfilePage.mainEntity.sameAs`. For authorized edits, use the built-in browser and let Yue sign in. Then check the account against the profile URL and USC homepage before editing. Read each field back after saving and check the public page.

| Profile | What to check |
|---|---|
| Google Scholar | Edit profile → Areas of interest. Keep established labels such as Anomaly Detection. Use short, comma-separated terms for the homepage research directions within the form limit. |
| Hugging Face | Edit profile → AI & ML interests. Connect PyOD and USC to the current research directions in plain language. Check the homepage link separately from paper claims. |
| OpenReview | Check Expertise against current research and the topics Yue can review. Preserve existing topics and dates. Leave unknown dates blank when allowed. Keep conflicts, relationships and submissions unchanged. |
| Semantic Scholar, OpenAlex, DBLP and ACL Anthology | Verify author identity and paper attribution. OpenAlex derives topics from works. Check the ORCID on the specific author entry before proposing a correction. |

For an identity change, verify the public person page against independent evidence such as ORCID, affiliation and known papers. Keep verified links in `sameAs` and exclude search, account and editing URLs. A single misplaced paper calls for a work-level correction. Obtain authorization before changing attribution or contacting a curator. Distinguish a submitted correction from a verified public change.

## Workflow

1. **Ask what changed** if the user hasn't specified clearly. Get: content type, the specific details (title, venue, year, authors, etc.).
2. **Read every target file** before editing, including `../yzhao062/README.md` when the change is in scope for it. Understand existing format and ordering.
3. **Verify external facts with a web search** before writing them. Use the agent's available web-search/browser tool for any fact you cannot read out of the repo: real conference dates (for `sort_date`), conference location, official venue acronym/abbreviation, arXiv ID, GitHub URL, project page, co-author homepage. Do not invent dates or URLs. If a search cannot confirm a fact, leave it out (omit the link, omit the `sort_date`) and state in the response that it was omitted because it was unverified.
4. **Make every edit** in the same response. For the website side, match the existing HTML/JSON structure. For the CV side, match the existing LaTeX formatting. For the profile README, match the existing Markdown. Preserve badge syntax while updating hardcoded values. Keep an alert block only while it satisfies the emphasis mapping above; otherwise merge, move, or remove it.
5. **For open-source changes**: edit `data/open-source.json`, then run the generation script. Do not hand-edit `cv/open-source.tex`.
6. **Verify consistency**: after editing, briefly confirm every touched surface agrees. For numbers, grep each figure across all three so no copy is left behind.

### Recommended searches for publication updates

When adding or moving a peer-reviewed paper, run these searches before writing:

- `<VENUE> <YEAR> conference dates location` — get real start/end dates for `sort_date` (the website sorts by descending `sort_date`, so accuracy here decides display order). Set `sort_date` to the conference start date in `YYYY-MM-DD` form. If two same-year venues collide on the regex-inferred default (the script in `publications.html` hardcodes month-by-venue, e.g., ACL→Aug, ICML→Jul, which can be wrong year-to-year), an explicit `sort_date` overrides it.
- `<paper title> arxiv` — find out whether an arXiv version exists. If one does, confirm its ID on the abstract page (see **Paper link** below).
- `<paper title> github` or check what the user pasted — only link a GitHub URL that the user provides or that you have confirmed exists.
- For news items mentioning a co-author, do **not** auto-link a homepage you have not verified. Use plain text instead.

## Format Guidelines

### Publications (website JSON)
```json
{
  "id": "conference-short-slug",
  "section": "conference",
  "title": "Paper Title",
  "paper_url": "https://arxiv.org/abs/...",
  "authors": "Author1, Author2, ..., and AuthorN",
  "venue": "VENUE, YEAR",
  "year": 2026,
  "links": [
    {"type": "github", "url": "https://github.com/..."}
  ],
  "abstract": "..."
}
```
Use `"section": "conference"` for conference papers, including Findings, Datasets and Benchmarks, and similar conference tracks; `"section": "workshop"` for workshop papers and for demo and tutorial tracks; and `"section": "journal"` for journal papers. The website and the CV list the two in separate sections, "Conference Papers" and "Workshop, Demo, and Tutorial Papers"; a conference paper that also appeared at a workshop stays a conference record and names the workshop as a second venue. The `links` array can include entries with `type` set to `"github"` (code), `"project"` (project page or website), `"huggingface"` (the paper's own dataset, model, or space), `"arxiv"` (the arXiv preprint, only while `paper_url` points elsewhere), or `"impact"` (an anchor on `opensource.html` whose rows describe this work), at most one per type. Add a link only when the paper prints it as its own release, or the paper's own repository links it, or that repository states it is the official code for this paper; a repository that only cites the paper, or an author homepage, does not count. Mark equal contribution with `†` in the `authors` string.

**Paper link: arXiv before OpenReview.** Wherever a surface links a paper (`paper_url` in the JSON, a CV link, the BibTeX `url`, a news or homepage link) and the choice is between its OpenReview forum and an arXiv version under the same title, use the arXiv abstract page. arXiv is open to every reader and serves the PDF directly. Acceptance does not change the link: the venue goes in `venue`, `booktitle`, and the CV venue line. Keep the OpenReview link until a same-title arXiv version appears, then switch every surface that links the paper. Do not add links to entries that have none. When `paper_url` becomes the arXiv page, drop the separate `"arxiv"` entry from `links`. If one surface already uses the same-title arXiv page, use that page to resolve a disagreement between existing links. When the arXiv preprint has a different title, keep the venue link as `paper_url` and list the preprint as an `"arxiv"` entry in `links`, as MetaOD does for "Automating Outlier Detection via Meta-Learning". (Yue, 2026-12-17. Testing Final-State Sufficiency in Multimodal Graph Reasoning, ICLR 2027, stays on OpenReview until it has an arXiv version.)

### Preprints (website JSON)
```json
{
  "id": "preprint-short-slug",
  "section": "preprint",
  "title": "Paper Title",
  "paper_url": "https://arxiv.org/abs/XXXX.XXXXX",
  "authors": "Author1, Author2, ..., and AuthorN",
  "venue": "arXiv preprint",
  "year": 2026,
  "links": [],
  "abstract": "..."
}
```
Preprints render under "Preprints & Working Papers" on `publications.html`, newest first by `sort_date`. Without a date, use the arXiv month or the record year. The arXiv ID breaks ties. For SSRN, use the abstract URL, `SSRN preprint` as the venue, and an `@article` with the SSRN number in the journal field. Only arXiv entries get an automatic PDF link.

### Publications (CV LaTeX)
Papers in the CV use `benumerate` with reverse numbering. Match the existing style:
```latex
\item AUTHOR\_LIST. ``TITLE.'' \textit{VENUE}, YEAR. \href{URL}{[PDF]}
```
- Mark equal contribution with `\equalcontrib`.
- The CV contains papers not on the website (older work, preprints). This is expected.

### Awards (website HTML in index.html)
```html
<li>AWARD_NAME (YEAR)</li>
```

### Awards (CV LaTeX)
```latex
AWARD_NAME & TYPE & DATE \\
```

## Important Reminders

- **Three publication surfaces, not two**: every publication add, move, or remove must touch `data/publications.json`, `cv/cv-full.tex`, AND `files/yue-zhao.bib`. The BibTeX file is a public copy-paste surface linked from `publications.html`; `scripts/ci_check_site.py` only checks that each JSON title has some BibTeX match, so it does not catch a stale venue or a leftover removed entry. `files/yue-zhao.bib` is hand-maintained, not generated.
- The CV is a **superset** of the website for publications — it includes older papers and preprints that may not be on the website.
- When adding a new peer-reviewed paper, add to **both** unless the user says otherwise.
- When adding a preprint, add to **both** `data/publications.json` (with `section: "preprint"`) and `cv/cv-full.tex`.
- Always preserve reverse chronological ordering in both places.
- Run `python scripts/generate_cv_open_source.py` after any change to `data/open-source.json`.
- For publication and bibliography changes, follow **Paper Identity and Publication Changes** and **Regenerating Prerendered HTML**. Also regenerate after lab or bio changes.
- **Publication ↔ lab-members sync**: When adding a new published paper to `data/publications.json`, check if any non-PhD lab member (in `data/lab-members.json`) is a co-author. If so, add the paper to their `publications` array. Note that author names may differ between the two files (e.g., display name vs legal name), so match carefully. Only list published papers with a venue, not arXiv-only preprints.

## News Item Trigger (index.html)

Some dual-update events also warrant a news item in the News section of `index.html` (top of the list, newest first). Add a news item — in addition to the dual update — when any of the following happens:

- A paper is **newly accepted** to a venue, including a move from preprint → conference, workshop, or journal, **when Yue-led credit framing applies**. This framing applies when Yue is last or co-last author, or a Yue-advised student is first author. Mention the title, venue, and lead author. When only neutral framing applies (Yue is a middle author and no Yue-advised student is first author), **skip the news item by default**: do the three-surface publication update and stop. A Yue-advised co-author in a middle slot does not by itself earn a news item. Add one anyway only if Yue asks, or if the result is unusually notable (best paper, oral, or spotlight; see the next trigger). (Confirmed by Yue 2026-07-17 on the COLM 2026 FlexRouter update.)
- A paper wins a **best paper / spotlight / oral** award.
- A new **grant or award** is received (PI or co-PI).
- A **PhD student passes their qualifying exam** or other major milestone.
- A new **open-source release** that is significant enough to flag publicly.
- A named **institutional leadership appointment** (institute or center director, associate director, or similar) is accepted. Name the institute, the term, and the people the role reports to or works with when the offer letter states them.

Match the tone and length of nearby items. For paper acceptance, a one-sentence congratulations with the venue in italics and an arXiv link is enough. Do not invent a homepage URL for a co-author you cannot verify; just write the name in plain text.

**Credit framing.** Check author positions before writing. When Yue is last (or co-last) author, or when a Yue-advised student is first author, use possessive framing ("Our paper", "Our group's work", "led by [student first author]"). When Yue is a middle author and no Yue-advised student is first author, the work is led by another lab; use neutral framing such as "Co-authored", "Collaborative paper at ...", or "Two papers Yue co-authored" instead of "Our paper", and do not introduce external first authors as "lead author" in a way that implies Yue is the senior advisor. The goal is to acknowledge the contribution without overclaiming credit from the leading lab.

If the user already has a relevant news item drafted or asks you to skip the news, do not add one.

### News and Travel

Keep entries in reverse chronological order in `index.html`, with one paragraph per item. After adding an item at the top, run `python scripts/prerender_pages.py`. It keeps the six newest entries visible and folds the rest under “Show more news”. Verify that all previous entries remain in their original order and that the Awards section is unchanged.

## CV Paper Count Check

**After every publication change**, verify that the `benumerate` start numbers in `cv/cv-full.tex` are correct. The CV uses four `benumerate` sections with reverse numbering, in this order (the website uses the same order):

- `benumerate{N1}` for Preprints (numbers N1 down to N2+1)
- `benumerate{N2}` for Conference Papers (numbers N2 down to N3+1)
- `benumerate{N3}` for Workshop, Demo, and Tutorial Papers (numbers N3 down to N4+1)
- `benumerate{N4}` for Journal Papers and Book Chapters (numbers N4 down to 1)

The rule: **N1 = total papers**, **N2 = conference + workshop/demo/tutorial + journal**, **N3 = workshop/demo/tutorial + journal**, **N4 = journal only**. When you add a paper to any section, increment the start numbers of that section and all sections above it.

Run `python scripts/check_cv_paper_count.py` to verify. If it reports a mismatch, fix the `benumerate` start numbers before compiling.
