"""Unit tests for shared justfile quoting assertions."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.justfile_quoting import find_unquoted_recipe_path_interpolations


REVIEW = "genes/ANOGA/e(y)2/e(y)2-ai-review.yaml"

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


@pytest.mark.parametrize(
    ("recipe", "args", "path_names", "expected"),
    [
        ("validate-terms", [REVIEW], {"file"}, ["validate-data", REVIEW]),
        ("validate-references", [REVIEW], {"file"}, ["validate", "data", REVIEW]),
        ("backfill-isoforms", ["ANOGA", "e(y)2"], {"organism", "gene"},
         ["run", "ai-gene-review", "backfill-isoforms", REVIEW]),
        ("backfill-record-sections", ["--dry-run", REVIEW], {"args"},
         ["run", "ai-gene-review", "backfill-record-sections", "--dry-run", REVIEW]),
        ("litscan-validate-gene-gap", [], {"paths"},
         ["run", "ai-gene-review", "litscan", "validate-gene-gap", "conf/litscan/gene_gap.yaml"]),
    ],
)
def test_per_gene_recipe_arguments(tmp_path, recipe, args, path_names, expected):
    root = Path(__file__).resolve().parents[1]
    source = (root / "project.justfile").read_text()
    body = source.split(f"\n{recipe} ", 1)[1].split("\n\n", 1)[0]
    assert not find_unquoted_recipe_path_interpolations(body, path_names)
    if shutil.which("just") is None:
        pytest.skip("just is not installed")
    for name in ("justfile", "project.justfile"):
        shutil.copyfile(root / name, tmp_path / name)
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    for executable in ("uv", "run_term_validator.sh", "run_reference_validator.sh"):
        stub = scripts / executable
        stub.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n')
        stub.chmod(0o755)
    result = subprocess.run(
        ["just", recipe, *args], cwd=tmp_path, check=True, text=True, capture_output=True,
        env={**os.environ, "PATH": str(scripts) + os.pathsep + os.environ["PATH"]},
    )
    assert result.stdout.splitlines()[:len(expected)] == expected
