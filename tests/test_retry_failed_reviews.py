"""Exercise retry writes, backoff, supersession and workflow isolation."""

import importlib.util
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "retry_reviews", ROOT / "scripts/retry_failed_reviews.py"
)
assert SPEC is not None and SPEC.loader is not None
retry = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(retry)
UTC = timezone.utc
NOW = datetime(2026, 9, 6, 12, tzinfo=UTC)


def run(**overrides):
    row = {
        "id": 20,
        "event": "pull_request",
        "status": "completed",
        "conclusion": "failure",
        "head_sha": "abc",
        "head_branch": "feature",
        "run_attempt": 1,
        "pull_requests": [{"number": 7}],
        "created_at": (NOW - timedelta(hours=5)).isoformat(),
        "updated_at": (NOW - timedelta(hours=2)).isoformat(),
    }
    return row | overrides


def pr(**overrides):
    # These are deliberately the opposite of merge eligibility.
    return {
        "state": "open",
        "draft": True,
        "user": {"login": "human"},
        "assignees": [{"login": "human"}],
        "base": {"repo": {"full_name": "owner/repo"}},
        "head": {"sha": "abc", "ref": "feature", "repo": {"full_name": "owner/repo"}},
    } | overrides


def reason(row=None, pull=None, peers=()):
    return retry.skip_reason(row or run(), pull or pr(), peers, NOW, 1, "owner/repo")


def test_human_owned_assigned_draft_can_be_retried():
    assert reason() is None


@pytest.mark.parametrize(
    "attempt,hours,eligible",
    [
        (1, 0.5, False),
        (1, 1, True),
        (2, 5, False),
        (2, 6, True),
        (3, 23, False),
        (3, 24, True),
        (8, 24, True),
    ],
)
def test_backoff_uses_latest_attempt_completion(attempt, hours, eligible):
    row = run(
        run_attempt=attempt, updated_at=(NOW - timedelta(hours=hours)).isoformat()
    )
    assert (reason(row) is None) == eligible


@pytest.mark.parametrize(
    "changes",
    [
        {"status": "queued", "conclusion": None},
        {"status": "in_progress", "conclusion": None},
        {"conclusion": "success"},
        {"conclusion": "cancelled"},
        {"conclusion": "skipped"},
        {"run_attempt": 50},
        {"created_at": (NOW - timedelta(days=30)).isoformat()},
        {"head_sha": "old"},
    ],
)
def test_ineligible_attempts_are_not_retried(changes):
    assert reason(run(**changes))


def test_closed_pr_and_superseding_reviews():
    assert reason(pull=pr(state="closed"))
    assert reason(peers=[run(id=21, status="in_progress", conclusion=None)])
    assert reason(peers=[run(id=21, created_at=(NOW - timedelta(hours=1)).isoformat())])
    assert reason(peers=[run(id=21, conclusion="success", updated_at=NOW.isoformat())])
    assert reason(peers=[run(id=21, conclusion="skipped")]) is None


def test_manual_run_is_rerunnable_despite_main_sha():
    assert reason(run(event="workflow_dispatch", head_sha="main-sha")) is None


@pytest.mark.parametrize("event", ["pull_request", "workflow_dispatch", "issue_comment"])
def test_generated_artifacts_are_not_retried(event):
    generated = pr(head=pr()["head"] | {"ref": "auto/generate-project-pages"})
    assert "generated artifacts" in reason(run(event=event), generated)


def test_automatic_fork_review_is_excluded_but_existing_manual_review_is_authorized():
    fork = pr(head=pr()["head"] | {"repo": {"full_name": "contributor/fork"}})
    assert "fork PRs" in reason(pull=fork)
    assert reason(run(event="workflow_dispatch", head_sha="main-sha"), fork) is None
    assert reason(run(event="issue_comment", head_sha="main-sha"), fork) is None


def test_missing_or_wrong_repository_metadata_fails_closed():
    assert reason(pull=pr(base={"repo": {"full_name": "other/repo"}}))
    assert reason(pull=pr(base={}))
    assert reason(pull=pr(head=pr()["head"] | {"repo": None}))


def open_pulls(numbers=range(1, 100)):
    """A paginated open-PR listing; every fixture PR is open unless narrowed."""
    return lambda path, *args: (
        [{"number": number, "head": {"ref": "feature"}} for number in numbers]
        if path.endswith("/pulls?state=open")
        else []
    )


def harness(monkeypatch, rows=None, current=None, reviews=None, fresh=None):
    rows = rows or [run()]
    writes = []
    monkeypatch.setenv("GH_RETRY_TOKEN", "writer")
    monkeypatch.setattr(retry, "workflow_runs", lambda *args: list(rows))
    monkeypatch.setattr(retry, "query_runs", lambda *args: [])  # no triage runs
    listing = open_pulls()
    monkeypatch.setattr(
        retry, "pages", lambda path, *args: listing(path) or reviews or []
    )

    def read(path):
        if "/actions/runs/" in path:
            return current or next(r for r in rows if path.endswith(str(r["id"])))
        if "/pulls/" in path:
            repo = path.split("/pulls/")[0].removeprefix("repos/")
            return pr(
                base={"repo": {"full_name": repo}},
                head={"sha": "abc", "ref": "feature", "repo": {"full_name": repo}},
            )
        if "/workflows/" in path:
            return {"workflow_runs": fresh or rows}
        raise AssertionError(path)

    monkeypatch.setattr(retry, "api", read)
    monkeypatch.setattr(
        retry, "gh", lambda *args, **kwargs: writes.append((args, kwargs))
    )
    return writes


