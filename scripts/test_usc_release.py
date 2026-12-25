"""Offline checks of the USC publication boundary."""

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import usc_release as release


REPO = Path(__file__).resolve().parents[1]


class ReleaseTests(unittest.TestCase):
    def test_selection(self):
        for name in ("agent-risk.html", "google89f655c59fe61622.html", "assets/js/plausible.js",
                     "includes/sidebar.html", "data/citations.json", "files/papers/agent-risk.bib",
                     "images/fortis/brand.json", "news-snapshots/record.pdf",
                     "output/pdf/neurips-2026-fortis/fortis-neurips-2026.pdf"):
            self.assertTrue(release._public(name), name)
        for name in ("scripts/test.py", "skills/demo/index.html", "AGENTS.local.md",
                     "external-research/notes.md", "images/fortis-logo-draft/build.py",
                     "files/run.cgi", "output/pdf/neurips-2026-fortis/sources.json"):
            self.assertFalse(release._public(name), name)

    def test_pinned_regular_files_only(self):
        with self.assertRaises(ValueError):
            release._blobs(REPO, "main")
        tree = (b"100644 blob aa\tindex.html\0" b"120000 blob bb\tfiles/leak.txt\0"
                b"100644 blob cc\tassets/.hidden/app.js\0" b"100644 blob dd\t../escape.html\0")
        with patch.object(subprocess, "check_output", return_value=tree):
            self.assertEqual(release._blobs(REPO, "a" * 40), {"index.html": "aa"})

    def test_evidence(self):
        links = "[log](queries.jsonl) [other](https://example.org/report.md) [x](../../secret.txt)"
        self.assertEqual(list(release._evidence("external-research/run/README.md", links)),
                         ["external-research/run/queries.jsonl"])

    def test_local_links(self):
        parser = release._Links({"index.html", "files/papers/p.bib"}, "index.html")
        parser.feed('<a href="https://viterbi-web.usc.edu/~yzhao010/">Home</a>'
                    '<a href="files/papers/p.bib?ref=1#cite">Bib</a><img src="//other.org/logo">')
        with self.assertRaisesRegex(ValueError, "missing images/bad.png"):
            parser.feed('<img data-src="images/bad.png">')

    def test_required_dependencies(self):
        for missing in ("includes/footer.html", "data/publications.json", "files/yue-zhao.bib"):
            with self.assertRaisesRegex(ValueError, missing):
                release._validate(REPO, (release.ROOT_FILES | release.RUNTIME) - {missing})

    @unittest.skipUnless((REPO / ".git").exists(), "export without Git objects")
    def test_current_commit(self):
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            release.build(REPO, sha, root)
            files = list(root.rglob("*"))
            self.assertFalse(any(p.is_symlink() or p.name.startswith(".") for p in files))
            self.assertFalse((root / "scripts").exists())
            self.assertFalse((root / "skills").exists())
            self.assertTrue((root / "external-research/news-search-2026-11-27/queries.jsonl").is_file())
            self.assertEqual((root / "index.html").read_bytes(),
                             subprocess.check_output(["git", "show", sha + ":index.html"], cwd=REPO))
            with self.assertRaisesRegex(ValueError, "empty staging"):
                release.build(REPO, sha, root)
