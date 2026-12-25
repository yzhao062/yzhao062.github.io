"""Offline tests for the USC deployment checks."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

if __package__:
    from . import usc_verify as verify
else:
    import usc_verify as verify


class VerifyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in (*verify.CORE, "new paper.html"):
            file = self.root / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(name.encode())
        self.index = self.root / "index.html"
        self.index.write_text(''.join(f'<script defer src="{s}"></script>' for s in verify.TRACKERS))
        mocked = patch.object(verify.http.client, "HTTPSConnection")
        self.connect = mocked.start()
        self.addCleanup(mocked.stop)
        self.conn = self.connect.return_value
        self.response = self.conn.getresponse.return_value
        self.response.status = 200
        self.response.length = 0

    def test_public_paths(self):
        names = [*verify.CORE, "new paper.html"]
        self.response.read.side_effect = [(self.root / name).read_bytes() for name in names]
        verify.verify_live(self.root, iter(["new paper.html", "index.html", "image.png"]))
        self.assertEqual(self.conn.close.call_count, len(names))
        for call in self.connect.call_args_list:
            self.assertEqual(call.args[0], "viterbi-web.usc.edu")
            self.assertLessEqual(call.kwargs["timeout"], 5)
        expected = ["", *verify.CORE[1:], "new%20paper.html"]
        self.assertEqual([c.args for c in self.conn.request.call_args_list],
                         [("GET", "/~yzhao010/" + path) for path in expected])

    def test_preflight(self):
        for name in ("missing.html", "../escape.html", "/absolute.html"):
            with self.assertRaises(verify.InvalidRelease):
                verify.verify_live(self.root, [name])
        self.index.write_text('<!-- <script src="assets/js/plausible.js"></script> -->'
                              '<script src="assets/js/webstat-tracker.js"></script>')
        with self.assertRaisesRegex(verify.InvalidRelease, "plausible"):
            verify.verify_live(self.root)
        self.connect.assert_not_called()

    def test_http_responses(self):
        for status in (403, 404, 410, 301, 429, 503):
            self.response.status = status
            error = verify.Mismatch if status in (403, 404, 410) else verify.Unavailable
            with self.subTest(status=status), self.assertRaises(error):
                verify.verify_live(self.root)
        self.assertEqual(self.connect.call_count, 6)
        self.assertEqual(self.conn.close.call_count, 6)

    def test_mismatch_and_interruption(self):
        self.response.read.return_value = b"old"
        with self.assertRaises(verify.Mismatch):
            verify.verify_live(self.root)
        self.response.length = 20
        with self.assertRaises(verify.Unavailable):
            verify.verify_live(self.root)
        self.response.read.side_effect = TimeoutError
        with self.assertRaises(verify.Unavailable):
            verify.verify_live(self.root)
        self.assertEqual(self.conn.close.call_count, 3)

    def test_time_budget(self):
        with patch.object(verify.time, "monotonic", side_effect=[0, 36]):
            with self.assertRaises(verify.Unavailable):
                verify.verify_live(self.root)
        self.connect.assert_not_called()


if __name__ == "__main__":
    unittest.main()