def test_sweep_issues_exact_failed_job_rerun(monkeypatch):
    writes = harness(monkeypatch)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert writes == [
        (("run", "rerun", "20", "--failed", "--repo", "owner/repo"), {"write": True})
    ]
    assert "retried failed jobs" in rows[0]


@pytest.mark.parametrize("state", ["APPROVED", "CHANGES_REQUESTED"])
@pytest.mark.parametrize("conclusion", ["failure", "timed_out"])
@pytest.mark.parametrize("verdict_hours_ago", [6, 3])
def test_current_verdict_does_not_strand_failed_check(
    monkeypatch, state, conclusion, verdict_hours_ago
):
    # #5433 had an approval before a later failed run on the same commit.
    # Also cover jobs that post a verdict and then fail before completing.
    review = {
        "id": 1,
        "user": {"login": "ai4c-reviewer[bot]"},
        "state": state,
        "commit_id": "abc",
        "submitted_at": (NOW - timedelta(hours=verdict_hours_ago)).isoformat(),
    }
    writes = harness(monkeypatch, rows=[run(conclusion=conclusion)], reviews=[review])
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert writes == [
        (("run", "rerun", "20", "--failed", "--repo", "owner/repo"), {"write": True})
    ]
    assert "retried failed jobs" in rows[0]


def test_recovery_does_not_depend_on_formal_review_lookup(monkeypatch):
    writes = harness(monkeypatch)

    def unavailable(path, *args):
        if path.endswith("/pulls?state=open"):
            return [{"number": 7, "head": {"ref": "feature"}}]
        raise subprocess.CalledProcessError(1, ["gh", "api", "reviews"])

    monkeypatch.setattr(retry, "pages", unavailable)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert len(writes) == 1
    assert "retried failed jobs" in rows[0]


@pytest.mark.parametrize(
    "kwargs", [{"dry_run": True}, {"limit": 0}, {"specific_pr": 8}]
)
def test_dry_run_zero_budget_and_specific_pr_never_write(monkeypatch, kwargs):
    writes = harness(monkeypatch)
    retry.sweep("owner/repo", NOW, **({"dry_run": False} | kwargs))
    assert not writes


def test_manual_retry_started_since_discovery_is_left_alone(monkeypatch):
    writes = harness(
        monkeypatch, current=run(status="queued", conclusion=None, run_attempt=2)
    )
    retry.sweep("owner/repo", NOW, dry_run=False)
    assert not writes


def test_new_review_arriving_during_sweep_prevents_retry(monkeypatch):
    writes = harness(
        monkeypatch, fresh=[run(id=30, status="in_progress", conclusion=None)]
    )
    retry.sweep("owner/repo", NOW, dry_run=False)
    assert not writes


def test_only_latest_failure_retried_once_per_pr(monkeypatch):
    old = run(
        id=10,
        created_at=(NOW - timedelta(days=1)).isoformat(),
        updated_at=(NOW - timedelta(hours=8)).isoformat(),
    )
    writes = harness(monkeypatch, rows=[old, run()])
    retry.sweep("owner/repo", NOW, dry_run=False)
    assert len(writes) == 1
    assert writes[0][0][2] == "20"


def test_read_failure_does_not_retry(monkeypatch):
    writes = harness(monkeypatch)

    def fail(path):
        raise subprocess.CalledProcessError(1, ["gh"])

    monkeypatch.setattr(retry, "api", fail)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    # One transient failure in a one-PR sweep is not an outage.
    assert not writes and errors == 0
    assert "warning; lookup failed (CalledProcessError)" in rows[0]
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False, specific_pr=7)
    assert not writes and errors == 1
    assert rows[-1].startswith("PR lookups failed for 1 of 1 candidate PRs")


@pytest.mark.parametrize("field,error", [("base", "AttributeError"), ("head", "TypeError")])
@pytest.mark.parametrize("refresh", [1, 2])
def test_null_pr_metadata_does_not_abort_other_prs(monkeypatch, field, error, refresh):
    older = run(
        id=10,
        pull_requests=[{"number": 8}],
        updated_at=(NOW - timedelta(hours=8)).isoformat(),
    )
    writes = harness(monkeypatch, rows=[older, run()])
    original = retry.api
    reads = 0

    def read(path):
        nonlocal reads
        if path.endswith("/pulls/8"):
            reads += 1
            if reads == refresh:
                return pr(**{field: None})
        return original(path)

    monkeypatch.setattr(retry, "api", read)
    rows, errors = retry.sweep("owner/repo", NOW, limit=1, dry_run=False)
    # A malformed payload is a bug, not a transient read failure.
    assert errors == 1
    assert f"PR #8, run 10: error ({error}); no further action on this PR." in rows
    assert len(writes) == 1 and writes[0][0][2] == "20"
    assert any("PR #7, run 20: retried failed jobs" in row for row in rows)


