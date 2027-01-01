"""Tests for ranking reviewed GO-CAM models by activity verdict."""

import csv
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from ai_gene_review.cli import app
from ai_gene_review.gocam_rank import rank_gocams


def _activity(verdict=None, **extra):
    return {"activity_id": "a", **({"verdict": verdict} if verdict else {}), **extra}


REVIEWS = {
    "perfect": [_activity("OK"), _activity("OK")],
    "single_wrong": [_activity("WRONG")],
    # Five models tied at 0.5, listed here from last to first expected.
    "tie_b": [_activity("UNCERTAIN")] * 2,
    "tie_a": [_activity("UNCERTAIN")] * 2,
    "tie_flags": [_activity("UNCERTAIN", qc_flags=["GENERIC_MF"]), _activity("UNCERTAIN")],
    "tie_conflict": [_activity("UNCERTAIN", consistency="CONFLICT"), _activity("UNCERTAIN")],
    "tie_wrong": [_activity("OK"), _activity("WRONG")],
    "unassessed": [_activity()],
    "partly_assessed": [_activity("OK"), _activity("OK"), _activity("UNCERTAIN"), _activity()],
}


@pytest.fixture
def gocams(tmp_path: Path) -> Path:
    """Reviewed models plus one cached model without a review."""
    root = tmp_path / "gocams"
    for model_id, activities in REVIEWS.items():
        (root / model_id).mkdir(parents=True)
        (root / model_id / f"{model_id}-review.yaml").write_text(
            yaml.safe_dump({"model": model_id, "title": model_id, "activity_reviews": activities})
        )
    (root / "unreviewed").mkdir()
    (root / "unreviewed" / "unreviewed-src.yaml").write_text("id: unreviewed\n")
    return root


def test_ranks_worst_first_with_tie_breakers(gocams: Path) -> None:
    assert [row.model_id for row in rank_gocams(gocams)] == [
        "single_wrong",
        "tie_wrong",
        "tie_conflict",
        "tie_flags",
        "tie_a",
        "tie_b",
        "partly_assessed",
        "perfect",
    ]


def test_min_activities_counts_only_assessed_activities(gocams: Path) -> None:
    assert [row.model_id for row in rank_gocams(gocams, min_activities=3)] == ["partly_assessed"]
    assert rank_gocams(gocams, min_activities=4) == []


def test_unassessed_activities_are_counted_separately(gocams: Path) -> None:
    rows = {row.model_id: (row.assessed, row.unassessed) for row in rank_gocams(gocams)}
    assert rows["partly_assessed"] == (3, 1)
    assert rows["perfect"] == (2, 0)


def test_malformed_review_error_names_the_file(gocams: Path) -> None:
    bad = gocams / "perfect" / "perfect-review.yaml"
    bad.write_text("activity_reviews: [1\nmodel: x")
    with pytest.raises(yaml.YAMLError, match="perfect-review.yaml"):
        rank_gocams(gocams)


def test_cli_prints_tsv_with_limit(gocams: Path) -> None:
    result = CliRunner().invoke(
        app, ["rank-gocams", "--gocams-dir", str(gocams), "--min-activities", "2", "--limit", "2"]
    )
    assert result.exit_code == 0, result.output
    reader = csv.DictReader(result.stdout.splitlines(), delimiter="\t")
    assert reader.fieldnames == [
        "score",
        "model_id",
        "assessed",
        "unassessed",
        "ok",
        "uncertain",
        "wrong",
        "conflicts",
        "qc_flags",
        "status",
        "taxon",
        "title",
    ]
    rows = list(reader)
    assert [(r["model_id"], r["score"]) for r in rows] == [
        ("tie_wrong", "0.500"),
        ("tie_conflict", "0.500"),
    ]


def test_cli_writes_output_file(gocams: Path, tmp_path: Path) -> None:
    out = tmp_path / "reports" / "rank.tsv"
    result = CliRunner().invoke(
        app, ["rank-gocams", "--gocams-dir", str(gocams), "-o", str(out)]
    )
    assert result.exit_code == 0, result.output
    assert len(out.read_text().splitlines()) == 9


def test_cli_rejects_missing_directory(tmp_path: Path) -> None:
    result = CliRunner().invoke(app, ["rank-gocams", "--gocams-dir", str(tmp_path / "nope")])
    assert result.exit_code != 0
