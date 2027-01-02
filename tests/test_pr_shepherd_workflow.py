"""Security contracts for the deterministic PR Shepherd closing pass."""

import re
import os
import subprocess
from pathlib import Path

import yaml
import pytest


ROOT = Path(__file__).parents[1]
SHEPHERD = ROOT / ".github/workflows/pr-shepherd.yml"
GENERATE_PAGES = ROOT / ".github/workflows/generate-pages.yaml"
CLAUDE_REVIEW = ROOT / ".github/workflows/claude-code-review.yml"
APPROVE_REGEN = ROOT / ".github/actions/approve-regen-pr/action.yml"


def _workflow(path: Path) -> dict:
    return yaml.safe_load(path.read_text())


def _step(job: dict, name: str) -> dict:
    return next(step for step in job["steps"] if step.get("name") == name)


def _action_uses(job: dict) -> set[str]:
    return {str(step["uses"]) for step in job["steps"] if "uses" in step}


def test_merge_controller_is_a_separate_job_with_trusted_checkout():
    jobs = _workflow(SHEPHERD)["jobs"]
    assert {"shepherd", "merge-ready"} <= jobs.keys()
    shepherd_job = jobs["shepherd"]
    merge_job = jobs["merge-ready"]

    # Separate jobs always receive separate runners; a future `needs` edge would
    # only order them and must not be confused with runner/process sharing.
    shepherd_actions = _action_uses(shepherd_job)
    merge_actions = _action_uses(merge_job)
    assert any(
        action.startswith("anthropics/claude-code-action@")
        for action in shepherd_actions
    )
    assert not any(
        action.startswith("anthropics/claude-code-action@") for action in merge_actions
    )
    assert _step(merge_job, "Generate scoped merge token")

    checkout = _step(merge_job, "Checkout trusted default branch")
    assert checkout["with"]["ref"] == "${{ github.event.repository.default_branch }}"
    assert checkout["with"]["token"] == "${{ github.token }}"
    assert checkout["with"]["persist-credentials"] is False


def test_review_recovery_has_an_independent_runner_budget_and_credential():
    workflow = _workflow(SHEPHERD)
    jobs = workflow["jobs"]
    assert "concurrency" not in workflow
    assert len({job["concurrency"]["group"] for job in jobs.values()}) == len(jobs)
    retry = jobs["retry-reviews"]
    assert "needs" not in retry
    assert "run_agent" not in retry["if"]
    assert "merge_mode" not in retry["if"]
    assert retry["permissions"] == {
        "contents": "read",
        "actions": "read",
        "pull-requests": "read",
        "issues": "read",
    }
    assert retry["env"]["RETRY_LIMIT"] == "${{ inputs.max_review_retries || '5' }}"
    checkout = _step(retry, "Checkout trusted default branch")
    assert checkout["with"]["ref"] == "${{ github.event.repository.default_branch }}"
    assert checkout["with"]["persist-credentials"] is False
    assert not any("claude-code-action" in use for use in _action_uses(retry))
    token = _step(retry, "Generate scoped retry token")
    assert "env.RETRY_MODE == 'execute'" in token["if"]
    assert "env.RETRY_LIMIT != '0'" in token["if"]
    assert {k: v for k, v in token["with"].items() if k.startswith("permission-")} == {
        "permission-actions": "write"
    }
    run = _step(retry, "Retry failed reviews (deterministic)")
    assert run["env"]["GH_TOKEN"] == "${{ github.token }}"
    assert run["env"]["GH_RETRY_TOKEN"] == "${{ steps.retry-token.outputs.token }}"
    inputs = workflow[True]["workflow_dispatch"]["inputs"]
    assert inputs["review_retry_mode"]["default"] == "audit"
    retry_mode = retry["env"]["RETRY_MODE"]
    assert (
        "vars.PR_SHEPHERD_RETRY_ENABLED == 'false' && 'audit' || 'execute'"
        in retry_mode
    )
    assert "inputs.review_retry_mode || 'audit'" in retry_mode


