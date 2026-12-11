"""Tests for shadowing upstream issue trackers (issues/<tracker>/)."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from ai_gene_review.cli import app
from ai_gene_review.shadow_issues.guard import find_notification_hazards
from ai_gene_review.shadow_issues.store import (
    TrackerConfig,
    iter_issue_folders,
    load_issue,
    queue_for,
    read_thread,
    render_thread,
    store_issue,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
HOOK = REPO_ROOT / ".claude" / "hooks" / "upstream_notification_hook.py"
GUARD = REPO_ROOT / "src" / "ai_gene_review" / "shadow_issues" / "guard.py"
AT = "@"  # kept out of literals so this file never reads as a mention


def make_issue(
    number=101,
    body="IPR001806 maps to GTPase activity",
    state="open",
    labels=("InterPro mapping",),
):
    """An issue as the GitHub REST API returns it (fields the store reads)."""
    return {
        "number": number,
        "html_url": f"https://github.com/example/tracker/issues/{number}",
        "title": "InterPro2GO issue: IPR001806 Small GTPase",
        "state": state,
        "state_reason": "completed" if state == "closed" else None,
        "labels": [{"name": name} for name in labels],
        "user": {"login": "curator1"},
        "created_at": "2025-03-01T10:00:00Z",
        "updated_at": "2025-03-05T10:00:00Z",
        "closed_at": "2025-03-05T10:00:00Z" if state == "closed" else None,
        "body": body,
    }


def comment(cid, body, created, updated=None):
    return {
        "event": "commented",
        "id": cid,
        "user": {"login": "curator2"},
        "created_at": created,
        "updated_at": updated or created,
        "body": body,
    }


@pytest.fixture
def tracker_dir(tmp_path):
    folder = tmp_path / "issues" / "example"
    folder.mkdir(parents=True)
    (folder / "tracker.yaml").write_text(
        yaml.safe_dump(
            {
                "repo": "example/tracker",
                "backfill_since": "2024-11-10",
                "prospective_since": "2026-11-10",
                "label_kinds": {"InterPro mapping": "MAPPING_RULE"},
            }
        )
    )
    return folder


@pytest.fixture
def config(tracker_dir):
    return TrackerConfig.load(tracker_dir)


def test_store_creates_stub_and_is_idempotent(config, tracker_dir):
    timeline = [comment(1, "Removed from IPR001806.", "2025-03-04T10:00:00Z")]
    assert store_issue(config, tracker_dir, make_issue(), timeline) == (2, True, 0)
    issue = yaml.safe_load((tracker_dir / "101" / "issue.yaml").read_text())
    assert issue["study"] == "RETROSPECTIVE"
    # Backfilled labels are post-resolution, so a retrospective stub gets no hint.
    assert issue["triage"] == {"status": "UNTRIAGED"}

    # A re-sync with nothing new appends nothing and leaves curated edits alone.
    issue["triage"] = {"status": "TRIAGED", "kind": "MAPPING_RULE", "in_scope": True}
    (tracker_dir / "101" / "issue.yaml").write_text(yaml.safe_dump(issue))
    later = {**make_issue(), "updated_at": "2025-04-01T00:00:00Z"}
    assert store_issue(config, tracker_dir, later, timeline) == (0, False, 0)
    assert (
        yaml.safe_load((tracker_dir / "101" / "issue.yaml").read_text())["triage"][
            "status"
        ]
        == "TRIAGED"
    )


def test_prospective_stub_gets_label_hint(config, tracker_dir):
    new = {**make_issue(number=202), "created_at": "2026-11-12T00:00:00Z"}
    store_issue(config, tracker_dir, new, [])
    issue = yaml.safe_load((tracker_dir / "202" / "issue.yaml").read_text())
    assert issue["study"] == "PROSPECTIVE"
    assert issue["triage"] == {"status": "UNTRIAGED", "suggested_kind": "MAPPING_RULE"}


def test_incomplete_timeline_items_are_skipped_not_fatal(config, tracker_dir):
    """One odd item (e.g. a cross-reference from a deleted repo) must not wedge the sync."""
    timeline = [
        comment(1, "kept", "2025-03-02T00:00:00Z"),
        {
            "event": "cross-referenced",
            "created_at": "2025-03-03T00:00:00Z",
            "source": {"issue": {"number": 9, "title": "gone"}},
        },
        {"event": "labeled", "id": 5, "created_at": "2025-03-03T00:00:00Z"},
        {"event": "subscribed", "id": 6, "created_at": "2025-03-03T00:00:00Z"},
    ]
    result = store_issue(config, tracker_dir, make_issue(), timeline)
    assert (result.appended, result.skipped) == (2, 2)
    bodies = [r.get("body") for r in read_thread(tracker_dir / "101" / "thread.jsonl")]
    assert "kept" in bodies


def test_edits_are_appended_as_new_versions(config, tracker_dir):
    store_issue(
        config, tracker_dir, make_issue(), [comment(1, "draft", "2025-03-02T00:00:00Z")]
    )
    edited = [
        comment(1, "final", "2025-03-02T00:00:00Z", updated="2025-03-03T00:00:00Z")
    ]
    # Closing an issue bumps its updated_at, as GitHub does.
    closed = {**make_issue(state="closed"), "updated_at": "2025-03-06T00:00:00Z"}
    store_issue(config, tracker_dir, closed, edited)
    records = read_thread(tracker_dir / "101" / "thread.jsonl")
    assert [r["body"] for r in records if r["type"] == "comment"] == ["draft", "final"]
    assert [r["state"] for r in records if r["type"] == "issue"] == ["open", "closed"]
    source, _ = load_issue(tracker_dir / "101")
    assert source["state"] == "closed" and source["comment_count"] == 1


def test_thread_survives_unicode_line_separators(config, tracker_dir):
    store_issue(config, tracker_dir, make_issue(body="line one\u2028line two"), [])
    store_issue(
        config,
        tracker_dir,
        {**make_issue(body="x"), "updated_at": "2025-04-01T00:00:00Z"},
        [],
    )
    assert [r["body"] for r in read_thread(tracker_dir / "101" / "thread.jsonl")] == [
        "line one\u2028line two",
        "x",
    ]


def test_snapshot_hides_later_comments_and_edits(config, tracker_dir):
    store_issue(
        config, tracker_dir, make_issue(), [comment(1, "draft", "2025-03-02T00:00:00Z")]
    )
    store_issue(
        config,
        tracker_dir,
        make_issue(),
        [
            comment(1, "final", "2025-03-02T00:00:00Z", updated="2025-03-03T00:00:00Z"),
            comment(2, "fixed in release 111", "2025-03-04T00:00:00Z"),
        ],
    )
    from ai_gene_review.shadow_issues.store import parse_time

    records = read_thread(tracker_dir / "101" / "thread.jsonl")
    snapshot = render_thread(records, as_of=parse_time("2025-03-02T12:00:00Z"))
    assert (
        "draft" in snapshot
        and "final" not in snapshot
        and "release 111" not in snapshot
    )
    blind = render_thread(records, opening_only=True)
    assert "IPR001806" in blind and "draft" not in blind and "final" not in blind
    # Labels can encode the curators' disposition, so the blind view omits them.
    assert "InterPro mapping" not in blind and "labels" not in blind


@pytest.mark.parametrize(
    "triage,shadow,state,ratings,expected",
    [
        (
            {"status": "UNTRIAGED"},
            {"status": "NOT_STARTED"},
            "open",
            {},
            "untriaged",
        ),
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "NOT_STARTED"},
            "open",
            {},
            "needs_shadow",
        ),
        (
            {"status": "TRIAGED", "in_scope": False},
            {"status": "NOT_STARTED"},
            "open",
            {},
            None,
        ),
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "IN_PROGRESS"},
            "closed",
            {},
            "in_progress",
        ),
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "DONE"},
            "open",
            {},
            None,
        ),
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "DONE"},
            "closed",
            {},
            "needs_rating",
        ),
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "DONE"},
            "closed",
            {"rating.yaml": "AGREE"},
            "needs_second_rating",
        ),
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "DONE"},
            "closed",
            {"rating.yaml": "AGREE", "rating-second.yaml": "AGREE"},
            None,
        ),
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "DONE"},
            "closed",
            {"rating.yaml": "PENDING_RELEASE", "rating-second.yaml": "AGREE"},
            "pending_release",
        ),
        # An adjudication to PENDING_RELEASE counts, not the raw score.
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "DONE"},
            "closed",
            {
                "rating.yaml": ("PARTIAL", "PENDING_RELEASE"),
                "rating-second.yaml": "AGREE",
            },
            "pending_release",
        ),
        # Only a second rating: still waiting for the primary one.
        (
            {"status": "TRIAGED", "in_scope": True},
            {"status": "DONE"},
            "closed",
            {"rating-second.yaml": "AGREE"},
            "needs_rating",
        ),
    ],
)
def test_queue_for(tmp_path, triage, shadow, state, ratings, expected):
    for name, downstream in ratings.items():
        rating = {"downstream": downstream}
        if isinstance(downstream, tuple):
            score, ruling = downstream
            rating = {
                "downstream": score,
                "adjudications": [
                    {
                        "dimension": "downstream",
                        "rater_value": score,
                        "adjudicated_value": ruling,
                    }
                ],
            }
        (tmp_path / name).write_text(yaml.safe_dump(rating))
    assert (
        queue_for(tmp_path, {"state": state}, {"triage": triage, "shadow": shadow})
        == expected
    )


@pytest.mark.parametrize(
    "text,kinds",
    [
        ("Shadows issues/go-annotation/6606", []),
        ("go-annotation 6606, see #12", []),
        ("Addresses geneontology/go-annotation#6606", ["shorthand_reference"]),
        (
            "see https://github.com/geneontology/go-ontology/issues/32321",
            ["url_reference"],
        ),
        ("see https://github.com/ai4curation/ai-gene-review/pull/1", []),
        (f"thanks {AT}ValWood", ["mention"]),
        (f"cc {AT}cmungall", []),
        # Our own GitHub App handles cannot notify an upstream curator.
        (f"{AT}ai4c-agent please re-review", []),
        (f"{AT}ai4c-reviewer approved", []),
        (f"{AT}ai4c-agentx please", ["mention"]),
        (f"`{AT}decorator` and ```\n{AT}code\n```", []),
        ("Co-Authored-By: Claude <noreply@anthropic.com>", []),
    ],
)
def test_guard(text, kinds):
    assert [h.kind for h in find_notification_hazards(text)] == kinds


def test_guard_script_keeps_markdown_headings_but_drops_commit_comments(tmp_path):
    body = tmp_path / "body.md"
    body.write_text("# Summary\n\n## geneontology/go-annotation#1\n")
    assert (
        subprocess.run(
            [sys.executable, str(GUARD), str(body)], capture_output=True
        ).returncode
        == 3
    )
    message = tmp_path / "COMMIT_EDITMSG"
    message.write_text("Title\n# geneontology/go-annotation#1 (git template comment)\n")
    run = subprocess.run(
        [sys.executable, str(GUARD), "--commit-msg", str(message)], capture_output=True
    )
    assert run.returncode == 0


def test_guard_script_jsonl_reports_each_offending_url(tmp_path):
    """The scheduled comment sweep feeds the guard one posted item per line."""
    items = tmp_path / "items.jsonl"
    items.write_text(
        "\n".join(
            json.dumps(item)
            for item in [
                {"url": "https://example.org/c1", "body": "ok, see #12"},
                {"url": "https://example.org/c2", "body": f"thanks {AT}ValWood"},
                {"url": "https://example.org/c3", "body": None},
                {
                    "url": "https://example.org/c4",
                    "body": "geneontology/go-annotation#1",
                },
            ]
        )
        + "\n"
    )
    run = subprocess.run(
        [sys.executable, str(GUARD), "--jsonl", str(items)],
        capture_output=True,
        text=True,
    )
    assert run.returncode == 3
    reported = [line.split(": ")[0] for line in run.stderr.splitlines()[:-1]]
    assert reported == ["https://example.org/c2", "https://example.org/c4"]
    # Only url and kind are reported, never the offending text itself.
    assert "go-annotation#" not in run.stderr
    assert "ValWood" not in run.stderr
    clean = tmp_path / "clean.jsonl"
    clean.write_text(json.dumps({"url": "u", "body": "fine"}) + "\n")
    assert (
        subprocess.run(
            [sys.executable, str(GUARD), "--jsonl", str(clean)], capture_output=True
        ).returncode
        == 0
    )


def test_guard_script_jsonl_skips_malformed_lines_without_failing(tmp_path):
    """A collection fault is reported but does not turn the sweep red."""
    items = tmp_path / "items.jsonl"
    items.write_text(
        "not json\n"
        + json.dumps({"body": "no url here"})
        + "\n"
        + json.dumps({"url": "https://example.org/ok", "body": "fine"})
        + "\n"
    )
    run = subprocess.run(
        [sys.executable, str(GUARD), "--jsonl", str(items)],
        capture_output=True,
        text=True,
    )
    assert run.returncode == 0
    assert "skipped line 1: not valid JSON" in run.stdout
    assert "skipped line 2: no url" in run.stdout
    assert run.stdout.startswith("::warning::")


@pytest.mark.parametrize(
    "content,returncode",
    [
        ("", 0),  # a quiet hour: nothing posted, nothing to check
        ("\n", 0),
        ("not json\n" + json.dumps({"html_url": "u", "body": "x"}) + "\n", 2),
    ],
)
def test_guard_script_jsonl_fails_when_nothing_could_be_checked(
    tmp_path, content, returncode
):
    """A collection whose every item is unreadable must not read as clean."""
    items = tmp_path / "items.jsonl"
    items.write_text(content)
    run = subprocess.run(
        [sys.executable, str(GUARD), "--jsonl", str(items)],
        capture_output=True,
        text=True,
    )
    assert run.returncode == returncode
    if returncode:
        assert "nothing was checked" in run.stderr


def test_comment_sweep_workflow_matches_guard_jsonl_contract():
    """The sweep's jq item shape and flag must match what guard.py reads."""
    from ai_gene_review.shadow_issues import guard

    workflow = yaml.safe_load(
        (REPO_ROOT / ".github/workflows/upstream-notification-guard.yml").read_text()
    )
    steps = workflow["jobs"]["comment-sweep"]["steps"]
    scripts = "\n".join(step.get("run", "") for step in steps)
    item_shape = (
        f'{{{guard.ITEM_URL_KEY}: .html_url, {guard.ITEM_BODY_KEY}: (.body // "")}}'
        " | tojson"
    )
    assert f"ITEM='{item_shape}'" in scripts
    assert f"shadow_issues/guard.py {guard.JSONL_FLAG} items.jsonl" in scripts
    # Only EXIT_HAZARD is reported as a leak, and only EXIT_NOTHING_CHECKED as a
    # broken collection; anything else (a crash) is neither.
    assert f'[ "$rc" -eq {guard.EXIT_HAZARD} ]' in scripts
    assert f'[ "$rc" -eq {guard.EXIT_NOTHING_CHECKED} ]' in scripts
    assert 1 not in (guard.EXIT_HAZARD, guard.EXIT_NOTHING_CHECKED)


