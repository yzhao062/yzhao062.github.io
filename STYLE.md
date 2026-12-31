# Site Style

This file records how the site looks and why, so that every page follows one style and the choices survive across sessions, agents, and editors. Read it before changing the look of any page, and update it in the same commit as the page when a design decision changes. The homepage (`index.html`) is the reference implementation.

The look in one line: a white page with hairlines, one cardinal accent, and circles. An Apollonian gasket sits faintly behind the page, section headings carry a small gasket mark, and diagrams are circle packings computed by script.

## Principles

- **One accent.** USC cardinal `#990000` is the only accent color. Kinds of work, states, and categories are told apart by icons, labels, and position, never by extra hues. The anomaly detection figure takes the deep shade `#7a2a2a` of the same cardinal for its rules, labels, icons, and figure strokes.
- **Hairlines over fills.** Structure comes from 1px rules and thin strokes. Text blocks have no background and no card border; reserve a tint for callouts and the anomaly detection software band.
- **Circles as the motif.** The background, the heading mark, the bullets, and the diagrams all use circles. Do not add a second motif such as hexagons, waves, or gradients.
- **Names before sentences.** A heading names the thing. The sentence that describes it sits underneath, smaller and gray.
- **Composition over grids.** Parallel items are arranged around a figure or in a deliberate layout. Three identical columns or three identical rows of cards read as monotone.
- **Quiet text, active figure.** Text stays in ink and grays, links keep the link blue, and the accent appears in labels, rules, and figure strokes.

## Tokens

### Color

| Role | Value | Where |
|---|---|---|
| Accent | `#990000` | section headings, kind labels, rules, figure strokes |
| Accent hairline | `rgba(153, 0, 0, 0.30)` | rule under section headings, callout rule |
| Accent soft | `rgba(153, 0, 0, 0.35)` to `0.55` | stacked text rules, bullets, chevrons |
| Accent wash | `#fbf1f1` | hover fill of a diagram circle |
| Deep accent | `#7a2a2a` | the anomaly detection figure’s rules, labels, icons, and strokes; the About card labels |
| Software background | `#faf6f6` | one band for the three anomaly detection projects |
| Selection | `rgba(153, 0, 0, 0.14)` | selected text |
| Ink | `#222`; titles `#1f1f1f` | body text, titles, names in diagrams |
| Secondary text | `#555` | questions and lines inside blocks |
| Tertiary text | `#6a6a6a`, `#6b6b6b` | block descriptions, dates, notes |
| Micro label | `#6b6b6b` | "Related work" and "Related software" labels; small text keeps at least 4.5:1 contrast on white |
| Hairline | `rgba(0, 0, 0, 0.12)`; light `0.08` | separators |
| Link | `#2B5597` | links; 1px underline at `rgba(43, 85, 151, 0.35)`, offset 2px |
| Venue tag | `#8a5a2a` | bracketed venue tags |

On hover a link's underline takes the link color. Sidebar contact and profile links use a bottom border so the underline stays attached to the text in Safari.

### Type

Two web fonts are self-hosted and loaded on every page through `css/common.css`: Roboto at weights 400 and 700, and Poppins at 700. No other weight is loaded, so a declared 500 renders as 400 and a declared 600 as 700; declare 400 or 700 in new rules. A system serif stack (`'Iowan Old Style', 'Palatino Linotype', Palatino, Georgia, serif`) sets the research slogan and the names in diagram circles without a download.

| Element | Font | Size | Weight and color |
|---|---|---|---|
| Section heading | Roboto | 1.7rem | 400, accent |
| Block title | Poppins | 1.55rem, 1.4rem on tablets, 1.3rem on phones | 700, `#1f1f1f` |
| Block description | Roboto | 0.98rem | 400, `#6a6a6a` |
| Research slogan | system serif | 1.5rem to 2.25rem, 1.8rem when stacked | 400, ink with italic accent prepositions |
| Research label | Roboto caps, tracking 0.1em | 0.7rem | 700, accent |
| Ecosystem question | Roboto | 0.95rem | 400, `#444`; its label 700, accent |
| Kind label | Roboto caps, tracking 0.09em | 0.68rem | 700, accent |
| Item name | Roboto | 1.12rem | 700, link |
| Item question | Roboto | 0.86rem | 400, `#555` |
| Supporting links | Roboto | 0.85rem | bold links |
| "Related work" label | Roboto caps, tracking 0.08em | 0.58rem | 700, `#6b6b6b` |
| Venue tag | Roboto | 0.72rem | 400, `#8a5a2a` |
| Name in a diagram circle | system serif | scales with the circle | 400, ink |

