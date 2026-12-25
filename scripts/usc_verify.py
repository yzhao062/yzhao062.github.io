"""Validate a prepared USC release and compare it to the public Apache response."""

import http.client
import time
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable
from urllib.parse import quote


TRACKERS = ("assets/js/plausible.js", "assets/js/webstat-tracker.js")
CORE = ("index.html", "publications.html", "sitemap.xml", "files/ZHAO_YUE_CV.pdf", *TRACKERS)


class InvalidRelease(ValueError):
    """The local release is incomplete."""


class Mismatch(RuntimeError):
    """The server returned different content or denied access to a public file."""


class Unavailable(RuntimeError):
    """The response was inconclusive. Do not roll back on this signal."""


class _Scripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sources = set()

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            src = dict(attrs).get("src")
            if src:
                self.sources.add(src.split("?")[0].removeprefix("./"))


def _paths(changed):
    return (*CORE, *sorted({p for p in changed if p.endswith(".html")} - set(CORE)))


def validate_release(root: Path, changed: Iterable[str] = ()) -> None:
    """Pass only new or changed files in the prepared tree, excluding deletions."""
    root = root.resolve()
    try:
        for name in _paths(changed):
            path = root / name
            if Path(name).is_absolute() or ".." in Path(name).parts:
                raise InvalidRelease("Expected a relative release path")
            if not path.resolve().is_relative_to(root) or not path.is_file() or not path.stat().st_size:
                raise InvalidRelease(f"Invalid or missing release file: {name}")
        scripts = _Scripts()
        scripts.feed((root / "index.html").read_text(encoding="utf-8"))
        scripts.close()
        for name in TRACKERS:
            if name not in scripts.sources:
                raise InvalidRelease(f"Homepage lacks tracker: {name}")
    except (OSError, UnicodeError) as exc:
        raise InvalidRelease("Cannot read prepared release") from exc


def verify_live(root: Path, changed: Iterable[str] = ()) -> None:
    """Check the canonical homepage and changed HTML serially. The scheduler retries."""
    paths = _paths(changed)
    validate_release(root, paths)
    deadline = time.monotonic() + 35
    for name in paths:
        expected = (root / name).read_bytes()
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise Unavailable("USC verification budget exhausted")
        path = "/~yzhao010/" + ("" if name == "index.html" else quote(name))
        conn = http.client.HTTPSConnection("viterbi-web.usc.edu", timeout=min(5, remaining))
        try:
            conn.request("GET", path, headers={"Cache-Control": "no-cache"})
            response = conn.getresponse()
            if response.status in (403, 404, 410):
                raise Mismatch(f"{name}: HTTP {response.status}")
            if response.status != 200:
                raise Unavailable(f"{name}: HTTP {response.status}")
            received = response.read(len(expected) + 1)
            if response.length and len(received) <= len(expected):
                raise Unavailable(f"{name}: interrupted response")
            if received != expected:
                raise Mismatch(f"{name}: content differs")
        except (OSError, http.client.HTTPException) as exc:
            raise Unavailable(f"{name}: {type(exc).__name__}") from exc
        finally:
            conn.close()
