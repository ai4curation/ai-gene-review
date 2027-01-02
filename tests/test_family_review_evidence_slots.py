"""Every FamilyReview claim class that states a verdict carries checkable quotes.

Node assessments and subfamily divergence calls used to have no ``supported_by``
slot, so their evidence could live only in free-text reasons that the reference
validator never reads. These tests keep the slot on each class that makes a claim.
"""

from pathlib import Path

import pytest
from linkml_runtime.utils.schemaview import SchemaView

SCHEMA = Path(__file__).resolve().parents[1] / "src/ai_gene_review/schema/family_review.yaml"


@pytest.mark.parametrize(
    "class_name",
    ["NodeAssessment", "Subfamily", "TermAssessment", "MemberException", "FunctionRequirement"],
)
def test_claim_classes_have_supported_by(class_name):
    sv = SchemaView(str(SCHEMA))
    assert "supported_by" in sv.class_slots(class_name), class_name


def test_supported_by_is_a_list_of_quotes():
    sv = SchemaView(str(SCHEMA))
    slot = sv.induced_slot("supported_by", "NodeAssessment")
    assert slot.range == "QuotedText"
    assert sv.induced_slot("supporting_text", "QuotedText").required
    assert slot.multivalued


# --- what a control states about the site ----------------------------------
#
# A control used to be able to state one position whatever the site's size, and
# nothing else. ``site_residues`` lets it report the site position by position,
# each tied to the anchor position it answers for, and ``site_absent`` lets a
# negative control say the region is not in the protein at all.


def test_a_control_can_report_the_site_position_by_position():
    sv = SchemaView(str(SCHEMA))
    assert "site_residues" in sv.class_slots("ProteinRef")
    slot = sv.induced_slot("site_residues", "ProteinRef")
    assert slot.range == "ControlResidue" and slot.multivalued
    assert list(sv.class_slots("ControlResidue")) == [
        "anchor_position", "position", "control_residue"
    ]


@pytest.mark.parametrize("slot_name", ["anchor_position", "position", "control_residue"])
def test_every_part_of_a_reported_position_is_required(slot_name):
    """A half-stated entry would be as unverifiable as the prose it replaces."""
    sv = SchemaView(str(SCHEMA))
    assert sv.induced_slot(slot_name, "ControlResidue").required


def test_a_reported_position_is_in_the_controls_own_numbering():
    """The commonest control error is copying the anchor's number, so say so here."""
    sv = SchemaView(str(SCHEMA))
    assert "own sequence" in sv.induced_slot("position", "ControlResidue").description


def test_a_negative_control_can_say_the_region_is_absent():
    sv = SchemaView(str(SCHEMA))
    assert sv.induced_slot("site_absent", "ProteinRef").range == "boolean"


def test_a_review_using_the_new_control_slots_validates(tmp_path):
    """The slots are usable in a document, not just present in the schema.

    The proteins here are placeholders: this checks the document shape, and real
    accessions with unverified positions would read as claims about real proteins.
    """
    import subprocess

    import yaml

    review = {
        "family_id": "PANTHER:PTHR00001",
        "family_name": "TEST FAMILY",
        "functional_coherence": "MOSTLY_COHERENT",
        "review_status": "DRAFT",
        "reference_protein": {"id": "UniProtKB:P00001"},
        "residue_sites": [{
            "site_id": "metal_pair",
            "site_source": "UNIPROT_FEATURE",
            "residues": [
                {"position": 410, "expected": ["H"], "role": "metal ligand"},
                {"position": 530, "expected": ["C"], "role": "nucleophile"},
            ],
            "positive_controls": [{
                "id": "UniProtKB:P00002",
                "site_residues": [
                    {"anchor_position": 410, "position": 60, "control_residue": "H"},
                    {"anchor_position": 530, "position": 176, "control_residue": "C"},
                ],
            }],
            "negative_controls": [{"id": "UniProtKB:P00003", "site_absent": True}],
        }],
    }
    path = tmp_path / "PTHR00001-review.yaml"
    path.write_text(yaml.safe_dump(review, sort_keys=False))
    done = subprocess.run(
        ["uv", "run", "linkml-validate", "--schema", str(SCHEMA),
         "--target-class", "FamilyReview", str(path)],
        capture_output=True, text=True,
    )
    assert done.returncode == 0, done.stdout + done.stderr
