"""The ASSAY_EVIDENCE pilot schema and its worked examples stay valid."""

from pathlib import Path

import yaml
from linkml.validator import validate

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "projects" / "ASSAY_EVIDENCE"
SCHEMA = str(PILOT / "assay_evidence.yaml")
TARGET = "AssayEvidenceCollection"


def _examples() -> dict:
    return yaml.safe_load((PILOT / "examples" / "caspase_parp1.yaml").read_text())


def test_worked_examples_conform_to_schema():
    assert not validate(_examples(), SCHEMA, TARGET).results


def test_unknown_attribution_status_is_rejected():
    data = _examples()
    data["records"][0]["attribution"]["status"] = "PROBABLY"
    assert validate(data, SCHEMA, TARGET).results


def test_attribution_is_required():
    data = _examples()
    del data["records"][0]["attribution"]
    assert validate(data, SCHEMA, TARGET).results


def test_examples_contrast_unresolved_and_resolved_designs():
    statuses = [r["attribution"]["status"] for r in _examples()["records"]]
    assert statuses == ["UNRESOLVED", "RESOLVED"]
