"""Tests for module HTML rendering."""

import gc
import re

import pytest
from linkml_runtime import SchemaView

from ai_gene_review import render_modules as render_modules_module
from ai_gene_review.module_process_conformance import OakGoProcessGraph
from ai_gene_review.module_qc import collect_module_qc
from ai_gene_review.render_modules import (
    collect_anchor_map,
    collect_module_stats,
    collect_module_taxa,
    collect_ptn_ids,
    evidence_url,
    make_summary,
    output_path_for_module,
    render_all_modules,
    render_module,
    render_modules_index,
)


MODULE_YAML = """id: MODULE:test
title: Test module
description: A small test module.
status: DRAFT
module:
  id: test_module
  label: Test module
  module_type: METABOLIC_PATHWAY
  context:
    taxa:
      - preferred_term: test taxon
        term:
          id: NCBITaxon:1
          label: root
  concepts:
    - preferred_term: test pathway
      term:
        id: GO:0008150
        label: biological_process
  parts:
    - order: 1
      role: first step
      node:
        id: first_step
        label: First step
        module_type: REACTION
        annotons:
          - id: first_activity
            label: First activity
            participant:
              selector_type: PROTEIN_COMPLEX
              protein_complex:
                preferred_term: test complex
                active_units:
                  - id: catalytic_unit
                    label: Catalytic unit
                    participant:
                      selector_type: FAMILY
                      family:
                        preferred_term: test enzyme family
                        representative_members:
                          - preferred_term: test representative enzyme
                        ancestral_nodes:
                          - preferred_term: test ancestral node
                            term:
                              id: PANTHER:PTN000000001
                              label: test ancestral node
                    role: catalytic subunit
            function:
              preferred_term: catalytic activity
              term:
                id: GO:0003824
                label: catalytic activity
  variant_sets:
    - id: route_axis
      label: Route variants
      axis: route
      selection: EXACTLY_ONE
      variants:
        - id: route_a
          label: Route A
          module_type: REACTION
        - id: route_b
          label: Route B
          module_type: REACTION
  connections:
    - source: first_activity
      target: route_a
      connection_type: PRECEDES
"""


def test_collect_module_stats():
    import yaml

    data = yaml.safe_load(MODULE_YAML)
    stats = collect_module_stats(data)

    assert stats["nodes"] == 4
    assert stats["parts"] == 1
    assert stats["variant_sets"] == 1
    assert stats["variants"] == 2
    assert stats["annotons"] == 1
    assert stats["connections"] == 1


def test_collect_module_taxa_and_ptns():
    import yaml

    data = yaml.safe_load(MODULE_YAML)

    assert collect_module_taxa(data) == ["test taxon"]
    assert collect_ptn_ids(data) == ["PANTHER:PTN000000001"]


def test_collect_anchor_map():
    import yaml

    data = yaml.safe_load(MODULE_YAML)
    anchors = collect_anchor_map(data)

    assert anchors["first_step"] == "#node-first_step"
    assert anchors["first_activity"] == "#annoton-first_activity"


def test_evidence_url_maps_doi_source_id():
    assert evidence_url({"source_id": "DOI:10.1016/j.tcb.2023.08.005"}) == (
        "https://doi.org/10.1016/j.tcb.2023.08.005"
    )


def test_output_path_for_module(tmp_path):
    modules_dir = tmp_path / "modules"
    yaml_path = modules_dir / "generic" / "test.yaml"
    output_dir = tmp_path / "pages" / "modules"

    assert output_path_for_module(yaml_path, output_dir, modules_dir) == (
        output_dir / "generic" / "test.html"
    )


def test_render_module_page(tmp_path):
    modules_dir = tmp_path / "modules"
    yaml_path = modules_dir / "generic" / "test.yaml"
    yaml_path.parent.mkdir(parents=True)
    yaml_path.write_text(MODULE_YAML)
    output_dir = tmp_path / "pages" / "modules"

    output_path, warnings = render_module(
        yaml_path,
        output_dir=output_dir,
        modules_dir=modules_dir,
    )

    assert warnings == []
    assert output_path == output_dir / "generic" / "test.html"
    assert output_path.exists()

    html = output_path.read_text()
    assert "Test module" in html
    assert "Route variants" in html
    assert "First activity" in html
    assert "data-tree-search" in html
    assert 'href="#annoton-first_activity"' in html
    assert "Active units" in html
    assert "Representative Members" in html


