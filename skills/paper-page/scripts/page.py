#!/usr/bin/env python3
"""Create a paper page, sync its citation and metadata, or check it read-only."""

import argparse
import json
import re
import sys
import textwrap
from datetime import date
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urljoin
from xml.etree import ElementTree

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ci_check_site import SearchMetadataParser, _extract_bib_titles, _normalize_title
from prerender_pages import SITE_BASE

LABELS = {"github": "Code", "arxiv": "arXiv", "huggingface": "Hugging Face",
          "impact": "Impact", "paper": "Full text"}


def author_names(record):
    names = re.split(r",\s*(?:and\s+)?|\s+and\s+", record["authors"].rstrip("."))
    return [name.rstrip("†‡* ") for name in names]


def page_title(record):
    names = author_names(record)
    credit = " & ".join(names) if len(names) <= 2 else names[0] + " et al."
    return record["title"] + " | " + credit


def venue_text(record):
    venue = record["venue"]
    if str(record["year"]) not in venue:
        venue += f', {record["year"]}'
    return venue


def resources(record):
    yield record["paper_url"], "Paper"
    for link in record["links"]:
        if link["type"] in LABELS:
            yield link["url"], LABELS[link["type"]]
    yield "#citation", "BibTeX"


def citation(record):
    library = (ROOT / "files/yue-zhao.bib").read_text(encoding="utf-8")
    entries = re.findall(r"^@\w+\{.*?^[ \t]*\}[ \t]*$", library, re.M | re.S)
    matches = [entry for entry in entries
               if _extract_bib_titles(entry) == [_normalize_title(record["title"])]]
    if len(matches) != 1:
        raise SystemExit("Expected one exact paper title in files/yue-zhao.bib")
    entry = matches[0]
    if not re.search(r"\byear\s*=\s*\{?" + str(record["year"]) + r"\b", entry, re.I):
        raise SystemExit("BibTeX year differs from publications.json")
    return entry


def metadata(record, canonical, page, bib):
    authors = author_names(record)
    people = []
    for name in authors:
        person = {"@type": "Person", "name": name}
        if name == "Yue Zhao":
            person["@id"] = SITE_BASE + "#person"
        people.append(person)
    match = re.search(r"\bdoi\s*=\s*\{([^}]+)\}", bib, re.I)
    doi = match.group(1).strip() if match else None
    article = {
        "@type": "ScholarlyArticle", "@id": "https://doi.org/" + doi if doi else record["paper_url"],
        "name": record["title"], "url": record["paper_url"], "author": people,
        "description": page.meta["description"], "datePublished": str(record["year"]),
    }
    if page.published:
        published = date.fromisoformat(page.published)
        if str(published.year) != str(record["year"]):
            raise SystemExit("Publication date differs from the publication year")
        article["datePublished"] = published.isoformat()
    if page.version:
        article["version"] = page.version
    if record.get("section") == "preprint":
        article["creativeWorkStatus"] = record["venue"]
    elif "conditionally accepted" in record["venue"].lower():
        article["creativeWorkStatus"] = "Conditionally accepted"
    else:
        proceedings = re.search(r"^\s*booktitle\s*=\s*\{([^{}]+)\}", bib, re.I | re.M)
        venue = proceedings.group(1) if proceedings else record["venue"]
        article["isPartOf"] = {"@type": "CreativeWork", "name": venue}
        pages = re.search(r"^\s*pages\s*=\s*\{([0-9]+)--([0-9]+)\}", bib, re.I | re.M)
        if pages:
            article["pagination"] = "–".join(pages.groups())
    if doi:
        article["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI", "value": doi}
    parts = []
    for anchor, label, sources in page.passages:
        if any(key not in page.sources for key in sources):
            raise SystemExit("Missing evidence link for #" + anchor)
        parts.append({
            "@type": "WebPageElement", "url": canonical + "#" + anchor, "name": label,
            "text": " ".join(page.visible[anchor].split()),
            "isBasedOn": [urljoin(canonical, page.sources[key]) for key in sources] or [record["paper_url"]],
        })
    return {"@context": "https://schema.org", "@type": "WebPage", "url": canonical,
            "name": record["title"], "mainEntity": article, "hasPart": parts,
            "relatedLink": [urljoin(canonical, link) for link in page.exports.values()]
                           + [urljoin(canonical, link) for link in page.artifacts]}