@pytest.mark.parametrize("payload", [None, [], {"workflow_runs": None}])
def test_malformed_branch_run_payload_does_not_abort_other_prs(monkeypatch, payload):
    older = run(
        id=10,
        pull_requests=[{"number": 8}],
        updated_at=(NOW - timedelta(hours=8)).isoformat(),
    )
    writes = harness(monkeypatch, rows=[older, run()])
    original = retry.api
    reads = 0

    def read(path):
        nonlocal reads
        if "/workflows/" in path:
            reads += 1
            if reads == 1:
                return payload
        return original(path)

    monkeypatch.setattr(retry, "api", read)
    rows, errors = retry.sweep("owner/repo", NOW, limit=1, dry_run=False)
    assert errors == 1
    assert "PR #8, run 10: error (TypeError); no further action on this PR." in rows
    assert len(writes) == 1 and writes[0][0][2] == "20"


def test_exhausted_run_does_not_spend_retry_budget(monkeypatch):
    exhausted = run(
        id=10,
        pull_requests=[{"number": 8}],
        run_attempt=50,
        updated_at=(NOW - timedelta(days=2)).isoformat(),
    )
    writes = harness(monkeypatch, rows=[exhausted, run()])
    rows, errors = retry.sweep("owner/repo", NOW, limit=1, dry_run=False)
    assert errors == 0
    assert "50-attempt limit" in rows[0]
    assert len(writes) == 1 and writes[0][0][2] == "20"


def test_failed_rerun_request_does_not_spend_successful_retry_capacity(monkeypatch):
    older = run(
        id=10,
        pull_requests=[{"number": 8}],
        updated_at=(NOW - timedelta(hours=8)).isoformat(),
    )
    harness(monkeypatch, rows=[older, run()])
    attempted = []

    def rerun(*args, **kwargs):
        attempted.append(args[2])
        if args[2] == "10":
            raise subprocess.CalledProcessError(1, ["gh"])

    monkeypatch.setattr(retry, "gh", rerun)
    rows, errors = retry.sweep("owner/repo", NOW, limit=1, dry_run=False)
    assert errors == 1
    assert attempted == ["10", "20"]
    assert any("PR #7, run 20: retried" in row for row in rows)


def test_resolve_dispatch_and_legacy_dispatch(monkeypatch):
    assert (
        retry.run_pr(
            run(event="workflow_dispatch", pull_requests=[], display_title="Review PR #42"),
            "o/r",
        ) == 42
    )
    monkeypatch.setattr(
        retry,
        "pages",
        lambda *args: [{"id": 99, "name": "dispatch-guard", "status": "completed"}],
    )
    monkeypatch.setattr(
        retry,
        "gh",
        lambda *args: "2026-09-06 Dispatched PR #7: head_ref='feature' author='human'",
    )
    assert retry.run_pr(run(event="workflow_dispatch", pull_requests=[]), "o/r") == 7


@pytest.mark.parametrize("payload,error", [(None, "AttributeError"), (run(pull_requests=None), "TypeError")])
def test_malformed_run_association_returns_diagnostic(payload, error):
    assert retry.resolve_run(payload, "owner/repo") == (payload, None, error)


def test_malformed_completed_run_association_does_not_abort_other_prs(monkeypatch):
    malformed = run(id=30, pull_requests=None)
    writes = harness(monkeypatch, rows=[run(), malformed], fresh=[run()])
    calls = 0

    def discovered(*args):
        nonlocal calls
        calls += 1
        return [run(), malformed] if calls == 1 else []

    monkeypatch.setattr(retry, "workflow_runs", discovered)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert "Run 30: cannot resolve PR (TypeError)." in rows
    assert "Run 30: deferred; PR association unavailable." in rows
    assert len(writes) == 1 and writes[0][0][2] == "20"


def test_legacy_aigr_dispatch_resolves_from_pr_number_environment(monkeypatch):
    monkeypatch.setattr(
        retry, "pages",
        lambda *args: [{"id": 99, "name": "claude-review", "status": "completed"}],
    )
    monkeypatch.setattr(retry, "gh", lambda *args: "2026-09-06T12:00:00Z   PR_NUMBER: 2804")
    assert retry.run_pr(run(event="workflow_dispatch", pull_requests=[]), "o/r") == 2804


def test_legacy_comment_title_cannot_override_numeric_workflow_input(monkeypatch):
    monkeypatch.setattr(
        retry, "pages",
        lambda *args: [{"id": 99, "name": "claude-review", "status": "completed"}],
    )
    monkeypatch.setattr(retry, "gh", lambda *args: "2026-09-06T12:00:00Z   PR_NUMBER: 2804")
    row = run(event="issue_comment", pull_requests=[], display_title="Review PR #999")
    assert retry.run_pr(row, "o/r") == 2804
    monkeypatch.setattr(retry, "gh", lambda *args: "no trustworthy association")
    assert retry.run_pr(row, "o/r") is None


def test_unresolved_active_legacy_run_defers_without_duplicate_writes(monkeypatch):
    writes = harness(
        monkeypatch,
        rows=[run(), run(id=30, pull_requests=[], status="queued", conclusion=None)],
    )
    rows, _ = retry.sweep("o/r", NOW, dry_run=False)
    assert not writes
    assert "active legacy review" in rows[-1]


def stale_queue(**overrides):
    return run(
        id=30,
        event="issue_comment",
        status="queued",
        conclusion=None,
        pull_requests=[],
        updated_at=(NOW - timedelta(days=2)).isoformat(),
    ) | overrides


