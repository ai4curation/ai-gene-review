"""The ASSAY_EVIDENCE pilot schema and its worked examples stay valid."""

from pathlib import Path
from typing import Any

import pytest
import yaml
from linkml.validator import validate

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "projects" / "ASSAY_EVIDENCE"
SCHEMA = str(PILOT / "assay_evidence.yaml")
TARGET = "AssayEvidenceCollection"


RECORD: dict[str, Any] = {
    "id": "PMID_1-time-course",
    "reference_id": "PMID:1",
    "evidence_depth": "ABSTRACT_ONLY",
    "methods": [{"id": "ECO:0000004", "label": "cell fractionation evidence"}],
    "system": {"kind": "CELL_LINE", "description": "x"},
    "perturbations": [{"kind": "STIMULUS", "selective": False, "description": "x"}],
    "readouts": [{"description": "x"}],
    "attribution": {"gene_product": "UniProtKB:P42574", "status": "UNRESOLVED", "co_varying": ["UniProtKB:P55210"], "basis": "x"},
}


@pytest.mark.parametrize("path", sorted((PILOT / "examples").glob("*.yaml")), ids=lambda p: p.stem)
def test_worked_examples_conform_to_schema(path):
    assert not validate(yaml.safe_load(path.read_text()), SCHEMA, TARGET).results


@pytest.mark.parametrize(
    "attribution,valid",
    [
        (RECORD["attribution"], True),
        ({**RECORD["attribution"], "status": "PROBABLY"}, False),
        (None, False),
    ],
)
def test_attribution_is_required_and_its_status_controlled(attribution, valid):
    record = {k: v for k, v in RECORD.items() if k != "attribution"}
    if attribution:
        record["attribution"] = attribution
    assert (not validate({"records": [record]}, SCHEMA, TARGET).results) is valid
