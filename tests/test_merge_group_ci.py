"""Protect the required integration check and cancellation boundaries."""

import os
import fnmatch
import shutil
from pathlib import Path
import subprocess

import pytest

import yaml

from ai_gene_review.validation.ci_scope import GENE_QUOTE_BASELINES, QUOTE_BASELINES
from tests.justfile_quoting import require_just


ROOT = Path(__file__).resolve().parents[1]


def test_scoped_steps_skip_their_tests_only_when_the_suite_runs_them():
    """The two steps repeat the suite's condition; if they drift apart, tests go unrun."""
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    steps = {s.get("name"): s for s in workflow["jobs"]["test"]["steps"]}
    suite = steps["Run test suite"]["if"]
    for name in ("Validate history records (scoped)", "Validate shadow issues (scoped)"):
        assert steps[name]["env"]["SUITE_RUNS"] == "${{ " + suite + " }}"
        assert 'if [ "$SUITE_RUNS" != "true" ]; then' in steps[name]["run"]
    # The suite step must collect the whole tests directory, those files included.
    assert steps["Run test suite"]["run"] == "just test"
    recipes = (ROOT / "justfile").read_text()
    assert "\ntest: pytest " in recipes
    pytest_recipe = recipes.split("\npytest:\n", 1)[1].split("\n", 1)[0].split()
    assert "tests" in pytest_recipe
    assert not {"-k", "-m", "--ignore", "--deselect"} & set(pytest_recipe)


def test_panther_trees_are_restored_before_use_and_saved_when_they_change():
    """A key that does not follow the contents freezes the cache at its first save."""
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    steps = workflow["jobs"]["test"]["steps"]
    names = [s.get("name") for s in steps]
    restore, save = (
        next(s for s in steps if s.get("name") == name)
        for name in ("Cache PANTHER family trees", "Save PANTHER family trees")
    )
    for user in ("Validate modules (scoped)", "Validate family reviews (scoped)"):
        assert names.index(restore["name"]) < names.index(user) < names.index(save["name"])
    prefix = "panther-trees-${{ runner.os }}-"
    contents = "hashFiles('.cache/panther_trees/**/*.json.gz')"
    assert restore["with"]["restore-keys"].strip() == prefix
    assert save["with"]["key"] == prefix + "${{ " + contents + " }}"
    assert "cache-matched-key" in save["if"] and contents in save["if"]


def test_queue_runs_required_check_without_cancelling_other_groups():
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    assert "merge_group" in workflow.get("on", workflow.get(True))
    assert workflow["jobs"]["test"]["strategy"]["matrix"]["python-version"] == ["3.12"]
    concurrency = workflow["concurrency"]
    assert concurrency["cancel-in-progress"] == "${{ github.event_name == 'pull_request' }}"
    assert "(github.event_name == 'push' && github.ref)" in concurrency["group"]
    assert "github.run_id" in concurrency["group"]
    steps = workflow["jobs"]["test"]["steps"]
    assert next(s for s in steps if s.get("id") == "changes")["uses"] == "dorny/paths-filter@v4"
    for name in ("Run test suite", "Test valid/invalid examples", "Check agentic automation",
                 "Validate modules (scoped)", "Validate family reviews (scoped)",
                 "Validate incoming local-source quotes",
                 "Validate history records (scoped)",
                 "Fetch benchmark baseline and review snapshot commits",
                 "Validate all gene schemas (merge queue)"):
        step = next(s for s in steps if s.get("name") == name)
        if name == "Validate incoming local-source quotes":
            assert "if" not in step
            assert 'just validate-incoming-quotes "$base" HEAD' in step["run"]
        else:
            assert "github.event_name == 'merge_group'" in step["if"]
    paint = next(s for s in steps if s.get("name", "").startswith("Verify PAINT slices"))
    assert "merge_group" not in paint["if"]


def test_queue_template_bounds_builds_and_introduces_no_bypass_actors():
    config = yaml.safe_load((ROOT / ".github/merge-queue-ruleset.yaml").read_text())
    assert config["bypass_actors"] == []
    assert config["conditions"]["ref_name"]["include"] == ["refs/heads/main"]
    rule, = config["rules"]
    assert rule["type"] == "merge_queue"
    assert rule["parameters"]["max_entries_to_build"] == 8
    assert rule["parameters"]["max_entries_to_merge"] == 1
    assert rule["parameters"]["grouping_strategy"] == "ALLGREEN"
    assert rule["parameters"]["check_response_timeout_minutes"] == 360


