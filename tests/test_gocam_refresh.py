"""Tests for refreshing the GO-CAM cache and computing GO-CAM review freshness.

All offline: the refresh is driven through ``apply_refresh`` with the real
low-level Minerva JSON fixture, edited the way upstream edits a model.
"""

import copy
import json
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from ai_gene_review.cli import app
from ai_gene_review.etl.gocam import (
    apply_refresh,
    content_sha256,
    read_manifest,
    referenced_model_ids,
    review_path,
    seed_gocam_review,
    src_path,
)
from ai_gene_review.gocam_review_freshness import (
    Freshness,
    pin_review,
    review_freshness,
)

FIXTURE = Path(__file__).parent / "input" / "gocam" / "568b0f9600000284.json"
MID = "568b0f9600000284"


@pytest.fixture
def raw() -> dict:
    """Live-shaped low-level JSON of a production model."""
    return json.loads(FIXTURE.read_text())


def _with_annotation(raw: dict, key: str, value: str) -> dict:
    """Copy of ``raw`` with one model-level annotation replaced."""
    edited = copy.deepcopy(raw)
    edited["annotations"] = [a for a in edited["annotations"] if a["key"] != key]
    edited["annotations"].append({"key": key, "value": value})
    return edited


@pytest.fixture
def reviewed_cache(raw, tmp_path) -> Path:
    """A cache holding the fixture model plus a pinned review of it."""
    apply_refresh({MID: raw}, cache_dir=tmp_path, today="2026-01-01")
    seed_gocam_review(MID, cache_dir=tmp_path)
    return tmp_path


def test_first_refresh_adds_and_writes_manifest(raw, tmp_path):
    summary = apply_refresh({MID: raw}, cache_dir=tmp_path, today="2026-01-01")
    assert summary.added == [MID]
    row = read_manifest(tmp_path)[MID]
    assert row["cache_status"] == "current"
    assert row["upstream_state"] == "production"
    assert row["content_sha256"] == content_sha256(src_path(MID, tmp_path))


def test_unchanged_refresh_is_a_noop(raw, reviewed_cache):
    before = src_path(MID, reviewed_cache).read_bytes()
    summary = apply_refresh({MID: raw}, cache_dir=reviewed_cache)
    assert summary.unchanged == 1 and not summary.changed
    assert src_path(MID, reviewed_cache).read_bytes() == before


def test_seeded_review_is_pinned_and_current(reviewed_cache):
    review = yaml.safe_load(review_path(MID, reviewed_cache).read_text())
    assert list(review)[:2] == ["model", "reviewed_version"]
    assert review_freshness(
        review_path(MID, reviewed_cache), reviewed_cache
    ).freshness == (Freshness.CURRENT)


def test_upstream_edit_makes_review_outdated(raw, reviewed_cache):
    edited = _with_annotation(raw, "title", "An edited title")
    summary = apply_refresh({MID: edited}, cache_dir=reviewed_cache)
    assert summary.changed == [MID]
    path = review_path(MID, reviewed_cache)
    assert review_freshness(path, reviewed_cache).freshness == Freshness.OUTDATED
    # A completed re-review re-pins, and the review is current again.
    assert pin_review(MID, cache_dir=reviewed_cache) is False  # no silent repin
    assert pin_review(MID, cache_dir=reviewed_cache, repin=True) is True
    assert review_freshness(path, reviewed_cache).freshness == Freshness.CURRENT


