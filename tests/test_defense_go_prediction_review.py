"""Tests for exporting defense-family calls as PredictionReview documents."""

from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from ai_gene_review.cli import app
from ai_gene_review.datamodel.gene_review_model import PredictionReview
from ai_gene_review.defense_go import (
    DefenseFamilyPrediction,
    DefensePredictionTarget,
    build_prediction_review,
    default_registry_path,
    load_registry,
    write_prediction_review,
)
from ai_gene_review.yaml_utils import safe_load

ECOLI = DefensePredictionTarget(
    id="Q46896",
    gene_symbol="ygbT",
    taxon_id="NCBITaxon:83333",
    taxon_label="Escherichia coli K-12",
    locus_tag="b2755",
)


def crispr_call(confidence: float | None = 0.94) -> DefenseFamilyPrediction:
    """Provide one resolvable CRISPR-Cas family call from a named predictor."""
    return DefenseFamilyPrediction(
        family="CRISPR/Cas",
        confidence=confidence,
        source="prokaryotic-immunity-predictor",
    )


def test_automatic_mapping_becomes_one_unadjudicated_prediction_row() -> None:
    """An automatic family mapping exports as a UNC row, not as a verdict."""
    document = build_prediction_review(ECOLI, [crispr_call()])

    assert [row["predicted_term"]["id"] for row in document["predictions"]] == [
        "GO:0099048"
    ]
    row = document["predictions"][0]
    assert row["source_method"] == "prokaryotic-immunity-predictor"
    assert row["predicted_term"]["label"] == "CRISPR-cas system"
    assert row["predicted_term_type"] == "GO_BP"
    assert row["review"]["assessment"] == "UNC"
    assert row["review"]["confidence_score"] == 1
    assert "supported_by" not in row["review"]
    assert document["status"] == "INITIALIZED"


def test_prediction_row_summary_records_family_confidence_and_evidence_policy() -> None:
    """Each row states where the suggestion came from and under what policy."""
    document = build_prediction_review(ECOLI, [crispr_call()])

    summary = document["predictions"][0]["review"]["summary"]
    assert "DEFENSE_FAMILY:CRISPR_CAS" in summary
    assert 'matched from "CRISPR/Cas"' in summary
    assert "confidence 0.94" in summary
    assert "evidence code IEA" in summary
    assert "registry version" in summary
    assert "UNC" in summary


def test_missing_predictor_confidence_is_reported_as_unstated() -> None:
    """A call without a confidence must not be exported as a confident one."""
    document = build_prediction_review(ECOLI, [crispr_call(confidence=None)])

    summary = document["predictions"][0]["review"]["summary"]
    assert "confidence not stated" in summary
    assert "confidence 0" not in summary


def test_exported_document_validates_against_the_prediction_review_schema() -> None:
    """The payload must be a real PredictionReview, not a look-alike mapping."""
    document = build_prediction_review(
        ECOLI, [crispr_call(), DefenseFamilyPrediction(family="CBASS")]
    )

    review = PredictionReview.model_validate(document)
    assert review.id == "Q46896"
    assert review.taxon.label == "Escherichia coli K-12"
    assert review.locus_tag == "b2755"
    assert review.predictions is not None
    assert len(review.predictions) == 1


def test_unmapped_family_is_named_in_the_description_rather_than_dropped() -> None:
    """A review-only family stays visible to curators with its own notes."""
    document = build_prediction_review(
        ECOLI, [DefenseFamilyPrediction(family="Thoeris")]
    )

    assert document["predictions"] == []
    description = document["description"]
    assert "DEFENSE_FAMILY:THOERIS" in description
    assert "Review the effector architecture before assigning GO terms." in description


def test_description_counts_the_emitted_rows_and_names_the_registry_version() -> None:
    """The document says what was exported and from which registry version."""
    registry = load_registry()
    document = build_prediction_review(
        ECOLI,
        [crispr_call(), DefenseFamilyPrediction(family="restriction modification")],
    )

    description = document["description"]
    assert f"registry version {registry.version}" in description
    assert "2 automatic GO suggestion" in description
    assert "UNC" in description


