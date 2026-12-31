# USC Homepage Deployment

USC serves `~/public_html` on `viterbi-scf01.vlab.usc.edu`. Its cron job pulls public GitHub main. A laptop, VPN and GitHub Actions runner are unnecessary for routine publication. Campus access is needed for installation, recovery and changes to the publisher itself. GitHub Pages keeps its own deployment process.

## Migration From the Half-Hour Job

The 15-minute job starts only after server installation. Until then the old publisher still copies almost the entire repository. Keep the old publisher running during preparation. The installer targets this existing account and schedule, not a fresh host. It keeps the existing private `~/.deploy.env` and Healthchecks check. Do not pass credentials on the command line.

After approval and publication, wait for the old job to deploy the reviewed commit. On the server, compare `git -C ~/site_repo rev-parse HEAD` with that full commit ID. Stop on a difference, an existing `~/.usc-site` or a failed command. Run this block once in Bash, entering the reviewed ID when asked.

```bash
(
  set -euo pipefail
  read -r -p 'Reviewed commit: ' revision
  test "$(git -C "$HOME/site_repo" rev-parse HEAD)" = "$revision"
  mkdir -m 700 "$HOME/.usc-site"
  mkdir -m 700 "$HOME/.usc-site/bin"
  git -C "$HOME/site_repo" archive "$revision" -- scripts/{apply_robustness_layer12,usc_deploy,usc_release,usc_verify}.py |
    tar -x -C "$HOME/.usc-site/bin" --strip-components=1
  python3 "$HOME/.usc-site/bin/apply_robustness_layer12.py" --check
)
```

The check builds a private edition and prints the retirement list. Confirm that no shared public documents or external links would break. It retains public HTML, verification files, typed assets, CV and papers, the flyer, public audit ledgers and the evidence they link to. Source scripts, build inputs, unlinked research notes and the old web-root Git metadata go to the private archive on activation. The new job will never run code from the incoming revision. New pages and files under the supported paths ship automatically. A new asset type needs a reviewed change to the pinned publication rules.

After reviewing that list and obtaining approval to change production, activate the exact revision. The installer repeats the checks, verifies live core files, saves the old script and crontab outside the web root, and replaces the one managed entry under the existing lock. If the lock is busy, wait for the current job to finish.

```bash
python3 ~/.usc-site/bin/apply_robustness_layer12.py --activate REVIEWED_FULL_SHA
crontab -l | grep deploy_site.sh
bash ~/deploy_site.sh
```

Expect one `7,22,37,52` line. The wrapper takes the lock, so the new cron line must omit an outer flock. Check the public URLs and Healthchecks after two ticks. Find the previous script and schedule in `~/.usc-site/legacy/` along with the retired files. Keep this backup outside the old installer's five-backup rotation.

## Routine Operation

The schedule avoids the top of the hour. Each tick checks the remote main revision at reduced CPU priority with a three-minute timeout. A release can contain up to 128 MiB, with a 32 MiB limit per file. The publisher checks for 320 MiB of free space before fetching and building. Low space pauses the update until a later tick finds enough room. These are local budgets for a shared server. An unchanged tip skips fetch, file traversal and HTTP verification except for a daily integrity check. A changed tip triggers a fetch and a private build. If validation rejects it, the publisher holds that revision without rebuilding. The publisher checks dependencies and refuses collisions with unmanaged files. It prepares each changed file outside the web root on the same filesystem and replaces it by rename, assets first and homepage last. Individual files stay readable. Concurrent requests can see different editions during a multi-file update.

The publisher checks HTTPS responses for the homepage, publications, sitemap, CV, both tracker scripts and changed HTML. Only after verification does it prune obsolete managed files and record the new revision. If the next tick confirms a mismatch, the publisher rolls back. An interruption during writes restores the prior release on the next tick. A timeout or 5xx leaves verification pending. Pending and blocked states cannot send healthy heartbeats. Healthy pings run about every 30 minutes against the existing 40-minute alert window. A failure triggers a failure ping, with repeat notifications throttled.