@pytest.mark.parametrize(
    "command,blocked",
    [
        ('git commit -m "Shadow go-annotation 6606"', False),
        ('git commit -m "Addresses geneontology/go-annotation#6606"', True),
        (f'gh pr create --title t --body "thanks {AT}ValWood"', True),
        ("gh issue view 6606 -R geneontology/go-annotation", False),
        ("grep -r geneontology/go-annotation#1 .", False),
        (
            "gh api repos/x/y/issues/1/comments --field body='geneontology/go-annotation#1'",
            True,
        ),
        (
            "gh api repos/x/y/issues/1/comments --raw-field=body='geneontology/go-annotation#1'",
            True,
        ),
    ],
)
def test_bash_hook(command, blocked):
    payload = json.dumps({"tool_input": {"command": command}, "cwd": str(REPO_ROOT)})
    run = subprocess.run(
        [sys.executable, str(HOOK)], input=payload, capture_output=True, text=True
    )
    assert run.returncode == (2 if blocked else 0)


@pytest.mark.parametrize(
    "tool,tool_input,blocked",
    [
        (
            "mcp__github__add_issue_comment",
            {"body": "Shadows geneontology/go-annotation#6596"},
            True,
        ),
        (
            "mcp__github_comment__update_claude_comment",
            {"body": f"done, thanks {AT}ValWood"},
            True,
        ),
        (
            "mcp__github__create_pull_request",
            {"title": "t", "body": "Shadows issues/go-annotation/6596"},
            False,
        ),
        ("Read", {"file_path": "issues/go-annotation/6596/thread.jsonl"}, False),
    ],
)
def test_hook_checks_github_mcp_tools(tool, tool_input, blocked):
    payload = json.dumps({"tool_name": tool, "tool_input": tool_input, "cwd": "."})
    run = subprocess.run(
        [sys.executable, str(HOOK)], input=payload, capture_output=True, text=True
    )
    assert run.returncode == (2 if blocked else 0)


