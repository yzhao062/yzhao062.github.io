"""Exercise the publisher in a temporary home, without cron or external services."""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import apply_robustness_layer12 as install
import usc_deploy as deploy
from usc_verify import CORE, InvalidRelease, Mismatch, Unavailable


A, B = "a" * 40, "b" * 40


class PublisherTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        (self.home / ".usc-site/releases").mkdir(parents=True)
        (self.home / "public_html").mkdir()
        self.site = deploy.Site(self.home)
        self.live = self.site.public
        self.old = self.site.release(A)
        self.new = self.site.release(B)
        for tree in (self.old, self.new):
            for name in CORE:
                path = tree / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("test")
            (tree / "index.html").write_text(
                '<script src="assets/js/plausible.js"></script>'
                '<script src="assets/js/webstat-tracker.js"></script>' + tree.name)
        (self.old / "obsolete.html").write_text("old")
        (self.new / "paper.html").write_text("paper")
        shutil.copytree(self.old, self.live, dirs_exist_ok=True)
        (self.live / "user.txt").write_text("preserve")
        self.site.record(A)
        self.remote = B
        self.git = self.mock("usc_deploy.git")
        self.git.side_effect = lambda repo, *args: self.remote
        self.verify = self.mock("usc_deploy.verify_live")

    def mock(self, name):
        p = patch(name)
        self.addCleanup(p.stop)
        return p.start()

    def state(self):
        return json.loads(self.site.state.read_text())

    def assert_restored(self):
        self.assertEqual(self.state()["sha"], A)
        self.assertEqual(self.state()["blocked"], B)
        self.assertFalse((self.live / "paper.html").exists())
        self.assertTrue((self.live / "obsolete.html").exists())
        self.assertEqual((self.live / "user.txt").read_text(), "preserve")
        self.assertEqual((self.live / "index.html").read_bytes(), (self.old / "index.html").read_bytes())

    def test_publish_idle_manual_rollback_and_retry(self):
        self.assertEqual(self.site.tick(), "deployed")
        self.assertIn("paper.html", self.verify.call_args.args[1])
        self.assertFalse((self.live / "obsolete.html").exists())
        self.assertEqual((self.live / "paper.html").stat().st_mode & 0o777, 0o644)
        self.assertEqual(json.loads((self.live / deploy.MARKER).read_text())["sha"], B)
        self.git.reset_mock()
        with patch("usc_deploy.inventory", side_effect=AssertionError):
            self.assertEqual(self.site.tick(), "idle")
        self.git.assert_called_once_with(self.site.repo, "ls-remote", "--exit-code", "origin", "refs/heads/main")
        self.verify.assert_called_once()
        self.git.reset_mock()
        self.site.tick("rollback")
        self.git.assert_not_called()
        self.assert_restored()
        self.assertEqual(self.site.tick(), "blocked")
        self.assertEqual(self.site.tick("retry"), "deployed")

    def test_confirmed_mismatch_rolls_back_and_holds(self):
        self.verify.side_effect = [Mismatch(), Mismatch(), None]
        for _ in range(2):
            with self.assertRaises(Mismatch):
                self.site.tick()
        self.assert_restored()
        self.assertEqual(self.site.tick(), "blocked")

    def test_network_failure_preserves_pending_and_previous(self):
        self.verify.side_effect = [Unavailable(), Unavailable(), None]
        with self.assertRaises(Unavailable):
            self.site.tick()
        with patch("usc_deploy.inventory", side_effect=AssertionError), self.assertRaises(Unavailable):
            self.site.tick()
        self.assertEqual(self.state()["pending"], B)
        self.assertTrue((self.live / "obsolete.html").exists())
        self.assertEqual(self.site.tick(), "verified")
        self.assertEqual(self.state()["previous"], A)

    def test_interruption_during_writes_recovers_offline(self):
        deploy.save(self.site.state, dict(self.state(), pending=B, phase="writing"))
        (self.live / "paper.html").write_text("paper")
        self.site.tick()
        self.git.assert_not_called()
        self.assert_restored()

    def test_preflight_and_collision_leave_site_in_place(self):
        (self.live / "paper.html").write_text("not managed")
        with self.assertRaises(ValueError):
            self.site.tick()
        self.assertEqual((self.live / "paper.html").read_text(), "not managed")
        (self.new / "index.html").unlink()
        with self.assertRaises(InvalidRelease):
            self.site.tick("retry")
        self.assertNotIn("pending", self.state())

    def test_low_space_retries_without_blocking_or_fetching(self):
        with patch("usc_deploy.shutil.disk_usage") as usage:
            usage.return_value.free = 1024
            with self.assertRaises(OSError):
                self.site.tick()
            self.git.assert_called_once_with(self.site.repo, "ls-remote", "--exit-code", "origin", "refs/heads/main")
            self.assertIsNone(self.state()["blocked"])
            usage.return_value.free = 512 * 1024 * 1024
            self.assertEqual(self.site.tick(), "deployed")

    def test_invalid_revision_does_not_rebuild(self):
        shutil.rmtree(self.new)
        leftover = self.site.releases / ".building"
        leftover.mkdir()
        (leftover / "stale").touch()
        with patch.object(deploy, "build", side_effect=ValueError("missing link")) as build:
            with self.assertRaises(ValueError):
                self.site.tick()
            self.assertFalse(leftover.exists())
            self.git.reset_mock()
            self.assertEqual(self.site.tick(), "blocked")
            self.git.assert_called_once_with(self.site.repo, "ls-remote", "--exit-code", "origin", "refs/heads/main")
            build.assert_called_once()
        self.assertEqual(self.state()["sha"], A)

    def test_symlink_rejected(self):
        (self.live / "paper.html").symlink_to(self.home / "outside")
        with self.assertRaises(ValueError):
            self.site.tick()
        self.assertNotIn("pending", self.state())

    def test_daily_repair(self):
        self.remote = A
        deploy.save(self.site.state, dict(self.state(), checked=0))
        (self.live / "index.html").write_text("drift")
        self.assertEqual(self.site.tick(), "daily-check")
        self.assertEqual((self.live / "index.html").read_bytes(), (self.old / "index.html").read_bytes())

    def test_single_lock_and_cron(self):
        cron = "MAILTO=local\n" + install.OLD + "\n"
        new = install.schedule(cron)
        self.assertIn("MAILTO=local", new)
        self.assertIn("7,22,37,52 ", new)
        self.assertIn(b"nice -n 10", install.WRAPPER)
        self.assertNotIn("flock", new)
        self.assertEqual(install.WRAPPER.count(b"flock"), 1)
        subprocess.run(["bash", "-n"], input=install.WRAPPER, check=True)
        for cron in (new, "", cron + install.OLD):
            with self.assertRaises(ValueError):
                install.schedule(cron)

    def test_heartbeat_throttling_and_private_failure_count(self):
        base = self.site.base
        with patch.dict(os.environ, HEALTHCHECK_URL="https://hc-ping.com/fixture"), \
                patch("urllib.request.urlopen") as call:
            for failed in [False, False, True, True, False]:
                deploy.ping_hc(base, failed)
            self.assertEqual(call.call_count, 3)
        log = base / "events.log"
        log.write_text("0 old error\n" * 12000)
        deploy.log_event(log, "fetch error")
        self.assertEqual(len(log.read_text().splitlines()), 2049)
        (base / "installed").touch()
        with patch("sys.argv", ["usc_deploy.py", "failures"]), patch.object(Path, "home", return_value=self.home):
            with self.assertRaisesRegex(SystemExit, "Incomplete"):
                deploy.main()
            os.utime(base / "installed", (0, 0))
            with patch("builtins.print") as report:
                deploy.main()
                report.assert_called_once_with(1)

    def test_migration_and_restore(self):
        self.site.state.unlink()
        (self.live / deploy.MARKER).unlink()
        (self.live / ".git").mkdir()
        (self.home / ".deploy.env").touch()
        entry = self.home / "deploy_site.sh"
        legacy = b"apply_robustness_layer12.py managed wiring"
        entry.write_bytes(legacy)
        cron = [install.OLD + "\n"]
        with patch.object(install, "crontab", side_effect=lambda: cron[0]), \
                patch.object(install, "install_cron", side_effect=lambda text: cron.__setitem__(0, text)), \
                patch.object(install, "git", side_effect=[A, A, "", "index.html"]), \
                patch.object(install, "verify_live"):
            install.migrate(self.home, A)
            self.assertEqual(cron[0], install.NEW + "\n")
            self.assertTrue((self.site.base / "legacy/files/.git").is_dir())
            self.assertEqual(entry.read_bytes(), install.WRAPPER)
            install.migrate(self.home, undo=True)
            self.assertEqual(entry.read_bytes(), legacy)
            self.assertEqual(cron[0], install.OLD + "\n")