### Strokes

Figure strokes stay between 1 and 1.5 CSS pixels, so a figure reads at the weight of the text rules around it. Connectors are 1.15px (1.6px on hover), kind circles about 1.3px, and the outer ring about 1.5px; the gray packing behind them is about 0.8px at `rgba(0, 0, 0, 0.14)`. Line icons use stroke 1.8 on a 24-unit grid, with round caps and joins.

## Page Structure

Main site pages use the Bootstrap container with the sidebar (`col-md-3`) and the content column (`col-md-9`); the BibTeX viewer (`bib-viewer.html`) uses a standalone container. The navbar, sidebar, and footer come from `includes/` and are styled in `css/common.css`. On `index.html`, `lab.html`, and `publications.html` they are prerendered between `PRERENDER` markers by `scripts/prerender_pages.py`: edit `includes/` and rerun the script, never the text between the markers.

The page look lives in `css/page-style.css`, linked after `css/common.css`. It sets the link underline, the selection color, the section headings, the bullets, the chevrons, the background layer, and the shared page components (`pg-*`) listed under Components. On the homepage, load `css/research.css` for the research introduction, the thought experiment and the anomaly detection section.

**Background.** A page opts into the gasket by placing `<div class="bg-gasket" aria-hidden="true"><img src="images/gasket.svg" alt="" decoding="async"></div>` as the first element of `<body>`, ahead of the navbar and the `.container`. The layer is fixed to the viewport at 10% opacity. A feathered white wash under the content column keeps the text clear, and sidebar text gets a white halo. `images/gasket.svg` and `images/gasket-mark.svg` come from `scripts/gen_gasket.py`.

**Headings.** A page's own title is an `h1` in ink with class `gasket-mark`; a title that already shows a logo, as on `lab.html`, drops the mark so that one emblem leads the page. Each major section is an `h2` with an `id`: accent color, weight 400, a hairline underneath, and the gasket mark before the text. Pages made of many short lists (`services.html`, `teaching.html`, `collaboration.html`) use `h2.pg-sec` instead, the same look at 1.3rem with tighter spacing, so the headings do not outweigh the lists. Inside a section, use a block heading or `.pg-h3`.

**Widths.** The content column is about 970px wide in a 1440px window and about 700px in an 1100px window, because the sidebar takes its share. Components therefore respond to the width of their own container through CSS container queries. Each ecosystem figure, for example, leaves its figure-centered layout below 880px of container width and drops to one column below 600px. Check every change at 1440px, at about 1100px, and at 390px.

## Components

**Sidebar links.** Align both edges of the contact and Follow me groups with the headshot on desktop. Below 992px, let the links use the column width up to 22rem. Set email and WeChat in the same two-column icon layout as the academic links and GitHub. Frame the Follow me group once with a light gray hairline, an 8px radius and a white fill. Pair the cardinal label with a gray count. Social marks sit in small circles (Zhihu and Xiaohongshu from Simple Icons v14). Research Interests and the anniversary mark follow.

**Paper pages** (`.pg-paper`). Use the site's two-column layout, with the article before the profile on phones. Follow the marked title with the byline, publication status and text links to the paper and its resources. A thin cardinal rule sets off the research question and short answer. Keep evidence visible and let the paper determine the section order and illustration. On `insurable-agents.html` the two branches of a single refund distinguish what the agent wrote from what the database recorded. The `paper-page` skill creates the shared structure once. Edit each page directly afterward.

- **Homepage research.** Set “Learning from Data. Acting for Us. Living with Us.” on one line with the prepositions in italic cardinal. Stack the phrases in narrow columns. Follow with the feedback loop from data to actions to human behavior and back to data. Keep three direct links and emphasize “auditing AI agents” in bold cardinal. Use the three phrases as labels above Anomaly Detection (`#anomaly-detection`), Auditable AI Systems (`#ecosystem`) and The Social Development of AI Agents (`#social-development`). Only Acting for Us carries “Current Focus”. On phones put a direct link to this focus above the stacked sidebar. Use the same heading size, label color, alignment and fading left rule for all three sections. Keep the anomaly detection figure compact through its internal spacing. Preserve its five examples, four paper groups and three software projects. Retain the four auditing questions and circle diagram, and the interactive thought experiment and related work in the third section.
- **Sidebar research interests** (`div.info-text.research-interests` in `includes/sidebar.html`). A bold "Research Interests" label (`id="research-interests"`) over a plain `ul.vert` of six short keywords: Anomaly Detection, AI Agent Auditing, Agent Risk Modeling, AI Agent Behavior, AI for Science, and Computational Social Science. The list is set at 0.93rem.

