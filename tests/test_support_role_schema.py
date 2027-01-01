"""The ``support_role`` slot: why a quote is cited for the claim it sits under."""

from pathlib import Path

import pytest
from linkml_runtime.utils.schemaview import SchemaView
from pydantic import ValidationError

from ai_gene_review.datamodel.gene_review_model import SupportingTextInReference

SCHEMA = Path(__file__).resolve().parents[1] / "src/ai_gene_review/schema/gene_review.yaml"


@pytest.mark.parametrize("class_name", ["SupportingText", "SupportingTextInReference", "QuotedText", "Finding"])
def test_quote_classes_carry_support_role(class_name):
    sv = SchemaView(str(SCHEMA))
    slot = sv.induced_slot("support_role", class_name)
    assert slot.range == "SupportRoleEnum"
    assert not slot.required


def test_support_role_values():
    sv = SchemaView(str(SCHEMA))
    assert set(sv.get_enum("SupportRoleEnum").permissible_values) == {
        "SUPPORTS", "CONSISTENT_WITH", "CONTRADICTS"}


@pytest.mark.parametrize("role", [None, "SUPPORTS", "CONSISTENT_WITH", "CONTRADICTS"])
def test_model_accepts_each_role(role):
    item = SupportingTextInReference(reference_id="PMID:1", supporting_text="q", support_role=role)
    assert item.support_role == role


def test_model_rejects_unknown_role():
    with pytest.raises(ValidationError):
        SupportingTextInReference(reference_id="PMID:1", supporting_text="q", support_role="REFUTES")


def test_contradicts_description_states_the_not_row_rule():
    """The per-value text a curator reads must match counts_as_evidence on NOT rows."""
    sv = SchemaView(str(SCHEMA))
    text = " ".join(sv.get_enum("SupportRoleEnum").permissible_values["CONTRADICTS"].description.split())
    assert "withdraws the negation" in text
    assert "MODIFY" in text
