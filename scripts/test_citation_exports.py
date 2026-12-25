"""Build citation fixtures only under temporary directories."""

import json
from pathlib import Path
import tempfile
import unittest

from citation_exports import ELECT, citations, sync_citations


RECORD = {"id": "example", "title": "Example: {Study}", "year": 2026,
          "authors": "A. Author.", "venue": "Example", "paper_url": "https://example.org/paper"}
ENTRY = """@article{test2026,
  title={{Example}: Study},
  author={Author, A.},
  year={2026}
}"""


class CitationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "files").mkdir()
        (self.root / "data").mkdir()
        (self.root / "files/yue-zhao.bib").write_text(ENTRY)
        (self.root / "data/publications.json").write_text(json.dumps([RECORD]))
        self.directory = self.root / "files/citations"

    def test_export_and_check(self):
        with self.assertRaisesRegex(ValueError, "Missing or stale"):
            sync_citations(self.root, check=True)
        self.assertFalse(self.directory.exists())
        self.assertEqual(sync_citations(self.root), {"example"})
        bib = self.directory / "example.bib"
        self.assertEqual(bib.read_bytes(), (ENTRY + "\n").encode())
        metadata = json.loads((self.directory / "example.json").read_text())
        self.assertEqual(metadata["bibtex_key"], "test2026")
        self.assertEqual(metadata["authors_display"], RECORD["authors"])
        self.assertTrue(metadata["bibtex_url"].endswith("/files/citations/example.bib"))
        self.assertEqual(sync_citations(self.root, check=True), {"example"})
        bib.write_text("stale")
        with self.assertRaisesRegex(ValueError, "example.bib"):
            sync_citations(self.root, check=True)
        self.assertEqual(bib.read_text(), "stale")
        sync_citations(self.root)
        self.assertEqual(bib.read_text(), ENTRY + "\n")
        (self.directory / "extra.json").touch()
        sync_citations(self.root)
        sync_citations(self.root, check=True)
        self.assertTrue((self.directory / "extra.json").exists())

    def test_without_public_url(self):
        record = RECORD.copy()
        del record["paper_url"]
        (self.root / "data/publications.json").write_text(json.dumps([record]))
        sync_citations(self.root)
        self.assertNotIn("paper_url", json.loads((self.directory / "example.json").read_text()))

    def test_no_guessing(self):
        duplicate = ENTRY + "\n" + ENTRY.replace("test2026", "other")
        self.assertEqual(list(citations([RECORD], duplicate)), [])
        self.assertEqual(list(citations([RECORD, dict(RECORD, id="other")], ENTRY)), [])
        self.assertEqual(list(citations([dict(RECORD, title="Position: Example Study")], ENTRY)), [])
        self.assertEqual(list(citations([dict(RECORD, year=2025)], ENTRY)), [])
        with self.assertRaisesRegex(ValueError, "duplicate bibliography key"):
            list(citations([RECORD], ENTRY + "\n" + ENTRY))
        with self.assertRaisesRegex(ValueError, "publication ID"):
            list(citations([dict(RECORD, id="../test")], ENTRY))

    def test_elect_preprint_alias(self):
        library = ENTRY.replace("test2026", "zhao2022elect") + "\n" + ENTRY.replace("test2026", "zhao2022toward")
        self.assertEqual(list(citations([RECORD], library)), [])
        matched, = citations([dict(RECORD, id=ELECT)], library)
        self.assertEqual(matched[1], "zhao2022toward")