@pytest.mark.parametrize(
    ("mode", "limit", "pr", "expected_mode"),
    [
        ("audit", "5", "2804", "--dry-run"),
        ("execute", "5", "", "--execute"),
        ("execute", "0", "", "--dry-run"),
    ],
)
def test_retry_workflow_invokes_explicit_modes(
    tmp_path, mode, limit, pr, expected_mode
):
    """Exercise the actual shell so zero budgets and audit cannot issue writes."""
    retry = _workflow(SHEPHERD)["jobs"]["retry-reviews"]
    script = _step(retry, "Retry failed reviews (deterministic)")["run"]
    uv = tmp_path / "uv"
    uv.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n')
    uv.chmod(0o755)
    env = dict(
        os.environ,
        PATH=f"{tmp_path}:{os.environ['PATH']}",
        RETRY_MODE=mode,
        RETRY_LIMIT=limit,
        RETRY_DELAY="1",
        SPECIFIC_PR=pr,
        GITHUB_REPOSITORY="ai4curation/ai-gene-review",
    )
    result = subprocess.run(
        ["bash", "-c", script], env=env, text=True, capture_output=True, check=True
    )
    args = result.stdout.splitlines()
    assert expected_mode in args
    assert ("--execute" in args) != ("--dry-run" in args)
    assert args[args.index("--max-retries") + 1] == limit
    assert ("--specific-pr" in args) == bool(pr)


def test_review_triggers_share_one_lane_without_comment_cancellation():
    workflow = _workflow(CLAUDE_REVIEW)
    assert workflow["run-name"].startswith("Review PR #")
    assert {"opened", "synchronize", "reopened", "ready_for_review"} <= set(
        workflow[True]["pull_request"]["types"]
    )
    group = workflow["concurrency"]["group"]
    assert "claude-review-${{ github.event_name }}" not in group
    assert "github.event.comment.body == '/review'" in group
    assert "github.event.comment.author_association" in group
    assert "format('ignored-{0}', github.run_id)" in group
    assert workflow["concurrency"]["cancel-in-progress"] is True


def test_review_comment_authorization_matches_the_concurrency_lane():
    """Changing comment authorization must also change its cancellation lane."""
    workflow = _workflow(CLAUDE_REVIEW)
    predicate = """github.event.issue.pull_request != null &&
        github.event.comment.body == '/review' &&
        contains(fromJSON('["OWNER","MEMBER","COLLABORATOR"]'),
                 github.event.comment.author_association)"""

    # Compare normalized tokens, including the entire role list and exact
    # comment match, so neither predicate can acquire an extra/missing guard.
    def tokens(value):
        return re.sub(r"\s+", "", value)

    concurrency = tokens(workflow["concurrency"]["group"])
    job_condition = tokens(workflow["jobs"]["claude-review"]["if"])
    shared = tokens(predicate)
    assert f"!({shared})" in concurrency
    assert f"github.event_name=='issue_comment'&&{shared})" in job_condition


def test_agent_scope_includes_maintainer_codex_branches_without_retry_overlap():
    prompt = _step(_workflow(SHEPHERD)["jobs"]["shepherd"], "Run PR Shepherd")["with"][
        "prompt"
    ]
    assert "`codex/`" in prompt
    assert "gh pr list --limit 1000" in prompt
    assert "Never modify human-authored PRs." not in prompt
    assert "SPECIFIC_PR does not bypass" in prompt
    assert "independent deterministic retry-reviews" in prompt
    assert "Do not rerun them or dispatch replacements here" in prompt
    assert "Failed runs outside the 30-day window or at the 50-attempt limit" in prompt


def test_audit_and_execute_have_literal_modes_and_distinct_tokens():
    workflow = _workflow(SHEPHERD)
    # PyYAML 1.1 parses the unquoted workflow key `on` as boolean true.
    include_drafts = workflow[True]["workflow_dispatch"]["inputs"]["include_drafts"]
    assert include_drafts["type"] == "boolean"
    assert include_drafts["default"] is False
    merge_job = workflow["jobs"]["merge-ready"]
    audit = _step(merge_job, "Audit merge-ready PRs (deterministic)")
    execute = _step(merge_job, "Merge ready PRs (deterministic)")

    assert audit["env"]["GH_TOKEN"] == "${{ github.token }}"
    assert "--dry-run" in audit["run"]
    assert "--execute" not in audit["run"]
    assert execute["env"]["GH_TOKEN"] == "${{ github.token }}"
    assert execute["env"]["GH_MERGE_TOKEN"] == (
        "${{ steps.ai4c-token-merge.outputs.token }}"
    )
    assert "--execute" in execute["run"]
    assert "--dry-run" not in execute["run"]
    for step in (audit, execute):
        assert '--required-check "test (3.12)"' in step["run"]
        assert "--trusted-reviewer" not in step["run"]
        assert "--allowed-path-prefix" not in step["run"]
        assert "draft_args+=(--include-drafts)" in step["run"]
        assert '"${draft_args[@]}"' in step["run"]