def test_hook_reads_gh_api_input_file(tmp_path):
    payload_file = tmp_path / "payload.json"
    payload_file.write_text('{"body": "see geneontology/go-annotation#1"}')
    payload = json.dumps(
        {
            "tool_input": {
                "command": f"gh api repos/x/y/issues/1/comments --input {payload_file}"
            },
            "cwd": str(tmp_path),
        }
    )
    run = subprocess.run(
        [sys.executable, str(HOOK)], input=payload, capture_output=True, text=True
    )
    assert run.returncode == 2


def test_bash_hook_reads_body_file(tmp_path):
    body = tmp_path / "body.md"
    body.write_text("Fixes https://github.com/geneontology/go-annotation/issues/1\n")
    payload = json.dumps(
        {
            "tool_input": {"command": f"gh pr create --title t --body-file {body}"},
            "cwd": str(tmp_path),
        }
    )
    run = subprocess.run(
        [sys.executable, str(HOOK)], input=payload, capture_output=True, text=True
    )
    assert run.returncode == 2


def test_cli_validate_show_outstanding(config, tracker_dir):
    store_issue(
        config, tracker_dir, make_issue(), [comment(1, "fixed", "2025-03-04T10:00:00Z")]
    )
    root = str(tracker_dir.parent)
    runner = CliRunner()

    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 0, result.output

    result = runner.invoke(
        app,
        [
            "shadow-issues",
            "show",
            "101",
            "--tracker",
            "example",
            "--root",
            root,
            "--opening-only",
        ],
    )
    assert (
        result.exit_code == 0
        and "IPR001806" in result.output
        and "fixed" not in result.output
    )

    result = runner.invoke(
        app, ["shadow-issues", "outstanding", "example", "--root", root]
    )
    assert result.exit_code == 0 and "## untriaged: 1" in result.output

    self_rating = tracker_dir / "101" / "self-rating.yaml"
    self_rating.write_text(
        "tracker: example\nnumber: 101\nworker: w\nconfidence: VERY_HIGH\n"
    )
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 1 and "VERY_HIGH" in result.output
    self_rating.write_text(
        "tracker: example\nnumber: 101\nworker: w\nconfidence: HIGH\n"
    )
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 0, result.output

    issue_yaml = tracker_dir / "101" / "issue.yaml"
    issue_yaml.write_text(issue_yaml.read_text().replace("NOT_STARTED", "FINISHED"))
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 1


def _commit(repo, path, message):
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(message, encoding="utf-8")
    subprocess.run(["git", "add", path], cwd=repo, check=True)
    # The message goes through a UTF-8 file, not argv, whose encoding follows the locale.
    message_file = repo / ".git" / "TEST_COMMIT_MSG"
    message_file.write_text(message, encoding="utf-8")
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.org",
            "-c",
            "i18n.commitEncoding=UTF-8",
            "commit",
            "-q",
            "-F",
            str(message_file),
        ],
        cwd=repo,
        check=True,
    )


