"""Tests for the check that a subfamily's ``clade_node_id`` is its clade root.

The logic tests run on a nine-leaf tree built in the test, so they are offline and
deterministic. One test reads the real PANTHER 19.0 release database and skips cleanly
when that cache (``just fetch-panther-release``) is absent.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation.module_validator import PaintAnnotationRow

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    FamilyTree,
    PantherRelease,
    parse_tree,
)
from ai_gene_review.validation.family_residue_validator import (
    CLADE_NODE_BASELINE,
    Outcome,
    ResidueCheck,
    baseline_key,
    blocking_failures,
    check_clade_nodes,
    load_clade_node_baseline,
    main,
    write_clade_node_baseline,
)

# AN0 (unassigned root)
# ├── AN1  SF1 ── AN2 SF1 (L1, L2), L3 SF1
# ├── AN4  SF2 ── AN5 SF3 (L4, L5), L6 SF2      SF3 is nested inside SF2
# └── AN7  ---- L7 SF4, AN8 ---- (L8 SF4, L9 SF5)  SF4 is split in two
NEWICK = (
    "(((L1:1,L2:1):1[&&NHX:Ev=0>1:ID=AN2],L3:1):1[&&NHX:Ev=0>1:ID=AN1],"
    "((L4:1,L5:1):1[&&NHX:Ev=0>1:ID=AN5],L6:1):1[&&NHX:Ev=0>1:ID=AN4],"
    "(L7:1,(L8:1,L9:1):1[&&NHX:Ev=0>1:ID=AN8]):1[&&NHX:Ev=0>1:ID=AN7])"
    "[&&NHX:Ev=0>1:ID=AN0];"
)
LABELS = {
    "AN0": "", "AN1": "SF1", "AN2": "SF1", "L1": "SF1", "L2": "SF1", "L3": "SF1",
    "AN4": "SF2", "AN5": "SF3", "L4": "SF3", "L5": "SF3", "L6": "SF2",
    "AN7": "", "L7": "SF4", "AN8": "", "L8": "SF4", "L9": "SF5",
}  # fmt: skip


def _tree() -> FamilyTree:
    """The test family PTHR1, with each node's PTN named after its AN id."""
    table = {
        an: (an.replace("AN", "PTN").replace("L", "PTN10"), f"PTHR1:{sf}" if sf else "")
        for an, sf in LABELS.items()
    }
    return FamilyTree.build("PTHR1", parse_tree(NEWICK), table)


def _review(subfamily: str | None, node: str | None) -> dict:
    """A family review with one subfamily entry."""
    entry: dict = {}
    if subfamily:
        entry["subfamily_id"] = f"PANTHER:PTHR1:{subfamily}"
    if node:
        entry["clade_node_id"] = f"PANTHER:{node}"
    return {"family_id": "PANTHER:PTHR1", "subfamilies": [entry]}


@pytest.mark.parametrize(
    "subfamily,node,outcome,fragment",
    [
        # the subfamily's own root
        ("SF1", "PTN1", Outcome.PASS, "is the root of PTHR1:SF1"),
        # a nested subfamily below the root is reported, not held against it
        ("SF2", "PTN4", Outcome.PASS, "2 leaves of nested subfamilies"),
        ("SF3", "PTN5", Outcome.PASS, "is the root of PTHR1:SF3"),
        # a node below the root that misses some of the subfamily's leaves
        ("SF1", "PTN2", Outcome.FAIL, "covers 2 of the subfamily's 3 leaves"),
        # a node above the root that takes in other subfamilies
        ("SF1", "PTN0", Outcome.FAIL, "6 leaves of other subfamilies"),
        # the root of a different subfamily
        ("SF1", "PTN4", Outcome.FAIL, "none of the 3 leaves of PTHR1:SF1"),
        # a node the family's tree does not have
        ("SF1", "PTN999", Outcome.FAIL, "is not a node of the PTHR1 tree"),
        # a subfamily PANTHER places at two separate roots cannot have one clade root
        ("SF4", "PTN7", Outcome.UNRESOLVED, "2 separate roots"),
        ("SF4", "PTN8", Outcome.UNRESOLVED, "covers 1 of the subfamily's 2 leaves"),
        # a subfamily the release tree does not label
        ("SF9", "PTN1", Outcome.UNRESOLVED, "labels no node PTHR1:SF9"),
        # no subfamily id: only the node's membership can be checked
        (None, "PTN1", Outcome.PASS, "no subfamily_id"),
    ],
)
def test_clade_node_outcomes(
    subfamily: str | None, node: str, outcome: Outcome, fragment: str
) -> None:
    """Each placement of a clade node gets the outcome its relation to the subfamily implies."""
    [result] = check_clade_nodes(_review(subfamily, node), _tree())
    assert result.kind == "CLADE_NODE"
    assert result.outcome is outcome, result.message
    assert fragment in result.message


def test_wrong_node_names_the_expected_root() -> None:
    """A failure says which node PANTHER puts at the subfamily's root."""
    [result] = check_clade_nodes(_review("SF1", "PTN2"), _tree())
    assert "PANTHER:PTN1" in result.message


def test_node_in_another_family_is_named() -> None:
    """A PTN from another family's tree says where it does sit."""
    [result] = check_clade_nodes(
        _review("SF1", "PTN999"), _tree(), locate=lambda ptn: ("PTHR2", "AN3")
    )
    assert result.outcome is Outcome.FAIL
    assert "sits in PTHR2" in result.message


