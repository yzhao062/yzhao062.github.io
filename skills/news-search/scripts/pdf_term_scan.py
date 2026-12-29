"""Scan a PDF for FORTIS Lab terms using PyMuPDF and report hits with page + context.

Usage: python -I pdf_term_scan.py <pdf_path>

Term list combines a curated SEED_TERMS set (tool names, author signals, distinctive
phrases) with every paper title in data/publications.json and every project name in
data/open-source.json plus their arXiv IDs, DOIs, OpenReview ids and repositories.
Addresses stored behind link text are read too, and titles also match without
spaces or punctuation. The skill's full-audit-mode contract
(SKILL.md + references/search-strategy.md) requires scanning every paper and tool;
hard-coding terms causes silent false negatives on titles not in the seed list.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves it out
from focus_queries import artifacts

REPO_ROOT = Path(__file__).resolve().parents[3]

SEED_TERMS = {
    "PyOD", "TrustLLM", "TrustGen", "agent-audit", "Aegis", "ADBench", "ADMoE",
    "SUOD", "TODS", "COPOD", "ECOD", "LSCP", "PyGOD", "BOND", "JailDAM",
    "DoxBench", "MetaOOD", "AD-LLM", "AD-AGENT", "NLP-ADBench", "FaceLock",
    "anywhere-agents", "agent-style", "TrustEval", "TyphoFormer", "ClimateLLM",
    "FigEdit", "Auditable Agents", "Sovereign-OS", "MAMA", "CDCR-SFT",
    "StealthRank", "Multimodal GEO", "Charts Are Not Images",
    "Therapeutics Data Commons", "MetaOD", "XGBOD", "HPOD", "DCSO",
    "ai-agent-risk", "agent-risk-logs", "auditable.bench", "Auditability Card",
    "import auditable", "from auditable import", "pip install auditable",
    "Yue Zhao", "Zhao Y.", "yzhao062", "Zhao et al",
}


SHORT_NAMES = {"CUA-SWE", "M3OOD", "DOG-DPO", "GLIP-OOD", "TAGFN"}  # case-sensitive whole words
IDENTIFIERS = set()  # filled by load_terms; a longer DOI or repository name is another work
TITLE_KEYS = {}  # filled by load_terms; start of a title, letters and digits only -> title
AUTHOR_NAMES = {"Yue Zhao", "Zhao Y.", "Zhao et al"}  # a lead at most, never evidence alone


def _arxiv_id(url):
    marker = "arxiv.org/abs/"
    if not url or marker not in url:
        return None
    return url.split(marker, 1)[1].split("?", 1)[0].split("#", 1)[0].strip().rstrip("/")


def _short_name(title):
    """The coined name before a title's colon (FrontierPhysics), or None for ordinary words."""
    name = title.split(":", 1)[0].strip()
    coined = ":" in title and re.fullmatch(r"\S{5,}", name) and re.search(r"[a-z]", name)
    return name if coined and len(re.findall(r"[A-Z]", name)) > 1 else None


def _identifiers(row):
    found = re.findall(r'doi\.org/(10\.\d+/[^"\s]+)|openreview\.net/\w+\?id=([\w-]+)'
                       r'|github\.com/([\w.-]+/[\w.-]+)', json.dumps(row))
    return {"".join(groups).rstrip(".") for groups in found}