def test_one_job_carries_the_required_context_and_shares_path_filters():
    """Validation and the suite share one runner; its matrix names `test (3.12)`."""
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    assert set(workflow["jobs"]) == {"test"}
    job = workflow["jobs"]["test"]
    assert job["strategy"]["matrix"]["python-version"] == ["3.12"]
    assert "needs" not in job and "if" not in job
    assert not job.get("continue-on-error")
    steps = job["steps"]
    names = [step.get("name") for step in steps]
    assert names.count("Check out repository") == 1
    changes = [s for s in steps if s.get("id") == "changes"]
    assert len(changes) == 1
    assert changes[0]["with"]["list-files"] == "shell"
    assert changes[0]["with"]["filters"] == ".github/ci-path-filters.yaml"
    # Every validation step precedes the test suite.
    assert names.index("Validate family reviews (scoped)") < names.index("Run test suite")
    filters = yaml.safe_load((ROOT / ".github/ci-path-filters.yaml").read_text())
    # Editing CI itself must exercise the complete suite before reaching the queue.
    assert ".github/workflows/main.yaml" in filters["src"]
    assert ".github/ci-path-filters.yaml" in filters["src"]


@pytest.mark.parametrize("name,full,scoped", [
    ("Validate modules (scoped)", "just validate-modules", "just validate-modules-changed abc"),
    ("Validate family reviews (scoped)", "just validate-families",
     "just validate-families-changed abc"),
])
@pytest.mark.parametrize("event,infra,expect_full", [
    ("schedule", "false", True),
    ("workflow_dispatch", "false", True),
    ("merge_group", "true", True),
    ("pull_request", "true", True),
    ("merge_group", "false", False),
    ("pull_request", "false", False),
])
def test_module_and_family_scoping_keeps_full_runs(name, full, scoped, event, infra, expect_full):
    """Full passes stay on schedule, dispatch and infra changes; otherwise scope."""
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    steps = workflow["jobs"]["test"]["steps"]
    step = next(s for s in steps if s.get("name") == name)
    assert step["env"]["BASE_SHA"] == "${{ steps.base.outputs.sha }}"
    base = next(s for s in steps if s.get("id") == "base")
    assert steps.index(base) < steps.index(step)
    script = (step["run"]
              .replace("${{ github.event_name }}", event)
              .replace("${{ steps.changes.outputs.infra }}", infra)
              .replace("just ", "echo just "))
    result = subprocess.run(["bash", "-c", script], env={**os.environ, "BASE_SHA": "abc"},
                            capture_output=True, text=True, check=True)
    assert result.stdout.strip() == (full if expect_full else scoped)


def test_caches_are_saved_once_and_before_the_test_suite():
    """Restores never save implicitly; each cache has one explicit save before tests."""
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    steps = workflow["jobs"]["test"]["steps"]
    assert not any(s.get("uses", "").startswith("actions/cache@") for s in steps)
    tests_start = next(i for i, s in enumerate(steps) if s.get("name") == "Run test suite")
    saves = [s for s in steps if s.get("uses") == "actions/cache/save@v6"]
    restores = [s for s in steps if s.get("uses") == "actions/cache/restore@v6"]
    assert {s["with"]["path"] for s in saves} == {s["with"]["path"] for s in restores}
    assert len({s["with"]["path"] for s in saves}) == len(saves)
    for save in saves:
        assert steps.index(save) < tests_start