def test_node_in_own_paint_slice_but_other_tree_is_unresolved() -> None:
    """PAINT attaches the node to this family while the release tree files it elsewhere.

    That is a discrepancy to report, not a wrong id (the PTHR23048:SF47 case). Rows of
    another family's slice for the same node do not count, so a node with no row in this
    family's own slice still fails.
    """

    def row(family: str) -> PaintAnnotationRow:
        return PaintAnnotationRow(
            family=family,
            node_curie="PANTHER:PTN999",
            go_id="GO:0000001",
            aspect="F",
            evidence="IBD",
            negated=False,
            seeds="",
            source_path=Path("x.tsv"),
        )

    own, other = row("PTHR1"), row("PTHR2")
    locate = lambda ptn: ("PTHR2", "AN3")  # noqa: E731
    [attested] = check_clade_nodes(
        _review("SF1", "PTN999"),
        _tree(),
        locate=locate,
        paint_index={"PANTHER:PTN999": [own, own, other]},
    )
    assert attested.outcome is Outcome.UNRESOLVED
    assert "cited by 2 row(s) in the PTHR1 PAINT slice" in attested.message
    assert "files it under PTHR2" in attested.message
    [unattested] = check_clade_nodes(
        _review("SF1", "PTN999"),
        _tree(),
        locate=locate,
        paint_index={"PANTHER:PTN999": [other]},
    )
    assert unattested.outcome is Outcome.FAIL


def test_missing_tree_is_unresolved_and_absent_node_is_skipped() -> None:
    """No tree means nothing can be decided; no clade_node_id means nothing to check."""
    [result] = check_clade_nodes(_review("SF1", "PTN1"), None)
    assert result.outcome is Outcome.UNRESOLVED
    assert check_clade_nodes(_review("SF1", None), _tree()) == []


def test_only_baselined_clade_node_failures_do_not_block() -> None:
    """A CLADE_NODE failure blocks unless that exact entry is in the baseline."""
    [fail] = check_clade_nodes(_review("SF1", "PTN2"), _tree())
    # A kind no real check emits, so this hand-made FAIL is not booked as coverage.
    other = ResidueCheck(
        "F", "s", "P1", 1, [], None, Outcome.FAIL, "m", kind="TEST_ONLY"
    )
    assert blocking_failures([fail]) == [fail]
    baseline = frozenset({baseline_key(fail)})
    assert blocking_failures([fail, other], baseline) == [other]
    # The same family and subfamily with a different wrong node is a new failure.
    [moved] = check_clade_nodes(_review("SF1", "PTN0"), _tree())
    assert moved.outcome is Outcome.FAIL
    assert blocking_failures([moved], baseline) == [moved]


def test_committed_baseline_is_well_formed() -> None:
    """The committed baseline parses, and every entry has the three keys exactly once."""
    path = CLADE_NODE_BASELINE
    entries = yaml.safe_load(path.read_text())["entries"]
    assert all(set(e) == {"family", "subfamily", "clade_node_id"} for e in entries)
    assert len(load_clade_node_baseline(path)) == len(entries)


def test_baseline_round_trip(tmp_path: Path) -> None:
    path = tmp_path / "baseline.yaml"
    keys = {("PANTHER:PTHR1", "PANTHER:PTHR1:SF1", "PANTHER:PTN2")}
    write_clade_node_baseline(keys, path)
    assert load_clade_node_baseline(path) == frozenset(keys)
    assert path.read_text().startswith("# ")


def test_main_without_release_is_quiet_and_passes(tmp_path: Path, capsys) -> None:
    """With no release tree, clade nodes are UNRESOLVED: one summary line, exit 0."""
    review = tmp_path / "PTHR11309-review.yaml"
    review.write_text(
        "family_id: PANTHER:PTHR11309\nsubfamilies:\n"
        "- subfamily_id: PANTHER:PTHR11309:SF23\n  clade_node_id: PANTHER:PTN1\n"
    )
    code = main(
        [
            str(review),
            "--release-db",
            str(tmp_path / "missing.sqlite"),
            "--baseline",
            str(tmp_path / "none.yaml"),
        ]
    )
    out = capsys.readouterr()
    assert code == 0
    assert "CLADE_NODE" not in out.err
    assert "1 subfamily clade node(s) were not checked" in out.out


RELEASE_DB = Path(__file__).resolve().parents[1] / DEFAULT_DB


@pytest.mark.skipif(not RELEASE_DB.exists(), reason="PANTHER release cache not fetched")
@pytest.mark.parametrize(
    "node,outcome",
    [
        # SF23 Frizzled-4: PTN008515986 is the subfamily's root in PANTHER 19.0
        ("PTN008515986", Outcome.PASS),
        # the family root is far too broad for one subfamily
        ("PTN000139394", Outcome.FAIL),
    ],
)
def test_frizzled_clade_node_against_release(node: str, outcome: Outcome) -> None:
    """The real PTHR11309 tree confirms the right root and rejects the family root."""
    release = PantherRelease(RELEASE_DB)
    review = {
        "family_id": "PANTHER:PTHR11309",
        "subfamilies": [
            {
                "subfamily_id": "PANTHER:PTHR11309:SF23",
                "clade_node_id": f"PANTHER:{node}",
            }
        ],
    }
    [result] = check_clade_nodes(review, release.tree("PTHR11309"), release.locate_node)
    assert result.outcome is outcome, result.message
