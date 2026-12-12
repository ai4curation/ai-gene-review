"""Contracts for the runner-saving `if:` and concurrency rules of the guards."""

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
COMMENT_GUARD = ROOT / ".github/workflows/untrusted-comment-guard.yml"
UPSTREAM_GUARD = ROOT / ".github/workflows/upstream-notification-guard.yml"
CONTROLLERS = ROOT / ".github/ai-controllers.json"


def _job(path: Path, name: str) -> dict:
    return yaml.safe_load(path.read_text())["jobs"][name]


def test_comment_guard_skips_only_controllers():
    """Every login the `if:` skips must be a controller the gate trusts.

    A login in the `if:` but not in the controllers file would never be
    checked, although the gate would no longer trust it. The reverse (a
    controller the `if:` omits) only costs a no-op run, so adding a controller
    does not require a workflow edit.
    """
    condition = _job(COMMENT_GUARD, "guard-comment")["if"]
    match = re.search(r"fromJSON\('(\[.*?\])'\)", condition)
    assert match, condition
    skipped = {login.lower() for login in json.loads(match.group(1))}
    controllers = {login.lower() for login in json.loads(CONTROLLERS.read_text())}
    assert skipped <= controllers


def test_comment_guard_still_skips_bots():
    condition = _job(COMMENT_GUARD, "guard-comment")["if"]
    assert "!endsWith(github.event.comment.user.login, '[bot]')" in condition


def test_upstream_guard_cancels_only_superseded_pushes():
    concurrency = _job(UPSTREAM_GUARD, "pr-text")["concurrency"]
    assert concurrency["cancel-in-progress"] == (
        "${{ github.event.action == 'synchronize' }}"
    )
    # Non-push events must get a unique group, so they are never cancelled.
    assert "github.event.action == 'synchronize' && 'push' || github.run_id" in (
        " ".join(concurrency["group"].split())
    )
