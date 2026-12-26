"""Tests for ``family.clade_nodes``: PANTHER tree nodes used as clade selectors."""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.module_logic import compile_module, iter_atoms
from ai_gene_review.validation.module_clade_nodes import (
    CladeNodeUse,
    iter_clade_node_uses,
    validate_clade_nodes,
)

# PTN1 is the family root; PTN2 holds leaves PTN3 (P1) and PTN4 (P2); PTN5 (P3) is outside PTN2.
TREE = {
    "leaves": {
        "PTN3": {"uniprot": "P1"},
        "PTN4": {"uniprot": "P2"},
        "PTN5": {"uniprot": "P3"},
    },
    "under": {"PTN1": ["PTN3", "PTN4", "PTN5"], "PTN2": ["PTN3", "PTN4"]},
}


def trees(family: str):
    """Return the test tree for PTHR1 and no tree for any other family."""
    return TREE if family == "PTHR1" else None


def family(nodes, members=("P1",), term="PANTHER:PTHR1:SF2", family_terms=()):
    """Build a family descriptor with clade nodes and representative members."""
    descriptor = {
        "clade_nodes": [{"term": {"id": node, "label": node.split(":")[-1]}} for node in nodes],
        "representative_members": [{"term": {"id": f"UniProtKB:{m}"}} for m in members],
    }
    if term:
        descriptor["term"] = {"id": term}
    if family_terms:
        descriptor["family_terms"] = [{"id": t} for t in family_terms]
    return descriptor


def doc(descriptor):
    """Wrap a family descriptor in a one-step module document."""
    return {"module": {"id": "m", "annotons": [{"id": "a", "participant": {"family": descriptor}}]}}


def check(descriptor):
    """Validate the clade nodes of one family descriptor against the test tree."""
    return validate_clade_nodes(list(iter_clade_node_uses(doc(descriptor))), trees)


def test_iter_clade_node_uses_reads_nodes_families_and_members():
    uses = list(iter_clade_node_uses(doc(family(["PANTHER:PTN2"], members=("P1", "P2")))))
    assert uses == [
        CladeNodeUse(
            path="$.module.annotons[0].participant.family.clade_nodes",
            ptn_curies=("PANTHER:PTN2",),
            families=frozenset({"PTHR1"}),
            representative_accessions=frozenset({"P1", "P2"}),
        )
    ]


def test_node_in_family_with_members_below_passes():
    assert check(family(["PANTHER:PTN2"], members=("P1", "P2"))) == ([], [])


def test_family_can_come_from_family_terms():
    descriptor = family(["PANTHER:PTN2"], term="NCBIfam:TIGR00001", family_terms=("PANTHER:PTHR1",))
    assert check(descriptor) == ([], [])


@pytest.mark.parametrize(
    "descriptor, fragment",
    [
        (family(["PANTHER:PTHR1"]), "expected clade node id PANTHER:PTN<digits>"),
        (family(["PANTHER:PTN2"], term="NCBIfam:TIGR00001"), "names no PANTHER family"),
        (family(["PANTHER:PTN99"]), "PANTHER:PTN99 is not a node of the PANTHER tree of PTHR1"),
        (family(["PANTHER:PTN2"], members=("P1", "P3")), "P3 is in the tree of PTHR1 but below none"),
    ],
)
def test_errors(descriptor, fragment):
    errors, _ = check(descriptor)
    assert len(errors) == 1 and fragment in errors[0]


def test_two_nodes_cover_members_as_a_union():
    assert check(family(["PANTHER:PTN2", "PANTHER:PTN5"], members=("P1", "P3"))) == ([], [])


def test_member_outside_the_tree_warns_but_does_not_block():
    errors, warnings = check(family(["PANTHER:PTN2"], members=("Q9",)))
    assert errors == []
    assert len(warnings) == 1 and "no representative member" in warnings[0]


def test_unavailable_tree_warns_and_checks_nothing():
    errors, warnings = check(family(["PANTHER:PTN2"], term="PANTHER:PTHR7"))
    assert errors == []
    assert len(warnings) == 1 and "tree of PTHR7 is not available" in warnings[0]