@pytest.mark.parametrize("during_discovery", [False, True])
def test_stale_jobless_unassociated_queue_does_not_starve_known_pr(monkeypatch, during_discovery):
    queued = stale_queue()
    writes = harness(monkeypatch, rows=[run(), queued], fresh=[run()])
    if during_discovery:
        calls = []

        def discovered(*args):
            calls.append(args)
            return [run()] if len(calls) == 1 else [queued]

        monkeypatch.setattr(retry, "workflow_runs", discovered)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert len(writes) == 1 and writes[0][0][2] == "20"
    assert sum("ignored for duplicate suppression" in row for row in rows) == 1
    assert any("No run was cancelled or retried" in row for row in rows)


@pytest.mark.parametrize(
    "changes,jobs",
    [
        ({"updated_at": (NOW - timedelta(hours=23)).isoformat()}, []),
        ({"status": "in_progress"}, []),
        ({"status": "waiting"}, []),
        ({"status": "pending"}, []),
        ({"pull_requests": [{"number": 7}]}, []),
        ({}, [{"id": 50, "status": "queued"}]),
        ({}, [{"id": 50, "status": "completed"}]),
    ],
)
def test_stale_queue_refresh_activity_still_blocks(monkeypatch, changes, jobs):
    calls = []

    def current(path):
        calls.append(path)
        return stale_queue(**changes)

    monkeypatch.setattr(retry, "api", current)
    monkeypatch.setattr(retry, "pages", lambda *args: jobs)
    ignored, diagnostic = retry.unassociated_active_disposition(stale_queue(), "owner/repo", NOW)
    assert not ignored and "deferred" in diagnostic
    assert calls == ["repos/owner/repo/actions/runs/30"]


@pytest.mark.parametrize("lookup", ["api", "pages"])
def test_stale_queue_refresh_read_failure_still_blocks(monkeypatch, lookup):
    monkeypatch.setattr(retry, "api", lambda *args: stale_queue())
    monkeypatch.setattr(retry, "pages", lambda *args: [])

    def fail(*args):
        raise subprocess.CalledProcessError(1, ["gh"])

    monkeypatch.setattr(retry, lookup, fail)
    ignored, diagnostic = retry.unassociated_active_disposition(stale_queue(), "owner/repo", NOW)
    assert not ignored and "cannot verify" in diagnostic


@pytest.mark.parametrize(
    "endpoint,payload",
    [
        ("run", None),
        ("run", []),
        ("jobs", {"jobs": None}),
        ("jobs", {"jobs": {}}),
    ],
)
def test_stale_queue_malformed_refresh_cannot_prove_no_activity(monkeypatch, endpoint, payload):
    def read(path):
        if path.endswith("/30"):
            return payload if endpoint == "run" else stale_queue()
        assert "/30/jobs?" in path
        return payload

    monkeypatch.setattr(retry, "api", read)
    ignored, diagnostic = retry.unassociated_active_disposition(stale_queue(), "owner/repo", NOW)
    assert not ignored
    assert "cannot verify an unassociated active review (TypeError)" in diagnostic


def test_recent_unassociated_queue_during_final_scan_has_explicit_deferral(monkeypatch):
    queued = stale_queue(updated_at=NOW.isoformat())
    writes = harness(monkeypatch, rows=[run(), queued], fresh=[run()])
    calls = []

    def discovered(*args):
        calls.append(args)
        return [run()] if len(calls) == 1 else [queued]

    monkeypatch.setattr(retry, "workflow_runs", discovered)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert not writes and errors == 0
    assert any("unassociated active review run 30" in row for row in rows)
    assert not any("RuntimeError" in row for row in rows)


def test_writer_token_only_reaches_rerun(monkeypatch):
    monkeypatch.setenv("GH_TOKEN", "reader")
    monkeypatch.setenv("GH_RETRY_TOKEN", "writer")
    environments = []

    def execute(args, **kwargs):
        environments.append(kwargs["env"])
        return subprocess.CompletedProcess(args, 0, stdout="{}")

    monkeypatch.setattr(retry.subprocess, "run", execute)
    retry.gh("api", "some/path")
    retry.gh("run", "rerun", "20", "--failed", write=True)
    assert [env["GH_TOKEN"] for env in environments] == ["reader", "writer"]
    assert all("GH_RETRY_TOKEN" not in env for env in environments)


def test_write_never_falls_back_to_discovery_credentials(monkeypatch):
    monkeypatch.setenv("GH_TOKEN", "reader")
    monkeypatch.delenv("GH_RETRY_TOKEN", raising=False)
    monkeypatch.setattr(retry.subprocess, "run", lambda *args, **kwargs: pytest.fail("subprocess ran"))
    with pytest.raises(RuntimeError, match="GH_RETRY_TOKEN"):
        retry.gh("run", "rerun", "20", "--failed", write=True)


def test_pr_event_with_empty_association_resolves_by_commit_and_branch(monkeypatch):
    monkeypatch.setattr(
        retry,
        "pages",
        lambda path: [
            {"number": 7, "head": {"ref": "feature"}},
            {"number": 8, "head": {"ref": "different"}},
        ],
    )
    assert retry.run_pr(run(pull_requests=[], head_branch="feature"), "o/r") == 7
    assert retry.run_pr(
        run(pull_requests=[], head_branch="feature", display_title="Review PR #999"), "o/r"
    ) == 7


