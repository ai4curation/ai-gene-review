"""Tests for projects/ANTIMICROBIAL_RESISTANCE/rhea_coverage.py (Rhea/rhea2go coverage of CARD entries).

All offline, on small fixtures: no UniProt, Rhea or GO downloads.
"""

import importlib.util
import sys
from pathlib import Path

import pytest

AR_DIR = Path(__file__).resolve().parents[1] / "projects/ANTIMICROBIAL_RESISTANCE"


def _load_module(name: str):
    """Load a project script as a module (projects/ is not an importable package)."""
    sys.path.insert(0, str(AR_DIR))
    spec = importlib.util.spec_from_file_location(name, AR_DIR / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


rc = _load_module("rhea_coverage")

DIRECTIONS = "RHEA_ID_MASTER\tRHEA_ID_LR\tRHEA_ID_RL\tRHEA_ID_BI\n12665\t12666\t12667\t12668\n50004\t50005\t50006\t50007\n"


@pytest.fixture
def directions():
    return rc.parse_rhea_directions(DIRECTIONS)


@pytest.mark.parametrize(
    "rhea_id,master",
    [
        ("RHEA:12665", "RHEA:12665"),
        ("RHEA:12668", "RHEA:12665"),
        ("RHEA:50005", "RHEA:50004"),
        ("RHEA:9", "RHEA:9"),
    ],
)
def test_master_ids_come_from_the_directions_file(directions, rhea_id, master):
    """A master id is not always a multiple of four (RHEA:12665), so arithmetic would be wrong."""
    assert rc.rhea_master(rhea_id, directions) == master


def test_external2go_keys_are_normalised(directions):
    text = (
        "! Generated on X with data version: 'releases/2026-07-26'\n"
        "RHEA:12666 > GO:aminoglycoside 3-N-acetyltransferase activity ; GO:0046353\n"
        "RHEA:50004 > GO:foo activity ; GO:0000001\n"
    )
    mapping, labels, version = rc.parse_external2go(text, directions)
    assert mapping == {"RHEA:12665": {"GO:0046353"}, "RHEA:50004": {"GO:0000001"}}
    assert labels["GO:0046353"] == "aminoglycoside 3-N-acetyltransferase activity"
    assert version == "releases/2026-07-26"


def test_go_edit_xrefs_skip_obsolete_terms():
    obo = (
        "[Term]\nid: GO:1\nname: x activity\nxref: EC:2.1.1.179\nxref: RHEA:42772\n\n"
        "[Term]\nid: GO:2\nname: obsolete y\nxref: RHEA:42776\nis_obsolete: true\n\n"
        "[Typedef]\nid: part_of\nxref: RHEA:1\n"
    )
    assert rc.parse_go_edit_xrefs(obo) == [
        {
            "id": "GO:1",
            "label": "x activity",
            "rhea": ["RHEA:42772"],
            "ec": ["2.1.1.179"],
        }
    ]


@pytest.mark.parametrize(
    "text,expected",
    [
        ("2.3.1.-", ["2.3.1.-"]),
        ("1.14.13.231; 2.7.-.-", ["1.14.13.231", "2.7.-.-"]),
        ("", []),
    ],
)
def test_partial_ec_numbers_are_kept(text, expected):
    assert rc.parse_ecs(text) == expected


@pytest.mark.parametrize(
    "rhea,status",
    [
        ([], "NO_RHEA"),
        (["RHEA:4"], "ALL_MAPPED"),
        (["RHEA:4", "RHEA:8"], "SOME_MAPPED"),
        (["RHEA:8"], "NONE_MAPPED"),
    ],
)
def test_rhea_status(rhea, status):
    assert rc.rhea_status(rhea, {"RHEA:4": {"GO:1"}}) == status


ANCESTORS = {
    "GO:0047921": {
        "GO:0034069",
        "GO:0016747",
    },  # 2'-N-AAC is_a aminoglycoside N-AT is_a acyltransferase
    "GO:0034069": {"GO:0016747"},
    "GO:0008988": {"GO:0008168"},
}


def test_uncovered_drops_terms_a_reaction_term_entails():
    """aro2go's aminoglycoside N-AT is covered when rhea2go gives the 2'-specific term."""
    assert rc.uncovered({"GO:0034069", "GO:0046677"}, {"GO:0047921"}, ANCESTORS) == {
        "GO:0046677"
    }


@pytest.mark.parametrize(
    "term,reaction_mf,relation",
    [
        ("GO:0034069", set(), "adds"),
        ("GO:0034069", {"GO:0016747"}, "refines"),
        ("GO:0008988", {"GO:0052912"}, "differs"),
    ],
)
def test_mf_relation(term, reaction_mf, relation):
    assert rc.mf_relation(term, reaction_mf, ANCESTORS) == relation


def test_uniprot_catalytic_activity_parsing():
    text = (
        "CATALYTIC ACTIVITY: Reaction=spectinomycin + ATP = 9-O-adenylylspectinomycin + diphosphate; "
        "Xref=Rhea:RHEA:63228, ChEBI:CHEBI:30616; Evidence={ECO:0000269|PubMed:1659306}; "
        "CATALYTIC ACTIVITY: Reaction=x = y; Xref=Rhea:RHEA:42772, ChEBI:CHEBI:1; EC=2.1.1.179;"
    )
    assert rc.uniprot_reactions(text) == {
        "RHEA:63228": (
            "spectinomycin + ATP = 9-O-adenylylspectinomycin + diphosphate",
            "",
        ),
        "RHEA:42772": ("x = y", "2.1.1.179"),
    }
