"""Retry failed review and issue-triage Actions independently of model and merge eligibility.

Only reruns existing failed jobs; never dispatches a new workflow, edits a PR
or issue, or changes reviews. Uses Actions attempts for persistent backoff. Ported from
DisMech's independent review recovery controller; no merge-queue dependency.
The CLI is read-only unless --execute and GH_RETRY_TOKEN are both supplied.
"""

import argparse
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode

WORKFLOW = "claude-code-review.yml"
# The `issues` event cannot fire again for an open issue, so a triage run that
# failed (typically a shared-account usage limit) is otherwise lost for good.
# Its runs are matched to issues by the run-name it sets.
ISSUE_WORKFLOW = "claude-issue-triage.yml"
ISSUE_RUN_NAME = "Triage issue"
RETRYABLE = {"failure", "timed_out"}
RERUN_WINDOW_DAYS = 30
STALE_JOBLESS_QUEUE_HOURS = 24
# claude-code-review.yml has set `run-name: Review PR #<number>` since this
# commit reached main (c7551cb3dbd). Comment runs use the default branch's
# workflow, so after this their display title is our run-name, not PR text.
RUN_NAME_SINCE = datetime(2026, 9, 28, tzinfo=UTC)
# A PR whose gh reads fail is skipped with a warning. At least this many such
# failures, and more than half of the PRs inspected, look like an outage and
# fail the job; so does the one PR of a --specific-pr sweep (#9340).
OUTAGE_MIN_ERRORS = 3
STDERR_LIMIT = 200
LOOKUP_ERRORS = (
    subprocess.SubprocessError,
    ValueError,
    KeyError,
    TypeError,
    AttributeError,
    RuntimeError,
)


def timestamp(value):
    return datetime.fromisoformat(value)


def describe(exc):
    """The exception class, plus a failed command's stderr when it has one.

    The text goes into a summary row, which render_summary routes by substring
    and links by `PR #N` / `run N`. Collapse it to one line and break up the
    `: ` that every routing phrase contains, so stderr cannot reroute a row.

    >>> describe(KeyError("x"))
    'KeyError'
    >>> describe(subprocess.CalledProcessError(1, ["gh"], stderr=" gh: Not Found  (HTTP 404) "))
    'CalledProcessError: gh - Not Found (HTTP 404)'
    """
    name = type(exc).__name__
    detail = (
        getattr(exc, "stderr", None)
        if isinstance(exc, subprocess.CalledProcessError)
        else None
    )
    if isinstance(detail, bytes):
        detail = detail.decode(errors="replace")
    detail = " ".join((detail or "").split()).replace("`", "").replace(": ", " - ")
    if not detail:
        return name
    if len(detail) > STDERR_LIMIT:
        # gh leads with the request URL and ends with the cause (HTTP 403,
        # rate limit, i/o timeout), so keep both ends and drop the middle.
        head = STDERR_LIMIT // 3
        tail = STDERR_LIMIT - head - 3
        detail = f"{detail[:head].rstrip()} … {detail[-tail:].lstrip()}"
    return f"{name}: {detail}"


def lookup_outage(failed, inspected):
    """Enough PR lookups failed that the sweep itself cannot be trusted.

    A small sweep is not an outage on its own: one transient failure among
    one or two candidates stays a warning.

    >>> lookup_outage(1, 500), lookup_outage(1, 1), lookup_outage(2, 2)
    (False, False, False)
    >>> lookup_outage(3, 4), lookup_outage(300, 500), lookup_outage(3, 6)
    (True, True, False)
    """
    return failed >= OUTAGE_MIN_ERRORS and 2 * failed > inspected


def gh(*args, write=False):
    env = os.environ.copy()
    writer = env.pop("GH_RETRY_TOKEN", None)
    if write and not writer:
        raise RuntimeError("GH_RETRY_TOKEN is required for review retry writes")
    if write:
        env["GH_TOKEN"] = writer
    result = subprocess.run(
        ["gh", *args],
        env=env,
        text=True,
        capture_output=True,
        check=True,
        timeout=120,
    )
    return result.stdout


