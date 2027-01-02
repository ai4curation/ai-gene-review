"""Unit tests for shared justfile quoting assertions."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.justfile_quoting import find_unquoted_recipe_path_interpolations, require_just


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "src/ai_gene_review/schema/gene_review.yaml"
REVIEW = "genes/ANOGA/e(y)2/e(y)2-ai-review.yaml"
PREDICTION = "genes/ANOGA/e(y)2/e(y)2-predictions-review.yaml"


def test_finds_each_unquoted_occurrence_on_a_mixed_line() -> None:
    text = 'recipe:\n    cd "{{root}}" && cp {{root}}/x.tsv out\n'
    assert find_unquoted_recipe_path_interpolations(text, {"root"}) == [
        "line 2: {{root}}"
    ]


def test_finds_whitespace_variant_and_new_path_function() -> None:
    text = "recipe:\n    cd {{ justfile_directory() }} && true\n"
    assert find_unquoted_recipe_path_interpolations(
        text, {"justfile_directory()"}
    ) == ["line 2: {{ justfile_directory() }}"]


def test_accepts_single_and_double_quotes() -> None:
    text = "recipe:\n    cd '{{ root }}' && cp \"{{root}}/x.tsv\" out\n"
    assert find_unquoted_recipe_path_interpolations(text, {"root"}) == []


@pytest.mark.parametrize("justfile", ["justfile", "project.justfile"])
def test_recipes_preserve_path_arguments(justfile: str) -> None:
    source = (ROOT / justfile).read_text()
    names = {
        "args", "ARGS", "benchmark", "cache_dir", "file", "files", "folder",
        "gene", "gene_id", "genes", "input_file", "md_file", "module", "organism",
        "output", "output_dir", "output_file", "packet", "path", "paths", "pattern",
        "project", "source", "spec", "target", "schema_path", "history_schema_path",
        "term_validator", "ref_validator", "oak_config", "ref_validator_config",
    }
    assert find_unquoted_recipe_path_interpolations(source, names) == []


@pytest.mark.parametrize(
    ("recipe", "args", "expected"),
    [
        ("ontology-cache-coverage", [REVIEW, "--check"],
         ["run", "python", "-m", "ai_gene_review.tools.ontology_cache_coverage", REVIEW, "--check"]),
        ("refresh-ontology-cache", [REVIEW, "--output-dir", "stage (1)"],
         ["run", "python", "-m", "ai_gene_review.tools.ontology_cache_refresh",
          REVIEW, "--output-dir", "stage (1)"]),
        ("validate-predictions", [PREDICTION],
         ["run", "linkml-validate", "--schema", SCHEMA, "--target-class", "PredictionReview", PREDICTION,
          "validate-data", PREDICTION, "-s", SCHEMA, "-t", "PredictionReview", "--labels", "-c", "conf/oak_config.yaml",
          "run", "python", "-m", "ai_gene_review.validation.term_severity", "--returncode", "0",
          "--what", "prediction term validation",
          "run", "validate-goa-support", PREDICTION,
          "run", "python", "-m", "ai_gene_review.validation.prediction_evidence", "--fetch",
          "--require-excerpts", "--report", "reports/prediction-evidence.json", PREDICTION]),
        ("validate-schema", [REVIEW], ["run", "linkml-validate", "--schema", SCHEMA,
                                       "--target-class", "GeneReview", REVIEW]),
        ("validate-gocam-review", [REVIEW],
         ["run", "linkml-validate", "-s", SCHEMA, "-C", "GoCamReview", REVIEW,
          "run", "python", "-m", "ai_gene_review.validation.quote_check", REVIEW]),
        ("validate-terms", [REVIEW], ["validate-data", REVIEW]),
        ("validate-references", [REVIEW], ["validate", "data", REVIEW]),
        ("backfill-isoforms", ["ANOGA", "e(y)2"],
         ["run", "ai-gene-review", "backfill-isoforms", REVIEW]),
        ("backfill-record-sections", ["--dry-run", REVIEW],
         ["run", "ai-gene-review", "backfill-record-sections", "--dry-run", REVIEW]),
        ("litscan-validate-gene-gap", [],
         ["run", "ai-gene-review", "litscan", "validate-gene-gap", "conf/litscan/gene_gap.yaml"]),
        ("benchmark-build", ["my dir/spec (1).yaml", "--probes", "my probes"],
         ["run", "ai-gene-review", "benchmark", "build", "my dir/spec (1).yaml",
          "-o", "my dir", "--probes", "my probes"]),
        ("deep-research-openai", ["ANOGA", "e(y)2", "--alias", "test name"],
         ["run", "python", "scripts/deep_research_wrapper.py", "ANOGA", "e(y)2",
          "openai", "--alias", "test name"]),
        ("fix-labels", [REVIEW, "--write"], ["run", "python",
         "src/ai_gene_review/tools/fix_labels.py", REVIEW]),
        ("fix-labels", [], ["run", "python", "src/ai_gene_review/tools/fix_labels.py", "--dry-run"]),
        ("visualize", ["ANOGA", "e(y)2"],
         ["run", "ai-gene-review", "visualize", REVIEW]),
        ("quality-report", ["", "--tsv", "output dir/report.tsv"],
         ["run", "python", "scripts/quality_report.py", "--tsv", "output dir/report.tsv"]),
        ("export-goa-changeset", ["group (1)"],
         ["run", "python", "scripts/export_goa_changeset.py", "--organism", "group (1)",
          "-o", "exports/goa_changeset_group (1).tsv"]),
        ("audit-rhea-review-mappings", ["--genes-dir", "my genes", "--strict"],
         ["run", "python", "-m", "ai_gene_review.validation.rhea_review_mappings",
          "--genes-dir", "my genes", "--strict"]),
        ("rhea-overrides", ["--genes", "my genes", "--tsv", "out dir/o.tsv"],
         ["run", "python", "projects/RHEA/rhea_overrides.py",
          "--genes", "my genes", "--tsv", "out dir/o.tsv"]),
    ],
)
def test_recipe_arguments(tmp_path, recipe, args, expected):
    require_just()
    for name in ("justfile", "project.justfile"):
        shutil.copyfile(ROOT / name, tmp_path / name)
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    for executable in ("uv", "term_validate.sh", "run_term_validator.sh", "run_reference_validator.sh"):
        stub = scripts / executable
        stub.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n')
        stub.chmod(0o755)
    result = subprocess.run(
        ["just", recipe, *args], cwd=tmp_path, check=False, text=True, capture_output=True,
        env={**os.environ, "PATH": str(scripts) + os.pathsep + os.environ["PATH"]},
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[:len(expected)] == expected


@pytest.mark.parametrize(("args", "cached", "commands"), [
    ([], True, ["fetch", "report", "figure"]),
    ([REVIEW, "--no-fetch"], True, ["report", "figure"]),
    (["a --no-fetch b"], True, ["fetch", "report", "figure"]),
    (["--no-fetch"], False, ["fetch", "report", "figure"]),
])
def test_rhea_coverage_fetch_policy(tmp_path, args, cached, commands):
    require_just()
    for name in ("justfile", "project.justfile"):
        shutil.copyfile(ROOT / name, tmp_path / name)
    aro = tmp_path / ".cache/aro/release.yaml"
    aro.parent.mkdir(parents=True)
    aro.touch()
    if cached:
        cache = tmp_path / ".cache/external2go/rhea2go"
        cache.parent.mkdir()
        cache.touch()
    uv = tmp_path / "uv"
    uv.write_text('#!/bin/sh\nprintf "%s\\n" "$4"\n')
    uv.chmod(0o755)
    result = subprocess.run(
        ["just", "rhea-coverage", *args], cwd=tmp_path, check=True, capture_output=True, text=True,
        env={**os.environ, "PATH": str(tmp_path) + os.pathsep + os.environ["PATH"]},
    )
    assert result.stdout.splitlines() == commands
