"""On USC, migrate the managed half-hour job to the reviewed pull publisher."""

import argparse
import fcntl
from pathlib import Path
import subprocess

from usc_deploy import MARKER, Site, digest, git, inventory, public_path, write
from usc_verify import verify_live


OLD = ("*/30 * * * * /usr/bin/flock -n $HOME/.deploy_site.lock "
       "$HOME/deploy_site.sh >/dev/null 2>&1 "
       "# managed-by yzhao062.github.io apply_robustness_layer12.py")
NEW = "7,22,37,52 * * * * $HOME/deploy_site.sh >/dev/null 2>&1 # managed-by usc-site"
WRAPPER = b"""#!/usr/bin/env bash
set -euo pipefail
# ping_hc moved to the pinned publisher. Legacy installers must stop here.
source "$HOME/.deploy.env"
export HEALTHCHECK_URL
exec /usr/bin/flock -n "$HOME/.deploy_site.lock" /usr/bin/nice -n 10 /usr/bin/timeout -k 10 180 \\
  /usr/bin/python3 "$HOME/.usc-site/bin/usc_deploy.py" "$@"
"""


def schedule(original):
    lines = original.splitlines()
    if [line for line in lines if "deploy_site.sh" in line] != [OLD]:
        raise ValueError("Expected exactly one managed legacy job")
    lines[lines.index(OLD)] = NEW
    return "\n".join(lines) + "\n"


def crontab():
    return subprocess.check_output(["crontab", "-l"], text=True)


def install_cron(text):
    subprocess.run(["crontab", "-"], input=text, text=True, check=True)


def legacy_files(site, release):
    # Only retire tracked, unmodified files from the old whole-repo deployment.
    current = inventory(release)
    for name, expected in current.items():
        path = public_path(site.public, name)
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f"Legacy copy differs from main: {name}")
    files = []
    tracked = git(site.repo, "ls-tree", "-rz", "--name-only", "HEAD").split("\0")
    for name in tracked:
        if not name or name in current or name.startswith(".github/"):
            continue
        path = public_path(site.public, name)
        if path.is_file():
            if path.read_bytes() != (site.repo / name).read_bytes():
                raise ValueError(f"Unexpected legacy contents: {name}")
            files.append(name)
    for name in (".git", ".github"):
        if public_path(site.public, name).is_dir():
            files.append(name)
    return files


def restore(home, backup, original):
    wrapper = home / "deploy_site.sh"
    if wrapper.read_bytes() not in (WRAPPER, (backup / "script").read_bytes()):
        raise ValueError("Deployment entry changed")
    if crontab() not in (original, schedule(original)):
        raise ValueError("Cron entries changed. Reconcile the saved schedule first.")
    install_cron(original)
    write(wrapper, (backup / "script").read_bytes(), 0o700)


def migrate(home, activate=None, undo=False):
    site = Site(home)
    wrapper = home / "deploy_site.sh"
    backup = site.base / "legacy"
    if undo:
        restore(home, backup, (backup / "cron").read_text())
        return
    original = crontab()
    new = schedule(original)
    if backup.exists() or site.state.exists() or (site.public / MARKER).exists():
        raise ValueError("Existing migration state. Inspect before continuing.")
    if b"apply_robustness_layer12.py managed wiring" not in wrapper.read_bytes():
        raise ValueError("Unrecognized legacy script")
    if not (home / ".deploy.env").is_file():
        raise ValueError("Missing heartbeat configuration")
    sha = git(site.repo, "rev-parse", "HEAD")
    if activate and sha != activate:
        raise ValueError("Review the new revision before activating")
    if sha != git(site.repo, "ls-remote", "--exit-code", "origin", "refs/heads/main").split()[0]:
        raise ValueError("Wait for the current job to publish main")
    if git(site.repo, "status", "--porcelain", "--untracked-files=no"):
        raise ValueError("Legacy checkout has edits")
    site.releases.mkdir(exist_ok=True)
    root = site.prepare(sha)
    retired = legacy_files(site, root)
    print(f"Review {sha}. Move these paths outside public_html:")
    print(*retired, sep="\n")
    if not activate:
        return
    verify_live(root)
    if original != crontab():
        raise ValueError("Schedule changed")
    backup.mkdir(mode=0o700)
    write(backup / "cron", original.encode())
    write(backup / "script", wrapper.read_bytes())
    archive = backup / "files"
    archive.mkdir()
    try:
        site.record(sha)
        (site.base / "events.log").touch()
        (site.base / "installed").touch()
        write(wrapper, WRAPPER, 0o700)
        install_cron(new)
        if crontab() != new:
            raise ValueError("Could not verify the new schedule")
        for name in retired:
            target = archive / name
            target.parent.mkdir(parents=True, exist_ok=True)
            (site.public / name).rename(target)
    except Exception:
        restore(home, backup, original)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--activate", metavar="REVIEWED_SHA")
    mode.add_argument("--restore-cron", action="store_true")
    args = parser.parse_args()
    home = Path.home()
    base = home / ".usc-site"
    if Path(__file__).resolve().parent != (base / "bin").resolve() or base.stat().st_mode & 0o077:
        parser.error("Install reviewed scripts in the private ~/.usc-site/bin directory")
    with (home / ".deploy_site.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        migrate(home, args.activate, args.restore_cron)


if __name__ == "__main__":
    main()