def test_execute_is_feature_gated_main_only_and_narrowly_scoped():
    merge_job = _workflow(SHEPHERD)["jobs"]["merge-ready"]
    assert "PR_SHEPHERD_MERGE_ENABLED" in merge_job["env"]["MERGE_MODE"]

    guard = _step(merge_job, "Validate execute-mode rollout guards")
    assert "PR_SHEPHERD_MERGE_ENABLED" in guard["env"]["MERGE_ENABLED"]
    assert "refs/heads/$DEFAULT_BRANCH" in guard["run"]
    assert "branches/$DEFAULT_BRANCH" in guard["run"]
    assert 'if [ "$protected" != "true" ]' in guard["run"]
    assert "::notice title=Protection smoke check passed::" in guard["run"]
    assert "manual verification" in guard["run"]

    token = _step(merge_job, "Generate scoped merge token")
    permissions = {
        name: value
        for name, value in token["with"].items()
        if name.startswith("permission-")
    }
    assert permissions == {
        "permission-contents": "write",
        "permission-pull-requests": "write",
    }
    assert "permission-issues" not in token["with"]
    assert "|| github.token" not in str(token)


def test_reviewer_app_token_cannot_write_pr_contents():
    job = _workflow(CLAUDE_REVIEW)["jobs"]["claude-review"]
    token = _step(job, "Generate ai4c-reviewer token")
    permissions = {
        name: value
        for name, value in token["with"].items()
        if name.startswith("permission-")
    }
    assert permissions == {"permission-pull-requests": "write"}


def test_generated_pages_runs_daily_or_manually():
    """Batch regeneration daily instead of rebuilding on every merge."""
    workflow = _workflow(GENERATE_PAGES)
    triggers = workflow[True]
    assert set(triggers) == {"schedule", "workflow_dispatch"}
    assert triggers["schedule"] == [{"cron": "23 8 * * *"}]
    assert triggers["workflow_dispatch"] is None
    assert workflow["concurrency"]["cancel-in-progress"] is False


def test_daily_generation_relies_on_main_validation_workflow():
    """A last-commit diff cannot validate a day's merges; main CI owns validation."""
    generation = GENERATE_PAGES.read_text()
    assert "HEAD~1" not in generation
    assert "steps.changed.outputs.files" not in generation
    main_ci = _workflow(ROOT / ".github/workflows/main.yaml")
    assert "pull_request" in main_ci[True]
    assert "schedule" in main_ci[True]
    validation = _step(main_ci["jobs"]["test"], "Validate gene reviews (scoped)")
    assert "just validate-changed" in validation["run"]
    assert "just validate-all" in validation["run"]


def test_pages_artifact_failures_do_not_block_regeneration():
    """Artifact failures remain observable without failing the legacy PR lane."""
    job = _workflow(GENERATE_PAGES)["jobs"]["generate-pages"]
    stage = _step(job, "Stage GitHub Pages artifact")
    summary = _step(job, "Summarize staged Pages site")
    upload = _step(job, "Upload GitHub Pages artifact")
    for step in (stage, summary, upload):
        assert step["continue-on-error"] is True
    for step in (summary, upload):
        assert step["if"] == "steps.pages-stage.outcome == 'success'"
    assert stage["id"] == "pages-stage"
    warning = _step(job, "Warn when Pages artifact build fails")
    for step in (stage, summary, upload):
        assert f"steps.{step['id']}.outcome == 'failure'" in warning["if"]
    assert "::warning" in warning["run"]


def test_pages_artifact_contains_rule_and_prediction_builds():
    """Both renderers must finish before the deployable artifact is staged."""
    job = _workflow(GENERATE_PAGES)["jobs"]["generate-pages"]
    steps = job["steps"]
    stage_index = steps.index(_step(job, "Stage GitHub Pages artifact"))
    upload_index = steps.index(_step(job, "Upload GitHub Pages artifact"))
    for name, command in (
        ("Render cached rule reviews and index", "just render-rule-pages"),
        ("Render ProtNLM prediction evaluations from all review sidecars", "just render-prediction-eval"),
        ("Build shared predictions browser", 'just deploy-predictions-browser "$BROWSER_TARGET"'),
        ("Build homology propagation browser", 'just deploy-propagation-browser "$BROWSER_TARGET"'),
    ):
        build = _step(job, name)
        assert build["run"] == command
        assert steps.index(build) < stage_index < upload_index


