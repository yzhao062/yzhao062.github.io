"""Export static citations for records with unambiguous bibliography matches."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from ci_check_site import _extract_bib_titles, _normalize_title


ROOT = Path(__file__).resolve().parents[1]
ELECT = "conference-elect-toward-unsupervised-outlier-model-selection"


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
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", pid) or pid in ids:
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


def sync_citations(root: Path, *, check: bool = False) -> set[str]:
    """Write or verify the citation directory. Return IDs with both formats."""
    records = json.loads((root / "data/publications.json").read_text(encoding="utf-8"))
    library = (root / "files/yue-zhao.bib").read_text(encoding="utf-8")
    directory = root / "files/citations"
    exports = {}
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
        exports[f"{pid}.bib"] = entry + "\n"
        exports[f"{pid}.json"] = json.dumps(metadata, ensure_ascii=False, indent=2) + "\n"

    if directory.is_symlink():
        raise ValueError("Expected a regular files/citations directory")
    # Preserve published URLs when a preprint moves to a new ID.
    if not check:
        directory.mkdir(exist_ok=True)
    for name, content in exports.items():
        path = directory / name
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {path}")
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        if check:
            raise ValueError(f"Missing or stale {name}. Run scripts/citation_exports.py")
        path.write_bytes(content.encode("utf-8"))
    return ids


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing")
    args = parser.parse_args()
    print(f"{len(sync_citations(ROOT, check=args.check))} static citations")