def _squash(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def _unsquash(text, start, length):
    """The passage that holds letters and digits number `start` to `start + length` of a text."""
    places = [m.start() for m in re.finditer(r"[a-zA-Z0-9]", text)][start:start + length]
    return " ".join(text[max(0, places[0] - 120):places[-1] + 120].split())


def _title_keys(title):
    """The first 38 letters of a title, and the first 34 of a long subtitle."""
    whole, subtitle = _squash(title), _squash(title.partition(":")[2])
    return ([whole[:38]] if len(whole) >= 20 else []) + ([subtitle[:34]] if len(subtitle) >= 30 else [])


def load_terms(repo_root=REPO_ROOT):
    terms, short = set(SEED_TERMS), set()
    for name, keys in artifacts():
        terms.add(name)
        terms.update(keys)
    for rel_path, field in (
        ("data/publications.json", "title"),
        ("data/open-source.json", "name"),
    ):
        path = repo_root / rel_path
        if not path.exists():
            continue
        for row in json.loads(path.read_text(encoding="utf-8")):
            value = str(row.get(field, "")).strip()
            if value:
                terms.add(value)
            if field == "title" and _short_name(value):
                short.add(_short_name(value))
            if field == "title":
                TITLE_KEYS.update((key, value) for key in _title_keys(value))
            IDENTIFIERS.update(_identifiers(row))
            urls = [row.get("paper_url")] + [link.get("url") for link in row.get("links", [])]
            for url in urls:
                arxiv = _arxiv_id(url)
                if arxiv:
                    terms.add(arxiv)
    SHORT_NAMES.update(short - terms)
    terms |= SHORT_NAMES | IDENTIFIERS
    terms.difference_update({"auditable", "GRADE", "Topology Matters", "No Attacker Needed"})
    # Sort by length desc so multi-word titles match before substrings; tie-break by name.
    return sorted(terms, key=lambda t: (-len(t), t.lower()))


TERMS = load_terms()


FALSE_POSITIVE_CTX = {
    "ECOD": ["decod", "encod", "decoding", "encoding", "code", "Code"],
    "BOND": ["bonds", "bonded", "bonding"],
    "MAMA": ["mammal", "Obama", "Mahama"],
    "SUOD": ["pseudo"],
}


def _page_texts(raw):
    """Return the page text with line-end hyphens kept (agent-risk), then dropped (Audit-able)."""
    raw = unicodedata.normalize("NFKC", raw)
    raw = raw.replace("‐", "-").replace("‑", "-").replace("\u00ad", "")
    for text in (raw, re.sub(r"(?<=[A-Za-z])-\s*\n\s*(?=[A-Za-z])", "", raw)):
        text = re.sub(r"(?:(?<=[-/])|(?<=\.)(?=\s*\d))\s*\n\s*", "", text)
        yield " ".join(text.split())


def _match(text):
    hits, lowered = [], text.lower()
    for term in TERMS:
        if term.lower() not in lowered:  # skips the slow regex for nearly every term
            continue
        # Word-boundary regex for short tool names to avoid false positives
        if (len(term) <= 4 and term.isupper()) or term == "FORTIS" or term in SHORT_NAMES:
            pattern = r"\b" + re.escape(term) + r"\b"
            flags = 0
        else:
            pattern = re.escape(term)
            flags = re.IGNORECASE
        if re.fullmatch(r"\d{4}\.\d{5}", term):
            pattern = rf"(?<!\d){pattern}(?!\d)"
        elif term in IDENTIFIERS or term in {"agent-risk", "agent-audit", "agent-defs"}:
            pattern = rf"(?<![\w-]){pattern}(?![\w-])"
        for m in re.finditer(pattern, text, flags=flags):
            start = max(0, m.start() - 120)
            end = min(len(text), m.end() + 120)
            ctx = text[start:end].replace("\n", " ").replace("  ", " ").strip()
            # Filter known false positives based on adjacent characters
            fp_markers = FALSE_POSITIVE_CTX.get(term, [])
            # Look at characters immediately around the match
            pre = text[max(0, m.start() - 4):m.start()]
            post = text[m.end():m.end() + 4]
            if any(fp.lower() in (pre + post).lower() for fp in fp_markers):
                continue
            # Hyphens excluded, a mention has the same position in both page texts.
            hits.append(((term, m.start() - text.count("-", 0, m.start())), ctx))
    return hits


def read_pages(path):
    """Return (visible text, link addresses) for each page."""
    with pymupdf.open(path) as doc:
        return [(page.get_text("text"),
                 unquote(" ".join(link["uri"] for link in page.get_links() if link.get("uri"))))
                for page in doc]


def scan_pages(pages):
    hits = []
    for number, (raw, links) in enumerate(pages, 1):
        found = {}
        for text in _page_texts(raw):
            for mention, ctx in _match(text):
                found.setdefault(mention, ctx)
        hits.extend((number, term, ctx) for (term, _), ctx in found.items())
        seen = {term for term, _ in found}
        for (term, _), ctx in _match(links):
            if term not in seen:
                seen.add(term)
                hits.append((number, term, f"link address: {ctx}"))
        # A title may cross the page break, so the next page is read too; it must start on this one.
        both = raw + "\n" + (pages[number][0][:300] if number < len(pages) else "")
        squashed, own = _squash(both), len(_squash(raw))
        for key, title in TITLE_KEYS.items():
            start = squashed.find(key)
            if 0 <= start < own and title not in seen:
                seen.add(title)
                hits.append((number, title, f"loose title match: {_unsquash(both, start, len(key))}"))
    return hits


def scan(path):
    return scan_pages(read_pages(path))


if __name__ == "__main__":
    path = sys.argv[1]
    hits = scan(path)
    if not hits:
        print(f"NO_MATCHES :: {path}")
    else:
        print(f"HITS :: {path} :: {len(hits)} matches")
        for page, term, ctx in hits:
            print(f"  p{page} [{term}] {ctx}")