def test_pages_deployment_requires_opt_in_and_publishable_artifact():
    """Only a complete, within-budget artifact may reach the Pages environment."""
    jobs = _workflow(GENERATE_PAGES)["jobs"]
    build = jobs["generate-pages"]
    deploy = jobs["deploy-pages"]
    assert deploy["needs"] == "generate-pages"
    assert "vars.PAGES_ARTIFACT_DEPLOY_ENABLED == 'true'" in deploy["if"]
    assert "needs.generate-pages.outputs.deployable == 'true'" in deploy["if"]
    assert "steps.pages-upload.outcome == 'success'" in build["outputs"]["deployable"]
    assert (
        "steps.pages-summary.outputs.deployable == 'true'"
        in build["outputs"]["deployable"]
    )
    summary = _step(build, "Summarize staged Pages site")["run"]
    assert ".deployable == true" in summary
    assert ".broken_local_links" in summary
    assert ".off_base_path_links" in summary
    assert "absolute deployment size ceiling" in summary
    assert deploy["concurrency"] == {"group": "pages", "cancel-in-progress": False}
    assert deploy["permissions"] == {"pages": "write", "id-token": "write"}
    assert deploy["environment"]["name"] == "github-pages"
    assert (
        _step(deploy, "Deploy validated Pages artifact")["uses"]
        == "actions/deploy-pages@v4"
    )


def test_generated_pages_waits_for_ci_and_exact_head_approval():
    workflow = _workflow(GENERATE_PAGES)
    job = workflow["jobs"]["generate-pages"]
    checkout = _step(job, "Checkout repository")
    create = _step(job, "Create or update regeneration PR")
    approve = _step(job, "Approve exact generated commit")
    warning = _step(job, "Warn when generated approval is unavailable")
    auto_merge = _step(job, "Validate protection and arm generated auto-merge")
    create_script = create["run"]
    auto_script = auto_merge["run"]

    step_names = [step.get("name") for step in job["steps"]]
    assert step_names.index("Create or update regeneration PR") < step_names.index(
        "Approve exact generated commit"
    )
    assert step_names.index("Approve exact generated commit") < step_names.index(
        "Warn when generated approval is unavailable"
    )
    assert step_names.index(
        "Warn when generated approval is unavailable"
    ) < step_names.index("Validate protection and arm generated auto-merge")

    assert checkout["with"]["ref"] == "${{ github.event.repository.default_branch }}"
    assert create["env"]["GH_TOKEN"] == "${{ steps.ai4c-token.outputs.token }}"
    assert "DEFAULT_BRANCH" not in create["env"]
    assert "MERGE_ENABLED" not in create["env"]
    assert "--auto" not in create_script
    assert "branches/main" not in create_script
    assert 'echo "head_sha=$(git rev-parse HEAD)" >> "$GITHUB_OUTPUT"' in (
        create_script
    )

    assert auto_merge["env"]["GH_TOKEN"] == "${{ steps.ai4c-token.outputs.token }}"
    assert auto_merge["env"]["DEFAULT_BRANCH"] == (
        "${{ github.event.repository.default_branch }}"
    )
    assert auto_merge["env"]["PR_NUMBER"] == ("${{ steps.regen-pr.outputs.pr_number }}")
    assert auto_merge["env"]["EXPECTED_HEAD"] == (
        "${{ steps.regen-pr.outputs.head_sha }}"
    )
    assert auto_merge["env"]["APPROVAL_OUTCOME"] == (
        "${{ steps.approve-generated.outcome }}"
    )
    assert "!cancelled()" in auto_merge["if"]
    assert "steps.regen-pr.outcome == 'success'" in auto_merge["if"]
    assert "--auto" in auto_script
    assert '--match-head-commit "$EXPECTED_HEAD"' in auto_script
    assert "MERGE_ENABLED" in auto_script

    flag_guard = auto_script.index('if [ "$MERGE_ENABLED" != "true" ]')
    branch_guard = auto_script.index('if [ "$DEFAULT_BRANCH" != "main" ]')
    pr_base_read = auto_script.index("--json baseRefName")
    pr_base_guard = auto_script.index('if [ "$pr_base" != "main" ]')
    protection_read = auto_script.index('"repos/$GITHUB_REPOSITORY/branches/main"')
    protection_guard = auto_script.index('if [ "$protected" != "true" ]')
    approval_guard = auto_script.index('if [ "$APPROVAL_OUTCOME" != "success" ]')
    head_guard = auto_script.index('if [ -z "$EXPECTED_HEAD" ]')
    arm = auto_script.index('echo "Arming auto-merge')
    merge = auto_script.index('gh pr merge "$PR_NUMBER"')
    assert (
        flag_guard
        < branch_guard
        < pr_base_read
        < pr_base_guard
        < protection_read
        < protection_guard
        < approval_guard
        < head_guard
        < arm
        < merge
    )
    assert "--base main" in create_script
    assert 'if ! protected="$(gh api' in auto_script
    assert "Generated auto-merge base check failed" in auto_script
    assert "Generated auto-merge protection check failed" in auto_script
    assert "Generated auto-merge head pin missing" in auto_script
    assert "refusing to arm auto-merge" in auto_script

    assert approve["id"] == "approve-generated"
    assert approve["continue-on-error"] is True
    assert approve["uses"] == "./.github/actions/approve-regen-pr"
    assert approve["with"]["pr-number"] == "${{ steps.regen-pr.outputs.pr_number }}"
    assert approve["with"]["base-branch"] == "main"
    assert approve["with"]["expected-author"] == "app/ai4c-agent"
    assert "always()" in warning["if"]
    assert "steps.approve-generated.outcome == 'failure'" in warning["if"]
    assert "!= 'success'" not in warning["if"]
    assert "::warning title=Generated PR approval unavailable::" in warning["run"]
    assert "the later step will not arm auto-merge" in warning["run"]

    action = APPROVE_REGEN.read_text()
    assert 'gh pr view "$PR_NUMBER"' in action
    assert '[ "$pr_base" != "$BASE_BRANCH" ]' in action
    assert '[ "$pr_author" != "$EXPECTED_AUTHOR" ]' in action
    assert '-f commit_id="$built_sha"' in action
    assert "permission-pull-requests: write" in action
    assert "permission-contents: write" not in action


