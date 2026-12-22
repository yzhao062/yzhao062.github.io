#!/usr/bin/env python3
"""Build a document-identity index from the audit record, and check candidates against it.

Why this exists. Every round before 2026-09-12 built its suppression set by collecting URL strings out
of `news-coverage-audit.md`. That is not a document identity, and the 2026-09-12 round paid for the
difference five times in one day:

  1. Google Patents serves one patent at `/en`, `/zh`, `/fr` and `/sk`. The index held all four, so a
     candidate arriving as `/en` missed the `/zh` copy already on file.
  2. Ledger 1b names a government report as "SLAC OSTI 3005876" with no link at all, so the report
     re-entered verification hours after being recorded.
  3. Ledger 3 row 41 names "Real Python Podcast #208" and the candidate arrived as an Apple Podcasts
     URL.
  4. Ledger 6 row A2 holds a paper under its arXiv ID and the candidate arrived as the workshop-hosted
     PDF of the same paper.
  5. Ledger 3 rows 37 and 39 name books by title, and the candidates arrived as O'Reilly reader URLs
     keyed by ISBN.

Each was fixed with one more special case. This script replaces the special cases: it extracts every
identifier a recorded document carries, not only its URL, and matches a candidate on any of them.

Usage:
    build_identity_index.py build [--audit PATH ...] [--out PATH]
    build_identity_index.py check --index PATH [--url URL ... | --stdin]

`build` writes one JSON object per line: the identifier, its kind, and where in the record it was
found. `check` reads candidate URLs and prints, for each, whether any identifier matches and which.
A `check` line may also be a bare identifier (a PMC ID, DOI or arXiv ID taken from a verdict), so a
candidate that arrived under its DOI can be matched to a row held under its PMC page. Each match is
tagged with its holder: [ledger] (a table row under a `## Ledger` heading), [notes] (any other
record text, such as round prose, opportunities or negative results), or [archive:<status>], where
only a recorded status means the document is on file. The closing count includes a candidate as
recorded only on a ledger row or a recorded archive status. Exit status 0 always; the output is the
answer.
"""
import argparse
import json
import os
import re
import sys
from collections import Counter

REPO_DEFAULT = [
    "news-coverage-audit.md",
    "citation-affiliation-audit.md",
    # Per-round notes moved out of the audit on 2026-10-17. They still name held, dropped and
    # verified-negative documents, so suppression must keep reading them.
    "external-research/news-coverage-rounds.md",
]
# Each run archive's candidate file holds every verdict, including the long-tail items that a
# Ledger 3 cluster row shows only by example, so suppression reads them too.
REPO_DEFAULT_GLOBS = ["external-research/news-search-*/candidates.jsonl"]
# Defaults resolve against the repository root, so the command works from any directory.
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

# --- extractors ---------------------------------------------------------------------------------
# Each returns a set of canonical identifier strings for one line of the record.

URL_RE = re.compile(r"https?://[^\s)\]|>\"']+")
ARXIV_RE = re.compile(r"(?:arxiv[:\s/]*|abs/|pdf/|html/)(\d{4}\.\d{4,5})", re.I)
DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", re.I)
# CN/US/EP/WO/DE/SK/JP/KR publication numbers as Google Patents spells them
PATENT_RE = re.compile(r"\b([A-Z]{2}\d{6,12}[A-Z]?\d?)\b")
OSTI_RE = re.compile(r"OSTI[\s:#]*(\d{6,8})", re.I)
ISBN_RE = re.compile(r"\b(97[89]\d{10})\b")
YT_RE = re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/)([A-Za-z0-9_-]{11})")
# "Talk Python To Me #497", "Real Python Podcast #208", "Episode #208"
EPISODE_RE = re.compile(r"([A-Z][A-Za-z' ]{3,40}?)\s*#(\d{1,4})\b")
# PubMed Central: "PMC9531007", or the numeric id in an E-utilities URL (db=pmc&id=9531007).
# A ledger row held under its PMC page and a candidate arriving under its DOI are one article
# only if this key exists; on 2026-11-09 the missing key let S271 repeat S197.
PMC_RE = re.compile(r"\b(PMC\d{5,9})\b")
PMC_EUTILS_RE = re.compile(r"db=pmc(?:&amp;|&)id=(\d{5,9})")
# Archive statuses that mean the document is on file. Any other status (unverified, dropped,
# topic-validation) records a decision about a candidate, not a ledger row.
RECORDED_STATUSES = {"kept", "already_recorded", "folded_into_existing", "duplicate", "patent_family_on_file", "counted"}


def norm_url(u):
    u = (u or "").strip().lower()
    u = re.sub(r"^[a-z][a-z0-9+.-]*://", "", u)
    u = re.sub(r"^www\.", "", u)
    u = u.split("#", 1)[0].rstrip("/")
    return u