A component used on more than one page is a shared `pg-*` class in `css/page-style.css`; a page defines its own class, under a page prefix (`eco-`, `rq-`, `.study`, `adm-`, `about-`, `aa-`), only for what no shared class covers. Bootstrap already defines `.row`, `.media`, `.mark`, `.card`, and more, and reusing one of those names changes layout without warning: a `.media` block turns into a flex row, and `.mark` gets a yellow background.

- **Block heading** (`header.eco-head`). The block's name as a Poppins title, with one gray description line under it. Use the block's name as the heading, a noun phrase such as "Auditable AI Systems".
- **Text block** (`.eco-note`). No fill and no border apart from a 1px top rule. Inside, in order: a head row with an 18px line icon and the kind label; each featured work on its own line as a bold link with the same weight; a gray line under the works, either the question they answer or a short description of what they do; and, where there are related links, a "Related work" label ("Related software" in the auditing Software block) followed by the links separated by `&nbsp;&middot;`. When a diagram connector joins the block, the script draws the top rule as part of the connector; otherwise the rule is CSS at 35% opacity of the ecosystem's accent.
- **Anomaly detection software** (`.adm-sw`). Group PyOD, PyGOD, and TODS on one pale cardinal background (`#faf6f6`). Separate them with space and keep the same background when they stack on narrow screens. Each project has a 20px mark and a short description.
- **Venue tag** (`.pg-venue`). A bracketed short venue after the link, such as `[EMNLP'26]`, in the venue color and never wrapped. Take venues from `data/publications.json` and shorten them the same way each time: `EMNLP'26`, `EMNLP Findings'26`, `ACL Findings'26`, `ACM AI Leadership Summit'26`. Preprints carry no tag except in the paired Position block, where `[SSRN]` identifies the preprint server beside the other paper's conference venue. For a sister project whose paper Yue did not co-author, link the citation in the description and name the first author, as in `[Liu et al., JMLR'24]` for PyGOD. Spell out conditional acceptance (`[Springer, cond. accepted]`).
- **Impact link** (`.pg-venue.pg-impact`). In the homepage ecosystem overview, a single linked award, citation, or usage figure can follow or replace the venue. Use the same bracketed style, allow long labels to wrap, and link to the evidence. The Software entry uses this style for an unbracketed "Star on GitHub" link with the GitHub icon.
- **Media row** (`.eco-mline`). A 24px square tile (the project logo, a dark `#232323` tile with a white brand icon, or an accent tile for press), a bold name, and one gray line.
- **Tagline** (`.pg-tag`). One gray line under a page title, smaller than the body text, such as a project's one-sentence description.
- **Code panel** (`.pg-code`). White, with a gray hairline frame and no shadow. `pyod.html` keeps its dark code blocks as the project's own look.
- **Caption** (`.pg-cap`). Small gray text under a figure or a table.
- **Lists.** Content lists (`ul.vert`) use hollow accent circles as bullets, on every page.
- **Disclosure.** `details.smart-details` chevrons are thin accent strokes.
- **Publication lists** (`publications.html`). Each section shows its newest 10 papers and collapses the rest under a "Show older" disclosure. The count lives in `RECENT_COUNT`, once in the page script and once in `scripts/prerender_pages.py`, and the two must match. The split does not depend on the date, so no section empties when the year turns. Keep the direct BibTeX and JSON links together in small type after each matched record’s resources.
- **Biography** (`details.about-bio`, homepage). `scripts/prerender_pages.py` builds it from `files/bio.txt`. When closed it shows a kind label ("Biography" with a person line icon), a concise introduction in gray, and a bold "Read the full biography" control in the link color with a chevron; opening it swaps the introduction for the full text and the control for "Show less". It takes no rule of its own, because the About heading already draws one.
- **Callout** (`.pg-callout`). A notice that must stand out gets a 2px accent hairline on the left and no fill; a leading `<strong>` label takes the accent. `.pg-callout-star` adds a star icon for the request to star a repository, and the homepage recruiting notice (`.about-callout`) adds its own icon. Warnings drop Bootstrap's yellow fill and keep a gray left hairline.
- **Icons.** Font Awesome serves inline UI such as external-link arrows and brand marks. Kind labels use custom line icons on a 24-unit grid, in the accent: a flag (position), bars (benchmark), sigma (theory), a three-node graph (method), code brackets (software), and a page of lines (media). The anomaly blocks reuse bars and code brackets and add a scatter plot (detection), a checklist (model selection), and stacked servers (systems and agents). Their paths are in `index.html`. Do not mix icon families within one block; the one exception is the publication link row, where Hugging Face links show the 🤗 emoji because Font Awesome has no Hugging Face mark, and every icon link there carries a text label for screen readers and a tooltip.

