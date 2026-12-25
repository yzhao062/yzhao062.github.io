"""Build the public USC tree from a pinned Git commit without a working copy."""

import json
import posixpath
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT_FILES = {
    "llms.txt", "robots.txt", "sitemap.xml", "citation-affiliation-audit.md",
    "news-coverage-audit.md", "news-coverage-matrix.csv",
}
STATIC = {
    "assets": {".woff2", ".ttf", ".js", ".css"},
    "css": {".css"},
    "data": {".json"},
    "files": {".bib", ".json", ".png", ".pdf", ".docx", ".txt"},
    "images": {".jpg", ".jpeg", ".png", ".webp", ".ico", ".gif", ".svg", ".pdf"},
    "includes": {".html"},
    "news-snapshots": {".md", ".html", ".pdf"},
}
RUNTIME = {
    "index.html", "lab.html", "publications.html", "bib-viewer.html",
    "includes/navbar.html", "includes/sidebar.html", "includes/footer.html",
    "data/citations.json", "data/publications.json", "data/open-source.json",
    "data/lab-members.json", "data/lab-current-phd.json", "data/lab-phd-alumni.json",
    "files/yue-zhao.bib", "files/ZHAO_YUE_CV.pdf", "assets/js/layout-shell.js",
    "assets/js/plausible.js", "assets/js/webstat-tracker.js",
}


def _public(name):
    path = Path(name)
    if len(path.parts) == 1:
        return name in ROOT_FILES or path.suffix == ".html"
    if name == "images/fortis/brand.json" or name in {
        "output/pdf/neurips-2026-fortis/fortis-neurips-2026.pdf",
        "output/pdf/neurips-2026-fortis/fortis-neurips-2026.png",
    }:
        return True
    return path.suffix.lower() in STATIC.get(path.parts[0], ())


def _blobs(repo, sha):
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Expected a full commit ID")
    tree = subprocess.check_output(["git", "ls-tree", "-rz", sha], cwd=repo)
    blobs = {}
    for entry in tree.decode().split("\0"):
        if not entry:
            continue
        info, name = entry.split("\t", 1)
        mode, kind, oid = info.split()
        if any(not part or part.startswith(".") for part in name.split("/")):
            continue
        if not name.isprintable() or "\\" in name:
            raise ValueError("Invalid release path")
        if kind == "blob" and mode in ("100644", "100755"):
            blobs[name] = oid
    return blobs


def _evidence(name, text):
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path:
            continue
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
        if target.startswith("external-research/") and Path(target).suffix in {".md", ".json", ".jsonl", ".tsv"}:
            yield target


class _Links(HTMLParser):
    def __init__(self, files, source):
        super().__init__()
        self.files = files
        self.source = source

    def handle_starttag(self, tag, attrs):
        for attr, value in attrs:
            if not value or attr not in ("href", "src", "data-src", "poster"):
                continue
            url = urlsplit(value)
            if url.netloc:
                if url.hostname not in ("yzhao062.github.io", "viterbi-web.usc.edu"):
                    continue
                if url.hostname == "viterbi-web.usc.edu" and not url.path.startswith("/~yzhao010/"):
                    continue
            elif url.scheme or not url.path:
                continue
            path = unquote(url.path).removeprefix("/~yzhao010/").lstrip("/")
            target = posixpath.normpath(path or "index.html")
            if target not in self.files:
                raise ValueError(f"{self.source} references missing {target}")


def _validate(directory, files):
    missing = (ROOT_FILES | RUNTIME) - files
    if missing:
        raise ValueError(f"Missing site files: {sorted(missing)}")
    for name in files:
        path = directory / name
        if name.endswith(".html") and not name.startswith("news-snapshots/"):
            # The includes are rendered in the context of top-level pages.
            parser = _Links(files, name)
            parser.feed(path.read_text(encoding="utf-8"))
            parser.close()
        elif name.startswith(("data/", "files/papers/")) and name.endswith(".json"):
            data = json.loads(path.read_text(encoding="utf-8-sig"))
            if name.startswith("data/lab-"):
                for member in data:
                    image = member.get("image")
                    if image and not urlsplit(image).netloc and image not in files:
                        raise ValueError(f"{name} references missing {image}")


def build(repo: Path, sha: str, directory: Path) -> None:
    if directory.is_symlink() or any(directory.iterdir()):
        raise ValueError("Expected an empty staging directory")
    blobs = _blobs(repo, sha)
    pending = {name for name in blobs if _public(name)}
    remaining = 128 * 1024 * 1024
    files = set()
    folders = {directory}
    # Stream one blob at a time. No source scripts, filters or archive links run.
    with subprocess.Popen(["git", "cat-file", "--batch"], cwd=repo,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as git:
        while pending:
            name = pending.pop()
            if name not in blobs:
                raise ValueError(f"Missing evidence: {name}")
            oid = blobs[name]
            git.stdin.write((oid + "\n").encode())
            git.stdin.flush()
            actual, kind, size = git.stdout.readline().decode().split()
            remaining -= int(size)
            if remaining < 0 or int(size) > 32 * 1024 * 1024:
                raise ValueError("USC edition exceeds its storage budget")
            data = git.stdout.read(int(size))
            if (actual != oid or kind != "blob" or not data or
                    len(data) != int(size) or git.stdout.read(1) != b"\n"):
                raise ValueError(f"Invalid or empty blob: {name}")
            out = directory / name
            for folder in reversed(out.relative_to(directory).parents):
                target = directory / folder
                if target not in folders:
                    target.mkdir()
                    target.chmod(0o755)
                    folders.add(target)
            out.write_bytes(data)
            out.chmod(0o644)
            files.add(name)
            if name.endswith(".md"):
                pending.update(set(_evidence(name, data.decode())) - files)
        git.stdin.close()
        if git.wait():
            raise ValueError("Git blob export failed")
    _validate(directory, files)