def patent_key(u):
    """Publication-number key, so one patent on Google Patents (any language), Patsnap or SureChEMBL
    is one document."""
    m = re.search(r"(?:patents\.google\.com/patent/|patsnap\.com/patent[/-]|surechembl\.org/api/patent/get_patent/)([a-z0-9-]+)", u)
    return patent_number_key(m.group(1)) if m else None


def patent_number_key(number):
    """Country and number without the kind code: CN116455723A and CN116455723B are one application."""
    m = re.match(r"([A-Z]{2})-?(\d+)", number.upper())
    return f"patent:{m.group(1)}{m.group(2)}" if m else None


def github_key(n):
    """Ref-insensitive GitHub file key: blob/<sha>, blob/HEAD and blob/main name one file, and a
    repository root is the same document as its README. On 2026-10-21 52 kept records repeated
    files already on file under another ref."""
    m = re.match(r"(?:github\.com|raw\.githubusercontent\.com)/([^/]+)/([^/]+)(?:/(.*))?$", n)
    if not m:
        return None
    owner, repo, rest = m.group(1), m.group(2).removesuffix(".git"), [p for p in (m.group(3) or "").split("/") if p]
    if n.startswith("raw.githubusercontent.com"):
        rest = rest[1:]
    elif rest and rest[0] in ("blob", "tree", "raw", "edit") and len(rest) >= 2:
        rest = rest[2:]
    elif rest and rest[0] in ("commit", "commits", "issues", "pull", "pulls", "discussions", "releases", "wiki"):
        return None
    if rest == ["readme.md"]:
        rest = []
    return "gh:" + "/".join([owner, repo] + rest)


def identifiers(line):
    """Every identifier a single line of the record carries, as (kind, canonical) pairs."""
    out = set()
    for u in URL_RE.findall(line):
        n = norm_url(u)
        if n:
            out.add(("url", n))
        pk = patent_key(n)
        if pk:
            out.add(("patent", pk))
        gk = github_key(n)
        if gk:
            out.add(("github", gk))
        for v in YT_RE.findall(u):
            out.add(("youtube", f"youtube:{v}"))
    for p in PMC_RE.findall(line):
        out.add(("pmc", f"pmc:{p.upper()}"))
    for p in PMC_EUTILS_RE.findall(line):
        out.add(("pmc", f"pmc:PMC{p}"))
    for a in ARXIV_RE.findall(line):
        out.add(("arxiv", f"arxiv:{a}"))
    for d in DOI_RE.findall(line):
        d = d.rstrip(".,;)\"'").lower()
        out.add(("doi", f"doi:{d}"))
        # arXiv DOIs and arXiv IDs name the same document
        m = re.match(r"doi:10\.48550/arxiv\.(\d{4}\.\d{4,5})", d and f"doi:{d}")
        if m:
            out.add(("arxiv", f"arxiv:{m.group(1)}"))
    for p in PATENT_RE.findall(line):
        # Require a patent-ish context word so ordinary alphanumerics do not become patent keys.
        if re.search(r"patent|CNIPA|USPTO|EPO|WIPO|DPMA", line, re.I):
            out.add(("patent", patent_number_key(p)))
    for o in OSTI_RE.findall(line):
        out.add(("osti", f"osti:{o}"))
    for i in ISBN_RE.findall(line):
        out.add(("isbn", f"isbn:{i}"))
    for name, num in EPISODE_RE.findall(line):
        name = re.sub(r"\s+", " ", name).strip().lower()
        if len(name) > 3 and "podcast" in line.lower() or "episode" in line.lower():
            out.add(("episode", f"episode:{name}#{num}"))
    return out


def _label(path):
    """Repo-relative path, so two run folders' candidates.jsonl stay distinguishable."""
    try:
        return os.path.relpath(os.path.abspath(path), REPO_ROOT)
    except ValueError:
        return os.path.basename(path)


def _where(path, line, section):
    """What a match in this file means: a ledger row, other record text, or an archived candidate
    with its status. Only the first and an archive entry with a recorded status are on file.
    A ledger row is a table row under a `## Ledger` heading; Run History, Upcoming Visibility
    Opportunities, Negative Results, Topic Validation, the round notes and the citation-affiliation
    audit name documents that are not counted, so they stay searchable as notes."""
    label = _label(path)
    if label.endswith("candidates.jsonl"):
        try:
            status = json.loads(line).get("status", "")
        except json.JSONDecodeError:
            status = ""
        return f"archive:{status or 'unknown'}"
    if "news-coverage-rounds" not in label and section.startswith("## Ledger") and line.lstrip().startswith("|"):
        return "ledger"
    return "notes"


def _on_file(where):
    return where == "ledger" or (where.startswith("archive:") and where[8:] in RECORDED_STATUSES)


