"""Tests for the source-defect causes that describe a misread paper.

BACKGROUND_CLAIM_CURATED and OVERINTERPRETED_RESULT record how an annotation
misused a sound paper: a background sentence curated as the paper's own result,
or a result read for more than it shows. The quote that the annotation rests
on, with its manuscript section, goes in supported_by.
"""

from pathlib import Path

import pytest
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin

from ai_gene_review.datamodel.gene_review_model import SourceDefect

SCHEMA = Path(__file__).parent.parent / "src/ai_gene_review/schema/gene_review.yaml"


def _defect(**overrides: object) -> dict:
    """A WRONG_REFERENCE defect resting on a background claim, with overrides."""
    defect: dict = {
        "defect_type": "WRONG_REFERENCE",
        "resource": "MGI",
        "slot": "DB:Reference",
        "requested_change": "REPOINT",
        "asserted_value": "PMID:11111",
        "corrected_value": "PMID:22222",
        "cause": "BACKGROUND_CLAIM_CURATED",
        "confidence": "CONFIRMED",
        "explanation": "The paper has no crest experiments; the claim cites PMID:22222.",
        "supported_by": [
            {
                "reference_id": "PMID:11111",
                "supporting_text": "X is an essential regulator of Y",
                "reference_section_type": "ABSTRACT",
            }
        ],
    }
    defect.update(overrides)
    return defect


def _review(defect: dict) -> dict:
    """Minimal GeneReview whose one annotation carries the given source defect."""
    return {
        "id": "Q12345",
        "gene_symbol": "TEST1",
        "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
        "description": "Test gene for source-defect cause validation",
        "references": [
            {"id": "PMID:11111", "title": "Paper whose background was curated"},
            {"id": "PMID:22222", "title": "Earlier paper with the actual evidence"},
        ],
        "existing_annotations": [
            {
                "term": {"id": "GO:0014029", "label": "neural crest formation"},
                "evidence_type": "IMP",
                "original_reference_id": "PMID:11111",
                "review": {
                    "summary": "IMP resting on a background sentence.",
                    "action": "REMOVE",
                    "reason": "The paper has no crest experiments.",
                    "source_defects": [defect],
                },
            }
        ],
    }


def _schema_errors(data: dict) -> list[str]:
    """Strict LinkML schema validation of a GeneReview; returns error messages."""
    validator = Validator(str(SCHEMA), [JsonschemaValidationPlugin(closed=True)], strict=True)
    report = validator.validate(data, "GeneReview")
    return [r.message for r in report.results]


@pytest.mark.parametrize(
    "cause", ["BACKGROUND_CLAIM_CURATED", "OVERINTERPRETED_RESULT"]
)
def test_misreading_causes_validate(cause: str):
    """Both misreading causes pass strict schema validation, section included."""
    assert not _schema_errors(_review(_defect(cause=cause)))


@pytest.mark.parametrize(
    "cause", ["BACKGROUND_CLAIM_CURATED", "OVERINTERPRETED_RESULT"]
)
def test_misreading_causes_in_model(cause: str):
    """The generated model accepts both causes (stored as their string values)."""
    sd = SourceDefect(**_defect(cause=cause))
    assert sd.cause == cause


def test_unknown_cause_rejected():
    """An out-of-enum cause fails schema validation."""
    assert _schema_errors(_review(_defect(cause="BAD_READING")))


def test_invalid_section_rejected():
    """The quote's reference_section_type must be a ManuscriptSection value."""
    bad = _defect()
    bad["supported_by"][0]["reference_section_type"] = "FIGURE_LEGEND_ISH"
    assert _schema_errors(_review(bad))
