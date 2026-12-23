"""The ASSAY_EVIDENCE pilot schema and its worked examples stay valid."""

from pathlib import Path

import pytest
import yaml
from linkml.validator import validate

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "projects" / "ASSAY_EVIDENCE"
SCHEMA = str(PILOT / "assay_evidence.yaml")
TARGET = "AssayEvidenceCollection"
CATALOG = ROOT / "projects" / "ASSAY_TO_FUNCTION" / "readout_catalog.yaml"

#: ECO ids used in the examples, with labels as looked up in OLS (ECO).
#: A label that drifts from its id fails here rather than passing silently.
ECO_LABELS = {
    "ECO:0000004": "cell fractionation evidence",
    "ECO:0000007": "immunofluorescence evidence",
    "ECO:0000112": "qualitative western immunoblotting evidence",
}


def _examples() -> dict:
    return yaml.safe_load((PILOT / "examples" / "caspase_parp1.yaml").read_text())


def test_worked_examples_conform_to_schema():
    assert not validate(_examples(), SCHEMA, TARGET).results


def test_unknown_attribution_status_is_rejected():
    data = _examples()
    data["records"][0]["attributions"][0]["status"] = "PROBABLY"
    assert validate(data, SCHEMA, TARGET).results


def test_attributions_are_required():
    data = _examples()
    del data["records"][0]["attributions"]
    assert validate(data, SCHEMA, TARGET).results


@pytest.mark.parametrize(
    "path, value",
    [
        (("methods", 0, "id"), "GO:0006915"),
        (("attributions", 0, "gene_product"), "CASP3"),
        (("reference_id",), "PMID16374543"),
    ],
)
def test_identifier_patterns_are_enforced(path, value):
    data = _examples()
    node = data["records"][0]
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    assert validate(data, SCHEMA, TARGET).results


def test_eco_ids_keep_their_looked_up_labels():
    for record in _examples()["records"]:
        for method in record["methods"]:
            assert ECO_LABELS.get(method["id"]) == method["label"], method


def test_readout_classes_exist_in_catalog():
    catalog = yaml.safe_load(CATALOG.read_text())
    classes = catalog["readouts"]
    for record in _examples()["records"]:
        for readout in record["readouts"]:
            if "readout_class" in readout:
                assert readout["readout_class"] in classes, readout


def test_co_active_caspases_each_get_an_attribution():
    first, second = _examples()["records"]
    assert {a["gene_product"] for a in first["attributions"]} == {
        "UniProtKB:P42574",
        "UniProtKB:P55210",
    }
    assert {a["status"] for a in first["attributions"]} == {"UNRESOLVED"}
    assert [a["status"] for a in second["attributions"]] == ["RESOLVED"]
