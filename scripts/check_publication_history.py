"""Check the staged paper update against an earlier Git tree, without modifying either."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = "data/publication-aliases.json"
RECORDS = "data/publications.json"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def tree(ref):
    paths = {}
    for line in git("ls-tree", "-r", ref, "--", "files/citations", "files/papers", "data").splitlines():
        meta, path = line.split("\t", 1)
        paths[path] = meta.split()[-1]
    records = json.loads(git("show", f"{ref}:{RECORDS}"))
    registry = json.loads(git("show", f"{ref}:{REGISTRY}")) if REGISTRY in paths else {"aliases": {}, "urls": {}}
    return {p["id"]: p for p in records}, registry, paths


def destinations(paper):
    urls = [paper.get("paper_url")]
    urls.extend(link.get("url") for link in paper.get("links", [])
                if link.get("type") in {"paper", "pdf", "doi", "arxiv"})
    return {url for url in urls if url and url.startswith("https://")
            and urlsplit(url).hostname not in {"github.com", "www.github.com"}}


def check(before, after):
    previous, old, files = before
    current, registry, staged = after
    aliases = registry["aliases"]
    errors = []
    for path, blob in files.items():
        if not path.startswith(("files/citations/", "files/papers/")):
            continue
        if path not in staged:
            errors.append(f"Missing published export: {path}")
        elif path.startswith("files/citations/") and Path(path).stem in aliases and staged[path] != blob:
            errors.append(f"Keep the original archived export: {path}")

    for group in ("aliases", "urls"):
        for key, target in old[group].items():
            if registry[group].get(key) != aliases.get(target, target):
                errors.append(f"Lost or reassigned historical {group} entry: {key}")

    for pid, paper in previous.items():
        target = aliases.get(pid, pid)
        if target not in current:
            errors.append(f"Missing paper or direct alias for {pid}")
            continue
        for url in destinations(paper) - destinations(current[target]):
            if registry["urls"].get(url) != target:
                errors.append(f"Keep the previous paper URL for {target}: {url}")
    for pid in current:
        if pid not in previous or f"files/citations/{pid}.bib" in files:
            for ext in ("bib", "json"):
                path = f"files/citations/{pid}.{ext}"
                if path not in staged:
                    errors.append(f"Missing staged citation: {path}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="HEAD", help="Previous commit (default: HEAD)")
    args = parser.parse_args()
    base = git("rev-parse", "--verify", "--end-of-options", args.base + "^{commit}")
    problems = check(tree(base), tree(git("write-tree")))
    if problems:
        raise SystemExit("\n".join(problems))
    print("Publication history and staged citation paths verified.")