def _run_changed_gene_recipe(tmp_path, paths, fail_validation=False, selected=()):
    """Execute the real recipe; replace only its external validation commands."""
    require_just()
    for name in ("justfile", "project.justfile"):
        shutil.copyfile(ROOT / name, tmp_path / name)
    calls = tmp_path / "calls"
    stub = tmp_path / "bin"
    stub.mkdir(exist_ok=True)
    uv = stub / "uv"
    uv.write_text(
        '#!/bin/sh\nprintf "%s\\0" "$@" >> "$CALL_LOG"\nprintf "\\n" >> "$CALL_LOG"\n'
        'if [ "$2" = "ai-gene-review" ] && [ "$FAIL_VALIDATION" = "1" ]; then exit 1; fi\n'
        'if [ "$5" = "baselined-reviews" ]; then printf "%s" "$SELECTED"; fi\n'
    )
    uv.chmod(0o755)
    result = subprocess.run(
        ["just", "validate-changed", *paths], cwd=tmp_path,
        env={**os.environ, "PATH": str(stub) + os.pathsep + os.environ["PATH"],
             "CALL_LOG": str(calls), "BASE_SHA": "abc",
             "SELECTED": "".join(f"{path}\n" for path in selected), "FAIL_VALIDATION": "1" if fail_validation else "0"},
        capture_output=True, text=True,
    )
    recorded = ([line.decode().rstrip("\0").split("\0")
                 for line in calls.read_bytes().splitlines()] if calls.exists() else [])
    return result, recorded


@pytest.mark.parametrize("source,state", [
    ("FN1-goa.tsv", "added"),
    ("FN1-goa-20261031.tsv", "modified"),
    ("arbitrary-snapshot.tsv", "modified"),
    ("arbitrary-snapshot.tsv", "deleted"),
    ("FN1-goa.tsv", "deleted"),
    ("FN1-goa-snapshots.yaml", "deleted"),
    ("FN1-goa-snapshots.yaml", "malformed"),
])
def test_source_only_changes_validate_the_affected_review(tmp_path, source, state):
    directory = tmp_path / "genes/human/FN1"
    directory.mkdir(parents=True)
    review = "genes/human/FN1/FN1-ai-review.yaml"
    (tmp_path / review).write_text("id: P02751\n")
    unrelated = tmp_path / "genes/human/OTHER/OTHER-ai-review.yaml"
    unrelated.parent.mkdir()
    unrelated.write_text("id: OTHER\n")
    changed = f"genes/human/FN1/{source}"
    if state != "deleted":
        (tmp_path / changed).write_text("snapshots: [broken" if state == "malformed" else state)
    filters = yaml.safe_load((ROOT / ".github/ci-path-filters.yaml").read_text())
    # These positive, simple glob cases exercise the configured selection scope;
    # the actual CI service still applies its own picomatch implementation.
    assert any(fnmatch.fnmatchcase(changed, pattern) for pattern in filters["genes"])
    assert not any(fnmatch.fnmatchcase(changed, pattern) for pattern in filters["infra"])
    result, calls = _run_changed_gene_recipe(tmp_path, [changed])
    assert result.returncode == 0, result.stdout + result.stderr
    assert calls == [
        ["run", "ai-gene-review", "validate", "--verbose", "--terms", review],
        ["run", "python", "src/ai_gene_review/tools/validate_pmid_references.py", "genes/human/FN1"],
    ]


def test_signed_excerpts_do_not_validate_every_gene():
    """A per-paper bundle is rechecked by the ungated incoming-quote step, not validate-all."""
    filters = yaml.safe_load((ROOT / ".github/ci-path-filters.yaml").read_text())
    changed = "signed_excerpts/PMID_1234.yaml"
    assert not any(fnmatch.fnmatchcase(changed, pattern) for pattern in filters["infra"])
    steps = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())["jobs"]["test"]["steps"]
    incoming = next(s for s in steps if s.get("name") == "Validate incoming local-source quotes")
    assert "if" not in incoming
    assert "just validate-incoming-quotes" in incoming["run"]


def test_every_conf_file_is_infra_unless_it_is_a_quote_baseline():
    """A new conf file must be classified: it reruns everything, or it is a scoped baseline."""
    filters = yaml.safe_load((ROOT / ".github/ci-path-filters.yaml").read_text())
    tracked = subprocess.run(["git", "ls-files", "conf"], cwd=ROOT, capture_output=True,
                             text=True, check=True).stdout.splitlines()
    not_infra = {path for path in tracked
                 if not any(fnmatch.fnmatchcase(path, pattern) for pattern in filters["infra"])}
    assert not_infra == set(QUOTE_BASELINES)
    assert set(GENE_QUOTE_BASELINES) <= set(filters["genes"])


