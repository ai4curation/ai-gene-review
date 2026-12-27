"""The ASSAY_EVIDENCE pilot schema and its worked examples stay valid."""

from pathlib import Path

import pytest
import yaml
from linkml.validator import validate

from tests.frozen_repo import FROZEN_REPO

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "projects" / "ASSAY_EVIDENCE"
SCHEMA = str(PILOT / "assay_evidence.yaml")
TARGET = "AssayEvidenceCollection"
CATALOG = ROOT / "projects" / "ASSAY_TO_FUNCTION" / "readout_catalog.yaml"

#: ECO ids used in the examples, with labels as returned by OLS for the ECO
#: ontology on 2026-12-22:
#:   https://www.ebi.ac.uk/ols4/ontologies/eco/classes?obo_id=ECO:0000004
#:   https://www.ebi.ac.uk/ols4/ontologies/eco/classes?obo_id=ECO:0000007
#:   https://www.ebi.ac.uk/ols4/ontologies/eco/classes?obo_id=ECO:0000112
#: This catches drift between the examples and the looked-up labels. It does not
#: re-check ECO itself, which needs an ontology-bound enum (an open question).
ECO_LABELS = {
    "ECO:0000004": "cell fractionation evidence",
    "ECO:0000007": "immunofluorescence evidence",
    "ECO:0000112": "qualitative western immunoblotting evidence",
}


def _examples() -> dict:
    """A frozen example, for tests that break one value of it."""
    path = FROZEN_REPO / "projects/ASSAY_EVIDENCE/examples/caspase_parp1.yaml"
    return yaml.safe_load(path.read_text())


LIVE_EXAMPLES = sorted((PILOT / "examples").glob("*.yaml"))


def _live_records() -> list[dict]:
    return [r for p in LIVE_EXAMPLES for r in yaml.safe_load(p.read_text())["records"]]


def test_frozen_example_is_valid():
    assert not validate(_examples(), SCHEMA, TARGET).results


@pytest.mark.parametrize("path", LIVE_EXAMPLES, ids=lambda p: p.stem)
def test_worked_examples_conform_to_schema(path):
    assert not validate(yaml.safe_load(path.read_text()), SCHEMA, TARGET).results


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
        (("attributions", 0, "gene_product"), "UniProtKB:CASP3"),
        (("attributions", 0, "co_varying", 0), "CASP7"),
        (("attributions", 0, "co_varying", 0), "UniProtKB:CASP7"),
    ],
)
def test_identifier_patterns_are_enforced(path, value):
    data = _examples()
    node = data["records"][0]
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    assert validate(data, SCHEMA, TARGET).results


def test_perturbation_target_pattern_is_enforced():
    data = _examples()
    data["records"][1]["perturbations"][0]["targets"] = ["CASP7"]
    assert validate(data, SCHEMA, TARGET).results


def test_catalog_axis_values_map_to_one_permissible_value():
    schema = yaml.safe_load(Path(SCHEMA).read_text())
    allowed = {
        "proximity": set(schema["enums"]["ProximityEnum"]["permissible_values"]),
        "convergence": set(schema["enums"]["ConvergenceEnum"]["permissible_values"]),
    }
    catalog = yaml.safe_load(CATALOG.read_text())["readouts"]
    for name, entry in catalog.items():
        for axis, values in allowed.items():
            if axis in entry:
                assert str(entry[axis]).upper() in values, (name, axis, entry[axis])


def test_abstract_only_not_supported_needs_no_verdict_changing_unseen_arm():
    for record in _live_records():
        if record["perturbation_coverage"] != "AS_STATED":
            continue
        open_arms = [
            arm for arm in record.get("unseen_arms_considered", [])
            if arm["could_change_verdict"]
        ]
        if open_arms:
            verdicts = {c["verdict"] for c in record.get("claims", [])}
            assert "NOT_SUPPORTED" not in verdicts, record["id"]


def test_eco_ids_keep_their_looked_up_labels():
    for record in _live_records():
        for method in record["methods"]:
            assert ECO_LABELS.get(method["id"], method["label"]) == method["label"], method


def test_readout_classes_exist_in_catalog():
    catalog = yaml.safe_load(CATALOG.read_text())
    classes = catalog["readouts"]
    for record in _live_records():
        for readout in record["readouts"]:
            if "readout_class" in readout:
                assert readout["readout_class"] in classes, readout