@pytest.mark.parametrize(
    "fetched_for,reason",
    [
        ("deleted", "deleted upstream"),
        ("development", "live state is development"),
        ("dropped", "not in production index"),
    ],
)
def test_withdrawn_reviewed_model_keeps_snapshot(
    raw, reviewed_cache, fetched_for, reason
):
    fetched = {
        "deleted": {MID: None},
        "development": {MID: _with_annotation(raw, "state", "development")},
        "dropped": {},
    }[fetched_for]
    review_before = review_path(MID, reviewed_cache).read_text()
    summary = apply_refresh(
        fetched, cache_dir=reviewed_cache, referenced={MID}, today="2026-02-02"
    )
    assert summary.withdrawn_kept == [MID]
    assert src_path(MID, reviewed_cache).exists()
    assert review_path(MID, reviewed_cache).read_text() == review_before
    row = read_manifest(reviewed_cache)[MID]
    assert (row["cache_status"], row["withdrawn_reason"]) == ("withdrawn", reason)
    assert row["withdrawn_since"] == "2026-02-02"
    path = review_path(MID, reviewed_cache)
    assert review_freshness(path, reviewed_cache).freshness == Freshness.WITHDRAWN
    # A later refresh keeps the original withdrawal date.
    apply_refresh(
        fetched, cache_dir=reviewed_cache, referenced={MID}, today="2026-03-03"
    )
    assert read_manifest(reviewed_cache)[MID]["withdrawn_since"] == "2026-02-02"


def test_withdrawn_unreferenced_model_is_removed(raw, tmp_path):
    apply_refresh({MID: raw}, cache_dir=tmp_path)
    summary = apply_refresh({}, cache_dir=tmp_path, referenced=set())
    assert summary.withdrawn_removed == [MID]
    assert not src_path(MID, tmp_path).parent.exists()
    assert MID not in read_manifest(tmp_path)


def test_referenced_model_ids(tmp_path):
    (tmp_path / "gocams" / "R1").mkdir(parents=True)
    (tmp_path / "gocams" / "R1" / "R1-review.yaml").write_text("model: gomodel:R1\n")
    (tmp_path / "modules").mkdir()
    (tmp_path / "modules" / "m.yaml").write_text(
        "nodes:\n- id: n\n  gocam_associations:\n  - model: gomodel:M1\n"
    )
    gene = tmp_path / "genes" / "human" / "G"
    gene.mkdir(parents=True)
    (gene / "G-ai-review.yaml").write_text(
        "existing_annotations:\n- review:\n    decomposed_into:\n"
        "      gocam_associations:\n      - model: G1\n"
    )
    assert referenced_model_ids(tmp_path, tmp_path / "gocams") == {"R1", "M1", "G1"}


def test_unpinned_review(reviewed_cache):
    path = review_path(MID, reviewed_cache)
    review = yaml.safe_load(path.read_text())
    del review["reviewed_version"]
    path.write_text(yaml.dump(review, sort_keys=False))
    assert review_freshness(path, reviewed_cache).freshness == Freshness.UNPINNED
    assert pin_review(MID, cache_dir=reviewed_cache) is True
    assert review_freshness(path, reviewed_cache).freshness == Freshness.CURRENT


def test_cli_status_warns_but_exits_zero(raw, reviewed_cache):
    apply_refresh(
        {MID: _with_annotation(raw, "title", "Edited")}, cache_dir=reviewed_cache
    )
    result = CliRunner().invoke(
        app, ["gocam-review-status", "--cache-dir", str(reviewed_cache)]
    )
    assert result.exit_code == 0, result.output
    assert "OUTDATED" in result.output and MID in result.output


def test_cli_pin(reviewed_cache):
    result = CliRunner().invoke(
        app, ["pin-gocam-reviews", "--cache-dir", str(reviewed_cache)]
    )
    assert result.exit_code == 0, result.output
    assert "Pinned 0 of 1" in result.output


def test_upstream_reordering_is_not_a_change(raw, reviewed_cache):
    """Live JSON lists individuals in no stable order; that must not outdate a review."""
    shuffled = copy.deepcopy(raw)
    shuffled["individuals"] = list(reversed(shuffled["individuals"]))
    shuffled["facts"] = list(reversed(shuffled["facts"]))
    before = src_path(MID, reviewed_cache).read_bytes()
    summary = apply_refresh({MID: shuffled}, cache_dir=reviewed_cache)
    assert summary.unchanged == 1 and not summary.changed
    assert src_path(MID, reviewed_cache).read_bytes() == before
    path = review_path(MID, reviewed_cache)
    assert review_freshness(path, reviewed_cache).freshness == Freshness.CURRENT