@pytest.mark.parametrize("baseline", GENE_QUOTE_BASELINES)
@pytest.mark.parametrize("selected", [
    [],
    ["genes/human/FN1/FN1-ai-review.yaml"],
    ["genes/human/FN1/FN1-ai-review.yaml", "genes/yeast/A(1)/A(1)-ai-review.yaml"],
])
def test_changed_baseline_validates_the_reviews_ci_scope_selects(tmp_path, baseline, selected):
    result, calls = _run_changed_gene_recipe(tmp_path, [baseline], selected=selected)
    assert result.returncode == 0, result.stdout + result.stderr
    assert calls[0] == ["run", "python", "-m", "ai_gene_review.validation.ci_scope",
                        "baselined-reviews", baseline, "--base", "abc"]
    validations = [call for call in calls if call[1] == "ai-gene-review"]
    assert validations == (
        [["run", "ai-gene-review", "validate", "--verbose", "--terms", *selected]] if selected else []
    )


def test_gene_validation_gets_the_integration_base():
    """validate-changed compares a baseline with the commit this run integrates onto."""
    steps = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())["jobs"]["test"]["steps"]
    genes = next(s for s in steps if s.get("name") == "Validate gene reviews (scoped)")
    base = next(s for s in steps if s.get("id") == "base")
    assert steps.index(base) < steps.index(genes)
    assert genes["env"]["BASE_SHA"] == "${{ steps.base.outputs.sha }}"


def test_changed_sources_and_reviews_are_deduplicated(tmp_path):
    directory = tmp_path / "genes/human/FN1"
    directory.mkdir(parents=True)
    reviews = ["genes/human/FN1/FN1-ai-review.yaml", "genes/human/FN1/SECOND-ai-review.yaml"]
    for review in reviews:
        (tmp_path / review).write_text("id: P02751\n")
    result, calls = _run_changed_gene_recipe(tmp_path, [
        reviews[0], "genes/human/FN1/FN1-goa.tsv", "genes/human/FN1/FN1-goa-snapshots.yaml",
    ])
    assert result.returncode == 0, result.stdout + result.stderr
    assert calls[0] == ["run", "ai-gene-review", "validate", "--verbose", "--terms", *reviews]
    assert len(calls) == 2  # The PMID check also runs once for the shared directory.


@pytest.mark.parametrize("gene", ["e(y)2", "gene with spaces"])
def test_changed_gene_paths_reach_both_validators_intact(tmp_path, gene):
    folder = Path("genes", "ANOGA", gene)
    (tmp_path / folder).mkdir(parents=True)
    review = str(folder / f"{gene}-ai-review.yaml")
    (tmp_path / review).touch()
    result, calls = _run_changed_gene_recipe(tmp_path, [review, str(folder / f"{gene}-goa.tsv")])
    assert result.returncode == 0, result.stdout + result.stderr
    assert calls == [
        ["run", "ai-gene-review", "validate", "--verbose", "--terms", review],
        ["run", "python", "src/ai_gene_review/tools/validate_pmid_references.py", str(folder)],
    ]


def test_changed_source_validation_failure_is_not_hidden(tmp_path):
    directory = tmp_path / "genes/human/FN1"
    directory.mkdir(parents=True)
    (directory / "FN1-ai-review.yaml").write_text("id: P02751\n")
    (directory / "FN1-goa-snapshots.yaml").write_text("snapshots: [broken")
    result, calls = _run_changed_gene_recipe(
        tmp_path, ["genes/human/FN1/FN1-goa-snapshots.yaml"], fail_validation=True,
    )
    assert result.returncode == 1
    assert len(calls) == 2


def test_unrelated_paths_and_deleted_reviews_do_not_select_other_genes(tmp_path):
    directory = tmp_path / "genes/human/FN1"
    directory.mkdir(parents=True)
    (directory / "FN1-ai-review.yaml").write_text("id: P02751\n")
    result, calls = _run_changed_gene_recipe(tmp_path, [
        "docs/source.tsv", "genes/human/DELETED/DELETED-ai-review.yaml",
    ])
    assert result.returncode == 0
    assert calls == []