def test_review_only_mapping_is_listed_but_not_emitted_as_a_row(
    tmp_path: Path,
) -> None:
    """A review_only GO mapping is a suggestion to a curator, not a prediction."""
    registry_path = tmp_path / "registry.yaml"
    registry_path.write_text(
        "\n".join(
            [
                'version: "test"',
                "families:",
                "  - id: DEFENSE_FAMILY:TEST",
                "    label: Test family",
                "    go_terms:",
                "      - term:",
                "          id: GO:0051607",
                "          label: defense response to virus",
                "        term_type: GO_BP",
                "        policy: review_only",
                "        rationale: Needs the effector mechanism first.",
            ]
        ),
        encoding="utf-8",
    )
    document = build_prediction_review(
        ECOLI,
        [DefenseFamilyPrediction(family="Test family")],
        registry=load_registry(registry_path),
    )

    assert document["predictions"] == []
    assert "GO:0051607" in document["description"]
    assert "review_only" in document["description"]


def test_one_term_reached_by_two_families_is_a_single_row_naming_both(
    tmp_path: Path,
) -> None:
    """Two family calls mapping to the same term must not duplicate the row."""
    registry_path = tmp_path / "registry.yaml"
    registry_path.write_text(
        "\n".join(
            [
                'version: "test"',
                "families:",
                "  - id: DEFENSE_FAMILY:ONE",
                "    label: One",
                "    go_terms:",
                "      - term: {id: GO:0051607, label: defense response to virus}",
                "        term_type: GO_BP",
                "        evidence_code: IEA",
                "        rationale: First route.",
                "  - id: DEFENSE_FAMILY:TWO",
                "    label: Two",
                "    go_terms:",
                "      - term: {id: GO:0051607, label: defense response to virus}",
                "        term_type: GO_BP",
                "        evidence_code: IEA",
                "        rationale: Second route.",
            ]
        ),
        encoding="utf-8",
    )
    document = build_prediction_review(
        ECOLI,
        [
            DefenseFamilyPrediction(family="One", source="predictor"),
            DefenseFamilyPrediction(family="Two", source="predictor"),
        ],
        registry=load_registry(registry_path),
    )

    assert len(document["predictions"]) == 1
    summary = document["predictions"][0]["review"]["summary"]
    assert "DEFENSE_FAMILY:ONE" in summary
    assert "DEFENSE_FAMILY:TWO" in summary


def test_calls_from_different_methods_stay_separate_rows(tmp_path: Path) -> None:
    """Provenance per method is kept: two predictors are two reviewable rows."""
    document = build_prediction_review(
        ECOLI,
        [
            DefenseFamilyPrediction(family="CRISPR-Cas", source="predictor-a"),
            DefenseFamilyPrediction(family="CRISPR-Cas", source="predictor-b"),
        ],
    )

    assert [row["source_method"] for row in document["predictions"]] == [
        "predictor-a",
        "predictor-b",
    ]


def test_default_source_method_is_used_when_a_call_names_no_predictor() -> None:
    """A call without a source still records which pipeline produced it."""
    document = build_prediction_review(
        ECOLI,
        ["CRISPR-Cas"],
        default_source_method="defense-family-export",
    )

    assert document["predictions"][0]["source_method"] == "defense-family-export"


def test_registry_and_predictor_outputs_are_recorded_as_provenance() -> None:
    """The registry that made the call reviewable is itself provenance."""
    document = build_prediction_review(
        ECOLI,
        [crispr_call()],
        source_documents=[
            "genes/ECOLI/ygbT/ygbT-uniprot.txt",
            "genes/ECOLI/ygbT/ygbT-uniprot.txt",
        ],
    )

    registry_relative = "src/ai_gene_review/defense_go/registry.yaml"
    assert document["source_documents"] == [
        registry_relative,
        "genes/ECOLI/ygbT/ygbT-uniprot.txt",
    ]
    assert default_registry_path().as_posix().endswith(registry_relative)