def api(path):
    return json.loads(gh("api", path))


def object_rows(value):
    """Reject malformed API collections instead of treating them as empty."""
    if not isinstance(value, list) or any(not isinstance(row, dict) for row in value):
        raise TypeError("Expected an API list of objects")
    return value


def pages(path, key=None):
    result = []
    for page in range(1, 1001):
        data = api(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}")
        rows = object_rows(data[key] if key else data)
        result.extend(rows)
        if len(rows) < 100:
            return result
    raise RuntimeError("API pagination exceeded 1000 pages")


def workflow_runs(repo, since, until, status=None, event=None):
    """Split search windows to avoid Actions' 1000-result filtered-query cap."""
    if status is None:
        # Avoid thousands of skipped comments and successful PR runs. Success
        # on a PR branch is checked just before retry; manual successes must be
        # indexed here because their Actions branch is main, not the PR branch.
        return [
            run
            for state in (
                "failure",
                "timed_out",
                "queued",
                "in_progress",
                "waiting",
                "pending",
                "requested",
                "cancelled",
                "action_required",
            )
            for run in workflow_runs(repo, since, until, state)
        ] + [
            run
            for trigger in ("workflow_dispatch", "issue_comment")
            for run in workflow_runs(repo, since, until, "success", trigger)
        ]
    return query_runs(repo, WORKFLOW, since, until, status, event)


