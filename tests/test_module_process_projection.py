"""Tests for grouping modules under GO categories."""

import pytest

from ai_gene_review.module_process_conformance import OakGoProcessGraph
from ai_gene_review.module_process_projection import (
    BIOLOGICAL_PROCESS as BP,
    CELLULAR_COMPONENT as CC,
    MOLECULAR_FUNCTION as MF,
    EXTRA_CATEGORIES,
    SLIM,
    project_modules,
    project_with_oak,
)
from ai_gene_review.render_modules import render_modules_index

# Ancestor closure of a small ontology; "both" has two category parents.
UP = {
    BP: set(),
    CC: set(),
    "metabolism": {BP},
    "lipid": {"metabolism", BP},
    "signaling": {BP},
    "both": {"lipid", "metabolism", "signaling", BP},
    "odd process": {BP},
    "unused": {BP},
    "complex": {CC},
    "bbsome": {"complex", CC},
    "vacuole": {CC},
    "kinase activity": {MF},
    "obsolete thing": set(),
    "receptor activity": {MF, "signaling", BP},
}
CATEGORIES = ["metabolism", "lipid", "signaling", "unused", "complex", "vacuole", "receptor activity"]


def project(terms_by_module):
    return project_modules(
        terms_by_module,
        CATEGORIES,
        lambda t: frozenset(UP.get(t, ())),
        lambda t: t if t in UP else None,
    )


@pytest.mark.parametrize(
    "terms,basis,specific",
    [
        (["lipid"], BP, ["lipid"]),
        (["both"], BP, ["lipid", "signaling"]),
        (["metabolism", "lipid"], BP, ["lipid"]),
        (["odd process"], BP, []),
        (["bbsome"], CC, ["complex"]),
        (["bbsome", "lipid"], BP, ["lipid"]),
        (["kinase activity"], None, []),
        ([], None, []),
        (["retired"], None, []),
    ],
)
def test_placement(terms, basis, specific):
    placement = project({"m": terms}).placements["m"]
    assert placement.basis == basis
    assert placement.most_specific == specific


def test_tree_nests_and_counts_each_module_once():
    projection = project({"a": ["both"], "b": ["lipid", "metabolism"], "c": ["bbsome"], "d": []})
    process, component = projection.trees
    assert (process.count, component.count, projection.unplaced) == (2, 1, 1)
    # Empty categories stay visible, as gaps, after the populated ones.
    assert [(n.id, n.count) for n in process.children] == [
        ("metabolism", 2),
        ("signaling", 1),
        ("unused", 0),
    ]
    assert [(n.id, n.count) for n in process.children[0].children] == [("lipid", 2)]
    # A function that is part_of a process is not a process category.
    assert process.children[1].children == []
    # Empty components are left out: their modules may be grouped by process.
    assert [n.id for n in component.children] == ["complex"]


def test_unknown_terms_are_reported():
    unknown = project({"m": ["retired", "obsolete thing", "lipid"]}).unknown_terms
    assert unknown == {"m": ["retired", "obsolete thing"]}


def test_unusable_ontology_gives_a_reason_not_an_empty_grouping():
    projection, failure = project_with_oak({"m": ["GO:0006629"]}, OakGoProcessGraph(None))
    assert projection is None
    assert failure


def summary(path):
    keys = ("nodes", "annotons", "parts", "variant_sets", "variants", "connections")
    return {
        "title": path,
        "source_path": path,
        "href": "x.html",
        "taxa": [],
        "ptn_ids": [],
        "concepts": [],
        "model_types": [],
        "stats": dict.fromkeys(keys, 0),
    }


def test_index_shows_category_browser(tmp_path):
    projection = project({"a": ["lipid"], "b": [], "c": ["odd process"]})
    html = render_modules_index(
        [summary("a"), summary("b"), summary("c")], tmp_path, projection=projection
    ).read_text()
    assert f'data-go-categories="{BP} lipid metabolism"' in html
    assert 'data-go-categories="none"' in html
    assert 'data-go-category="lipid"' in html
    assert f"other {BP}</span>" in html


def test_index_reports_missing_grouping(tmp_path):
    html = render_modules_index(
        [summary("a")], tmp_path, projection_failure="no snapshot"
    ).read_text()
    assert "no snapshot" in html
    assert "data-go-browser" not in html


@pytest.mark.integration
def test_go_snapshot_has_slim_and_live_extra_categories():
    go = OakGoProcessGraph("sqlite:obo:go")
    assert "GO:0006629" in go.subset_members(SLIM)
    for term, label in EXTRA_CATEGORIES.items():
        assert go.label(term) == label
        assert {BP, CC} & go.ancestors(term), term