Check [USC deployment status](https://viterbi-web.usc.edu/~yzhao010/site-deploy.json) against [GitHub main](https://github.com/yzhao062/yzhao062.github.io/commits/main/) without VPN. The marker reports the last verified revision, deployment time and verification time in UTC. Confirm incoming traffic separately in the analytics dashboard. Private event logs record changed deployments, daily checks and failures. A missing heartbeat can indicate a stopped job even if every public file still matches.

```bash
tail -20 ~/.usc-site/events.log
cat ~/.usc-site/state.json
bash ~/deploy_site.sh failures
```

The event log shrinks to its latest 2,048 lines after crossing 128 KiB. Count only logged failures in the preceding seven days. Skipped ticks do not count. Expect incomplete coverage during the first week. No credentials or raw HTTP responses belong in the log.

## Recovery

Use the following commands on the server only after deciding which action to take. A normal tick needs no manual trigger.

- `bash ~/deploy_site.sh rollback` restores the last verified release for a pending update, or the previous edition for a completed update. It holds the rejected revision and returns a nonzero status to keep the alert active. Check the public marker and private state.
- A different main revision releases the hold automatically. To retry the same revision after resolving the cause, run `bash ~/deploy_site.sh retry`.
- For a scheduler migration failure, inspect `~/.usc-site/legacy/` and run `python3 ~/.usc-site/bin/apply_robustness_layer12.py --restore-cron` to restore the backed-up script and schedule. The installer stops if the schedule or wrapper has drifted. This restores the old broad publication policy, including its deletion behavior on its next tick. It does not put Git metadata back online. Keep the backup and reconcile the installation before another migration.

If storage is tight, check available space before activation. Keep room for the active, previous and incoming private editions and the retirement archive. Do not delete a release while it appears in `state.json`.

## Public Sync Monitor

[Website sync](.github/workflows/website-sync.yml) checks main after each push and successful Build CV PDF run. The latter covers [bot pushes that do not trigger another push workflow](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow). A GitHub runner waits until 31 minutes after run creation without polling USC. During a burst, GitHub keeps one release check running and at most one pending. Each checks the current main, including changes since the trigger. A newer pending check can replace an older one and delay detection of that change.

Every check compares the homepage, publications, sitemap, CV and both tracker scripts on GitHub Pages. For USC the request budget per successful attempt depends on the trigger.

| Trigger | USC reads | What it checks |
| --- | ---: | --- |
| Push or CV build | 1 | Release marker |
| Best-effort hourly schedule at minute 43 | 2 | Marker and homepage |
| Manual dispatch | 7 | Marker and all six files |

The USC publisher already verifies all six public files before writing the marker and again daily. The monitor checks the revision and flags verification timestamps older than 30 hours or more than five minutes ahead of the runner. Daily publication may repair drift before a check sees it. Use a manual run for an independent comparison of all six files. No campus login or deployment credentials are needed.

The monitor accepts the main revision from 30 minutes ago and any newer revision, using [GitHub push times](https://docs.github.com/en/rest/repos/repos#list-repository-activities). An unrelated push cannot excuse an older missing change. After a mismatch or read failure it waits ten seconds and checks once more. A persistent mismatch or inability to verify fails the run. The log identifies the affected host and path when available. It never publishes or rolls back.

Keep [Actions email notifications](https://github.com/settings/notifications) enabled for failed runs. [Notification recipients](https://docs.github.com/en/actions/concepts/workflows-and-actions/notifications-for-workflow-runs) depend on who triggered the workflow or last edited its schedule. Check the Actions tab for bot runs. Queueing can delay checks. [GitHub can delay or drop scheduled runs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) and disables schedules after 60 days of inactivity in public repositories. The 30-minute allowance sets the failure threshold, with no delivery deadline.