def test_render_all_modules_with_index(tmp_path):
    modules_dir = tmp_path / "modules"
    yaml_path = modules_dir / "generic" / "test.yaml"
    yaml_path.parent.mkdir(parents=True)
    yaml_path.write_text(MODULE_YAML)
    output_dir = tmp_path / "pages" / "modules"

    output_paths, warnings = render_all_modules(
        modules_dir=modules_dir,
        output_dir=output_dir,
        go=OakGoProcessGraph(None),
    )

    # Without an ontology the index is still written, and says what is missing.
    assert len(warnings) == 1
    assert warnings[0].startswith("Module index: GO grouping omitted")
    assert output_dir / "generic" / "test.html" in output_paths
    assert output_dir / "index.html" in output_paths
    assert (output_dir / "index.html").exists()

    index_html = (output_dir / "index.html").read_text()
    assert "Test module" in index_html
    # The index renders as a sortable table of modules with derived metadata columns.
    assert "<table" in index_html
    assert "data-module-table" in index_html
    assert "data-module-row" in index_html
    for column in ("Nodes", "Annotons", "Parts", "Variant", "Variants", "Connections"):
        assert column in index_html
    assert "Taxon" in index_html
    assert "PTNs" in index_html
    assert "test taxon" in index_html
    # Derived counts for the single test module should be present in the row.
    assert "METABOLIC_PATHWAY".replace("_", " ").title() in index_html


@pytest.mark.integration
def test_render_all_modules_groups_by_go_category(tmp_path):
    modules_dir = tmp_path / "modules"
    modules_dir.mkdir()
    (modules_dir / "test.yaml").write_text(MODULE_YAML)

    _, warnings = render_all_modules(modules_dir, tmp_path / "pages")

    assert warnings == []
    html = (tmp_path / "pages" / "index.html").read_text()
    assert 'data-go-categories="GO:0008150"' in html
    assert "other biological process</span>" in html


def test_render_modules_index_table_lists_all_modules(tmp_path):
    """The index table renders one row per module with its derived stats."""
    import yaml

    modules_dir = tmp_path / "modules"
    modules_dir.mkdir()
    output_dir = tmp_path / "pages" / "modules"
    output_dir.mkdir(parents=True)
    index_path = output_dir / "index.html"

    data = yaml.safe_load(MODULE_YAML)
    summary = make_summary(
        data,
        modules_dir / "test.yaml",
        output_dir / "test.html",
        index_path,
        qc={
            "leaf_nodes_missing_representatives": [],
            "intentionally_ungrounded_leaf_nodes": [
                {
                    "id": "distributed_step",
                    "label": "Distributed step",
                    "annoton_count": 1,
                    "selector_types": ["ANY_WITH_FUNCTION"],
                }
            ],
            "gene_reviews": {"with_review": 0, "total_genes": 0},
            "module_deep_research": {"has_deep_research": False},
        },
    )

    render_modules_index([summary], output_dir=output_dir)
    html = index_path.read_text()

    # Exactly one data row for the one module summary.
    assert html.count("<tr data-module-row>") == 1
    # Derived numeric metadata surfaced in the table.
    assert str(summary["stats"]["nodes"]) in html
    assert str(summary["stats"]["connections"]) in html
    assert str(len(summary["ptn_ids"])) in html
    # Concepts derived from the module document appear.
    assert "test pathway" in html
    assert "Open&nbsp;leaves" in html
    assert re.search(
        r'<td class="num" data-sort-value="0">\s*0\s*</td>\s*'
        r'<td class="num" data-sort-value="1">\s*1\s*</td>',
        html,
    )


def test_render_modules_index_collapses_long_descriptions(tmp_path):
    import yaml

    modules_dir = tmp_path / "modules"
    modules_dir.mkdir()
    output_dir = tmp_path / "pages" / "modules"
    output_dir.mkdir(parents=True)
    index_path = output_dir / "index.html"

    data = yaml.safe_load(MODULE_YAML)
    data["description"] = " ".join(["long description text"] * 40)
    summary = make_summary(
        data,
        modules_dir / "test.yaml",
        output_dir / "test.html",
        index_path,
    )

    render_modules_index([summary], output_dir=output_dir)
    html = index_path.read_text()

    assert "module-desc-more" in html
    assert "[more...]" in html
    assert summary["description_preview"] in html


def test_render_all_modules_builds_one_schema_view_and_one_qc_per_module(
    tmp_path, monkeypatch
):
    """Memory must not grow with the module count (issue #10734).

    ``SchemaView`` instances are never freed, so a new one per module exhausted
    the runner that publishes the site.
    """
    modules_dir = tmp_path / "modules"
    modules_dir.mkdir()
    for number in range(4):
        (modules_dir / f"m{number}.yaml").write_text(MODULE_YAML)

    def live_schema_views() -> int:
        gc.collect()
        return sum(isinstance(obj, SchemaView) for obj in gc.get_objects())

    qc_calls = []

    def counted_qc(yaml_path, *args, **kwargs):
        qc_calls.append(yaml_path.name)
        return collect_module_qc(yaml_path, *args, **kwargs)

    monkeypatch.setattr(render_modules_module, "collect_module_qc", counted_qc)
    before = live_schema_views()

    render_all_modules(
        modules_dir=modules_dir,
        output_dir=tmp_path / "pages" / "modules",
        genes_dir=tmp_path / "genes",
        go=OakGoProcessGraph(None),
    )

    assert live_schema_views() - before <= 1
    assert qc_calls == ["m0.yaml", "m1.yaml", "m2.yaml", "m3.yaml"]
