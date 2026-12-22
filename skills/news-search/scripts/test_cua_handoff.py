import json
import tempfile
import unittest
from pathlib import Path

import pymupdf

from cua_handoff import document_url, intake, make, pending, read_tsv
from pdf_term_scan import scan

COPOD = "COPOD: Copula-Based Outlier Detection"


def pdf(path, *pages):
    """Write one page per (text, link address) pair."""
    with pymupdf.open() as doc:
        for text, link in pages:
            page = doc.new_page()
            page.insert_text((40, 40), text)
            if link:
                page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(40, 30, 200, 50), "uri": link})
        doc.save(path)


class ScannerTests(unittest.TestCase):
    def terms(self, *pages):
        with tempfile.TemporaryDirectory() as tmp:
            pdf(Path(tmp) / "a.pdf", *pages)
            return {(page, term) for page, term, _ in scan(Path(tmp) / "a.pdf")}

    def test_addresses_behind_link_text(self):
        hits = self.terms(("source", "https://arxiv.org/abs/2604.05485v2"),
                          ("source", "https://doi.org/10.1145%2F3806096.3844816"),
                          ("source", "https://openreview.net/pdf?id=rPgWlvf9X7"),
                          ("source", "https://github.com/winstonll/COPOD/issues/3"))
        for hit in ((1, "2604.05485"), (2, "10.1145/3806096.3844816"), (3, "rPgWlvf9X7"), (4, "winstonll/COPOD")):
            self.assertIn(hit, hits)

    def test_neighbouring_identifiers_are_other_works(self):
        self.assertFalse(self.terms(("source", "https://doi.org/10.1145/3806096.3844860"),
                                    ("10.1145/3806096.38448161 12604.054850", "")))

    def test_title_without_spaces_or_punctuation(self):
        self.assertIn((1, COPOD), self.terms(("COPOD - Copula Based Outlier De-\ntection", "")))
        self.assertIn((1, COPOD), self.terms(("COPOD: Copula-Based", ""), ("Outlier Detection", "")))


class HandoffTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def archive(self, date, queue="", candidates=()):
        folder = self.root / f"news-search-{date}"
        folder.mkdir()
        (folder / "download-queue.tsv").write_text("url\twhy\n" + queue)
        (folder / "candidates.jsonl").write_text("".join(json.dumps(c) + "\n" for c in candidates))
        return folder

    def test_bot_check_redirect(self):
        self.assertEqual(document_url({"url": "https://openreview.net/challenge?redirect=%2Fforum%3Fid%3DGV6yjHJ2W5"}),
                         "https://openreview.net/forum?id=GV6yjHJ2W5")

    def test_addresses_wait_until_fetched_or_resolved(self):
        blocked = [dict(url=f"https://x.org/{n}", title=n, status="paywall_or_blocked") for n in "abc"]
        self.archive("2030-01-01", "https://x.gov/r.pdf\treport\nhttps://x.gov/s.pdf\treport\n", blocked)
        later = self.archive("2030-02-01", "", [dict(url="https://x.org/a", status="kept"),
                                                dict(url="https://x.org/b", status="already_recorded"),
                                                dict(url="https://x.org/c", status="duplicate"),
                                                dict(url=None, status="dropped")])
        (later / "documents-scanned.tsv").write_text("item\toutcome\turl\nD1\tskipped\thttps://x.gov/r.pdf\n"
                                                     "D2\tnot-run\thttps://x.gov/s.pdf\n")
        self.assertEqual(list(pending(later)), ["https://x.gov/s.pdf", "https://x.org/b", "https://x.org/c"])

    def test_round_trip(self):
        archive = self.archive("2030-01-01", "https://x.gov/r.pdf\treport\nhttps://x.gov/s.pdf\treport > note\n")
        queries, downloads, sites = make(archive)
        self.assertEqual(downloads, 2)
        text = (archive / "CUA-HANDOFF.md").read_text()
        self.assertIn('"2604.05485"', text)
        self.assertNotIn("Zhao", text)
        self.assertEqual(text.count('"2401.05561"'), 3)  # in the three TrustLLM queries, not in a batch

        returned = self.root / "returned"
        returned.mkdir()
        pdf(returned / "r.pdf", ("A federal report that relies on TrustLLM for its evaluation.\n" * 4, ""))
        pdf(returned / "scan.pdf", ("", ""))
        pdf(returned / "stray.pdf", ("A report that nobody logged.\n" * 10, ""))
        (returned / "log.tsv").write_text(
            "item\toutcome\tfile\turl\tnote\n"
            "D1\tsaved\tr.pdf\thttps://cdn.x.gov/r.pdf\t\nG1\tsaved\tscan.pdf\thttps://x.mil/scan.pdf\t\n"
            "G2\tsaved\tgone.pdf\thttps://x.mil/gone.pdf\t\nS1\tnone\n")
        for _ in range(2):  # a repeated intake adds no second row
            problems, _ = intake(archive, returned)
        for problem in ("no log line for item D2", "no log line, so no address: stray.pdf",
                        "logged but missing from the folder: gone.pdf", "no text layer: scan.pdf"):
            self.assertIn(problem, problems)
        self.assertEqual(len(problems), queries + downloads + sites - 4 + 3)
        rows = {row["item"]: row for row in read_tsv(archive / "documents-scanned.tsv")}
        self.assertEqual(len(rows), 4)
        self.assertEqual((rows["D1"]["url"], rows["D1"]["hits"]), ("https://x.gov/r.pdf", "TrustLLM (p. 1)"))
        self.assertIn("https://cdn.x.gov/r.pdf", rows["D1"]["note"])
        self.assertEqual(list(pending(archive)), ["https://x.gov/s.pdf"])
        with self.assertRaises(SystemExit):  # a new list would give s.pdf the number of r.pdf
            make(archive)


if __name__ == "__main__":
    unittest.main()