def test_discovery_splits_above_github_search_limit(monkeypatch):
    calls = []

    def read(path):
        calls.append(path)
        if len(calls) == 1:
            return {"total_count": 1001, "workflow_runs": []}
        return {"total_count": 1, "workflow_runs": [run(id=len(calls))]}

    monkeypatch.setattr(retry, "api", read)
    found = retry.workflow_runs("o/r", NOW - timedelta(days=1), NOW, "failure")
    assert len(calls) == 3
    assert {r["id"] for r in found} == {2, 3}
    assert all("status=failure" in path for path in calls)


def test_discovery_reads_later_pages(monkeypatch):
    def read(path):
        rows = (
            [run(id=i) for i in range(100)]
            if path.endswith("&page=1")
            else [run(id=101)]
        )
        return {"total_count": 101, "workflow_runs": rows}

    monkeypatch.setattr(retry, "api", read)
    assert (
        len(retry.workflow_runs("o/r", NOW - timedelta(days=1), NOW, "failure")) == 101
    )


def test_operator_minimum_delay_can_increase_backoff():
    assert retry.delay_hours(1, 12) == 12
    assert retry.delay_hours(2, 12) == 12
    assert retry.delay_hours(3, 12) == 24


def test_newer_manual_review_prevents_write(monkeypatch):
    manual = run(
        id=30,
        event="workflow_dispatch",
        head_sha="main",
        pull_requests=[],
        display_title="Review PR #7",
        status="in_progress",
        conclusion=None,
    )
    writes = harness(monkeypatch, rows=[run(), manual])
    retry.sweep("o/r", NOW, dry_run=False)
    assert not writes


def test_manual_fork_branch_main_does_not_match_unrelated_manual_reviews(monkeypatch):
    manual = run(event="workflow_dispatch", head_sha="default-branch-sha")
    unrelated = run(
        id=30,
        event="issue_comment",
        pull_requests=[{"number": 99}],
        conclusion="success",
        created_at=(NOW - timedelta(hours=1)).isoformat(),
    )
    writes = harness(monkeypatch, rows=[manual])
    original = retry.api

    def read(path):
        if "/workflows/" in path:
            assert "branch=main" in path
            return {"workflow_runs": [] if "event=pull_request" in path else [unrelated]}
        if "/pulls/" in path:
            return pr(head={"sha": "abc", "ref": "main", "repo": {"full_name": "contributor/fork"}})
        return original(path)

    monkeypatch.setattr(retry, "api", read)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert len(writes) == 1 and writes[0][0][2] == "20"


def test_late_success_on_old_commit_does_not_hide_current_failure():
    old = run(id=15, head_sha="old", conclusion="success", updated_at=NOW.isoformat())
    assert reason(peers=[old]) is None


def test_zero_delay_explicitly_bypasses_backoff():
    assert retry.delay_hours(1, 0) == 0
    assert retry.delay_hours(5, 0) == 0


def test_summary_links_actions_first_and_keeps_diagnostics():
    rows = [
        "Run 30: cannot resolve PR (CalledProcessError).",
        "Run 30: deferred; PR association unavailable.",
        "PR #9, run 29: skipped; PR is closed.",
        "PR #7, run 20: retried failed jobs (attempt 2).",
        "PR #8, run 21: deferred; retry budget reached.",
    ]
    summary = retry.render_summary("owner/repo", rows, False, 1)
    assert "Live run: 1 rerun requests accepted (limit: 1)." in summary
    assert "1 PRs deferred at the retry limit" in summary
    assert "[PR #7](https://github.com/owner/repo/pull/7)" in summary
    assert "[run 20](https://github.com/owner/repo/actions/runs/20)" in summary
    assert "[Run 30](https://github.com/owner/repo/actions/runs/30)" in summary
    assert summary.index("### Restarted runs") < summary.index("<details>")
    assert "PR lookup diagnostics (2 messages)" in summary
    assert "Messages, not unique PRs or runs" in summary
    assert "they have not been queued" in summary
    for row in rows:
        assert row.split(": ", 1)[1] in summary


def test_summary_dry_run_does_not_claim_restarts():
    summary = retry.render_summary(
        "owner/repo", ["PR #7, run 20: would retry failed jobs (attempt 2)."], True, 5
    )
    assert "Dry run: no rerun requests issued; 1 would restart (limit: 5)." in summary
    assert "### Would restart (dry run) (1)" in summary
    assert "### Restarted runs" not in summary


@pytest.mark.parametrize(
    "row",
    [
        "Review retries disabled (budget 0).",
        "No failed review runs need recovery.",
        "Retries deferred: an active legacy review cannot yet be associated with a PR.",
        "Discovery failed (CalledProcessError); no retries issued.",
        "PR #7, run 20: error (CalledProcessError); no further action on this PR.",
    ],
)
def test_summary_preserves_zero_action_and_error_notices(row):
    summary = retry.render_summary("owner/repo", [row], False, 5)
    assert "Live run: 0 rerun requests accepted" in summary
    assert row.split(": ")[-1] in summary


def test_main_writes_same_linked_summary_to_stdout_and_actions(
    monkeypatch, tmp_path, capsys
):
    output = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(output))
    monkeypatch.setattr(
        retry,
        "sweep",
        lambda *args: (["PR #7, run 20: would retry failed jobs (attempt 2)."], 0),
    )
    monkeypatch.setattr(
        retry,
        "sweep_issues",
        lambda *args: (["Issue #9, run 30: would retry failed jobs (attempt 2)."], 0),
    )
    assert retry.main(["--repo", "owner/repo"]) == 0
    assert capsys.readouterr().out.strip() == output.read_text().strip()
    text = output.read_text()
    assert "https://github.com/owner/repo/actions/runs/20" in text
    assert "## Issue-triage retry sweep" in text
    assert "[Issue #9](https://github.com/owner/repo/issues/9)" in text


