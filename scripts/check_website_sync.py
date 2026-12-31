"""Check releases and scheduled heartbeats from a GitHub runner."""

import datetime as dt
import hashlib
import http.client
import json
import re
import subprocess
import sys
import time

from usc_verify import CORE


REPO = "repos/yzhao062/yzhao062.github.io"
SITES = {"USC": ("viterbi-web.usc.edu", "/~yzhao010/"), "Pages": ("yzhao062.github.io", "/")}
GRACE = dt.timedelta(minutes=30)


class CheckError(ValueError):
    """Diagnostic safe for public workflow logs."""


def reason(exc):
    return str(exc) if isinstance(exc, CheckError) else type(exc).__name__


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", REPO + path], timeout=20))


def revisions(now):
    """Accept the last main tip at the cutoff and each subsequent push."""
    head = api("/git/ref/heads/main")["object"]["sha"]
    allowed = [head]
    events = api("/activity?ref=refs%2Fheads%2Fmain&per_page=100")
    for event in events:
        if event["after"] != allowed[-1]:
            raise CheckError("Inconsistent GitHub activity for main")
        pushed = dt.datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
        if now - pushed > GRACE:
            return allowed
        before = event["before"]
        if not re.fullmatch("[0-9a-f]{40}", before) or before == "0" * 40:
            raise CheckError("Missing previous main revision")
        allowed.append(before)
    raise CheckError("No pre-cutoff revision in GitHub activity")


def tree(sha):
    data = api(f"/git/trees/{sha}?recursive=1")
    if data["truncated"]:
        raise CheckError("Incomplete GitHub tree")
    return {item["path"]: item["sha"] for item in data["tree"] if item["type"] == "blob"}


def read(site, name):
    host, prefix = SITES[site]
    conn = http.client.HTTPSConnection(host, timeout=7)
    try:
        path = prefix + ("" if name == "index.html" else name)
        conn.request("GET", path, headers={"Cache-Control": "no-cache", "User-Agent": "homepage-sync-check"})
        response = conn.getresponse()
        if response.status != 200:
            raise CheckError(f"HTTP {response.status}")
        limit = 8 * 1024 * 1024
        body = response.read(limit + 1)
        if len(body) > limit or response.length:
            raise CheckError("Oversized or incomplete response")
        return body
    finally:
        conn.close()


def usc_paths(event):
    if event in ("push", "workflow_run"):
        return ("site-deploy.json",)
    if event == "schedule":
        return ("site-deploy.json", "index.html")
    return ("site-deploy.json", *CORE)


def compare(allowed, event="workflow_dispatch"):
    trees = [tree(sha) for sha in allowed]
    for name in CORE:
        if name not in trees[0]:
            raise CheckError(f"Missing required file in main: {name}")
    errors = []
    for site in SITES:
        paths = usc_paths(event) if site == "USC" else CORE
        for name in paths:
            try:
                body = read(site, name)
                if name == "site-deploy.json":
                    marker = json.loads(body)
                    actual = marker["sha"]
                    verified = dt.datetime.strptime(marker["verified_at"], "%Y-%m-%dT%H:%M:%SZ").replace(
                        tzinfo=dt.timezone.utc
                    )
                    age = dt.datetime.now(dt.timezone.utc) - verified
                    if not -dt.timedelta(minutes=5) <= age <= dt.timedelta(hours=30):
                        raise CheckError("USC verification timestamp outside daily check window")
                    expected = allowed
                else:
                    actual = hashlib.sha1(f"blob {len(body)}\0".encode() + body, usedforsecurity=False).hexdigest()
                    expected = [t.get(name) for t in trees]
                if actual == expected[0]:
                    continue
                if actual in expected:
                    print(f"{site} {name} still within push grace period")
                else:
                    errors.append(f"{site} {name}: differs from main beyond 30-minute push allowance")
            except (http.client.HTTPException, OSError, ValueError, KeyError, TypeError) as exc:
                errors.append(f"{site} {name}: could not verify ({reason(exc)})")
    return errors


def main(event="workflow_dispatch"):
    for attempt in range(2):
        try:
            allowed = revisions(dt.datetime.now(dt.timezone.utc))
            print(f"main {allowed[0]}, oldest accepted revision {allowed[-1]}")
            errors = compare(allowed, event)
        except (subprocess.SubprocessError, OSError, KeyError, TypeError, ValueError) as exc:
            errors = [f"Cannot verify GitHub reference or tree ({reason(exc)})"]
        if not errors:
            print("Both sites are current or within the push grace period.")
            return
        if not attempt:
            time.sleep(10)
    for issue in errors:
        print(f"::error::{issue}")
    sys.exit("Website sync check failed")


if __name__ == "__main__":
    main(*sys.argv[1:])
