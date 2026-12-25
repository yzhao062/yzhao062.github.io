---
name: paper-page
description: Create, customize or verify one static paper page on Yue Zhao's personal site, including discoverability by research question, the Publications project link and citation metadata. Use for a dedicated paper page or 论文独立页, not routine publication list edits.
---

# Paper Page

Design for a search agent that knows a problem but no paper title, fetches HTML without JavaScript, and may see only one passage. It should decide whether to recommend the paper, qualify the answer and return a citation and evidence. Keep the same text useful to a human reader. Use `insurable-agents.html` as a worked example. Read `STYLE.md` and `SEARCH_VISIBILITY.md` before editing. Run commands from the site root with the project Python.

## Choose the Destination

Find the exact record in `data/publications.json`. For a batch, use Yue Zhao's first or last authorships after 2025, counting solo papers once, unless the user specifies another scope. Prioritize papers whose primary source is difficult to retrieve. Check the existing project link and other local pages. Improve an equivalent page in place. Preserve external project sites and avoid a second copy on the lab domain.

Read the paper and public artifacts. Check the author order, status, venue, year and version against the paper and `files/yue-zhao.bib`. Use the paper's DOI only after verifying it. A repository citation can identify software instead. Keep private notes, draft PDFs and local paths out of every published file.

## Update an Existing Paper

Follow [dual-update](../dual-update/SKILL.md) for the publication, bibliography and CV. Use the same publication ID and canonical slug after acceptance. Look up retired IDs in `data/publication-aliases.json`. Both `check` and `sync` resolve them to the current record. Check who owns the existing project URL before creating a page.

For a venue change, update the visible title, author line, venue, status, summary and paper links before syncing. Preserve the preprint date in the version history. When the proceedings appear, set `data-published` to the verified publication date in the record year, or omit it if unknown. Recheck each claim against that version. Preserve passage IDs, public artifacts and links to previous versions. Run `sync` on the existing slug. It writes the embedded citation and JSON-LD and the two `files/papers/<slug>` exports. Prerendering separately writes the publication list's `files/citations/<id>` pair. Verify that both BibTeX files describe the same version. Their JSON files serve different readers and have different schemas.

## Start a Page

Choose a stable lowercase slug that survives venue changes. For a new page, supply a short original description naming the research problem and contribution. This example shows how the Insurable Agents page began. Running it again leaves the existing page untouched.

```bash
python skills/paper-page/scripts/page.py create preprint-insurable-agents insurable-agents \
  --description "What evidence does an insurer need to cover an AI agent? Yue Zhao proposes four conditions and studies case-note errors in simulated retail refunds across 16 models."
```

Put a verified DOI in the matching entry of `files/yue-zhao.bib` and omit it if unknown. Creation requires one matching normalized title and year. The script fills `assets/page.html.tmpl` once. Edit the resulting root HTML directly, since the regular site build leaves it alone. Preserve the USC canonical, title, byline, venue, original paper and public artifacts. Check initials, suffixes and equal-contribution marks by hand. A stored abstract may be a summary. Never present it as a quotation without checking the original.

## Write the Part Only This Paper Can Supply

Start with a question someone might ask without knowing the title. Give the answer in ordinary HTML in `.pg-paper-lead`. Distinguish a proposal from a measured result. Put the evidence and its limits together, with a link to the relevant section, data or code. Use descriptive headings with stable IDs so a search result can lead directly to the evidence.

Choose the body to suit the work. For a position paper, trace one disputed decision back to the records that resolve it. Walk one input through a method and show when it fails. A benchmark page can show a task, a scoring rule and what a score cannot establish. For theory, pair the assumptions of a result with a counterexample. Omit sections that add no information.

Keep the title, answer, scope, attribution and important links readable without JavaScript. Use `pg-*` classes for shared styles. Give custom styles a paper-specific prefix. Include a text equivalent for each diagram. Check every quantity against the source, including denominator, experimental conditions and exceptions. Clearly label simulated or constructed examples. End with a usable citation and a contextual link to related work when helpful.