@pytest.mark.parametrize(
    "payload",
    [
        None,
        [],
        {"total_count": None, "workflow_runs": []},
        {"total_count": 0, "workflow_runs": None},
        {"total_count": 0, "workflow_runs": {}},
        {"total_count": 1, "workflow_runs": [None]},
    ],
)
def test_cli_malformed_discovery_reports_error_without_writes(monkeypatch, capsys, payload):
    writes = []
    monkeypatch.setenv("GH_RETRY_TOKEN", "writer")
    monkeypatch.setattr(retry, "api", lambda path: payload)
    monkeypatch.setattr(retry, "gh", lambda *args, **kwargs: writes.append(args))
    assert retry.main(["--repo", "owner/repo", "--execute"]) == 1
    assert not writes
    summary = capsys.readouterr().out
    assert "Discovery failed (TypeError); no retries issued." in summary
    assert "Live run: 0 rerun requests accepted" in summary


def test_cli_discovery_request_failure_reports_error_without_writes(monkeypatch, capsys):
    writes = []
    monkeypatch.setenv("GH_RETRY_TOKEN", "writer")

    def fail(path):
        raise subprocess.CalledProcessError(1, ["gh"])

    monkeypatch.setattr(retry, "api", fail)
    monkeypatch.setattr(retry, "gh", lambda *args, **kwargs: writes.append(args))
    assert retry.main(["--repo", "owner/repo", "--execute"]) == 1
    assert not writes
    assert "Discovery failed (CalledProcessError); no retries issued." in capsys.readouterr().out


@pytest.mark.parametrize("mode", [[], ["--dry-run"]])
def test_cli_defaults_to_read_only_even_with_a_writer_available(monkeypatch, mode):
    writes = harness(monkeypatch)
    assert retry.main(["--repo", "owner/repo", *mode]) == 0
    assert not writes


def test_execute_requires_writer_before_discovery(monkeypatch):
    monkeypatch.delenv("GH_RETRY_TOKEN", raising=False)
    monkeypatch.setattr(retry, "sweep", lambda *args: pytest.fail("discovery ran"))
    with pytest.raises(SystemExit) as exc:
        retry.main(["--repo", "owner/repo", "--execute"])
    assert exc.value.code == 2


class _FrozenDatetime(datetime):
    """datetime whose now() is the fixtures' NOW, so main() sees the same clock."""

    @classmethod
    def now(cls, tz=None):
        return NOW if tz is None else NOW.astimezone(tz)


def test_execute_cli_uses_explicit_live_mode(monkeypatch):
    # main() reads the wall clock; without freezing it, the fixture run drifts
    # outside GitHub's 30-day rerun window once NOW is a month old.
    monkeypatch.setattr(retry, "datetime", _FrozenDatetime)
    writes = harness(monkeypatch)
    assert retry.main(["--repo", "owner/repo", "--execute", "--min-delay-hours", "0"]) == 0
    assert len(writes) == 1


# --- #9340: lookup failures are per-PR warnings, and lookups are bounded ---


def failing_prs(monkeypatch, failing, stderr="gh: API rate limit exceeded (HTTP 403)"):
    """Make every read of the given PR numbers fail as gh does."""
    original = retry.api

    def read(path):
        if any(path.endswith(f"/pulls/{number}") for number in failing):
            raise subprocess.CalledProcessError(1, ["gh", "api", path], stderr=stderr)
        return original(path)

    monkeypatch.setattr(retry, "api", read)


def candidates(*numbers):
    return [
        run(
            id=100 + number,
            pull_requests=[{"number": number}],
            updated_at=(NOW - timedelta(hours=2 + number)).isoformat(),
        )
        for number in numbers
    ]


def test_one_failed_pr_lookup_is_a_warning_and_others_are_retried(monkeypatch):
    writes = harness(monkeypatch, rows=candidates(1, 2, 3))
    failing_prs(monkeypatch, {2})
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert sorted(w[0][2] for w in writes) == ["101", "103"]
    assert (
        "PR #2, run 102: warning; lookup failed (CalledProcessError: gh - API rate "
        "limit exceeded (HTTP 403)); skipped this sweep."
    ) in rows


def test_most_pr_lookups_failing_fails_the_job(monkeypatch):
    writes = harness(monkeypatch, rows=candidates(1, 2, 3, 4))
    failing_prs(monkeypatch, {1, 2, 3})
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 1
    assert [w[0][2] for w in writes] == ["104"]
    assert "PR lookups failed for 3 of 4 candidate PRs" in rows[-1]


def test_specific_pr_lookup_failure_fails_the_job(monkeypatch):
    harness(monkeypatch, rows=candidates(1, 2))
    failing_prs(monkeypatch, {2})
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False, specific_pr=2)
    assert errors == 1


