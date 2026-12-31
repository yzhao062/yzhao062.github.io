"""Offline tests for release, scheduled and manual sync checks."""

import datetime as dt
import hashlib
import json
import unittest
from unittest.mock import patch

import check_website_sync as sync


NOW = dt.datetime(2026, 12, 25, tzinfo=dt.timezone.utc)
A, B, C = ("a" * 40, "b" * 40, "c" * 40)


def event(age, after, before):
    stamp = NOW - dt.timedelta(seconds=age)
    return {"after": after, "before": before, "timestamp": stamp.isoformat()}


def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data, usedforsecurity=False).hexdigest()


def marker(sha, age=0):
    stamp = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=age)
    return json.dumps({"sha": sha, "verified_at": stamp.strftime("%Y-%m-%dT%H:%M:%SZ")}).encode()


class MonitorTests(unittest.TestCase):
    def test_push_cutoff_and_successive_pushes(self):
        for age, valid in [(1799, [C, B, A]), (1800, [C, B, A]), (1801, [C, B])]:
            events = [event(60, C, B), event(age, B, A), event(4000, A, "0" * 40)]
            with patch.object(sync, "api", side_effect=[{"object": {"sha": C}}, events]):
                self.assertEqual(sync.revisions(NOW), valid)

    def test_truncated_tree(self):
        with patch.object(sync, "api", return_value={"truncated": True}):
            with self.assertRaisesRegex(sync.CheckError, "Incomplete"):
                sync.tree(C)

    @patch("check_website_sync.http.client.HTTPSConnection")
    def test_invalid_http_response(self, conn):
        response = conn.return_value.getresponse.return_value
        response.status = 403
        with self.assertRaisesRegex(sync.CheckError, "HTTP 403"):
            sync.read("USC", "index.html")
        response.status = 200
        for body, length in [(b"partial", 10), (b"x" * (8 * 1024 * 1024 + 1), 0)]:
            response.read.return_value = body
            response.length = length
            with self.assertRaisesRegex(sync.CheckError, "Oversized or incomplete"):
                sync.read("Pages", "index.html")
        self.assertEqual(conn.return_value.close.call_count, 3)
        self.assertEqual(sync.reason(OSError("private details")), "OSError")

    def test_activity_race(self):
        with patch.object(sync, "api", side_effect=[{"object": {"sha": C}}, [event(10, B, A)]]):
            with self.assertRaises(ValueError):
                sync.revisions(NOW)

    def test_grace_does_not_hide_prior_lag(self):
        def tree(rev):
            return dict.fromkeys(sync.CORE, blob(rev.encode()))

        def read(site, path):
            if path == "site-deploy.json":
                return marker(B)
            return B.encode() if site == "USC" else C.encode()

        with patch.object(sync, "tree", tree), patch.object(sync, "read", side_effect=read) as fetch:
            self.assertFalse(sync.compare([C, B]))
            self.assertEqual(fetch.call_count, 2 * len(sync.CORE) + 1)
            errors = sync.compare([C])
            self.assertEqual(len(errors), len(sync.CORE) + 1)
            self.assertTrue(all("USC" in error for error in errors))

    def test_automatic_request_budget_and_pages_coverage(self):
        for event, paths in [("push", []), ("workflow_run", []), ("schedule", ["index.html"])]:
            def read(site, path):
                return marker(C) if path == "site-deploy.json" else b"good"

            with self.subTest(event=event), patch.object(sync, "read", side_effect=read) as fetch, \
                    patch.object(sync, "tree", return_value=dict.fromkeys(sync.CORE, blob(b"good"))):
                self.assertFalse(sync.compare([C], event))
                expected = [("USC", "site-deploy.json"), *(("USC", p) for p in paths)]
                expected.extend(("Pages", p) for p in sync.CORE)
                self.assertEqual([call.args for call in fetch.call_args_list], expected)

    def test_release_requires_current_and_recently_verified_marker(self):
        for body, reason in [
            (marker(B), "differs from main"),
            (marker(C, 31), "outside daily check window"),
            (marker(C, -1), "outside daily check window"),
            (json.dumps({"sha": C, "verified_at": None}).encode(), "TypeError"),
            (json.dumps({"sha": C, "verified_at": "abc"}).encode(), "ValueError"),
            (json.dumps({"sha": C}).encode(), "KeyError"),
        ]:
            with self.subTest(body=body), patch.object(sync, "read", side_effect=[body] + [b"good"] * len(sync.CORE)), \
                    patch.object(sync, "tree", return_value=dict.fromkeys(sync.CORE, blob(b"good"))):
                errors = sync.compare([C], "push")
                self.assertEqual(len(errors), 1)
                self.assertIn("USC site-deploy.json", errors[0])
                self.assertIn(reason, errors[0])

    def test_schedule_checks_homepage_even_when_marker_is_current(self):
        bodies = [marker(C), b"wrong"] + [b"good"] * len(sync.CORE)
        with patch.object(sync, "read", side_effect=bodies), \
                patch.object(sync, "tree", return_value=dict.fromkeys(sync.CORE, blob(b"good"))):
            errors = sync.compare([C], "schedule")
        self.assertEqual(len(errors), 1)
        self.assertIn("USC index.html", errors[0])

    def test_bad_marker_and_pages_drift(self):
        def read(site, path):
            if path == "site-deploy.json":
                return b"{}"
            return b"wrong" if site == "Pages" and path == "index.html" else b"good"

        with patch.object(sync, "tree", return_value=dict.fromkeys(sync.CORE, blob(b"good"))), \
                patch.object(sync, "read", read):
            errors = sync.compare([C])
        self.assertEqual(len(errors), 2)
        self.assertTrue(any("Pages index.html" in e for e in errors))
        self.assertTrue(any("USC site-deploy.json" in e for e in errors))

    @patch("check_website_sync.time.sleep")
    @patch("check_website_sync.revisions", return_value=[C])
    def test_transient_recovery_and_persistent_failure(self, revisions, sleep):
        with patch("builtins.print"), patch.object(sync, "compare", side_effect=[["lag"], []]) as compare:
            sync.main("push")
        self.assertEqual([call.args for call in compare.call_args_list], [([C], "push")] * 2)
        sleep.assert_called_once_with(10)
        with patch("builtins.print"), patch.object(sync, "compare", return_value=["lag"]):
            with self.assertRaises(SystemExit):
                sync.main()