def test_prior_work_finds_mandated_forms_and_skips_own_records(tmp_path):
    from ai_gene_review.shadow_issues.prior_work import commits_naming_issues

    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    _commit(tmp_path, "genes/a.yaml", "Fix annotation (issues/go-annotation/7001)")
    _commit(tmp_path, "genes/b.yaml", "Review gene, cf. go-annotation 7003")
    _commit(
        tmp_path,
        "issues/go-annotation/7002/issue.yaml",
        "Shadow go-annotation 7002: the shadow work itself",
    )
    found = commits_naming_issues(tmp_path, "go-annotation")
    assert sorted(found) == [7001, 7003]


RATING = {
    "tracker": "example",
    "number": 101,
    "rater": "shadow-issues-rater",
    "rater_model": "claude-sonnet-5",
    "rater_run": "https://github.com/ai4curation/ai-gene-review/actions/runs/1",
    "independence": "DIFFERENT_MODEL",
    "rated_at": "2026-11-11T00:00:00Z",
    "self_rating_seen": "NEVER",
    "outcome": "CONCORDANT",
    "triage": "AGREE",
    "downstream": "PENDING_RELEASE",
    "summary": "Same fix.",
}


@pytest.mark.parametrize(
    "change,error",
    [
        ({"self_rating_seen": False}, "self_rating_seen"),
        ({"independence": "SELF_DECLARED"}, "SELF_DECLARED"),
        ({"report_url": "ftp://example.org/x"}, "report_url"),
    ],
)
def test_rating_fields_are_checked(config, tracker_dir, change, error):
    store_issue(config, tracker_dir, make_issue(), [])
    (tracker_dir / "101" / "report.md").write_text("# report\n")
    (tracker_dir / "101" / "rating.yaml").write_text(
        yaml.safe_dump({**RATING, **change})
    )
    result = CliRunner().invoke(
        app, ["shadow-issues", "validate", "example", "--root", str(tracker_dir.parent)]
    )
    assert result.exit_code == 1 and error in result.output


def test_rating_needs_report_and_is_tabulated(config, tracker_dir):
    store_issue(config, tracker_dir, make_issue(), [])
    (tracker_dir / "101" / "rating.yaml").write_text(yaml.safe_dump(RATING))
    root = str(tracker_dir.parent)
    runner = CliRunner()
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 1 and "no report.md" in result.output

    (tracker_dir / "101" / "report.md").write_text("# report\n")
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 0, result.output

    result = runner.invoke(app, ["shadow-issues", "ratings", "example", "--root", root])
    assert "| example 101 |" in result.output and "DIFFERENT_MODEL" in result.output

    # A second rating is kept beside the primary one and needs its own report.
    second = {**RATING, "independence": "SAME_MODEL_SEPARATE_RUN", "outcome": "PARTIAL"}
    (tracker_dir / "101" / "rating-same-model.yaml").write_text(yaml.safe_dump(second))
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 1 and "no report-same-model.md" in result.output
    (tracker_dir / "101" / "report-same-model.md").write_text("# second\n")
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 0, result.output
    result = runner.invoke(app, ["shadow-issues", "ratings", "example", "--root", root])
    assert (
        "rating-same-model" in result.output
        and "SAME_MODEL_SEPARATE_RUN" in result.output
    )


def test_adjudication_is_shown_and_checked(config, tracker_dir):
    store_issue(config, tracker_dir, make_issue(), [])
    (tracker_dir / "101" / "report.md").write_text("# report\n")
    ruling = {
        "dimension": "downstream",
        "rater_value": "PARTIAL",
        "adjudicated_value": "PENDING_RELEASE",
        "by": "coordinator",
        "at": "2026-11-11T00:00:00Z",
        "reason": "Nothing released yet.",
    }
    rating_path = tracker_dir / "101" / "rating.yaml"
    root = str(tracker_dir.parent)
    runner = CliRunner()
    scored = {**RATING, "downstream": "PARTIAL"}
    rating_path.write_text(yaml.safe_dump({**scored, "adjudications": [ruling]}))
    result = runner.invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 0, result.output
    result = runner.invoke(app, ["shadow-issues", "ratings", "example", "--root", root])
    assert "PARTIAL → PENDING_RELEASE*" in result.output

    for change, error in [
        ({"dimension": "vibes"}, "vibes"),
        # rater_value must restate the score it disputes.
        ({"rater_value": "AGREE"}, "rater_value AGREE but the rating has PARTIAL"),
        # Both values must be values of the dimension's own enum.
        ({"adjudicated_value": "SUBSTANTIAL"}, "SUBSTANTIAL is not a downstream value"),
        (
            {"dimension": "harm", "rater_value": "NONE", "adjudicated_value": "AGREE"},
            "AGREE is not a harm value",
        ),
    ]:
        rating_path.write_text(
            yaml.safe_dump(
                {**scored, "harm": "NONE", "adjudications": [{**ruling, **change}]}
            )
        )
        result = runner.invoke(
            app, ["shadow-issues", "validate", "example", "--root", root]
        )
        assert result.exit_code == 1 and error in result.output, (change, result.output)


def test_pending_release_is_only_a_downstream_value(config, tracker_dir):
    store_issue(config, tracker_dir, make_issue(), [])
    (tracker_dir / "101" / "report.md").write_text("# report\n")
    (tracker_dir / "101" / "rating.yaml").write_text(
        yaml.safe_dump({**RATING, "actions": "PENDING_RELEASE"})
    )
    result = CliRunner().invoke(
        app, ["shadow-issues", "validate", "example", "--root", str(tracker_dir.parent)]
    )
    assert result.exit_code == 1 and "PENDING_RELEASE" in result.output