def render(record, canonical, description, slug):
    links = []
    for url, label in resources(record):
        artifact = " data-artifact" if label in {"Code", "Hugging Face"} else ""
        links.append(f'<a{artifact} href="{escape(url)}">{label}</a>')
    template = Template((SKILL / "assets/page.html.tmpl").read_text(encoding="utf-8"))
    return template.substitute(
        title=escape(record["title"]), page_title=escape(page_title(record)),
        authors=escape(record["authors"].rstrip(".")), venue=escape(venue_text(record)),
        canonical=canonical, description=escape(description), slug=slug,
        links=textwrap.indent("\n".join(links), " " * 14),
    )


class PaperParser(SearchMetadataParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.ids = set()
        self.headings = []
        self.visible = {"h1": "", "byline": ""}
        self.capture = None
        self.passages = []
        self.sources = {}
        self.exports = {}
        self.artifacts = []
        self.published = None
        self.version = None

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        a = dict(attrs)
        if tag == "article":
            self.published = a.get("data-published")
            self.version = a.get("data-version")
        if tag == "a" and a.get("href"):
            self.links.add(a["href"])
            if a.get("id"):
                self.sources[a["id"]] = a["href"]
            if "data-artifact" in a:
                self.artifacts.append(a["href"])
        if tag == "link" and a.get("rel") == "alternate":
            self.exports[a.get("type")] = a.get("href")
        if tag in ("p", "dd") and a.get("data-passage"):
            anchor = a.get("id")
            if not anchor or anchor in self.visible:
                raise SystemExit("Each data-passage needs a unique id")
            self.passages.append((anchor, a["data-passage"], a.get("data-sources", "").split()))
            self.visible[anchor] = ""
            self.capture = (anchor, tag)
        if tag in ("h1", "h2"):
            self.headings.append((tag, a.get("id")))
        if tag == "h1":
            self.capture = ("h1", tag)
        elif "pg-paper-byline" in a.get("class", "").split():
            self.capture = ("byline", tag)
        if a.get("id"):
            if a["id"] in self.ids:
                raise SystemExit("Duplicate id: " + a["id"])
            self.ids.add(a["id"])

    def handle_data(self, data):
        super().handle_data(data)
        if self.capture:
            self.visible[self.capture[0]] += data

    def handle_endtag(self, tag):
        super().handle_endtag(tag)
        if self.capture and self.capture[1] == tag:
            self.capture = None


def sync(path, record, canonical, *, write=False):
    source = path.read_text(encoding="utf-8")
    page = PaperParser()
    page.feed(source)
    if write and (page.visible["h1"].split() != record["title"].split()
                  or record["paper_url"] not in page.links):
        raise SystemExit("Check the page title and primary link before syncing this publication")
    bib = citation(record)
    schema = metadata(record, canonical, page, bib)
    raw = json.dumps(schema, indent=2, ensure_ascii=False)
    folder = ROOT / "files/papers"
    exports = {folder / (path.stem + ".bib"): bib + "\n", folder / (path.stem + ".json"): raw + "\n"}
    updated = source
    for start, end, value in [
        ('<script type="application/ld+json" id="paper-metadata">', "</script>",
         "\n" + textwrap.indent(raw.replace("<", r"\u003c"), "  ") + "\n  "),
        ('<code id="bibtex">', "</code>", escape(bib, quote=False)),
    ]:
        if source.count(start) != 1:
            raise SystemExit("Expected exactly one " + start)
        left = updated.index(start) + len(start)
        right = updated.index(end, left)
        updated = updated[:left] + value + updated[right:]
    if write:
        folder.mkdir(exist_ok=True)
        for dest, text in exports.items():
            dest.write_text(text, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        return
    errors = []
    if page.title.strip() != page_title(record) or page.meta.get("og:title") != record["title"]:
        errors.append("Stale HTML title or og:title")
    if not page.meta.get("description") or page.meta.get("og:description") != page.meta["description"]:
        errors.append("Missing description or stale og:description")
    if source != updated or any(not dest.is_file() or dest.read_text(encoding="utf-8") != text
                                for dest, text in exports.items()):
        errors.append("Stale BibTeX or JSON-LD. Run page.py sync with this ID and slug.")
    for mime, ext in (("application/x-bibtex", "bib"), ("application/json", "json")):
        target = f"files/papers/{path.stem}.{ext}"
        if page.exports.get(mime) != target or target not in page.links:
            errors.append("Missing alternate or direct link to " + target)
    if not page.passages or any(not part["text"] for part in schema["hasPart"]):
        errors.append("Add nonempty, independently understandable data-passage paragraphs")
    byline = record["authors"].rstrip(".") + " · " + venue_text(record)
    for key, expected in (("h1", record["title"]), ("byline", byline)):
        if page.visible[key].split() != expected.split():
            errors.append(f"Visible {key} differs from publications.json. Expected {expected}")
    if page.canonicals != [canonical] or page.meta.get("og:url") != canonical:
        errors.append("Canonical and og:url must match " + canonical)
    urls = ElementTree.parse(ROOT / "sitemap.xml").findall(".//{*}loc")
    if sum(loc.text == canonical for loc in urls) != 1:
        errors.append("Expected one sitemap entry for " + canonical)
    if [x["url"] for x in record["links"] if x["type"] == "project"] != [canonical]:
        errors.append("Missing or incorrect project link in publications.json")
    if sum(tag == "h1" for tag, _ in page.headings) != 1 or not any(
        tag == "h2" and anchor for tag, anchor in page.headings
    ):
        errors.append("Expected one h1 and an anchored section")
    for href, label in resources(record):
        if href not in page.links:
            errors.append(f"Missing {label} link: {href}")
    for href in page.links:
        if href.startswith("#") and href[1:] not in page.ids:
            errors.append("Broken anchor: " + href)
    if errors:
        raise SystemExit("\n".join(errors))
    print("Paper checks passed:", path.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("create", "sync", "check"))
    parser.add_argument("publication_id")
    parser.add_argument("slug")
    parser.add_argument("--description")
    args = parser.parse_args()
    if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", args.slug):
        parser.error("Use a flat lowercase slug without .html")
    records = json.loads((ROOT / "data/publications.json").read_text(encoding="utf-8"))
    record = next((p for p in records if p["id"] == args.publication_id), None)
    if not record or not record.get("paper_url"):
        parser.error("Choose a publication ID with a public paper URL")
    path = ROOT / (args.slug + ".html")
    canonical = SITE_BASE + path.name
    if args.action != "create":
        return sync(path, record, canonical, write=args.action == "sync")
    if not args.description or not args.description.strip():
        parser.error("Supply an original problem-focused --description")
    for item in records:
        for link in item.get("links", []):
            if link["type"] == "project" and (item == record or link["url"] == canonical):
                parser.error(f'Existing project for {item["id"]}: {link["url"]}')
    if path.exists():
        parser.error(f"{path.name} already exists. Edit it in place.")
    if any((ROOT / "files/papers" / (args.slug + ext)).exists() for ext in (".bib", ".json")):
        parser.error("Existing citation exports use this slug")
    citation(record)
    html = render(record, canonical, args.description, args.slug)
    with path.open("x", encoding="utf-8") as output:
        output.write(html)
    sync(path, record, canonical, write=True)
    print("Created", path.name, "Add the body, sync and register", canonical)


if __name__ == "__main__":
    main()