def _rank(where):
    if where == "ledger":
        return 0
    if where.startswith("archive:") and where[8:] in RECORDED_STATUSES:
        return 1
    return 2 if where == "notes" else 3


def build(paths, out_path):
    seen = {}
    per_file = Counter()
    for path in paths:
        if not os.path.exists(path):
            print(f"  skip (missing): {path}", file=sys.stderr)
            continue
        with open(path, encoding="utf-8", errors="replace") as fh:
            section = ""
            for lineno, line in enumerate(fh, 1):
                if line.startswith("## "):
                    section = line
                where = None
                for kind, ident in identifiers(line):
                    where = where or _where(path, line, section)
                    # Keep the most authoritative holder: a ledger row beats a recorded archive
                    # entry, which beats round prose, which beats an unverified or dropped candidate.
                    if ident not in seen:
                        per_file[_label(path)] += 1
                    if ident not in seen or _rank(where) < _rank(seen[ident]["where"]):
                        seen[ident] = {"id": ident, "kind": kind, "where": where,
                                       "source": f"{_label(path)}:{lineno}"}
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        for ident in sorted(seen):
            fh.write(json.dumps(seen[ident], ensure_ascii=False) + "\n")
    kinds = Counter(v["kind"] for v in seen.values())
    print(f"{len(seen)} identifiers -> {out_path}")
    print(f"  by kind : {dict(kinds.most_common())}")
    print(f"  by file : {dict(per_file.most_common())}")
    return seen


def candidate_identifiers(url):
    """The identifiers a bare candidate URL implies. Deliberately narrower than identifiers():
    a candidate has no prose, so only what the URL itself encodes counts."""
    out = set()
    n = norm_url(url)
    if n:
        out.add(f"url:{n}" if False else n)
    pk = patent_key(n)
    if pk:
        out.add(pk)
    gk = github_key(n)
    if gk:
        out.add(gk)
    for v in YT_RE.findall(url):
        out.add(f"youtube:{v}")
    for p in PMC_RE.findall(url):
        out.add(f"pmc:{p.upper()}")
    for p in PMC_EUTILS_RE.findall(url):
        out.add(f"pmc:PMC{p}")
    for a in ARXIV_RE.findall(url):
        out.add(f"arxiv:{a}")
    for d in DOI_RE.findall(url):
        out.add(f"doi:{d.rstrip('.,;)').lower()}")
    for i in ISBN_RE.findall(url):
        out.add(f"isbn:{i}")
    for o in OSTI_RE.findall(url):
        out.add(f"osti:{o}")
    return out


def check(index_path, urls):
    idx = {}
    with open(index_path, encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            idx[r["id"]] = r
    recorded = other = 0
    for u in urls:
        matches = [(i, idx[i]) for i in candidate_identifiers(u) if i in idx]
        if matches:
            # `where` says whether the holder is a ledger row, other record text, or an archived
            # candidate and its status; only a ledger row or a recorded status is on file.
            if any(_on_file(r.get("where", "ledger")) for _, r in matches):
                recorded += 1
            else:
                other += 1
            for i, r in matches:
                print(f"MATCH  {r['kind']:<8} {i}  <- {r['source']} [{r.get('where', 'ledger')}]\n       {u}")
        else:
            print(f"new    {u}")
    print(f"\n{recorded} of {len(urls)} candidates already recorded (a ledger row or a recorded archive status); "
          f"{other} more match only notes or an unrecorded archive entry, so judge those by hand", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--audit", action="append", default=None,
                   help="record file to read; repeatable. Defaults to the audit, the citation-affiliation audit and the "
                        "round notes. Every run archive's candidates.jsonl is added either way.")
    b.add_argument("--out", default="identity-index.jsonl")
    c = sub.add_parser("check")
    c.add_argument("--index", required=True)
    c.add_argument("--url", action="append", default=[])
    c.add_argument("--stdin", action="store_true", help="read candidate URLs from stdin, one per line")
    a = ap.parse_args()

    if a.cmd == "build":
        import glob
        paths = list(a.audit) if a.audit else [os.path.join(REPO_ROOT, p) for p in REPO_DEFAULT]
        # The run archives are part of the record whatever --audit names: they hold the
        # long-tail items a cluster row shows only by example.
        for g in REPO_DEFAULT_GLOBS:
            for p in sorted(glob.glob(os.path.join(REPO_ROOT, g))):
                if p not in paths:
                    paths.append(p)
        build(paths, a.out)
    else:
        urls = list(a.url)
        if a.stdin:
            urls += [l.strip() for l in sys.stdin if l.strip()]
        if not urls:
            ap.error("give --url or --stdin")
        check(a.index, urls)


if __name__ == "__main__":
    main()
