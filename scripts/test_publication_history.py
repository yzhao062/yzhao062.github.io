"""Check promotion and alias retention without modifying the checkout."""

import copy
import unittest

from check_publication_history import check


class HistoryTests(unittest.TestCase):
    def setUp(self):
        self.paper = {"paper_url": "https://arxiv.org/abs/2601.12345"}
        self.registry = {"aliases": {"older": "old"}, "urls": {"https://example.org/v1": "old"}}
        self.files = {"files/citations/old.bib": "a", "files/citations/old.json": "b",
                      "files/papers/slug.bib": "c"}
        self.before = ({"old": self.paper}, self.registry, self.files)
        self.after = ({"new": {"paper_url": "https://example.org/final"}},
                      {"aliases": {"old": "new", "older": "new"},
                       "urls": {"https://example.org/v1": "new", self.paper["paper_url"]: "new"}},
                      {**self.files, "files/citations/new.bib": "d", "files/citations/new.json": "e"})

    def test_update_and_move(self):
        self.assertEqual(check(self.before, self.before), [])
        self.assertEqual(check(self.before, self.after), [])

    def test_loss(self):
        for i, field, key in [(1, "aliases", "old"), (1, "aliases", "older"),
                              (1, "urls", self.paper["paper_url"]), (1, "urls", "https://example.org/v1"),
                              (2, None, "files/citations/old.bib"), (2, None, "files/citations/new.json"),
                              (2, None, "files/papers/slug.bib")]:
            with self.subTest(key=key):
                after = copy.deepcopy(self.after)
                del (after[i][field] if field else after[i])[key]
                self.assertTrue(check(self.before, after))
        self.after[2]["files/citations/old.bib"] = "mutated"
        self.assertTrue(check(self.before, self.after))

    def test_query_link_requires_full_destination(self):
        url = "https://openreview.net/forum?id=example"
        self.paper["paper_url"] = url
        self.assertTrue(check(self.before, self.after))
        self.after[0]["new"]["links"] = [{"type": "paper", "url": url}]
        self.assertEqual(check(self.before, self.after), [])