def test_registry_provenance_is_relative_to_the_project_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Provenance must resolve from any cwd: the validator uses the project root."""
    monkeypatch.chdir(tmp_path)

    document = build_prediction_review(ECOLI, [crispr_call()])

    assert document["source_documents"] == [
        "src/ai_gene_review/defense_go/registry.yaml"
    ]


def test_method_version_and_reference_are_carried_onto_every_row() -> None:
    """Pipeline version and citation belong on the rows a curator reads."""
    document = build_prediction_review(
        ECOLI,
        [crispr_call()],
        source_version="2026-12-22",
        source_reference_id="PMID:40703034",
    )

    row = document["predictions"][0]
    assert row["source_version"] == "2026-12-22"
    assert row["source_reference_id"] == "PMID:40703034"


def test_unknown_family_fails_fast() -> None:
    """An unregistered family must stop the export, not be quietly skipped."""
    with pytest.raises(KeyError, match="Unknown defense family"):
        build_prediction_review(ECOLI, ["Zorya"])


def test_no_calls_exports_an_assessed_absence() -> None:
    """An empty predictor result is still a document, with no fabricated rows."""
    document = build_prediction_review(ECOLI, [])

    assert document["predictions"] == []
    assert "no defense-family calls" in document["description"]


def test_write_prediction_review_round_trips(tmp_path: Path) -> None:
    """The written file must reload as the same payload."""
    document = build_prediction_review(ECOLI, [crispr_call()])
    path = tmp_path / "ygbT-defense-family-predictions-review.yaml"

    write_prediction_review(path, document)

    assert safe_load(path.read_text(encoding="utf-8")) == document
    assert PredictionReview.model_validate(safe_load(path.read_text(encoding="utf-8")))


def test_cli_writes_a_reviewable_document_with_predictor_confidence(
    tmp_path: Path,
) -> None:
    """The CLI is the pipeline entry point: family calls in, review YAML out."""
    output = tmp_path / "ygbT-defense-family-predictions-review.yaml"
    result = CliRunner().invoke(
        app,
        [
            "export-defense-prediction-review",
            "Q46896",
            "ygbT",
            "--taxon-id",
            "NCBITaxon:83333",
            "--taxon-label",
            "Escherichia coli K-12",
            "--family",
            "CRISPR-Cas=0.94",
            "--family",
            "Thoeris",
            "--source-method",
            "prokaryotic-immunity-predictor",
            "--output",
            str(output),
        ],
    )

    assert result.exit_code == 0, result.output
    document = safe_load(output.read_text(encoding="utf-8"))
    assert PredictionReview.model_validate(document)
    assert [row["predicted_term"]["id"] for row in document["predictions"]] == [
        "GO:0099048"
    ]
    assert "confidence 0.94" in document["predictions"][0]["review"]["summary"]
    assert "DEFENSE_FAMILY:THOERIS" in document["description"]


def test_cli_rejects_a_non_numeric_confidence(tmp_path: Path) -> None:
    """A malformed confidence must fail rather than be exported as absent."""
    result = CliRunner().invoke(
        app,
        [
            "export-defense-prediction-review",
            "Q46896",
            "ygbT",
            "--taxon-id",
            "NCBITaxon:83333",
            "--taxon-label",
            "Escherichia coli K-12",
            "--family",
            "CRISPR-Cas=high",
        ],
    )

    assert result.exit_code == 1
    assert "is not a number" in result.output


def test_cli_reports_an_unregistered_family(tmp_path: Path) -> None:
    """An unknown family stops the export; expanding the registry is the fix."""
    result = CliRunner().invoke(
        app,
        [
            "export-defense-prediction-review",
            "Q46896",
            "ygbT",
            "--taxon-id",
            "NCBITaxon:83333",
            "--taxon-label",
            "Escherichia coli K-12",
            "--family",
            "Zorya",
        ],
    )

    assert result.exit_code != 0
    assert isinstance(result.exception, KeyError)