def test_generated_artifact_allowlist_is_fully_anchored():
    workflow = _workflow(GENERATE_PAGES)
    job = workflow["jobs"]["generate-pages"]
    create_script = _step(job, "Create or update regeneration PR")["run"]
    match = re.search(r"grep -vE '([^']+)'", create_script)
    assert match, "could not find the generated-artifact allowlist"
    allowlist = match.group(1)

    def allowed(path: str) -> bool:
        result = subprocess.run(
            ["grep", "-Eq", allowlist],
            input=f"{path}\n",
            text=True,
            check=False,
        )
        return result.returncode == 0

    for path in (
        "genes/human/TP53/TP53-ai-review.html",
        "pages/projects/index.html",
        "pages/projects/nested/report.html",
        "app/index.html",
        "app/data.js",
        "app/schema.js",
        "app/predictions/index.html",
        "app/predictions/data.js",
        "app/predictions/schema.js",
        "app/predictions/source-files.json",
        "app/propagation/index.html",
        "app/propagation/data.js",
        "app/propagation/schema.js",
        "app/propagation/source-files.json",
        "rules/arba/index.html",
        "rules/arba/ARBA00000900/ARBA00000900-review.html",
        "reports/validation-all.tsv",
    ):
        assert allowed(path), path

    for path in (
        "genes/human/TP53/TP53-ai-review.yaml",
        "genes/human/TP53/TP53-ai-review.html-notes.md",
        "pages",
        "app/extra.js",
        "app/predictions/source-files.json.bak",
        "app/predictions/curated-review.yaml",
        "app/propagation/curated-review.yaml",
        "app/propagation/source-files.json.bak",
        "rules/arba/ARBA00000900/ARBA00000900-review.yaml",
        "rules/arba/ARBA00000900/ARBA00000900-review.html.bak",
        "reports",
        "src/ai_gene_review/render.py",
    ):
        assert not allowed(path), path


def test_propagation_failure_blocks_publication_but_preserves_regeneration():
    job = _workflow(GENERATE_PAGES)["jobs"]["generate-pages"]
    build = _step(job, "Build homology propagation browser")
    assert build["continue-on-error"] is True
    assert _step(job, "Stage GitHub Pages artifact")["if"] == "steps.propagation-build.outcome == 'success'"
    for name in ("Check for changes", "Create or update regeneration PR"):
        assert 'app/propagation/' in _step(job, name)['run']
    assert "steps.propagation-build.outcome == 'failure'" in _step(job, "Warn when Pages artifact build fails")['if']


def test_publication_does_not_run_biological_validation():
    workflow = _workflow(GENERATE_PAGES)
    assert not any('validate-modules' in step.get('run', '') for step in workflow['jobs']['generate-pages']['steps'])
    assert 'validate-modules' not in (ROOT / 'project.justfile').read_text().split('build-pages:', 1)[1].splitlines()[0]
    ci = _workflow(ROOT / '.github/workflows/main.yaml')
    assert 'just validate-modules\n' in _step(ci['jobs']['test'], 'Validate modules (scoped)')['run']
