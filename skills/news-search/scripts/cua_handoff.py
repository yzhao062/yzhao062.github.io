"""Write a round's browser download handoff, or scan the documents that came back.

  python cua_handoff.py make <archive> [--pending-only]
  python -I cua_handoff.py intake <archive> <folder>

<archive> is the round's run folder, external-research/news-search-<date>. `make` writes
CUA-HANDOFF.md there from pending-sites.tsv (url, scope), download-queue.tsv (url, why),
blocked candidates and the standard queries and sites in references/cua-handoff.md.
Use --pending-only to limit work to this round's gaps. A download stays on
the list in later rounds until documents-scanned.tsv says it was saved or skipped, or a later
round resolves the candidate. `intake` reads <folder>/log.tsv, scans every file it names, and updates
documents-scanned.tsv. Documents that a script fetched go through the same intake, with the
item column left empty.
"""

import argparse
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import unquote, urljoin

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves it out
from pdf_term_scan import AUTHOR_NAMES, TERMS, read_pages, scan_pages

FIXED = Path(__file__).resolve().parents[1] / "references/cua-handoff.md"
COLUMNS = ["item", "outcome", "url", "file", "pages", "hits", "note"]
READ = {"kept", "counted", "long_tail", "notes-only", "first_party", "dropped", "refuted",
        "topic-validation", "verified-negative"}  # a duplicate or folded record may be unread
SITES = "(site:.gov OR site:.mil OR site:gov.uk OR site:gov.au OR site:gc.ca OR site:europa.eu)"
SITE_TERMS = '`PyOD`, `TrustLLM`, `"outlier detection" python`'


