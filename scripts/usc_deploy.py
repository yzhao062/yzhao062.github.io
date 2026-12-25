"""Locked USC pull deployment. Run through ~/deploy_site.sh on the publisher."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

from usc_release import build
from usc_verify import Mismatch, validate_release, verify_live


MARKER = "site-deploy.json"
SHA = re.compile("[0-9a-f]{40}")


def git(repo, *args):
    return subprocess.check_output(
        ["git", "-C", str(repo), "-c", "pack.threads=1", *args], timeout=45,
        env=dict(os.environ, GIT_TERMINAL_PROMPT="0"), stderr=subprocess.DEVNULL
    ).decode().strip()


def write(path, data, mode=0o600, scratch=None):
    # Keep temporary files outside the web root on the same filesystem.
    with tempfile.NamedTemporaryFile(dir=scratch or path.parent, prefix=".usc-write-", delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(data)
            f.close()
            tmp.chmod(mode)
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def save(path, data):
    write(path, (json.dumps(data, sort_keys=True) + "\n").encode())


def digest(path):
    return hashlib.sha256(path.read_bytes()).digest()


def inventory(root):
    return {p.relative_to(root).as_posix(): digest(p)
            for p in root.rglob("*") if p.is_file()}


def changed_pages(old, new):
    return sorted(n for n in new if n.endswith(".html") and old.get(n) != new[n])


def public_path(root, name):
    path = root
    for part in Path(name).parts:
        path = path / part
        if part in ("..", "/") or path.is_symlink():
            raise ValueError("Unsafe web path")
    return path


def publish(source, public, names, scratch):
    # Existing URLs stay readable. Publish assets before referring HTML.
    for name in sorted(names, key=lambda n: (n.endswith(".html"), n == "index.html", n)):
        path = public_path(public, name)
        src = source / name
        if path.is_file() and digest(path) == digest(src) and path.stat().st_mode & 0o777 == 0o644:
            continue
        path.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
        write(path, src.read_bytes(), 0o644, scratch)


def prune(public, old, new):
    for name in old.keys() - new.keys():
        path = public_path(public, name)
        if path.exists():
            if digest(path) != old[name]:
                raise ValueError("Refusing to prune a modified file")
            path.unlink()


class Site:
    def __init__(self, home):
        self.repo = home / "site_repo"
        self.public = home / "public_html"
        self.base = home / ".usc-site"
        self.releases = self.base / "releases"
        self.state = self.base / "state.json"
        if self.public.is_symlink() or self.base.is_symlink() or not self.public.is_dir():
            raise ValueError("Expected a physical public_html and private workspace")
        if self.public.stat().st_dev != self.base.stat().st_dev:
            raise ValueError("Private workspace must share the web filesystem")

    def release(self, sha):
        if not SHA.fullmatch(sha):
            raise ValueError("Invalid revision")
        return self.releases / sha

    def clean_old(self, keep):
        for path in self.releases.iterdir():
            if path.name == ".building" or (SHA.fullmatch(path.name) and path.name not in keep):
                shutil.rmtree(path)

    def check_space(self):
        if shutil.disk_usage(self.base).free < 320 * 1024 * 1024:
            raise OSError("Low disk space for USC release")

    def prepare(self, sha):
        root = self.release(sha)
        if not root.exists():
            self.check_space()
            stage = self.releases / ".building"
            stage.mkdir()
            try:
                build(self.repo, sha, stage)
                validate_release(stage)
                stage.rename(root)
            finally:
                if stage.exists():
                    shutil.rmtree(stage)
        validate_release(root)
        return root

    def record(self, sha, previous=None, blocked=None):
        stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        marker = {"sha": sha, "deployed_at": stamp, "verified_at": stamp}
        write(self.public / MARKER, json.dumps(marker).encode(), 0o644, self.base)
        save(self.state, dict(marker, previous=previous, blocked=blocked, checked=time.time()))

    def restore(self, state):
        good = self.release(state["sha"])
        failed = self.release(state["pending"])
        if state["phase"] != "check-restore":
            validate_release(good)
            old, new = inventory(good), inventory(failed)
            publish(good, self.public, old, self.base)
            prune(self.public, new, old)
            state.update(phase="check-restore", pages=changed_pages(new, old))
            save(self.state, state)
        verify_live(good, state["pages"])
        self.record(state["sha"], state.get("previous"), state["pending"])

    def revert(self, state):
        state["phase"] = "restore"
        save(self.state, state)
        self.restore(state)

    def finish(self, state):
        active = self.release(state["sha"])
        target = self.release(state["pending"])
        try:
            verify_live(target, state["pages"])
        except Mismatch:
            if state["phase"] == "mismatch":
                self.revert(state)
            else:
                state["phase"] = "mismatch"
                save(self.state, state)
            raise
        prune(self.public, inventory(active), inventory(target))
        self.record(state["pending"], state["sha"])
        self.clean_old({state["sha"], state["pending"]})

    def tick(self, command="tick"):
        state = json.loads(self.state.read_text())
        for temp in self.base.glob(".usc-write-*"):
            temp.unlink(missing_ok=True)
        if command == "rollback":
            if "pending" not in state:
                if not state["previous"]:
                    raise ValueError("No previous verified edition")
                state = {"sha": state["previous"], "pending": state["sha"]}
            self.revert(state)
            return "rolled-back"
        if "pending" in state:
            if state["phase"] == "writing":
                self.revert(state)
                return "rolled-back"
            if state["phase"] in ("restore", "check-restore"):
                self.restore(state)
                return "rolled-back"
            self.finish(state)
            return "verified"
        remote = git(self.repo, "ls-remote", "--exit-code", "origin", "refs/heads/main").split()[0]
        self.release(remote)
        if remote == state.get("blocked") and command != "retry":
            return "blocked"
        if remote == state["sha"]:
            if time.time() - state["checked"] >= 86400:
                active = self.release(remote)
                validate_release(active)
                if time.time() - state.get("repaired", 0) >= 86400:
                    publish(active, self.public, inventory(active), self.base)
                    state["repaired"] = time.time()
                    save(self.state, state)
                verify_live(active)
                marker = {k: state[k] for k in ("sha", "deployed_at")}
                marker["verified_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                write(self.public / MARKER, json.dumps(marker).encode(), 0o644, self.base)
                save(self.state, dict(state, verified_at=marker["verified_at"], checked=time.time()))
                return "daily-check"
            return "idle"

        self.clean_old({state["sha"], state["previous"], remote})
        self.check_space()
        git(self.repo, "fetch", "--quiet", "--no-tags", "origin", "refs/heads/main")
        if git(self.repo, "rev-parse", "FETCH_HEAD") != remote:
            raise ValueError("Main advanced during fetch")
        try:
            target = self.prepare(remote)
            old, new = inventory(self.release(state["sha"])), inventory(target)
            for name in new:
                path = public_path(self.public, name)
                if path.exists() and name not in old:
                    raise ValueError("New path already exists outside managed inventory")
        except ValueError:
            save(self.state, dict(state, blocked=remote))
            raise
        state.update(pending=remote, phase="writing", pages=changed_pages(old, new))
        save(self.state, state)
        try:
            publish(target, self.public, new, self.base)
        except Exception:
            self.revert(state)
            raise
        state["phase"] = "verify"
        save(self.state, state)
        self.finish(state)
        return "deployed"


def ping_hc(base, failed):
    status = "fail" if failed else "ok"
    stamp = base / "heartbeat"
    if stamp.exists() and stamp.read_text() == status and time.time() - stamp.stat().st_mtime < 1100:
        return
    url = os.environ["HEALTHCHECK_URL"]
    if not url.startswith("https://hc-ping.com/"):
        raise ValueError("Invalid heartbeat configuration")
    with urllib.request.urlopen(url + ("/fail" if failed else ""), timeout=8):
        write(stamp, status.encode())


def log_event(log, result):
    if log.stat().st_size > 128 * 1024:
        write(log, b"".join(log.read_bytes().splitlines(keepends=True)[-2048:]))
    with log.open("a") as f:
        print(int(time.time()), result, file=f)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", nargs="?", choices=("tick", "retry", "rollback", "failures"), default="tick")
    command = parser.parse_args().command
    site = Site(Path.home())
    log = site.base / "events.log"
    if command == "failures":
        start = time.time() - 7 * 86400
        if (site.base / "installed").stat().st_mtime > start:
            sys.exit("Incomplete seven-day window")
        print(sum(float(line.split()[0]) >= start and line.endswith(" error")
                  for line in log.read_text().splitlines()))
        return
    os.umask(0o022)
    try:
        result = site.tick(command)
    except Exception as exc:
        if sys.stderr.isatty() and isinstance(exc, (ValueError, Mismatch)):
            print(str(exc), file=sys.stderr)
        result = type(exc).__name__ + " error"
    if result not in ("idle", "blocked"):
        log_event(log, "recovered error" if result == "rolled-back" and command == "tick" else result)
    failed = result.endswith("error") or result in ("rolled-back", "blocked")
    try:
        ping_hc(site.base, failed)
    except Exception:
        sys.exit("Heartbeat failed")
    print(result)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