@pytest.mark.parametrize(
    "evidence,error",
    [
        ({"kind": "THREAD", "ref": "comment:1"}, None),
        (
            {
                "kind": "GOA_DIFF",
                "ref": "QuickGO",
                "checked_at": "2026-11-11T00:00:00Z",
                "source_release": "GO 2026-08-05",
                "source_release_date": "2026-08-05",
            },
            None,
        ),
        (
            {
                "kind": "GOA_DIFF",
                "ref": "QuickGO",
                "checked_at": "2026-11-11T00:00:00Z",
                "source_release": "GO 2026-08-05",
            },
            "needs source_release_date",
        ),
        (
            {
                "kind": "GOA_DIFF",
                "ref": "QuickGO",
                "checked_at": "2026-11-11T00:00:00Z",
                "source_release_date": "2026-08-05",
            },
            "needs source_release",
        ),
        (
            {
                "kind": "MAPPING_RELEASE",
                "ref": "PAINT",
                "source_release_date": "2026-08-28",
            },
            "needs checked_at",
        ),
    ],
)
def test_downstream_evidence_names_its_release(config, tracker_dir, evidence, error):
    """A downstream check is only meaningful with the release it looked at."""
    store_issue(config, tracker_dir, make_issue(), [])
    path = tracker_dir / "101" / "issue.yaml"
    issue = yaml.safe_load(path.read_text())
    issue["resolution"] = {
        "status": "RESOLVED",
        "summary": "fixed",
        "evidence": [evidence],
    }
    path.write_text(yaml.safe_dump(issue))
    result = CliRunner().invoke(
        app, ["shadow-issues", "validate", "example", "--root", str(tracker_dir.parent)]
    )
    if error is None:
        assert result.exit_code == 0, result.output
    else:
        assert result.exit_code == 1 and error in result.output, result.output


def test_agreement_compares_raters(config, tracker_dir):
    """Inter-rater agreement is counted per dimension over issues rated twice."""
    store_issue(config, tracker_dir, make_issue(), [])
    folder = tracker_dir / "101"
    for name, extra in [
        ("rating", {"actions": "AGREE"}),
        ("rating-second", {"actions": "PARTIAL", "outcome": "PARTIAL"}),
    ]:
        (folder / f"{name}.yaml").write_text(yaml.safe_dump({**RATING, **extra}))
        (folder / f"{name.replace('rating', 'report')}.md").write_text("# r\n")
    result = CliRunner().invoke(
        app,
        ["shadow-issues", "agreement", "example", "--root", str(tracker_dir.parent)],
    )
    assert result.exit_code == 0, result.output
    assert "issues rated twice or more: 1" in result.output
    assert "| outcome | 1 | 0 | 0% |" in result.output
    assert "| triage | 1 | 1 | 100% |" in result.output
    assert "| actions | 1 | 0 | 0% |" in result.output
    # A dimension neither rater scored is not counted.
    assert "| harm | 0 | 0 | - |" in result.output
    assert "raw agreement" in result.output


def test_ratings_links_resolve_outside_the_projects_folder(config, tracker_dir):
    store_issue(config, tracker_dir, make_issue(), [])
    (tracker_dir / "101" / "rating.yaml").write_text(yaml.safe_dump(RATING))
    (tracker_dir / "101" / "report.md").write_text("# r\n")
    root = str(tracker_dir.parent)
    result = CliRunner().invoke(
        app, ["shadow-issues", "ratings", "example", "--root", root]
    )
    assert (
        "(https://github.com/ai4curation/ai-gene-review/blob/main/issues/example/101/report.md)"
        in result.output
    )
    result = CliRunner().invoke(
        app,
        [
            "shadow-issues",
            "ratings",
            "example",
            "--root",
            root,
            "--link-base",
            "../issues",
        ],
    )
    assert "(../issues/example/101/report.md)" in result.output


@pytest.mark.parametrize(
    "name,expected",
    [
        ("rating.yaml", "report.md"),
        ("rating-same-model.yaml", "report-same-model.md"),
        # Only the leading "rating" is the role; a label containing it is kept.
        ("rating-rerating.yaml", "report-rerating.md"),
    ],
)
def test_report_for(name, expected):
    from ai_gene_review.shadow_issues.store import report_for

    assert report_for(Path("x") / name).name == expected


def test_report_for_rejects_other_files():
    from ai_gene_review.shadow_issues.store import report_for

    with pytest.raises(ValueError):
        report_for(Path("x/self-rating.yaml"))


def test_paint_diff(tmp_path):
    """paint-diff lists node annotations added, removed or changed between two slices."""
    header = "family\tnode\tgo_id\taspect\tevidence\tnegated\tseeds\ttaxon\tdate\n"
    old = tmp_path / "old.tsv"
    new = tmp_path / "new.tsv"
    old.write_text(
        header
        + "PTHR1\tPTN1\tGO:0004776\tF\tIBD\tfalse\tUniProtKB:A\ttaxon:\t20260528\n"
        + "PTHR1\tPTN1\tGO:0004775\tF\tIBD\tfalse\tUniProtKB:A\ttaxon:\t20260528\n"
        + "PTHR1\tPTN2\tGO:0006099\tP\tIBD\tfalse\tUniProtKB:A\ttaxon:\t20260528\n"
    )
    new.write_text(
        header
        + "PTHR1\tPTN1\tGO:0004775\tF\tIBD\tfalse\tUniProtKB:A|UniProtKB:B\ttaxon:\t20261002\n"
        + "PTHR1\tPTN2\tGO:0006099\tP\tIBD\tfalse\tUniProtKB:A\ttaxon:\t20260528\n"
        + "PTHR1\tPTN3\tGO:0004776\tF\tIKR\ttrue\tUniProtKB:C\ttaxon:\t20261002\n"
    )
    result = CliRunner().invoke(
        app, ["shadow-issues", "paint-diff", str(old), str(new)]
    )
    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert "removed\tPTN1\tGO:0004776\tIBD\t\t20260528" in lines
    assert "added\tPTN3\tGO:0004776\tIKR\tNOT\t20261002" in lines
    assert (
        "changed\tPTN1\tGO:0004775\tIBD\t\tseeds +UniProtKB:B\tdate 20260528 -> 20261002"
        in lines
    )
    assert not any("PTN2" in line for line in lines)

    result = CliRunner().invoke(
        app, ["shadow-issues", "paint-diff", str(old), str(new), "--go", "GO:0004775"]
    )
    assert [line.split("\t")[0] for line in result.output.splitlines()] == ["changed"]


def test_paint_diff_shows_every_changed_column(tmp_path):
    """A change outside date and seeds is still shown, not an empty 'changed' line."""
    header = "family\tnode\tgo_id\taspect\tevidence\tnegated\tseeds\ttaxon\tdate\n"
    old, new = tmp_path / "old.tsv", tmp_path / "new.tsv"
    old.write_text(
        header + "PTHR1\tPTN1\tGO:1\tF\tIBD\tfalse\tUniProtKB:A\ttaxon:\t20260528\n"
    )
    new.write_text(
        header + "PTHR1\tPTN1\tGO:1\tF\tIBD\tfalse\tUniProtKB:A\ttaxon:9606\t20260528\n"
    )
    result = CliRunner().invoke(
        app, ["shadow-issues", "paint-diff", str(old), str(new)]
    )
    assert result.output.splitlines() == [
        "changed\tPTN1\tGO:1\tIBD\t\ttaxon taxon: -> taxon:9606"
    ]

    # A format change is reported once, and rows are compared on shared columns.
    new.write_text(
        "family\tnode\tgo_id\taspect\tevidence\tnegated\tseeds\tdate\n"
        "PTHR1\tPTN1\tGO:1\tF\tIBD\tfalse\tUniProtKB:A\t20260528\n"
        "PTHR1\tPTN2\tGO:1\tF\tIBD\tfalse\tUniProtKB:A\t20261002\n"
    )
    old.write_text(
        header
        + "PTHR1\tPTN1\tGO:1\tF\tIBD\tfalse\tUniProtKB:A\ttaxon:\t20260528\n"
        + "PTHR1\tPTN2\tGO:1\tF\tIBD\tfalse\tUniProtKB:A\ttaxon:\t20260528\n"
    )
    result = CliRunner().invoke(
        app, ["shadow-issues", "paint-diff", str(old), str(new)]
    )
    assert result.output.splitlines() == [
        "header\t-taxon",
        "changed\tPTN2\tGO:1\tIBD\t\tdate 20260528 -> 20261002",
    ]


