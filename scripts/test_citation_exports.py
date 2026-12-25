"""Build citation fixtures only under temporary directories."""

from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest

from citation_exports import ELECT, END, START, citations, sync_citations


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
        self.registry = self.root / "data/publication-aliases.json"
        self.registry.write_text('{"aliases": {}, "urls": {}}')
        self.viewer = self.root / "bib-viewer.html"
        self.viewer.write_text(START + "\n          var MOVED = {};\n" + END + "\n")
        self.directory = self.root / "files/citations"

    def test_migration_keeps_published_files_and_reports_changes(self):
        sync_citations(self.root)
        legacy = {p: p.read_bytes() for p in self.directory.iterdir()}
        for current, aliases in [("accepted", {"example": "accepted"}),
                                 ("final", {"example": "final", "accepted": "final"})]:
            record = dict(RECORD, id=current, venue=current)
            (self.root / "data/publications.json").write_text(json.dumps([record]))
            self.registry.write_text(json.dumps({"aliases": aliases, "urls": {"https://example.org/v1": current}}))
            before = self.viewer.read_bytes()
            with self.assertRaisesRegex(ValueError, "bib-viewer.html"):
                sync_citations(self.root, check=True)
            self.assertEqual(self.viewer.read_bytes(), before)
            with redirect_stdout(io.StringIO()) as log:
                sync_citations(self.root, report=True)
            self.assertEqual(log.getvalue().splitlines(), ["Updated bib-viewer.html",
                             f"Updated files/citations/{current}.bib", f"Updated files/citations/{current}.json"])
            embedded = self.viewer.read_text().split("var MOVED = ")[1].split(";")[0]
            self.assertEqual(json.loads(embedded), aliases)
            self.assertEqual(sync_citations(self.root, check=True), {current})
            for path, data in legacy.items():
                self.assertEqual(path.read_bytes(), data)
            legacy = {p: p.read_bytes() for p in self.directory.iterdir()}

    def test_bad_registry(self):
        for aliases in [{"old": "missing"}, {"example": "example"}, {"a": "b", "b": "a"},
                        {"old": "new", "new": "example"}, {"</script>": "example"}]:
            self.registry.write_text(json.dumps({"aliases": aliases, "urls": {}}))
            with self.assertRaisesRegex(ValueError, "Invalid publication alias"):
                sync_citations(self.root)
        self.registry.write_text('{"aliases": {"a":"example","a":"example"}, "urls": {}}')
        with self.assertRaisesRegex(ValueError, "Duplicate publication registry key"):
            sync_citations(self.root)
        for url in ["file:///tmp/old", "https://example.org/?token=x", "https://example.org/#paper",
                    "https://name:pass@example.org/", "https://github.com/user/project", "https://www.github.com/"]:
            self.registry.write_text(json.dumps({"aliases": {}, "urls": {url: "example"}}))
            with self.assertRaisesRegex(ValueError, "Invalid historical publication URL"):
                sync_citations(self.root)
        self.assertFalse(self.directory.exists())

    def test_alias_url_owned_by_another_publication(self):
        other = dict(RECORD, id="other", paper_url="https://example.org/v1")
        (self.root / "data/publications.json").write_text(json.dumps([RECORD, other]))
        self.registry.write_text('{"aliases": {}, "urls": {"https://example.org/v1": "example"}}')
        with self.assertRaisesRegex(ValueError, "Conflicting historical publication URL"):
            sync_citations(self.root)

    def test_current_export_losing_its_match(self):
        sync_citations(self.root)
        for replacement in (dict(RECORD, year=2027), dict(RECORD, title="New title")):
            (self.root / "data/publications.json").write_text(json.dumps([replacement]))
            for check in (False, True):
                with self.assertRaisesRegex(ValueError, "Cannot refresh existing citation example"):
                    sync_citations(self.root, check=check)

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