def test_atom_carries_clade_node_ids():
    atom = next(iter_atoms(compile_module(doc(family(["PANTHER:PTN2"])))))
    assert atom.clade_node_ids == ("PANTHER:PTN2",)
    assert atom.family_ids == ("PANTHER:PTHR1:SF2",)


def test_label_must_be_the_bare_node_id():
    descriptor = family(["PANTHER:PTN2"])
    descriptor["clade_nodes"][0]["term"]["label"] = "FLAGELLAR CLADE"
    errors, _ = check(descriptor)
    expected = (
        "$.module.annotons[0].participant.family.clade_nodes: "
        "the label of PANTHER:PTN2 must be the bare node id, got 'FLAGELLAR CLADE'"
    )
    assert errors == [expected]


def test_label_is_not_judged_when_the_node_has_no_id():
    descriptor = family(["PANTHER:PTN2"])
    descriptor["clade_nodes"][0]["term"] = {"label": "anything"}
    errors, _ = check(descriptor)
    assert len(errors) == 1 and "got <missing>" in errors[0]


def test_empty_clade_nodes_is_not_a_use():
    assert list(iter_clade_node_uses(doc(family([])))) == []


FIXTURE = yaml.safe_load(Path("tests/input/panther_clade_nodes.yaml").read_text())
RECORDED_NODES = {f"PANTHER:{clade['node']}" for clade in FIXTURE["clades"]}


def modules_with_clade_nodes() -> dict[str, list[CladeNodeUse]]:
    """Every module that declares clade nodes, found by reading the modules themselves."""
    found = {}
    for path in sorted(Path("modules").glob("*.yaml")):
        if "clade_nodes" not in (text := path.read_text()):
            continue
        if uses := list(iter_clade_node_uses(yaml.safe_load(text))):
            found[str(path)] = uses
    return found


CLADE_NODE_MODULES = modules_with_clade_nodes()


def test_flagellar_module_declares_its_two_clade_nodes():
    """Removing either node from the pilot module is a visible change."""
    uses = CLADE_NODE_MODULES["modules/bacterial_flagellar_assembly_export.yaml"]
    assert {curie for use in uses for curie in use.ptn_curies} == {
        "PANTHER:PTN002145799",
        "PANTHER:PTN001252392",
    }


def fixture_tree(family_id: str):
    """The recorded clades of one family as a compact tree (only the recorded nodes are known)."""
    clades = [c for c in FIXTURE["clades"] if c["family"] == family_id]
    if not clades:
        return None
    return {
        "leaves": {leaf["leaf"]: leaf for clade in clades for leaf in clade["leaves"]},
        "under": {clade["node"]: [leaf["leaf"] for leaf in clade["leaves"]] for clade in clades},
    }


@pytest.mark.parametrize("path", sorted(CLADE_NODE_MODULES))
def test_module_clade_nodes_hold_against_recorded_leaf_sets(path):
    """Every clade node a module declares is recorded, and its tree members sit below it.

    The recorded leaf sets stand in for the PANTHER tree while the pinned release
    differs from the one the API serves, when the live check only warns. A module
    that gains a clade node fails here until the node's leaf set is recorded.
    """
    uses = CLADE_NODE_MODULES[path]
    unrecorded = sorted({curie for use in uses for curie in use.ptn_curies} - RECORDED_NODES)
    assert not unrecorded, f"{path}: record the leaf sets of {unrecorded} in tests/input/panther_clade_nodes.yaml"
    assert validate_clade_nodes(uses, fixture_tree) == ([], [])


@pytest.mark.parametrize(
    "node, leaf_count, subfamilies, member",
    [
        ("PTN002145799", 11, {"PTHR34040:SF2", "PTHR34040:SF8"}, "P0AC07"),
        ("PTN001252392", 23, {"PTHR30435:SF2", "PTHR30435:SF29", "PTHR30435:SF33"}, "P0ABX2"),
    ],
)
def test_recorded_clades_match_what_the_flagellar_module_says(node, leaf_count, subfamilies, member):
    """The leaf counts and subfamilies stated in the module descriptions are the recorded ones."""
    clade = next(c for c in FIXTURE["clades"] if c["node"] == node)
    assert len(clade["leaves"]) == leaf_count
    assert {leaf["subfamily"] for leaf in clade["leaves"]} == subfamilies
    assert member in {leaf["uniprot"] for leaf in clade["leaves"]}