def read_tsv(path):
    if not path.exists():
        return []
    lines = [line.split("\t") for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    return [dict(zip(lines[0], (cell.strip() for cell in line + [""] * len(lines[0])))) for line in lines[1:]]


def document_url(row):
    """The document's own address, taken out of a bot-check redirect when there is one."""
    url = row.get("final_url") or row.get("url") or ""
    inner = re.search(r"/challenge\?redirect=([^&]+)", url)
    return urljoin(url, unquote(inner[1])) if inner else url


def pending(archive, current_only=False):
    """Addresses still to fetch, from every round up to this one that kept a queue."""
    todo = {}
    folders = [archive] if current_only else sorted(archive.parent.glob("news-search-*"))
    for folder in folders:
        if folder.name > archive.name or not (folder / "download-queue.tsv").exists():
            continue
        todo.update((row["url"], row["why"]) for row in read_tsv(folder / "download-queue.tsv"))
        for line in (folder / "candidates.jsonl").read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            if row.get("status") == "paywall_or_blocked":
                todo.setdefault(document_url(row), " ".join(row["title"].split())[:90])
            elif row.get("status") in READ:
                todo.pop(document_url(row), None)  # a later round read it by another route
        for row in read_tsv(folder / "documents-scanned.tsv"):
            if row["outcome"] in {"saved", "skipped"}:
                todo.pop(row["url"], None)
    return todo


def make(archive, pending_only=False):
    if any(row["item"] for row in read_tsv(archive / "documents-scanned.tsv")):
        raise SystemExit("This list has already been worked on, and rewriting it would renumber the items "
                         "that log.tsv refers to. The next round carries over what is left.")
    text = FIXED.read_text(encoding="utf-8")
    part = {name: body.strip() for name, body in re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", text, re.M | re.S)}
    queries = re.search(r"```\n(.*?)\n```", part["Google Queries"], re.S)[1].splitlines()
    named = " ".join(queries)
    ids = sorted((t for t in TERMS if re.fullmatch(r"\d{4}\.\d{5}", t) and t not in named), reverse=True)
    for start in range(0, len(ids), 10):
        queries.append(" OR ".join(f'"{i}"' for i in ids[start:start + 10])
                       + f" {SITES} -site:osti.gov -site:nih.gov -site:par.nsf.gov")
    sites = re.findall(r"^\| (https\S+) \| (.+) \|$", part["Site Searches"], re.M)
    priority = [(row["url"], row["scope"]) for row in read_tsv(archive / "pending-sites.tsv")]
    downloads = pending(archive, current_only=pending_only)
    if pending_only:
        queries, sites = [], []
    out = [f"# Browser Download Handoff, {archive.name.removeprefix('news-search-')}", "",
           "Work through the numbered items below and save the documents for a later full-text search. "
           "Start with unfinished priority sites, then direct downloads, Google and standard site searches.", "",
           f"**Save folder:** `~/Downloads/{archive.name}/`", "",
           "## Rules", "", part["Rules"], "", "## Return Log", "", part["Return Log"], "",
           "## Priority Sites", ""]
    out += [f"- **S{n}** <{url}> ({scope})" for n, (url, scope) in enumerate(priority, 1)]
    out += ["", "## Direct Downloads", ""]
    out += [f"- **D{n}** <{url}> ({why})" for n, (url, why) in enumerate(downloads.items(), 1)]
    if queries:
        out += ["", "## Google Queries", ""]
        out += [f"- **G{n}** `{q}`" for n, q in enumerate(queries, 1)]
    if sites:
        out += ["", "## Standard Site Searches", "", f"Search each site for {SITE_TERMS}.", ""]
        out += [f"- **S{n}** <{url}> ({holder})" for n, (url, holder) in enumerate(sites, len(priority) + 1)]
    (archive / "CUA-HANDOFF.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    return len(queries), len(downloads), len(priority) + len(sites)


def read_document(path):
    """Return (page count, hits), or (0, reason) for a file that cannot be searched."""
    try:
        pages = read_pages(path)
    except Exception as error:
        return 0, f"unreadable: {error}"
    if sum(len(text.strip()) for text, _ in pages) < 200:
        return 0, "no text layer"
    return len(pages), scan_pages(pages)


def summary(hits):
    where = {}
    for page, term, _ in hits:
        if term not in AUTHOR_NAMES:
            where.setdefault(term, []).append(str(page))
    return "; ".join(f"{term} (p. {', '.join(dict.fromkeys(pages))})" for term, pages in where.items())


def intake(archive, folder):
    handoff = archive / "CUA-HANDOFF.md"
    text = handoff.read_text(encoding="utf-8") if handoff.exists() else ""
    listed = dict(re.findall(r"^- \*\*([GDS]\d+)\*\* [`<]([^`>]+)", text, re.M))
    log = read_tsv(folder / "log.tsv")
    on_disk = {p.name for p in folder.iterdir() if p.is_file() and p.name != "log.tsv" and not p.name.startswith(".")}
    logged = {row["file"] for row in log if row["file"]}
    items = {row["item"] for row in log} - {""}  # empty when a script fetched the documents
    problems = [f"no log line for item {item}" for item in listed if (items or not log) and item not in items]
    problems += [f"unfinished item {row['item']}: {row['note']}" for row in log if row["outcome"] == "not-run"]
    problems += [f"no log line, so no address: {name}" for name in sorted(on_disk - logged)]
    problems += [f"logged but missing from the folder: {name}" for name in sorted(logged - on_disk)]
    problems += [f"saved without an address: {row['file']}" for row in log if row["file"] and not row["url"]]
    names = sorted(on_disk)
    with ProcessPoolExecutor(8) as pool:
        results = dict(zip(names, pool.map(read_document, [folder / name for name in names])))
    problems += [f"{result}: {name}" for name, (_, result) in results.items() if isinstance(result, str)]

    old = read_tsv(archive / "documents-scanned.tsv")
    rows = {(row["item"], row["url"], row["file"]): row for row in old}
    # A resumed session replaces its not-run marker while keeping prior downloads.
    rows = {key: row for key, row in rows.items() if row["outcome"] != "not-run" or row["item"] not in items}
    for row in log:
        if row["item"].startswith("D") and row["item"] in listed and row["url"] != listed[row["item"]]:
            row["note"] = f"{row['note']} final address {row['url']}".strip() if row["url"] else row["note"]
            row["url"] = listed[row["item"]]
        pages, hits = results.get(row["file"], (0, ""))
        row.update(pages=str(pages or ""), hits=hits if isinstance(hits, str) else summary(hits))
        rows[row["item"], row["url"], row["file"]] = row
    lines = ["\t".join(COLUMNS)] + ["\t".join(row.get(c, "") for c in COLUMNS) for row in rows.values()]
    (archive / "documents-scanned.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return problems, results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["make", "intake"])
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path, nargs="?")
    parser.add_argument("--pending-only", action="store_true", help="Only this run's unfinished sites and downloads")
    args = parser.parse_args()
    if args.action == "make":
        print("Wrote {}: {} queries, {} downloads, {} site searches".format(
            args.archive / "CUA-HANDOFF.md", *make(args.archive, pending_only=args.pending_only)))
        raise SystemExit
    if not args.folder:
        parser.error("intake needs the folder of returned files")
    problems, results = intake(args.archive, args.folder)
    read = {name: hits for name, (pages, hits) in results.items() if pages}
    print(f"{len(read)} documents read, {sum(p for p, _ in results.values())} pages")
    for name, hits in read.items():
        if summary(hits):
            print(f"\nHIT {name}")
            for page, term, context in hits:
                if term not in AUTHOR_NAMES:
                    print(f"  p{page} [{term}] {context}")
        elif hits:
            print(f"\nNAME ONLY {name}: {hits[0][2]}")
    for problem in problems:
        print(f"PROBLEM {problem}")
    raise SystemExit(bool(problems))