## Diagrams

A diagram is drawn from geometry that a script computes and is embedded as static SVG, so it renders without JavaScript and stays sharp at any size.

**Packing.** The Auditable AI diagram uses a circle packing with a Steiner chain of six circles inside an outer circle, moved off-center so that the largest circle is about 1.5 times the radius of the smallest; the gaps are filled by the Apollonian recursion in gray hairline. `scripts/gen_eco_packing.py` computes it with arguments `0.16 65 0 0.014`; the last one drops circles smaller than 0.014 of the outer radius. Leave the center empty. Place Position, Theory, and Benchmark in the three largest circles and Method, Software, and Media in the others. Each circle sits on the side of the figure closest to its text block. Kind circles are white discs with an accent stroke, the outer ring is accent, and the filling circles are gray.

**Lettering.** Inside each kind circle, centered: the kind in small tracked capitals (Roboto 700, accent), a short accent hairline, and the core work's name in the system serif, regular weight, in ink, on two lines when one line would crowd the circle. A circle with two works shows two equal-size links, one per line: Auditable Agents and Insurable Agents. Circles hold no icons and no counts. The names still link to their works, without an underline and with `tabindex="-1"`, because the text block carries the same link for keyboard and screen-reader users; the SVG itself is `aria-hidden`.

**Connectors.** `assets/js/eco-map.js` draws one stroke per kind in the auditing figure. The stroke leaves its circle at a small ring dot, reaches the inner end of the text block's top rule, and continues along the rule, fading outwards (opacity 0.7, then 0.32, then 0.08). Side blocks join at exactly 45 degrees; the two bottom blocks join with a vertical drop that ends in a small solid node on the rule. Corners get 6px fillets, and nothing else curves. Hovering a circle or its text block lights the circle, the stroke, and the block together. Below 880px of container width, or without JavaScript, the strokes are absent and each block keeps a plain light accent rule.

## Tried and Rejected

Each of these was built, viewed, and judged worse: the owner judged the homepage items during the redesign, and the last three were decided in the site-wide restyle of December 2026. Bring one back only with a new reason.

- A separate color for each kind of work: busier than one accent, and weaker as a set.
- Gray filled cards with a thick left rule beside the diagram: the cards and the figure read as two separate objects.
- A center circle labeled "AUDITABLE AI" inside a ring of six equal circles: forced symmetry, and the label repeats the heading.
- A gasket whose labeled circles differ about threefold in radius: the small circles look unimportant.
- S-shaped curved connectors: they read as flagella.
- Straight connectors at assorted angles: stiff, and unrelated to one another.
- A lifecycle row (before, during, and after a run) or individual news items inside the ecosystem block: the block names kinds of work and outlets, and dated news belongs under News and Travel.
- Evidence of outside use in the homepage block: it belongs on `opensource.html#impact`.
- Three identical columns, or three identical rows, of cards as a whole composition: monotone.
- A question or slogan as the block heading ("What can a record from before, during, or after a run decide?"): the heading is the name.
- The biography behind a plain disclosure line: most visitors would not see that it opens.
- Red page titles on project pages beside ink titles elsewhere: the site read as two systems.
- The gasket mark beside the FORTIS logo in the Lab title: two emblems compete.
- A color for each project type on `opensource.html`, or for each mechanism class (detect, enforce, recover) on `auditable-agents.html`: the labels and their position already tell them apart.

## Applying the Style to a Page

1. Link `css/page-style.css` after `css/common.css`, and add the `bg-gasket` layer as the first element of `<body>`.
2. Use an `h1` for the page title, with `gasket-mark` unless the title already shows a logo, and give each major section an `h2` with an `id`.
3. Replace page-local inline styles that restate a token (red borders, tinted boxes, one-off grays) with the shared `pg-*` components, and add a page-prefixed class only for what they do not cover. The content and its order stay as they are.
4. If `includes/` changed, rerun `scripts/prerender_pages.py`. Then run `scripts/ci_check_site.py` on a checkout that holds only the files to publish (for example the output of `git checkout-index -a --prefix=<dir>/`), because local agent folders such as `.claude/` add false errors.
5. Compare screenshots at 1440px, at about 1100px, and at 390px against the page before the change and against the homepage.