def test_closed_prs_are_dropped_without_per_pr_reads(monkeypatch):
    writes = harness(monkeypatch, rows=candidates(1, 2, 3))
    listing = open_pulls([3])
    monkeypatch.setattr(retry, "pages", lambda path, *args: listing(path))
    reads = []
    original = retry.api

    def read(path):
        reads.append(path)
        return original(path)

    monkeypatch.setattr(retry, "api", read)
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert [w[0][2] for w in writes] == ["103"]
    assert not any(p.endswith(("/pulls/1", "/pulls/2", "/runs/101", "/runs/102")) for p in reads)
    assert "Failed review runs of PRs that are no longer open, not retried: 2." in rows


def test_comment_run_with_run_name_resolves_without_jobs_or_logs(monkeypatch):
    def unexpected(*args, **kwargs):
        pytest.fail("jobs or logs were read for a comment run with a trusted run-name")

    monkeypatch.setattr(retry, "pages", unexpected)
    monkeypatch.setattr(retry, "gh", unexpected)
    comment = run(
        event="issue_comment",
        pull_requests=[],
        display_title="Review PR #8891",
        created_at="2026-12-19T05:23:24+00:00",
    )
    assert retry.run_pr(comment, "o/r") == 8891


def test_comment_run_before_run_name_still_reads_logs(monkeypatch):
    calls = []
    monkeypatch.setattr(
        retry, "pages",
        lambda *args: [{"id": 99, "name": "claude-review", "status": "completed"}],
    )

    def log(*args):
        calls.append(args)
        return "2026-09-06T12:00:00Z   PR_NUMBER: 2804"

    monkeypatch.setattr(retry, "gh", log)
    comment = run(
        event="issue_comment",
        pull_requests=[],
        display_title="Review PR #999",
        created_at="2026-09-27T12:00:00+00:00",
    )
    assert retry.run_pr(comment, "o/r") == 2804
    # gh >= 2.101 exits 1 on job logs (ANSI colour) without this flag.
    assert calls == [("api", "--allow-escape-sequences", "repos/o/r/actions/jobs/99/logs")]


def test_describe_keeps_both_ends_of_long_stderr():
    stderr = "gh: https://api.github.com/" + "x" * 400 + " (HTTP 403) rate limit"
    text = retry.describe(subprocess.CalledProcessError(1, ["gh"], stderr=stderr))
    assert text.startswith("CalledProcessError: gh - https://api.github.com/")
    assert text.endswith("(HTTP 403) rate limit")
    assert len(text) < 240 and "\n" not in text


def test_stderr_cannot_reroute_a_warning_row():
    row = (
        "PR #2, run 102: warning; lookup failed (CalledProcessError: x - "
        "retried failed jobs); skipped this sweep."
    )
    assert retry.row_group(row) == "Warnings"
    summary = retry.render_summary("owner/repo", [row], False, 5)
    assert "### Warnings (1)" in summary
    assert "Live run: 0 rerun requests accepted" in summary


def test_main_exits_zero_and_annotates_isolated_lookup_warning(monkeypatch, capsys):
    row = "PR #2, run 102: warning; lookup failed (CalledProcessError); skipped this sweep."
    monkeypatch.setattr(retry, "sweep", lambda *args: ([row], 0))
    monkeypatch.setattr(retry, "sweep_issues", lambda *args: ([], 0))
    assert retry.main(["--repo", "owner/repo"]) == 0
    assert f"::warning title=retry-reviews::{row}" in capsys.readouterr().out


def test_finished_pr_runs_on_closed_branches_are_not_resolved(monkeypatch):
    writes = harness(monkeypatch)
    merged = run(id=40, pull_requests=[], head_branch="merged-branch")
    active = run(
        id=41, pull_requests=[], head_branch="merged-branch", status="queued", conclusion=None
    )
    resolved = []
    monkeypatch.setattr(retry, "workflow_runs", lambda *args: [run(), merged, active])
    original = retry.resolve_run
    monkeypatch.setattr(
        retry, "resolve_run", lambda r, repo: resolved.append(r["id"]) or original(r, repo)
    )
    monkeypatch.setattr(retry, "run_pr", lambda r, repo: 7 if r["id"] == 20 else None)
    monkeypatch.setattr(
        retry, "unassociated_active_disposition", lambda *args: (True, "Run 41: ignored.")
    )
    rows, errors = retry.sweep("owner/repo", NOW, dry_run=False)
    # The finished run is dropped unread; an active one is still checked.
    assert sorted(resolved) == [20, 41]
    assert "Finished review runs on branches with no open PR, not resolved: 1." in rows
    assert errors == 0 and len(writes) == 1


# --- Failed issue-triage runs ---


def issue_run(**overrides):
    return run(
        **{"event": "issues", "pull_requests": [], "display_title": "Triage issue #9"}
        | overrides
    )


def issue(**overrides):
    return {"number": 9, "state": "open"} | overrides


def issue_reason(row=None, item=None, peers=()):
    return retry.issue_skip_reason(row or issue_run(), item or issue(), peers, NOW, 1)


def test_issue_run_is_keyed_by_run_name_not_title():
    assert retry.run_issue(issue_run()) == 9
    assert retry.run_issue(issue_run(event="workflow_dispatch")) == 9
    assert retry.run_issue(issue_run(display_title="Review TP53 (#9)")) is None
    assert retry.run_issue(issue_run(event="issue_comment")) is None


