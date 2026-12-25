"""Offline tests of the citation and passage exports, including an unseen paper."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

if __package__:
    from . import page
else:
    import page

from prerender_pages import render_material_links


class PaperPageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        override = patch.object(page, "ROOT", self.root)
        override.start()
        self.addCleanup(override.stop)
        self.path = self.root / "trial.html"
        self.url = page.SITE_BASE + self.path.name
        self.record = dict(id="preprint-trial", title="A & B", authors="First Author†, and Yue Zhao†.",
                           paper_url="https://example.org/work", year=2026,
                           venue="Sample workshop", links=[dict(type="project", url=self.url)])
        (self.root / "files").mkdir()
        self.bib = self.root / "files/yue-zhao.bib"
        self.bib.write_text("@article{test,\n  title={{A} & B},\n  year={2026}\n}\n")
        (self.root / "sitemap.xml").write_text(f"<urlset><url><loc>{self.url}</loc></url></urlset>")
        html = page.render(self.record, self.url, "A & B", "trial")
        self.path.write_text(html.replace(
            "</header>", '</header><svg><title>Diagram title</title></svg>'
            '<p id="result" data-passage="Result" data-sources="source">'
            'A &amp; B found <strong>one</strong> example.</p>'
            '<a id="source" href="https://example.org/data">Data</a>'))
        self.sync()
        (self.root / "llms.txt").write_text(
            f"[Trial]({self.url}) [BibTeX]({page.SITE_BASE}files/papers/trial.bib) "
            f"[JSON]({page.SITE_BASE}files/papers/trial.json)")

    def sync(self):
        page.sync(self.path, self.record, self.url, page.bibliography([self.record])[self.record["id"]], write=True)

    def check(self):
        page.sync(self.path, self.record, self.url, page.bibliography([self.record])[self.record["id"]])

    def test_check_all_catches_stale_or_missing_exports(self):
        records = [self.record]
        entries = page.bibliography(records)
        page.check_all(records, entries)
        for ext in ("bib", "json"):
            path = self.root / "files/papers" / ("trial." + ext)
            path.write_text("stale")
            with self.assertRaisesRegex(SystemExit, "Stale BibTeX"):
                page.check_all(records, entries)
            self.assertEqual(path.read_text(), "stale")
            self.sync()
        for path in (self.root / "files/papers").glob("*"):
            path.unlink()
        with self.assertRaisesRegex(SystemExit, "Stale BibTeX"):
            page.check_all(records, entries)
        self.path.unlink()
        with self.assertRaisesRegex(SystemExit, "expected a page"):
            page.check_all(records, entries)

    def test_create_before_registering_project(self):
        data = self.root / "data"
        data.mkdir()
        self.record["links"] = []
        (data / "publications.json").write_text(json.dumps([self.record]))
        (data / "publication-aliases.json").write_text('{"aliases": {}, "urls": {}}')
        with patch.object(sys, "argv", ["page.py", "create", self.record["id"], "new-page",
                                        "--description", "Sample description"]):
            page.main()
        self.assertTrue((self.root / "new-page.html").is_file())
        self.assertTrue((self.root / "files/papers/new-page.json").is_file())
        self.assertEqual((self.root / "files/papers/new-page.bib").read_text(), self.bib.read_text())

    def test_check_all_requires_unique_owner_and_index(self):
        records = [self.record]
        entries = page.bibliography(records)
        with self.assertRaisesRegex(SystemExit, "one publication"):
            page.check_all([self.record, dict(self.record, id="other")], entries)
        (self.root / "llms.txt").write_text(f"[Trial]({self.url})")
        with self.assertRaisesRegex(SystemExit, "Missing llms.txt"):
            page.check_all(records, entries)

    def test_promotion_keeps_slug_and_resolves_old_id(self):
        data = self.root / "data"
        data.mkdir()
        self.record.update(id="conference-trial", year=2027, venue="Sample conference")
        self.path.write_text(self.path.read_text().replace("Sample workshop, 2026", "Sample conference, 2027"))
        old = self.bib.read_text()
        self.bib.write_text(old + old.replace("test,", "test2027,").replace("2026", "2027"))
        (data / "publications.json").write_text(json.dumps([self.record]))
        (data / "publication-aliases.json").write_text(json.dumps(
            {"aliases": {"preprint-trial": "conference-trial"}, "urls": {}}))
        self.path.write_text(self.path.read_text().replace("<article", '<article data-published="2026-05-09"'))
        with patch.object(sys, "argv", ["page.py", "sync", "preprint-trial", "trial"]):
            with self.assertRaisesRegex(SystemExit, "Update data-published"):
                page.main()
        self.path.write_text(self.path.read_text().replace('data-published="2026-05-09"', 'data-published="2027-04-10"')
                             .replace("</article>", "<p>Preprint posted 2026-05-09.</p></article>"))
        with patch.object(sys, "argv", ["page.py", "sync", "preprint-trial", "trial"]):
            page.main()
        with patch.object(sys, "argv", ["page.py", "check-all"]):
            page.main()
        self.assertIn("year={2027}", (self.root / "files/papers/trial.bib").read_text())
        self.assertIn("2027-04-10", (self.root / "files/papers/trial.json").read_text())
        self.assertIn("Preprint posted 2026-05-09", self.path.read_text())
        self.assertIn(self.url, self.path.read_text())

    def test_sync_does_not_hide_lost_links(self):
        export = self.root / "files/papers/trial.json"
        original = export.read_bytes()
        self.record["links"].append(dict(type="github", url="https://github.com/example/test"))
        with self.assertRaisesRegex(SystemExit, "Missing Code link"):
            self.sync()
        self.record["links"].pop()
        self.path.write_text(self.path.read_text().replace("files/papers/trial.json", "files/papers/new.json"))
        with self.assertRaisesRegex(SystemExit, "Missing alternate"):
            self.sync()
        self.assertEqual(original, export.read_bytes())

    def test_publication_links_stay_on_current_site(self):
        local = "".join(render_material_links(self.record))
        self.assertIn('href="trial.html"', local)
        external = "https://example.org/trial.html"
        self.record["links"][0]["url"] = external
        self.assertIn(f'href="{external}"', "".join(render_material_links(self.record)))

    def test_one_fetch(self):
        self.check()
        html = self.path.read_text()
        parsed = page.PaperParser()
        parsed.feed(html)
        graph = json.loads((self.root / "files/papers/trial.json").read_text())
        self.assertEqual(parsed.schemas, [graph])
        article = graph["mainEntity"]
        self.assertEqual(article["@id"], self.record["paper_url"])
        self.assertEqual([p["name"] for p in article["author"]], ["First Author", "Yue Zhao"])
        self.assertEqual(article["author"][1]["@id"], page.SITE_BASE + "#person")
        self.assertEqual(parsed.title, "A & B | First Author & Yue Zhao")
        self.assertNotIn("creativeWorkStatus", article)
        self.assertEqual(article["isPartOf"]["name"], "Sample workshop")
        self.assertEqual(graph["hasPart"][0]["text"], "A & B found one example.")
        self.assertEqual(graph["hasPart"][0]["isBasedOn"], ["https://example.org/data"])
        self.assertEqual((self.root / "files/papers/trial.bib").read_text(), self.bib.read_text())
        self.sync()
        self.assertEqual(self.path.read_text(), html)

    def test_publication_details(self):
        self.path.write_text(self.path.read_text().replace(
            "<article", '<article data-published="2026-05-09" data-version="3"'))
        self.bib.write_text(self.bib.read_text().replace(
            "year={2026}", "booktitle={Sample proceedings},\n  pages={1--5},\n  year={2026}"))
        self.sync()
        self.check()
        article = json.loads((self.root / "files/papers/trial.json").read_text())["mainEntity"]
        self.assertEqual(article["datePublished"], "2026-05-09")
        self.assertEqual(article["version"], "3")
        self.assertEqual(article["isPartOf"]["name"], "Sample proceedings")
        self.assertEqual(article["pagination"], "1–5")

    def test_drift(self):
        html = self.path.read_text()
        for old, new in [('>A &amp; B</h1>', '>C</h1>'), ('Sample workshop, 2026', 'Other venue'),
                         ('<strong>one', '<strong>two'), ('data-sources="source"', 'data-sources="gone"'),
                         ('og:description" content="A', 'og:description" content="B'),
                         ('og:title" content="A', 'og:title" content="C')]:
            with self.subTest(old=old), self.assertRaises(SystemExit):
                self.path.write_text(html.replace(old, new))
                self.check()
        self.path.write_text(html)
        self.bib.write_text(self.bib.read_text().replace("year=", "doi={10.1234/test},\n  year="))
        with self.assertRaises(SystemExit):
            self.check()
        self.sync()
        self.check()
        self.assertIn("https://doi.org/10.1234/test", self.path.read_text())

    def test_ambiguous_citation(self):
        self.bib.write_text(self.bib.read_text() * 2)
        with self.assertRaises(SystemExit):
            self.sync()

    def test_wrong_publication_does_not_replace_exports(self):
        before = self.path.read_bytes()
        self.record["paper_url"] = "https://example.org/other"
        with self.assertRaises(SystemExit):
            self.sync()
        self.assertEqual(self.path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