def test_paint_diff_rejects_a_file_that_is_not_a_slice(tmp_path):
    from ai_gene_review.shadow_issues.cli import read_paint_slice

    path = tmp_path / "x.tsv"
    path.write_text("node\tgo_id\nPTN1\tGO:1\n")
    with pytest.raises(ValueError, match="no evidence, negated, date columns"):
        read_paint_slice(path)


def test_paint_diff_ignores_a_column_reorder(tmp_path):
    """Same columns in another order is not a format change worth a header line."""
    old, new = tmp_path / "old.tsv", tmp_path / "new.tsv"
    old.write_text("node\tgo_id\tevidence\tnegated\tdate\nPTN1\tGO:1\tIBD\tfalse\t1\n")
    new.write_text("date\tnode\tgo_id\tevidence\tnegated\n1\tPTN1\tGO:1\tIBD\tfalse\n")
    result = CliRunner().invoke(
        app, ["shadow-issues", "paint-diff", str(old), str(new)]
    )
    assert result.exit_code == 0 and result.output == "", result.output


@pytest.mark.parametrize("name", ["issue.yaml", "rating.yaml"])
def test_validate_and_ratings_survive_an_empty_file(config, tracker_dir, name):
    """An empty or half-written file is reported, not a traceback that stops the run."""
    store_issue(config, tracker_dir, make_issue(), [])
    (tracker_dir / "101" / "rating.yaml").write_text(yaml.safe_dump(RATING))
    (tracker_dir / "101" / "report.md").write_text("# r\n")
    (tracker_dir / "101" / name).write_text("")
    root = str(tracker_dir.parent)
    result = CliRunner().invoke(
        app, ["shadow-issues", "validate", "example", "--root", root]
    )
    assert result.exit_code == 1, result.output
    assert result.exception is None or isinstance(result.exception, SystemExit), (
        result.output
    )
    if name == "rating.yaml":
        # An empty second rating beside a full one reaches agreement's comparison.
        (tracker_dir / "101" / "rating.yaml").write_text(yaml.safe_dump(RATING))
        (tracker_dir / "101" / "rating-second.yaml").write_text("")
        (tracker_dir / "101" / "report-second.md").write_text("# r\n")
        ratings = CliRunner().invoke(
            app, ["shadow-issues", "ratings", "example", "--root", root]
        )
        assert ratings.exit_code == 0, ratings.output
        assert "| rating-second |" in ratings.output, ratings.output
        agreement = CliRunner().invoke(
            app, ["shadow-issues", "agreement", "example", "--root", root]
        )
        assert agreement.exit_code == 0, agreement.output
        assert "issues rated twice or more: 1" in agreement.output
        assert "| triage | 0 | 0 | - |" in agreement.output
    else:
        # The other commands read issue.yaml through load_issue, which names it.
        repo = tracker_dir.parent.parent
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        _commit(repo, "genes/a.yaml", "Unrelated change")
        for command in ("ratings", "outstanding", "stats", "backfill-prior-work"):
            result = CliRunner().invoke(
                app, ["shadow-issues", command, "example", "--root", root]
            )
            assert type(result.exception) is ValueError, result.output
            assert "issue.yaml is empty or not a mapping" in str(result.exception)


