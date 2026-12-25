"""Export static citations for records with unambiguous bibliography matches."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from ci_check_site import _extract_bib_titles, _normalize_title


ROOT = Path(__file__).resolve().parents[1]
ELECT = "conference-elect-toward-unsupervised-outlier-model-selection"
ID = re.compile(r"[a-z0-9][a-z0-9_-]*")
START = "          // BEGIN generated publication aliases"
END = "          // END generated publication aliases"


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate publication registry key: {key}")
        result[key] = value
    return result


def load_aliases(root: Path, records: list[dict]) -> dict[str, str]:
    """Every retired ID and paper URL points directly to a current publication."""
    registry = json.loads((root / "data/publication-aliases.json").read_text(encoding="utf-8"),
                          object_pairs_hook=_unique)
    if not isinstance(registry, dict) or registry.keys() != {"aliases", "urls"} or not all(
            isinstance(group, dict) for group in registry.values()):
        raise ValueError("Expected aliases and urls objects in publication-aliases.json")
    current = {record["id"] for record in records}
    if len(current) != len(records) or not all(isinstance(k, str) and ID.fullmatch(k) for k in current):
        raise ValueError("Unsafe or duplicate publication ID")
    for old, target in registry["aliases"].items():
        if not ID.fullmatch(old) or old in current or not isinstance(target, str) or target not in current:
            raise ValueError(f"Invalid publication alias: {old} -> {target}")
    owners = defaultdict(set)
    for paper in records:
        for link in [{"type": "paper", "url": paper.get("paper_url")}, *paper.get("links", [])]:
            if link["type"] in {"paper", "arxiv", "pdf", "doi"} and link.get("url"):
                owners[link["url"].split("?")[0].split("#")[0]].add(paper["id"])
    for url, target in registry["urls"].items():
        parts = urlsplit(url)
        if (not url.startswith("https://") or not parts.hostname or parts.netloc.lower() != parts.hostname
                or parts.hostname in {"github.com", "www.github.com"}
                or "?" in url or "#" in url or re.search(r"\s", url)
                or not isinstance(target, str) or target not in current):
            raise ValueError(f"Invalid historical publication URL: {url}")
        if owners[url] - {target}:
            raise ValueError(f"Conflicting historical publication URL: {url}")
    return registry["aliases"]


def _viewer(source: str, aliases: dict[str, str]) -> str:
    if source.count(START) != 1 or source.count(END) != 1 or source.index(START) >= source.index(END):
        raise ValueError("Expected a single publication alias block in bib-viewer.html")
    block = json.dumps(aliases, sort_keys=True, indent=2).replace("\n", "\n          ")
    return source.partition(START)[0] + f"{START}\n          var MOVED = {block};\n{END}" + source.partition(END)[2]


def citations(records, library):
    # Same exact title normalization and entry boundaries as paper-page.
    entries = re.findall(r"^@\w+\{.*?^[ \t]*\}[ \t]*$", library, re.M | re.S)
    by_title = defaultdict(list)
    keys = set()
    for entry in entries:
        match = re.match(r"@\w+\{([^,\s]+),", entry)
        if not match or match[1] in keys or entry.count("\n@"):
            raise ValueError("Malformed or duplicate bibliography key")
        key = match[1]
        keys.add(key)
        titles = _extract_bib_titles(entry)
        years = re.findall(r"^\s*year\s*=\s*\{?(\d{4})\}?\s*,?\s*$", entry, re.I | re.M)
        if len(titles) == len(years) == 1 and titles[0]:
            by_title[titles[0], years[0]].append((key, entry))

    def identity(record):
        return _normalize_title(record["title"]), str(record["year"])

    identities = Counter(map(identity, records))
    ids = set()
    for record in records:
        pid = record["id"]
        if not ID.fullmatch(pid) or pid in ids:
            raise ValueError(f"Unsafe or duplicate publication ID: {pid}")
        ids.add(pid)
        group = identity(record)
        candidates = by_title[group]
        # The bibliography explicitly retains zhao2022elect as a preprint alias.
        if pid == ELECT and {k for k, _ in candidates} == {"zhao2022toward", "zhao2022elect"}:
            candidates = [(k, e) for k, e in candidates if k == "zhao2022toward"]
        if identities[group] == len(candidates) == 1:
            key, entry = candidates[0]
            yield record, key, entry


def sync_citations(root: Path, *, check: bool = False, report: bool = False) -> set[str]:
    """Write or verify static exports and the viewer. Return IDs with both formats."""
    records = json.loads((root / "data/publications.json").read_text(encoding="utf-8"))
    aliases = load_aliases(root, records)
    viewer = root / "bib-viewer.html"
    library = (root / "files/yue-zhao.bib").read_text(encoding="utf-8")
    directory = root / "files/citations"
    exports = {viewer: _viewer(viewer.read_text(encoding="utf-8"), aliases)}
    ids = set()
    for record, key, entry in citations(records, library):
        pid = record["id"]
        ids.add(pid)
        metadata = {field: record[field] for field in
                    ("id", "title", "year", "venue")}
        if record.get("paper_url"):
            metadata["paper_url"] = record["paper_url"]
        metadata["authors_display"] = record["authors"]
        metadata["bibtex_key"] = key
        metadata["bibtex_url"] = f"https://viterbi-web.usc.edu/~yzhao010/files/citations/{pid}.bib"
        exports[directory / f"{pid}.bib"] = entry + "\n"
        exports[directory / f"{pid}.json"] = json.dumps(metadata, ensure_ascii=False, indent=2) + "\n"

    if directory.is_symlink():
        raise ValueError("Expected a regular files/citations directory")
    for record in records:
        pid = record["id"]
        if pid not in ids and any((directory / f"{pid}.{ext}").exists() for ext in ("bib", "json")):
            raise ValueError(f"Cannot refresh existing citation {pid}: check title, year and duplicate entries")
    # Preserve published URLs when a preprint moves to a new ID.
    if not check:
        directory.mkdir(exist_ok=True)
    for path, content in exports.items():
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {path}")
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        if check:
            raise ValueError(f"Missing or stale {path.relative_to(root)}. Run scripts/citation_exports.py")
        path.write_bytes(content.encode("utf-8"))
        if report:
            print(f"Updated {path.relative_to(root)}")
    return ids


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing")
    args = parser.parse_args()
    print(f"{len(sync_citations(ROOT, check=args.check, report=True))} static citations")
