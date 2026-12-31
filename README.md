# FORTIS Lab Website and CV

This repository hosts the [FORTIS Lab website](https://viterbi-web.usc.edu/~yzhao010/) and the LaTeX source for Yue Zhao's academic CV.

## How to Update Your Info on the Lab Page

Member sections are data-driven. Update JSON files instead of editing `lab.html` directly.

### Files to edit

- `data/lab-current-phd.json` for current Ph.D. students
- `data/lab-phd-alumni.json` for Ph.D. alumni (same card layout as current students)
- `data/lab-members.json` for current Master/Undergrad members and all past members

### Workflow

1. **Fork and clone** this repository.
2. **Add your photo** under `images/others/` (square, `.webp` preferred).
3. **Update the correct JSON file** (do **not** manually edit `lab.html`).
4. **Preview locally** by opening `lab.html` in a browser.
5. **Keep commits clean** (no `.DS_Store`, `.idea/*.xml`, etc.).
6. **Open a PR**.

### JSON Examples

#### Current Ph.D. student (`data/lab-current-phd.json`)

```json
{
  "name": "Jane Doe",
  "profile_url": "https://example.com",
  "image": "images/others/jane_doe.webp",
  "alt": "Jane Doe",
  "year_info": "1st year, Joined Fortis in Aug 2026",
  "research": "LLM Safety, Robustness",
  "awards": ["Example Fellowship"],
  "email": "janedoe@usc.edu",
  "co_advised_by": {
    "name": "Prof. X",
    "url": "https://example.com/prof-x"
  }
}
```

`awards` and `co_advised_by` are optional. `co_advised_by` accepts either a single `{ "name", "url" }` object or an array of them when a student has more than one co-advisor.

#### Current Master/Undergrad (`data/lab-members.json`)

```json
{
  "group": "current",
  "name": "Jane Doe",
  "profile_url": "https://example.com",
  "image": "images/others/jane_doe.webp",
  "alt": "Jane Doe",
  "research": "Multimodal / Generative AI",
  "status_text": "Master Student",
  "email": "janedoe@usc.edu",
  "awards": ["Example Fellowship"],
  "publications": ["Paper title, Venue 2026"]
}
```

`awards` and `publications` are optional.

#### Past member (`data/lab-members.json`)

```json
{
  "group": "past",
  "name": "Jane Doe",
  "profile_url": "https://example.com",
  "status_text": "Master Student → Now Ph.D. Student at XYZ",
  "email": "janedoe@xyz.edu",
  "publications": ["Paper title, Venue 2026"]
}
```

#### Ph.D. alumni (`data/lab-phd-alumni.json`)

Same fields as a current Ph.D. student, with `status_label` required and an optional `destination`:

```json
{
  "name": "Jane Doe",
  "profile_url": "https://example.com",
  "image": "images/others/jane_doe.webp",
  "alt": "Jane Doe",
  "year_info": "With Fortis Aug 2022 – May 2027",
  "research": "LLM Safety, Robustness",
  "status_label": "Passed Ph.D. Defense, May 2027",
  "destination": "Example Lab"
}
```

To move a Ph.D. student to alumni, cut the record from `data/lab-current-phd.json` into this file and update `year_info` and `status_label`. A name in both files fails the prerender and the site checks.

#### Moving someone from current to past

Change `"group": "current"` to `"group": "past"` in `data/lab-members.json`. Optionally update `status_text` and `email`. That single field change moves the member automatically.

---

## Maintainer Reference

The rest of this document is for the repo maintainer (Yue Zhao). Before changing how a page looks, read [STYLE.md](STYLE.md), which records the visual style: colors, type, components, diagrams, and the choices already rejected.

### Repository Structure

```
├── index.html, lab.html, publications.html, ...   Website HTML pages
├── data/                           Shared data (single source of truth)
│   ├── publications.json           Publication list (website)
│   ├── open-source.json            Open-source projects (website + CV)
│   ├── lab-current-phd.json        Current PhD students
│   ├── lab-phd-alumni.json         PhD alumni
│   ├── lab-members.json            Other lab members (current + past)
│   └── citations.json              Per-paper citation counts (pushed by meta-finder)
├── cv/                             LaTeX CV sources
│   ├── cv-full.tex                 Full academic CV
│   ├── cv-1page.tex                1-page condensed CV
│   ├── research.tex                Shared research slogan, questions and PDF metadata
│   ├── open-source.tex             Auto-generated from data/open-source.json
│   └── res.cls                     Document class
├── files/                          PDFs, bib file, bio
│   ├── ZHAO_YUE_CV.pdf             Compiled CV (auto-updated by CI)
│   └── yue-zhao.bib                BibTeX file
├── scripts/
│   ├── generate_cv_open_source.py  Generates cv/open-source.tex from JSON
│   ├── sync_open_source_metadata.mjs  Refreshes stars/dates from GitHub API
│   ├── fetch_paper_metadata.py     Batch-fetches abstracts from arXiv/S2
│   └── ci_check_site.py            CI site validation
├── skills/                         Agent skills (shared by Claude Code + Codex)
│   ├── dual-update/                Update content on both website and CV
│   └── condense-cv/                Generate short CV variants
├── .github/workflows/              CI/CD pipelines
├── css/, assets/, images/          Website static assets
└── includes/                       Shared HTML fragments (navbar, footer, sidebar)
```

### How Content Flows

The homepage, publications page, and lab page contain generated copies of the shared navbar, sidebar, and footer. Edit `includes/*.html`, then run `python scripts/prerender_pages.py`; do not hand-edit `PRERENDER:layout-*` blocks. Their identity and navigation remain available without JavaScript. Other pages retain the shared JavaScript loader. Run `python scripts/ci_check_site.py` before committing. It also checks canonical URLs, search metadata, and shared Person references. See [Search visibility](SEARCH_VISIBILITY.md) for the Search Console and deployment routine.

Keep the publication ID and the landing page slug through venue changes. If a rename is unavoidable, follow [dual-update](skills/dual-update/SKILL.md) and map each retired ID directly to the current record in `data/publication-aliases.json`. Record historical public destinations under `urls`. The viewer resolves aliases locally from a generated block. Published files under retired IDs retain their original content. Run `python scripts/check_publication_history.py` after staging and `python skills/paper-page/scripts/page.py check-all` for the curated pages.

Prerendering also writes direct BibTeX and JSON files under `files/citations/` for unique bibliography matches. Commit them with the updated publication list. Generation preserves old URLs when an ID changes. `authors_display` in each JSON record reproduces the page credit line, which can include contribution marks or abbreviated lists. Users can still access the original BibTeX viewer and the curated `files/papers/` records. Run `python scripts/citation_exports.py --check` to detect drift.

Web-Stat logs selected link clicks as events in Page Views. Separate those labels from page loads when analyzing visits. Use the page name view to group aliases under each host. The BibTeX viewer uses Plausible only, strips the query string and sends the matched publication ID as `paper_id`. Configure `bibtex_view` and `bibtex_copy` as custom event goals and enable the `paper_id` property. A copy measures clipboard success. Direct `.bib` clicks use File Download.

Plausible keeps only approved public OpenReview and SSRN identifiers in outbound queries. When adding a paper with a query-based link, check the allowlist in `assets/js/plausible.js`. Run `node scripts/test_analytics.cjs` to exercise both hosts offline.

#### Open-source projects (fully automated)

```
GitHub API
  → scripts/sync_open_source_metadata.mjs   (refreshes stars, dates)
  → data/open-source.json                   (single source of truth)
  → scripts/generate_cv_open_source.py      (generates LaTeX)
  → cv/open-source.tex                      (included by cv-full.tex)
  → files/ZHAO_YUE_CV.pdf                   (compiled by CI)
```

CI runs this chain daily. To run locally:

```bash
node scripts/sync_open_source_metadata.mjs
python scripts/generate_cv_open_source.py
```

#### Publications abstracts

`data/publications.json` contains abstracts for all 100 papers. When adding new papers (via `/dual-update` or manually), include the abstract in the JSON entry. If abstracts are missing in bulk, run:

```bash
python scripts/fetch_paper_metadata.py
```

This fetches abstracts from arXiv (for papers with arXiv URLs) and Semantic Scholar (fallback), with title validation to prevent wrong-paper matches.

#### Citation counts (pushed in from meta-finder)

`data/citations.json` is written by the private `meta-finder` repo, which owns
citation data for both repos. Its `update-citations` workflow refreshes
Semantic Scholar per-paper counts every two days, then runs
`citation-tracker/sync_site_citations.py` to push the counts here through the
GitHub Contents API. Nothing in this repo fetches Semantic Scholar or runs on a
schedule to keep the file current. (The citation-affiliation audit scripts under
`scripts/` are separate: they query OpenAlex and Dimensions for who cites the
work, not how often.)

```
Semantic Scholar API
  → meta-finder: citation-tracker/update_citations.py --s2-only
  → meta-finder: citation-tracker/per_paper_citations.json
  → meta-finder: citation-tracker/sync_site_citations.py   (Contents API push)
  → data/citations.json                                    (this repo)
```

The push direction runs this way because `meta-finder` is private and this repo
is public, so the credential stays on the private side. It is a fine-grained PAT
with Contents write on this repo only, held as the `SITE_REPO_TOKEN` secret in
meta-finder. Without that secret the sync step reports a skip and exits 0, so
the workflow stays green before setup and after the token expires it fails
loudly rather than going quiet.

Records join to `data/publications.json` on `id`, and `scripts/ci_check_site.py`
warns when an id here is missing from the publication list. The push is skipped
when the site already holds exactly what would be written, so the file's git
history tracks real changes: new citations, but also a title correction or a
reordered record. `generated_at` is when the file was last published, not when
the counts were last checked.

The reverse direction already exists: meta-finder's `profile-sync` workflow
pulls `publications.json` and `open-source.json` from here every Sunday. A
publication added here therefore reaches the citation data after that weekly
sync, not immediately.

#### Other shared content (manual, skill-assisted)

Use the `/dual-update` agent skill to update both website and CV in one pass.

| Content | Website | CV |
|---|---|---|
| Publications | `data/publications.json` | `cv/cv-full.tex` |
| Awards and Grants | `index.html` | `cv/cv-full.tex` |
| Services | `services.html` | `cv/cv-full.tex` |
| Teaching | `teaching.html` | `cv/cv-full.tex` |
| PhD Students | `data/lab-current-phd.json`, `data/lab-phd-alumni.json` | `cv/cv-full.tex` |
| Open-source | `data/open-source.json` | `cv/open-source.tex` (auto-generated) |

### Building the CV Locally

```bash
cd cv
latexmk -pdf -interaction=nonstopmode cv-full.tex
latexmk -pdf -interaction=nonstopmode cv-1page.tex
```

### CI Workflows

| Workflow | Trigger | What it does |
|---|---|---|
| `build-cv.yml` | Daily + push to `cv/` or `data/open-source.json` | Syncs GitHub metadata, regenerates tex, compiles CV PDF, commits |
| `site-checks.yml` | Push / PR | Runs `scripts/ci_check_site.py` |
| `lighthouse.yml` | Push / PR | Lighthouse performance audit |