def test_backfill_prior_work_records_commits_naming_the_issue(config, tracker_dir):
    """backfill-prior-work writes a NAMES_ISSUE entry for a commit naming the issue,
    and a non-ASCII subject survives git log and write_yaml as UTF-8."""
    store_issue(config, tracker_dir, make_issue(), [])
    repo = tracker_dir.parent.parent
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    _commit(repo, "genes/a.yaml", "Fix café annotation (issues/example/101)")
    # A user's git config may ask for latin-1 log output; the reader must override it.
    # latin-1 can represent é, so git really re-encodes and the subject below is
    # mangled without the pin; a subject latin-1 cannot represent would be passed
    # through unchanged and would prove nothing.
    subprocess.run(
        ["git", "config", "i18n.logOutputEncoding", "latin1"], cwd=repo, check=True
    )
    root = str(tracker_dir.parent)
    result = CliRunner().invoke(
        app, ["shadow-issues", "backfill-prior-work", "example", "--root", root]
    )
    assert result.exit_code == 0, result.output
    issue = yaml.safe_load(
        (tracker_dir / "101" / "issue.yaml").read_text(encoding="utf-8")
    )
    sha = subprocess.run(
        ["git", "rev-parse", "--short=12", "HEAD"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert issue["prior_work"] == [
        {
            "relation": "NAMES_ISSUE",
            "commit": sha,
            "subject": "Fix café annotation (issues/example/101)",
        }
    ]


def test_backfill_prior_work_leaves_an_unnamed_issue_untouched(config, tracker_dir):
    """With no commit naming the issue, backfill-prior-work does not rewrite issue.yaml."""
    store_issue(config, tracker_dir, make_issue(), [])
    repo = tracker_dir.parent.parent
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    _commit(repo, "genes/a.yaml", "Unrelated change")
    path = tracker_dir / "101" / "issue.yaml"
    before = path.read_bytes()
    result = CliRunner().invoke(
        app,
        [
            "shadow-issues",
            "backfill-prior-work",
            "example",
            "--root",
            str(tracker_dir.parent),
        ],
    )
    assert result.exit_code == 0, result.output
    assert "prior_work updated on 0 issues" in result.output, result.output
    assert path.read_bytes() == before


@pytest.mark.parametrize(
    "content,message",
    [
        (b"summary: caf\xe9\n", "rating.yaml is not readable"),
        (b"- a list\n", "rating.yaml is not a mapping"),
    ],
)
@pytest.mark.parametrize("command", ["ratings", "agreement"])
def test_rating_readers_name_an_unreadable_rating(
    config, tracker_dir, command, content, message
):
    """A rating file that is not UTF-8, or not a mapping, fails naming it in every
    command that reads ratings."""
    store_issue(config, tracker_dir, make_issue(), [])
    folder = tracker_dir / "101"
    (folder / "rating.yaml").write_bytes(content)
    (folder / "report.md").write_text("# r\n")
    (folder / "rating-second.yaml").write_text(yaml.safe_dump(RATING))
    (folder / "report-second.md").write_text("# r\n")
    result = CliRunner().invoke(
        app, ["shadow-issues", command, "example", "--root", str(tracker_dir.parent)]
    )
    assert type(result.exception) is ValueError, result.output
    assert message in str(result.exception)


def test_queue_for_names_an_unreadable_rating(tmp_path):
    """The rater's queue listing fails naming a rating file that is not UTF-8."""
    (tmp_path / "rating.yaml").write_bytes(b"summary: caf\xe9\n")
    issue = {
        "triage": {"status": "TRIAGED", "in_scope": True},
        "shadow": {"status": "DONE"},
    }
    with pytest.raises(ValueError, match="rating.yaml is not readable") as info:
        queue_for(tmp_path, {"state": "closed"}, issue)
    # UnicodeDecodeError is itself a ValueError; the named error must replace it.
    assert type(info.value) is ValueError


def test_read_rating_rejects_a_non_mapping(tmp_path):
    """An empty rating (a rater part-way through) reads as {}; a list is refused."""
    from ai_gene_review.shadow_issues.store import read_rating

    path = tmp_path / "rating.yaml"
    path.write_text("")
    assert read_rating(path) == {}
    path.write_text("- a list\n")
    with pytest.raises(ValueError, match="rating.yaml is not a mapping"):
        read_rating(path)


def test_thread_round_trips_non_ascii(tmp_path):
    """thread.jsonl is written and read as UTF-8, and a re-sync appends nothing."""
    from ai_gene_review.shadow_issues.store import append_new_records

    path = tmp_path / "thread.jsonl"
    record = {
        "key": "comment:1",
        "updated_at": "2026-11-11T00:00:00Z",
        "body": "café\u2028é",
    }
    assert append_new_records(path, [record]) == 1
    assert path.read_bytes().decode("utf-8").count("café") == 1
    assert read_thread(path) == [record]
    assert append_new_records(path, [record]) == 0


def test_load_issue_names_a_missing_file(config, tracker_dir):
    store_issue(config, tracker_dir, make_issue(), [])
    (tracker_dir / "101" / "issue.yaml").unlink()
    with pytest.raises(ValueError, match="issue.yaml is missing"):
        load_issue(tracker_dir / "101")
    (tracker_dir / "101" / "issue.yaml").write_text("title: 'cut off")
    with pytest.raises(ValueError, match="issue.yaml is not readable"):
        load_issue(tracker_dir / "101")
    (tracker_dir / "101" / "issue.yaml").write_bytes(b"title: \xc3")
    with pytest.raises(ValueError, match="issue.yaml is not readable") as info:
        load_issue(tracker_dir / "101")
    assert type(info.value) is ValueError


@pytest.mark.parametrize(
    "name,content,message",
    [
        ("issue.yaml", None, "issue.yaml: missing; run sync"),
        ("source.yaml", None, "source.yaml: missing; run sync"),
        ("source.yaml", "", "source.yaml: empty or not a mapping; run sync"),
        (
            "source.yaml",
            "title: 'cut off",
            "source.yaml: not valid YAML (ScannerError); run sync",
        ),
        (
            "source.yaml",
            "number: 202\n",
            "source.yaml: number 202 does not match the folder; run sync",
        ),
        ("issue.yaml", "title: 'cut off", "issue.yaml: not valid YAML (ScannerError)"),
        ("issue.yaml", b"title: \xc3", "issue.yaml: not readable as UTF-8"),
        ("issue.yaml", "- a list\n", "issue.yaml: not a mapping"),
        ("self-rating.yaml", "- a list\n", "self-rating.yaml: not a mapping"),
        ("rating.yaml", "- a list\n", "rating.yaml: not a mapping"),
    ],
)
def test_validate_reports_a_broken_mirror(config, tracker_dir, name, content, message):
    """What load_issue refuses, validate reports, so its pointer leads somewhere."""
    store_issue(config, tracker_dir, make_issue(), [])
    path = tracker_dir / "101" / name
    if content is None:
        path.unlink()
    elif isinstance(content, bytes):
        path.write_bytes(content)
    else:
        path.write_text(content)
    result = CliRunner().invoke(
        app, ["shadow-issues", "validate", "example", "--root", str(tracker_dir.parent)]
    )
    assert result.exit_code == 1 and message in result.output, result.output


def test_validate_survives_evidence_missing_required_fields(config, tracker_dir):
    """A missing required slot is reported by the schema check, not a traceback."""
    store_issue(config, tracker_dir, make_issue(), [])
    path = tracker_dir / "101" / "issue.yaml"
    issue = yaml.safe_load(path.read_text())
    issue["resolution"] = {
        "status": "RESOLVED",
        "summary": "fixed",
        "evidence": [{"ref": "x"}],
    }
    issue["shadow"]["work_products"] = [{"kind": "OTHER"}]
    path.write_text(yaml.safe_dump(issue))
    result = CliRunner().invoke(
        app, ["shadow-issues", "validate", "example", "--root", str(tracker_dir.parent)]
    )
    assert result.exit_code == 1, result.output
    assert result.exception is None or isinstance(result.exception, SystemExit), (
        result.output
    )
    assert "kind" in result.output and "path" in result.output, result.output


def test_paint_diff_rejects_a_repeated_key(tmp_path):
    """Two rows with one key would silently drop one, so reading the slice fails."""
    from ai_gene_review.shadow_issues.cli import read_paint_slice

    header = "family\tnode\tgo_id\taspect\tevidence\tnegated\tseeds\ttaxon\tdate\n"
    row = "PTHR1\tPTN1\tGO:1\tF\tIBD\tfalse\tUniProtKB:A\ttaxon:{}\t20260528\n"
    path = tmp_path / "dup.tsv"
    path.write_text(header + row.format("1") + row.format("2"))
    with pytest.raises(ValueError, match="more than one row"):
        read_paint_slice(path)


def test_ratings_shows_only_the_last_adjudication(config, tracker_dir):
    """A re-rating appends a ruling; the table shows the raw score and the final one."""
    store_issue(config, tracker_dir, make_issue(), [])
    rating = {
        **RATING,
        "downstream": "PARTIAL",
        "adjudications": [
            {
                "dimension": "downstream",
                "rater_value": "PARTIAL",
                "adjudicated_value": v,
                "by": "coordinator",
                "at": "2026-11-17T00:00:00Z",
                "reason": "r",
            }
            for v in ("PENDING_RELEASE", "AGREE")
        ],
    }
    (tracker_dir / "101" / "rating.yaml").write_text(yaml.safe_dump(rating))
    (tracker_dir / "101" / "report.md").write_text("# r\n")
    result = CliRunner().invoke(
        app, ["shadow-issues", "ratings", "example", "--root", str(tracker_dir.parent)]
    )
    assert "| PARTIAL → AGREE* |" in result.output, result.output
    assert "PENDING_RELEASE" not in result.output

    # A ruling that upholds the rater's score is still marked as adjudicated.
    rating["adjudications"] = [
        {**rating["adjudications"][0], "adjudicated_value": "PARTIAL"}
    ]
    (tracker_dir / "101" / "rating.yaml").write_text(yaml.safe_dump(rating))
    result = CliRunner().invoke(
        app, ["shadow-issues", "ratings", "example", "--root", str(tracker_dir.parent)]
    )
    assert "| PARTIAL* |" in result.output, result.output


def test_effective_score_tolerates_a_ruling_without_a_value():
    """queue_for reads ratings before validate does, so a bad ruling must not crash it."""
    from ai_gene_review.shadow_issues.store import effective_score

    rating = {"downstream": "PARTIAL", "adjudications": [{"dimension": "downstream"}]}
    assert effective_score(rating, "downstream") == "PARTIAL"


def test_committed_tracker_validates():
    """The committed mirror stays schema-valid."""
    tracker = REPO_ROOT / "issues" / "go-annotation"
    assert TrackerConfig.load(tracker).repo == "geneontology/go-annotation"
    assert iter_issue_folders(tracker)
    result = CliRunner().invoke(
        app,
        ["shadow-issues", "validate", "go-annotation", "--root", str(tracker.parent)],
    )
    assert result.exit_code == 0, result.output


@pytest.mark.parametrize(
    "product,expected",
    [
        ({"path": "a.yaml"}, []),
        ({"path": "gone.yaml"}, ["gone.yaml does not exist"]),
        # A product that did not land may be absent (main never had it).
        ({"path": "gone.yaml", "landed": False, "preserved_diff": "d.patch"}, []),
        (
            {"path": "pure-rename.yaml", "landed": False, "preserved_diff": "d.patch"},
            [],
        ),
        ({"path": "a.yaml", "landed": False}, ["no preserved_diff"]),
        ({"path": "a.yaml", "landed": False, "preserved_diff": "d.patch"}, []),
        (
            {"path": "a.yaml", "landed": False, "preserved_diff": "missing.patch"},
            ["missing.patch does not exist"],
        ),
        (
            {"path": "new.yaml", "landed": False, "preserved_diff": "d.patch"},
            [],
        ),
        (
            {"path": "moved.yaml", "landed": False, "preserved_diff": "d.patch"},
            [],
        ),
        (
            {"path": "b.yaml", "landed": False, "preserved_diff": "d.patch"},
            ["has no diff of b.yaml"],
        ),
    ],
)
def test_work_product_problems(tmp_path, product, expected):
    """A product that did not land must point at a committed diff."""
    from ai_gene_review.shadow_issues.cli import work_product_problems

    (tmp_path / "a.yaml").write_text("x\n")
    (tmp_path / "d.patch").write_bytes(
        # A hunk body may hold bytes that are not UTF-8 (a latin-1 file's diff).
        b"diff --git a/a.yaml b/a.yaml\n--- a/a.yaml\n+++ b/a.yaml\n-caf\xe9\n"
        b" context a/b.yaml\n"
        b"diff --git a/gone.yaml b/gone.yaml\n--- a/gone.yaml\n+++ b/gone.yaml\n"
        # A pure rename has no ---/+++ headers, only git's rename lines.
        b"diff --git a/was.yaml b/pure-rename.yaml\nsimilarity index 100%\n"
        b"rename from was.yaml\nrename to pure-rename.yaml\n"
        b"diff --git a/new.yaml b/new.yaml\nnew file mode 100644\n"
        b"--- /dev/null\n+++ b/new.yaml\n+x\n"
        b"diff --git a/old.yaml b/moved.yaml\n--- a/old.yaml\n+++ b/moved.yaml\n"
    )
    issue = {"shadow": {"work_products": [{"kind": "GENE_REVIEW", **product}]}}
    problems = work_product_problems(issue, tmp_path)
    assert len(problems) == len(expected)
    assert all(e in p for e, p in zip(expected, problems))


@pytest.mark.skipif(sys.platform == "win32", reason="the fake gh is a shell script")
@pytest.mark.parametrize(
    "env,gh_stdout,gh_exit,expected_token,raises_naming",
    [
        ({}, b"gho_abc123\n", 0, "gho_abc123", None),
        ({}, b"", 0, None, None),
        # gh that fails must not have its output used, even if it printed something.
        ({}, b"not logged in\n", 1, None, None),
        ({}, b"gho_caf\xe9\n", 0, None, "`gh auth token`"),
        ({"GITHUB_TOKEN": "env_abc123"}, b"gho_abc123\n", 0, "env_abc123", None),
        # A non-UTF-8 byte in the environment arrives as a lone surrogate on POSIX.
        ({"GH_TOKEN": "env_caf\udce9"}, b"gho_abc123\n", 0, None, "GH_TOKEN"),
    ],
)
def test_github_token(
    tmp_path, monkeypatch, env, gh_stdout, gh_exit, expected_token, raises_naming
):
    """A token is returned as ASCII text; a non-ASCII one fails naming its source.

    gh is a real executable on PATH printing raw bytes, so the test also fails if
    github_token decodes gh's output strictly (an anonymous UnicodeDecodeError).
    """
    from ai_gene_review.shadow_issues import sync

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (bin_dir / "gh.out").write_bytes(gh_stdout)
    gh = bin_dir / "gh"
    gh.write_text(f'#!/bin/sh\ncat "{bin_dir / "gh.out"}"\nexit {gh_exit}\n')
    gh.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    for var in ("GITHUB_TOKEN", "GH_TOKEN"):
        monkeypatch.delenv(var, raising=False)
    for var, value in env.items():
        monkeypatch.setenv(var, value)
    if raises_naming:
        with pytest.raises(
            ValueError, match=f"token from {raises_naming} is not ASCII"
        ) as info:
            sync.github_token()
        # Exactly ValueError: a UnicodeDecodeError (a ValueError subclass) would mean
        # the bytes were decoded strictly and the source was never named.
        assert type(info.value) is ValueError
    else:
        assert sync.github_token() == expected_token