## Make Each Answer Citable

Preserve verified publication details when upgrading a page. On the main `article`, use `data-published` for the publication date of the bibliographic record (YYYY-MM-DD) and `data-version` for the revision the page discusses. Keep a preprint’s first posting date and give later revision dates in the visible history. Omit unknown values. For proceedings papers, the export reads the venue and numeric page range from the BibTeX entry. If author lists differ across versions, link each citation separately and identify the version behind each result.

Mark the relevant visible paragraphs and definitions (`p` and `dd`) with stable IDs and `data-passage` labels such as `Position`, `Experimental result` and `Scope`. Each paragraph should make sense in isolation. Include the paper name and measured population with a result. Name a nearby question the evidence cannot settle. Avoid generic FAQ padding or text intended only for bots.

For example, `<p id="finding" data-passage="Experimental result" data-sources="counts results">` points to ordinary evidence links with IDs `counts` and `results`. Use space-separated IDs. Without a source ID, the passage cites the primary paper. Mark official code and dataset anchors with `data-artifact`. Use the actual released version for record-level claims.

Run `sync` after editing. It derives the WebPage and ScholarlyArticle JSON-LD from the publication, visible passages and links. The matching BibTeX entry comes from the site's bibliography. Only the contents of `script#paper-metadata`, `code#bibtex` and the two files under `files/papers/` are generated. Preserve the template tags and check the resulting diff. Never edit the exports separately.

## Connect and Verify

Use relative filenames for navigation between site pages so links stay on the current host or local preview. Both the static and JavaScript Publications renderers strip the USC site prefix from local project links, including the preprint `[website]` button. Keep absolute USC URLs in the source data, canonical tags, JSON-LD, sitemap and `llms.txt`. Preserve external project and paper URLs.

1. Keep `paper_url` pointing to the original. Add exactly one `project` link with the absolute USC URL to the record. Register that URL in `sitemap.xml`. Link the page, direct JSON and BibTeX from `llms.txt` beside a short problem description. Update any existing homepage research text and matching SVG links. Keep dated news intact. Preserve the flat filename when the publication changes status.
2. Substitute the actual publication ID and slug below. The paper check reads the page without rewriting it. For the site check, use a clean export containing the intended changes as described in `STYLE.md`. Resolve conflicts at the source. Never hand-edit prerendered lists.

```bash
python skills/paper-page/scripts/page.py sync preprint-insurable-agents insurable-agents
python scripts/prerender_pages.py
python scripts/citation_exports.py --check
python skills/paper-page/scripts/page.py check preprint-insurable-agents insurable-agents
python skills/paper-page/scripts/page.py check-all
python scripts/ci_check_site.py
```

3. Run `python scripts/check_publication_history.py` against the staged update in the Git checkout. Check every previous publication ID in the viewer and each previously published citation URL. Keep the existing page stem in the weekly report.
4. Test with a fresh reader or retrieval agent. Start from the public index with no title or ID. Ask for a paper addressing a specific problem, a numerical or technical claim with scope and its primary evidence, a plausible unsupported inference, and an exact citation. Record the answers, retrieved URLs, failure cases and corrections. Check whether the unsupported inference is rejected. Repeat with plain text and with the exports. Retrieving a known ID alone does not test discovery.
5. Check the page at 1440, 1100 and 390 px. Test the project destination in static and live Publications, the original paper link, citation, artifacts and mobile layout. Confirm that the visible title, byline, status, description and JSON-LD agree. If the venue changes, run the checks with the current publication ID and recheck the citation.
6. Deliver a local preview. Keep commit and publication separate until authorized. After deployment, verify the mirror and USC canonical. Compare non-title queries before and after indexing. Track whether the right work and scope appear, which source is cited and which URL receives visits. A crawlable page alone does not establish a ranking improvement.
