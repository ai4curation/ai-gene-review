"""PMID extraction separates well-formed ids from invalid ones."""

import pytest

from ai_gene_review.tools.validate_pmid_references import extract_pmids_from_markdown


@pytest.mark.parametrize(
    "text,valid,invalid",
    [
        ("This references [PMID:12345] and [PMID:67890]", {"PMID:12345", "PMID:67890"}, set()),
        ("Invalid [PMID:xxx12345] and valid [PMID:67890]", {"PMID:67890"}, {"PMID:xxx12345"}),
        (
            "Mixed: [PMID:12345, PMID:xx8232552, PMID:9590172]",
            {"PMID:12345", "PMID:9590172"},
            {"PMID:xx8232552"},
        ),
        ("Without brackets: PMID:12345 and PMID:abc123", {"PMID:12345"}, {"PMID:abc123"}),
        ('Complex: [PMID:12345, "some text"], PMID:67890.', {"PMID:12345", "PMID:67890"}, set()),
        ("All invalid: [PMID:xxx123, PMID:abc456]", set(), {"PMID:xxx123", "PMID:abc456"}),
    ],
)
def test_pmid_extraction(text, valid, invalid):
    assert extract_pmids_from_markdown(text) == (valid, invalid)