def test_issue_retry_guards():
    assert issue_reason() is None
    assert issue_reason(item=issue(state="closed"))
    assert issue_reason(item=issue(pull_request={}))
    assert issue_reason(issue_run(conclusion="success"))
    assert issue_reason(issue_run(run_attempt=50))
    assert issue_reason(issue_run(created_at=(NOW - timedelta(days=30)).isoformat()))
    assert issue_reason(issue_run(updated_at=(NOW - timedelta(minutes=30)).isoformat()))
    assert issue_reason(peers=[issue_run(id=21, status="queued", conclusion=None)])
    newer = issue_run(id=21, created_at=(NOW - timedelta(hours=1)).isoformat())
    assert issue_reason(peers=[newer])
    succeeded = issue_run(id=21, conclusion="success", updated_at=NOW.isoformat())
    assert issue_reason(peers=[succeeded])
    assert issue_reason(peers=[issue_run(id=21, conclusion="skipped")]) is None


def issue_harness(monkeypatch, rows, fresh=(), item=None):
    writes = []

    def runs(repo, workflow, since, until):
        assert workflow == "claude-issue-triage.yml"
        return list(fresh if since == NOW else rows)

    def read(path):
        if "/actions/runs/" in path:
            return next(r for r in rows if path.endswith(f"/{r['id']}"))
        assert "/issues/" in path
        return item or issue()

    monkeypatch.setattr(retry, "query_runs", runs)
    monkeypatch.setattr(retry, "api", read)
    monkeypatch.setattr(
        retry, "gh", lambda *args, **kwargs: writes.append((args, kwargs))
    )
    return writes


def test_issue_sweep_reruns_latest_failure_once(monkeypatch):
    old = issue_run(id=10, created_at=(NOW - timedelta(days=1)).isoformat())
    writes = issue_harness(monkeypatch, [old, issue_run()])
    rows, errors = retry.sweep_issues("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert writes == [
        (("run", "rerun", "20", "--failed", "--repo", "owner/repo"), {"write": True})
    ]
    assert rows == ["Issue #9, run 20: retried failed jobs (attempt 2)."]


@pytest.mark.parametrize("kwargs", [{}, {"dry_run": False, "limit": 0}])
def test_issue_sweep_dry_run_and_zero_budget_never_write(monkeypatch, kwargs):
    writes = issue_harness(monkeypatch, [issue_run()])
    retry.sweep_issues("owner/repo", NOW, **kwargs)
    assert not writes


def test_issue_sweep_budget_defers_the_rest(monkeypatch):
    rows = [issue_run(id=20 + n, display_title=f"Triage issue #{n}") for n in (1, 2, 3)]
    writes = issue_harness(monkeypatch, rows)
    report, _ = retry.sweep_issues("owner/repo", NOW, limit=2, dry_run=False)
    assert len(writes) == 2
    assert sum("retry budget reached" in row for row in report) == 1


def test_issue_sweep_leaves_closed_issue_and_new_dispatch_alone(monkeypatch):
    writes = issue_harness(monkeypatch, [issue_run()], item=issue(state="closed"))
    retry.sweep_issues("owner/repo", NOW, dry_run=False)
    assert not writes
    dispatched = issue_run(
        id=40, event="workflow_dispatch", status="in_progress", conclusion=None
    )
    writes = issue_harness(monkeypatch, [issue_run()], fresh=[dispatched])
    retry.sweep_issues("owner/repo", NOW, dry_run=False)
    assert not writes


def test_issue_sweep_counts_unnamed_failures_on_one_line(monkeypatch):
    legacy = [issue_run(id=n, display_title=f"Some issue title {n}") for n in (20, 21, 22)]
    writes = issue_harness(monkeypatch, legacy)
    rows, errors = retry.sweep_issues("owner/repo", NOW, dry_run=False)
    assert not writes and errors == 0
    assert sum("not retried: 3." in row for row in rows) == 1


def test_issue_sweep_read_failure_warns_and_write_failure_errors(monkeypatch):
    def fail(*args, **kwargs):
        raise subprocess.CalledProcessError(1, ["gh"], stderr="gh: HTTP 502")

    issue_harness(monkeypatch, [issue_run()])
    monkeypatch.setattr(retry, "gh", fail)
    rows, errors = retry.sweep_issues("owner/repo", NOW, dry_run=False)
    assert errors == 1 and "error (CalledProcessError" in rows[0]
    monkeypatch.setattr(retry, "api", fail)
    rows, errors = retry.sweep_issues("owner/repo", NOW, dry_run=False)
    assert errors == 0
    assert [retry.row_group(row) for row in rows] == ["Warnings"]


def test_specific_pr_skips_issues_and_issue_errors_fail_the_job(monkeypatch):
    calls = []
    monkeypatch.setattr(retry, "sweep", lambda *args: ([], 0))
    monkeypatch.setattr(
        retry, "sweep_issues", lambda *args: calls.append(args) or (["x: error (E)"], 1)
    )
    assert retry.main(["--repo", "o/r", "--specific-pr", "7"]) == 0
    assert not calls
    assert retry.main(["--repo", "o/r"]) == 1
    assert len(calls) == 1


def test_triage_workflow_sets_the_run_name_and_dispatch_input_the_sweep_needs():
    path = ROOT / ".github/workflows" / retry.ISSUE_WORKFLOW
    config = yaml.safe_load(path.read_text())
    assert config["run-name"].startswith(f"{retry.ISSUE_RUN_NAME} #${{{{")
    # PyYAML reads the bare `on:` key as True.
    assert config[True]["workflow_dispatch"]["inputs"]["issue_number"]["required"] is True