def query_runs(repo, workflow, since, until, status=None, event=None):
    """One workflow's runs created in a window; no status filter when None."""
    params = {"created": f"{since.isoformat()}..{until.isoformat()}"}
    if status:
        params["status"] = status
    if event:
        params["event"] = event
    query = urlencode(params)
    path = f"repos/{repo}/actions/workflows/{workflow}/runs?{query}"
    first = api(path + "&per_page=100&page=1")
    if first["total_count"] > 1000:
        if (until - since).total_seconds() <= 1:
            raise RuntimeError(f"Too many {workflow} runs in a one-second window")
        middle = since + (until - since) / 2
        return query_runs(repo, workflow, since, middle, status, event) + query_runs(
            repo, workflow, middle, until, status, event
        )
    rows = object_rows(first["workflow_runs"])
    for page in range(2, (first["total_count"] + 99) // 100 + 1):
        rows.extend(object_rows(api(path + f"&per_page=100&page={page}")["workflow_runs"]))
    return rows


def run_pr(run, repo):
    """Use API association or our run-name; recover legacy dispatches from logs.

    Never match PR titles. Legacy manual runs have no PR association in the
    Actions API, but their trusted guard prints the numeric dispatch input.
    """
    prs = run.get("pull_requests", [])
    if len(prs) == 1:
        return prs[0]["number"]
    if run["event"] == "pull_request":
        # Actions can return an empty association even for PR-triggered runs
        # (observed after merges). Resolve by commit/ref, never by title.
        linked = pages(f"repos/{repo}/commits/{run['head_sha']}/pulls")
        numbers = {
            p["number"] for p in linked if p["head"]["ref"] == run["head_branch"]
        }
        return numbers.pop() if len(numbers) == 1 else None
    if run["event"] not in {"workflow_dispatch", "issue_comment"}:
        return None
    # Legacy issue-comment display titles can be arbitrary contributor text,
    # even if they resemble our run-name, so comment runs trust the title only
    # once the run-name existed. Dispatches previously used the fixed workflow
    # name, so they may always trust this shape. Reading the title avoids a
    # jobs and a log request per comment run (#9340).
    if run["event"] == "workflow_dispatch" or (
        run["event"] == "issue_comment"
        and timestamp(run["created_at"]) >= RUN_NAME_SINCE
    ):
        match = re.fullmatch(r"Review PR #(\d+)", run.get("display_title") or "")
        if match:
            return int(match[1])
    jobs = pages(f"repos/{repo}/actions/runs/{run['id']}/jobs", "jobs")
    for job in jobs:
        if job["status"] != "completed":
            continue
        if job["name"] not in {"dispatch-guard", "claude-review"}:
            continue
        # Job logs contain ANSI colour codes, which gh >= 2.101 refuses to
        # print without this flag (exit 1, #9340).
        log = gh(
            "api", "--allow-escape-sequences", f"repos/{repo}/actions/jobs/{job['id']}/logs"
        )
        # Match the workflow's env/guard output, not arbitrary agent prose.
        found = re.findall(r"(?:Dispatched PR #|\bPR_NUMBER: )([0-9]+)", log)
        numbers = {int(number) for number in found}
        if len(numbers) == 1:
            return numbers.pop()
    return None


def delay_hours(attempt, minimum):
    if minimum == 0:
        return 0
    return max(minimum, (1, 6, 24)[min(max(attempt - 1, 0), 2)])


def resolve_run(run, repo):
    """Bounded, read-only metadata lookup; retain deterministic report order."""
    try:
        return run, run_pr(run, repo), None
    except LOOKUP_ERRORS as exc:
        return run, None, describe(exc)


def unassociated_active_disposition(run, repo, now):
    """Return whether an unresolved active record may be ignored, with a reason.

    GitHub can retain old queued issue-comment records with no jobs at all.
    They must not veto every other PR indefinitely. This exception is only for
    a queued record with no updates for 24 hours whose exact refreshed record
    is still unassociated and whose fresh job list is empty. Never cancel or
    rerun it. Any evidence of actual activity, or any failed lookup, still
    blocks recovery because we cannot establish which PR is being reviewed.
    """
    prefix = f"Run {run['id']}"
    blocked = f"{prefix}: deferred; active review has no trusted PR association."
    stale = timedelta(hours=STALE_JOBLESS_QUEUE_HOURS)
    try:
        if run["status"] != "queued" or now - timestamp(run["updated_at"]) < stale:
            return False, blocked
        current = api(f"repos/{repo}/actions/runs/{run['id']}")
        if (
            current["id"] != run["id"]
            or current["status"] != "queued"
            or now - timestamp(current["updated_at"]) < stale
            or current.get("pull_requests") != []
        ):
            return False, blocked
        jobs = pages(f"repos/{repo}/actions/runs/{run['id']}/jobs", "jobs")
        if jobs:
            return False, blocked
        return True, (
            f"{prefix}: ignored for duplicate suppression; refreshed queued record "
            f"has no jobs or PR association and no updates for at least "
            f"{STALE_JOBLESS_QUEUE_HOURS} hours. No run was cancelled or retried."
        )
    except LOOKUP_ERRORS as exc:
        return False, (
            f"{prefix}: deferred; cannot verify an unassociated active review "
            f"({describe(exc)})."
        )


def skip_reason(run, pr, peers, now, minimum, repo):
    if run["status"] != "completed" or run["conclusion"] not in RETRYABLE:
        return "latest attempt is not a failed or timed-out run"
    if now - timestamp(run["created_at"]) >= timedelta(days=RERUN_WINDOW_DAYS):
        return "outside GitHub's 30-day rerun window"
    if run.get("run_attempt", 1) >= 50:
        return "GitHub's 50-attempt limit reached"
    if pr["state"] != "open":
        return "PR is closed"
    if (pr.get("base", {}).get("repo") or {}).get("full_name", "").casefold() != repo.casefold():
        return "PR base repository does not match the review repository"
    if pr["head"]["ref"].startswith("auto/generate-"):
        return "generated artifacts have a separate review lifecycle"
    if run["event"] not in {"pull_request", "workflow_dispatch", "issue_comment"}:
        return "review trigger is outside the supported recovery scope"
    if run["event"] == "pull_request" and (
        (pr["head"].get("repo") or {}).get("full_name", "").casefold() != repo.casefold()
    ):
        return "automatic review does not support fork PRs"
    # Existing manual review runs already passed their workflow's dispatch or
    # trusted-comment gate. Retrying one preserves that authorization, including
    # the documented workflow_dispatch path for fork PRs.
    if run["event"] == "pull_request" and run["head_sha"] != pr["head"]["sha"]:
        return "superseded by a new PR commit"
    for peer in peers:
        if peer["id"] == run["id"] or peer.get("conclusion") == "skipped":
            continue
        if peer["status"] != "completed":
            return "another review is queued or running"
        if peer["event"] == "pull_request" and peer["head_sha"] != pr["head"]["sha"]:
            continue
        if timestamp(peer["created_at"]) > timestamp(run["created_at"]):
            return "a newer review run exists"
        if peer.get("conclusion") == "success" and timestamp(
            peer["updated_at"]
        ) > timestamp(run["updated_at"]):
            return "another review succeeded after this failure"
    # A formal verdict does not repair a failed Actions check. It may predate
    # this run (PR #5433), or the job may fail after posting it. Recover the
    # failed job in either case; workflow peers above prevent duplicate runs.
    wait = delay_hours(run.get("run_attempt", 1), minimum)
    if now - timestamp(run["updated_at"]) < timedelta(hours=wait):
        return f"waiting {wait:g} hours after latest failure"
    return None


def sweep(
    repo,
    now,
    minimum=1,
    limit=5,
    lookback=RERUN_WINDOW_DAYS,
    dry_run=True,
    specific_pr=None,
):
    if limit == 0:
        return ["Review retries disabled (budget 0)."], 0
    if not dry_run and not os.environ.get("GH_RETRY_TOKEN"):
        raise RuntimeError("GH_RETRY_TOKEN is required for --execute")
    runs = {
        r["id"]: r for r in workflow_runs(repo, now - timedelta(days=lookback), now)
    }
    runs = [r for r in runs.values() if r.get("conclusion") != "skipped"]
    rows, errors, indexed, unknown_active = [], 0, {}, False
    open_prs = None
    if specific_pr is None:
        # Only open PRs can be retried. One paginated listing bounds the
        # per-run lookups below (#9340): a finished pull_request run whose
        # branch no open PR uses belongs to a merged or closed PR, and
        # resolving it would cost a commit lookup for nothing.
        listing = pages(f"repos/{repo}/pulls?state=open")
        open_prs = {p["number"] for p in listing}
        open_refs = {p["head"]["ref"] for p in listing}
        kept = [
            r
            for r in runs
            if r["event"] != "pull_request"
            or r["status"] != "completed"
            or r.get("pull_requests")
            or r.get("head_branch") in open_refs
        ]
        if len(kept) < len(runs):
            rows.append(
                "Finished review runs on branches with no open PR, not resolved: "
                f"{len(runs) - len(kept)}."
            )
        runs = kept
    # Historic manual runs require separate jobs/log requests. Bound lookup
    # concurrency so the 30-day census fits the job lifetime. Writes stay serial.
    with ThreadPoolExecutor(max_workers=4) as pool:
        resolved = list(pool.map(lambda run: resolve_run(run, repo), runs))
    for run, number, error in resolved:
        if error:
            rows.append(f"Run {run['id']}: cannot resolve PR ({error}).")
        if number:
            indexed.setdefault(number, []).append(run)
        elif run["status"] != "completed":
            ignored, diagnostic = unassociated_active_disposition(run, repo, now)
            rows.append(diagnostic)
            unknown_active = unknown_active or not ignored
        elif run.get("conclusion") in RETRYABLE:
            rows.append(f"Run {run['id']}: deferred; PR association unavailable.")
    if unknown_active:
        return [
            *rows,
            "Retries deferred: an active legacy review cannot yet be associated with a PR.",
        ], 0

    candidates = sorted(
        [
            (r, n)
            for n, group in indexed.items()
            for r in [max(group, key=lambda item: item["created_at"])]
            if r.get("conclusion") in RETRYABLE
            and (specific_pr is None or n == specific_pr)
        ],
        key=lambda pair: pair[0]["updated_at"],
    )
    if open_prs is not None:
        # Most failed runs in the window belong to merged or closed PRs, which
        # skip_reason would reject after two reads each (#9340). The refresh
        # below still re-reads each remaining PR before any write.
        closed = sum(number not in open_prs for _, number in candidates)
        candidates = [pair for pair in candidates if pair[1] in open_prs]
        if closed:
            rows.append(
                f"Failed review runs of PRs that are no longer open, not retried: {closed}."
            )
    retried, failed_lookups = set(), 0
    for run, number in candidates:
        if number in retried:
            continue
        prefix = f"PR #{number}, run {run['id']}"
        writing = False
        try:
            # Refresh the exact attempt and PR before any write. A manual rerun
            # may already have changed this run to queued since discovery.
            current = api(f"repos/{repo}/actions/runs/{run['id']}")
            pr = api(f"repos/{repo}/pulls/{number}")
            reason = skip_reason(current, pr, indexed[number], now, minimum, repo)
            if reason:
                rows.append(f"{prefix}: skipped; {reason}.")
                continue
            if len(retried) >= limit:
                rows.append(f"{prefix}: deferred; retry budget reached.")
                continue
            # Recheck branch-triggered runs for pushes/runs arriving during
            # this sweep, plus manual runs created since discovery began.
            # Manual runs execute on the default branch; a fork PR can itself
            # have a head named main. Only PR events associate by head branch.
            # Manual peers are associated separately below, never by branch.
            query = urlencode({
                "branch": pr["head"]["ref"], "event": "pull_request", "per_page": 100,
            })
            fresh = api(f"repos/{repo}/actions/workflows/{WORKFLOW}/runs?{query}")
            recent = workflow_runs(repo, now, datetime.now(UTC))
            # An old manual run can be rerun during discovery without changing
            # created_at. Include active attempts across the full rerun window.
            for state in ("queued", "in_progress", "waiting", "pending", "requested"):
                recent += workflow_runs(
                    repo,
                    now - timedelta(days=RERUN_WINDOW_DAYS),
                    datetime.now(UTC),
                    state,
                )
            peers = object_rows(fresh["workflow_runs"]).copy()
            blocked_by_unassociated = False
            for peer in {r["id"]: r for r in recent}.values():
                if peer.get("conclusion") == "skipped":
                    continue
                peer_number = run_pr(peer, repo)
                if peer_number == number:
                    peers.append(peer)
                elif peer_number is None and peer["status"] != "completed":
                    ignored, diagnostic = unassociated_active_disposition(peer, repo, now)
                    if diagnostic not in rows:
                        rows.append(diagnostic)
                    if not ignored:
                        rows.append(
                            f"{prefix}: deferred; unassociated active review run "
                            f"{peer['id']} prevents checking for a duplicate review."
                        )
                        blocked_by_unassociated = True
                        break
            if blocked_by_unassociated:
                continue
            current = api(f"repos/{repo}/actions/runs/{run['id']}")
            pr = api(f"repos/{repo}/pulls/{number}")
            reason = skip_reason(current, pr, peers, now, minimum, repo)
            if reason:
                rows.append(f"{prefix}: skipped; {reason}.")
                continue
            if not dry_run:
                writing = True
                gh(
                    "run",
                    "rerun",
                    str(run["id"]),
                    "--failed",
                    "--repo",
                    repo,
                    write=True,
                )
            retried.add(number)
            rows.append(
                f"{prefix}: {'would retry' if dry_run else 'retried'} failed jobs "
                f"(attempt {current.get('run_attempt', 1) + 1})."
            )
        except LOOKUP_ERRORS as exc:
            # A malformed payload recurs on every sweep, so it stays an error;
            # a failed gh read (5xx, rate limit) is retried next sweep.
            if writing or not isinstance(exc, subprocess.SubprocessError):
                errors += 1
                rows.append(
                    f"{prefix}: error ({describe(exc)}); no further action on this PR."
                )
            else:
                # A read that fails for one PR skips that PR; it is retried
                # on the next sweep. Only a widespread failure fails the job.
                failed_lookups += 1
                rows.append(
                    f"{prefix}: warning; lookup failed ({describe(exc)}); "
                    "skipped this sweep."
                )
    if lookup_outage(failed_lookups, len(candidates)) or (
        specific_pr is not None and failed_lookups
    ):
        errors += 1
        rows.append(
            f"PR lookups failed for {failed_lookups} of {len(candidates)} "
            "candidate PRs; this looks like an API outage or rate limit."
        )
    return rows or ["No failed review runs need recovery."], errors


def run_issue(run):
    """The issue number from our run-name; never from an issue title.

    Runs from before the run-name was added show the issue title instead and
    stay unresolved.

    >>> run_issue({"event": "issues", "display_title": "Triage issue #9"})
    9
    >>> run_issue({"event": "issues", "display_title": "Triage issue #9 again"})
    """
    if run["event"] not in {"issues", "workflow_dispatch"}:
        return None
    match = re.fullmatch(
        rf"{re.escape(ISSUE_RUN_NAME)} #(\d+)", run.get("display_title") or ""
    )
    return int(match[1]) if match else None


def issue_skip_reason(run, issue, peers, now, minimum):
    if run["status"] != "completed" or run["conclusion"] not in RETRYABLE:
        return "latest attempt is not a failed or timed-out run"
    if now - timestamp(run["created_at"]) >= timedelta(days=RERUN_WINDOW_DAYS):
        return "outside GitHub's 30-day rerun window"
    if run.get("run_attempt", 1) >= 50:
        return "GitHub's 50-attempt limit reached"
    if "pull_request" in issue:
        return "number belongs to a pull request"
    if issue["state"] != "open":
        return "issue is closed"
    for peer in peers:
        if peer["id"] == run["id"] or peer.get("conclusion") == "skipped":
            continue
        if peer["status"] != "completed":
            return "another run is queued or running"
        if timestamp(peer["created_at"]) > timestamp(run["created_at"]):
            return "a newer run exists"
        if peer.get("conclusion") == "success" and timestamp(
            peer["updated_at"]
        ) > timestamp(run["updated_at"]):
            return "another run succeeded after this failure"
    wait = delay_hours(run.get("run_attempt", 1), minimum)
    if now - timestamp(run["updated_at"]) < timedelta(hours=wait):
        return f"waiting {wait:g} hours after latest failure"
    return None


def sweep_issues(
    repo, now, minimum=1, limit=5, lookback=RERUN_WINDOW_DAYS, dry_run=True
):
    """Rerun the latest failed triage run of each open issue.

    Same backoff, budget size and newer-run guard as the review pass.
    """
    if limit == 0:
        return ["Issue-triage retries disabled (budget 0)."], 0
    rows, groups, legacy = [], {}, 0
    for run in query_runs(repo, ISSUE_WORKFLOW, now - timedelta(days=lookback), now):
        number = run_issue(run)
        if number:
            groups.setdefault(number, []).append(run)
        elif run.get("conclusion") in RETRYABLE:
            legacy += 1
    # One line, not one per run: these recur on every sweep until they age out
    # of the rerun window, and none of them can be acted on.
    if legacy:
        rows.append(
            f"Failed issue-triage runs without an issue number in their name, not retried: {legacy}."
        )
    latest = [
        (max(group, key=lambda run: run["created_at"]), number)
        for number, group in groups.items()
    ]
    candidates = sorted(
        (pair for pair in latest if pair[0].get("conclusion") in RETRYABLE),
        key=lambda pair: pair[0]["updated_at"],
    )
    if not candidates:
        rows.append("No failed issue-triage runs need recovery.")
    retried = failed_lookups = errors = 0
    for run, number in candidates:
        prefix = f"Issue #{number}, run {run['id']}"
        writing = False
        try:
            current = api(f"repos/{repo}/actions/runs/{run['id']}")
            issue = api(f"repos/{repo}/issues/{number}")
            reason = issue_skip_reason(current, issue, groups[number], now, minimum)
            if reason:
                rows.append(f"{prefix}: skipped; {reason}.")
                continue
            if retried >= limit:
                rows.append(f"{prefix}: deferred; retry budget reached.")
                continue
            # A manual dispatch for this issue may have started since discovery.
            peers = groups[number] + [
                peer
                for peer in query_runs(repo, ISSUE_WORKFLOW, now, datetime.now(UTC))
                if run_issue(peer) == number
            ]
            current = api(f"repos/{repo}/actions/runs/{run['id']}")
            reason = issue_skip_reason(current, issue, peers, now, minimum)
            if reason:
                rows.append(f"{prefix}: skipped; {reason}.")
                continue
            if not dry_run:
                writing = True
                gh("run", "rerun", str(run["id"]), "--failed", "--repo", repo, write=True)
            retried += 1
            rows.append(
                f"{prefix}: {'would retry' if dry_run else 'retried'} failed jobs "
                f"(attempt {current.get('run_attempt', 1) + 1})."
            )
        except LOOKUP_ERRORS as exc:
            # Same split as the review pass: a failed read is retried next sweep.
            if writing or not isinstance(exc, subprocess.SubprocessError):
                errors += 1
                rows.append(f"{prefix}: error ({describe(exc)}); no further action on this issue.")
            else:
                failed_lookups += 1
                rows.append(
                    f"{prefix}: warning; lookup failed ({describe(exc)}); skipped this sweep."
                )
    if lookup_outage(failed_lookups, len(candidates)):
        errors += 1
        rows.append(
            f"Issue lookups failed for {failed_lookups} of {len(candidates)} "
            "candidate issues; this looks like an API outage or rate limit."
        )
    return rows, errors


def nonnegative(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return number


WARNINGS = "Warnings"


def row_group(row):
    """The summary section a row belongs in. Warnings are matched first, so
    nothing quoted inside one (such as a command's stderr) can reroute it."""
    if re.match(r"(?:PR|Issue) #\d+, run \d+: warning;", row):
        return WARNINGS
    if ": retried failed jobs" in row:
        return "Restarted runs"
    if ": would retry failed jobs" in row:
        return "Would restart (dry run)"
    if ": deferred; retry budget reached" in row:
        return "Deferred at retry limit"
    if row.startswith("Run "):
        return "PR lookup diagnostics"
    if ": skipped;" in row:
        return "Skipped"
    if ": error (" in row or row.startswith((
        ("Discovery failed", "PR lookups failed", "Issue lookups failed")
    )):
        return "Errors"
    return "Notices"


def annotations(rows):
    """GitHub workflow-command warnings, so a warning shows on the run page
    even though it does not fail the job."""
    escaped = (
        row.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
        for row in rows
        if row_group(row) == WARNINGS
    )
    return [f"::warning title=retry-reviews::{row}" for row in escaped]


def render_summary(
    repo, rows, dry_run, limit, heading="Review retry sweep", item="PRs"
):
    """Make actions prominent without changing sweep decisions."""
    groups = {
        "Restarted runs": [],
        "Would restart (dry run)": [],
        "Deferred at retry limit": [],
        "Errors": [],
        WARNINGS: [],
        "Notices": [],
        "Skipped": [],
        "PR lookup diagnostics": [],
    }
    for row in rows:
        group = row_group(row)
        linked = re.sub(
            r"\bPR #(\d+)",
            lambda m: f"[{m[0]}](https://github.com/{repo}/pull/{m[1]})",
            row,
        )
        linked = re.sub(
            r"\bIssue #(\d+)",
            lambda m: f"[{m[0]}](https://github.com/{repo}/issues/{m[1]})",
            linked,
        )
        linked = re.sub(
            r"\b([Rr]un) (\d+)",
            lambda m: f"[{m[0]}](https://github.com/{repo}/actions/runs/{m[2]})",
            linked,
        )
        groups[group].append(linked)
    restarted = len(groups["Restarted runs"])
    preview = len(groups["Would restart (dry run)"])
    if dry_run:
        lead = f"Dry run: no rerun requests issued; {preview} would restart (limit: {limit})."
    else:
        lead = f"Live run: {restarted} rerun requests accepted (limit: {limit})."
    parts = [
        f"## {heading}",
        lead,
        (
            "Accepted requests restart failed jobs on existing workflow runs; they do not "
            "mean the runs have completed or passed."
        ),
        (
            f"{len(groups['Deferred at retry limit'])} {item} deferred at the retry limit. "
            "They are reconsidered on the next sweep, subject to fresh eligibility checks; "
            "they have not been queued by this sweep."
        ),
    ]
    for title, items in groups.items():
        if not items:
            continue
        listing = "\n".join(f"- {row}" for row in items)
        if title == "PR lookup diagnostics":
            # One unresolved run can produce both an error and a deferral row.
            listing = (
                "Messages, not unique PRs or runs; no retry issued for these entries.\n\n"
                + listing
            )
        if title in {"Skipped", "PR lookup diagnostics"}:
            parts.append(
                f"<details>\n<summary>{title} ({len(items)} messages)</summary>\n\n"
                f"{listing}\n\n</details>"
            )
        else:
            parts.append(f"### {title} ({len(items)})\n\n{listing}")
    return "\n\n".join(parts) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--min-delay-hours", type=nonnegative, default=1)
    parser.add_argument("--max-retries", type=nonnegative, default=5)
    parser.add_argument(
        "--lookback-days",
        type=int,
        choices=range(1, RERUN_WINDOW_DAYS + 1),
        default=RERUN_WINDOW_DAYS,
    )
    parser.add_argument("--specific-pr", type=int)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="report only (the default)")
    mode.add_argument("--execute", action="store_true", help="rerun eligible failed jobs")
    args = parser.parse_args(argv)
    dry_run = not args.execute
    if args.execute and not os.environ.get("GH_RETRY_TOKEN"):
        parser.error("--execute requires GH_RETRY_TOKEN; refusing to use discovery credentials")
    try:
        rows, errors = sweep(
            args.repo,
            datetime.now(UTC),
            args.min_delay_hours,
            args.max_retries,
            args.lookback_days,
            dry_run,
            args.specific_pr,
        )
    except LOOKUP_ERRORS as exc:
        rows, errors = (
            [f"Discovery failed ({describe(exc)}); no retries issued."],
            1,
        )
    summary = render_summary(args.repo, rows, dry_run, args.max_retries)
    # A specific-PR request is about that PR; leave issues alone.
    if args.specific_pr is None:
        try:
            issue_rows, issue_errors = sweep_issues(
                args.repo,
                datetime.now(UTC),
                args.min_delay_hours,
                args.max_retries,
                args.lookback_days,
                dry_run,
            )
        except LOOKUP_ERRORS as exc:
            issue_rows, issue_errors = (
                [f"Discovery failed ({describe(exc)}); no retries issued."],
                1,
            )
        errors += issue_errors
        rows = rows + issue_rows
        summary += "\n" + render_summary(
            args.repo,
            issue_rows,
            dry_run,
            args.max_retries,
            heading="Issue-triage retry sweep",
            item="issues",
        )
    print(summary)
    for warning in annotations(rows):
        print(warning)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as stream:
            stream.write(summary)
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
