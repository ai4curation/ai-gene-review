"""CLI tests for the PN analysis scripts, on synthetic inputs.

The scripts are loaded by path because ``projects/PROTEOSTASIS/scripts`` is not
a package. Fixtures are synthetic so the tests do not depend on the refreshable
``gocams/`` cache or on the review corpus.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest
import yaml
from openpyxl import Workbook
from typer.testing import CliRunner

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
HUMAN = "NCBITaxon:9606"
runner = CliRunner()


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


alignment = _load("pn_gocam_alignment")
counts = _load("pn_review_action_counts")


@pytest.fixture
def workbook(tmp_path: Path) -> Path:
    """A two-row PN workbook: an mTORC1 regulator and ULK1 in the next class."""
    path = tmp_path / "pn.xlsx"
    book = Workbook()
    sheet = book.active
    sheet.title = "DENSE"
    sheet.append(["order", "Gene Symbol", "Branch", "Class", "Group", "UniProt ID"])
    sheet.append(
        [
            1,
            "MTOR",
            "Autophagy-Lysosome Pathway",
            "Pre-initiation autophagy signaling",
            "mTORC1 pathway, direct",
            "P42345",
        ]
    )
    sheet.append(
        [
            2,
            "ULK1",
            "Autophagy-Lysosome Pathway",
            "Autophagophore initiation and elongation",
            "ULK1 pathway, direct",
            "O75385",
        ]
    )
    book.save(path)
    return path


@pytest.fixture
def gocam_dir(tmp_path: Path) -> Path:
    """One human model in which MTOR directly inhibits ULK1, plus a mouse row."""
    root = tmp_path / "gocams"
    model_dir = root / "m1"
    model_dir.mkdir(parents=True)
    a1, a2 = "gomodel:m1/a1", "gomodel:m1/a2"
    (model_dir / "m1-src.yaml").write_text(
        yaml.safe_dump(
            {
                "title": "mTORC1 inhibits ULK1",
                "activities": [
                    {
                        "id": a1,
                        "causal_associations": [
                            {"predicate": "RO:0002630", "downstream_activity": a2}
                        ],
                    },
                    {"id": a2},
                ],
            }
        )
    )
    header = "activity_id\tgene_label\ttaxon\tmodel_title\tmf_label\n"
    rows = [
        f"{a1}\tMTOR Hsap\t{HUMAN}\tmTORC1 inhibits ULK1\tprotein kinase activity\n",
        f"{a2}\tULK1 Hsap\t{HUMAN}\tmTORC1 inhibits ULK1\tprotein kinase activity\n",
        "gomodel:m2/a1\tZNF598 Mmus\tNCBITaxon:10090\tMouse RQC\tligase activity\n",
    ]
    (root / "index.tsv").write_text(header + "".join(rows))
    return root


def test_model_shows_causal_edges_beside_pn_placements(
    workbook: Path, gocam_dir: Path
) -> None:
    """Each activity is printed with its PN placement and its causal edges."""
    result = runner.invoke(
        alignment.app,
        ["model", "m1", "--workbook", str(workbook), "--gocam-dir", str(gocam_dir)],
    )
    assert result.exit_code == 0, result.output
    assert (
        "Pre-initiation autophagy signaling > mTORC1 pathway, direct" in result.output
    )
    assert (
        "Autophagophore initiation and elongation > ULK1 pathway, direct"
        in result.output
    )
    assert "--directly negatively regulates--> ULK1" in result.output


def test_gaps_counts_only_human_models(gocam_dir: Path) -> None:
    """A gene in a mouse model only does not count as covered."""
    result = runner.invoke(alignment.app, ["gaps", "--gocam-dir", str(gocam_dir)])
    assert result.exit_code == 0, result.output
    assert "## Ribosome-associated quality control: 0/" in result.output
    assert "Mouse RQC" not in result.output


def test_action_counts_separate_protein_binding(tmp_path: Path) -> None:
    """Protein-binding rows and NEW proposals are kept out of the other totals,
    and unlisted actions (here PENDING) land in a remainder so each list closes."""
    review = tmp_path / "GENE1-ai-review.yaml"
    annotations = [
        ("GO:0005515", "REMOVE"),
        ("GO:0005515", "KEEP_AS_NON_CORE"),
        ("GO:0003924", "ACCEPT"),
        ("GO:0005737", "KEEP_AS_NON_CORE"),
        ("GO:0005739", "MARK_AS_OVER_ANNOTATED"),
        ("GO:0016887", "NEW"),
        ("GO:0005515", "PENDING"),
        ("GO:0008150", "PENDING"),
    ]
    review.write_text(
        yaml.safe_dump(
            {
                "existing_annotations": [
                    {"term": {"id": term}, "review": {"action": action}}
                    for term, action in annotations
                ]
            }
        )
    )
    batches = tmp_path / "review_batches.tsv"
    batches.write_text(
        f"gene_symbol\treview_yaml_path\nGENE1\t{review}\nGENE1\t{review}\n"
    )
    result = runner.invoke(counts.app, ["actions", "--review-batches", str(batches)])
    assert result.exit_code == 0, result.output
    figures = dict(line.split("\t") for line in result.output.strip().splitlines())
    assert figures["genes"] == "1"
    assert figures["existing"] == "7"
    assert figures["binding"] == "3"
    assert figures["binding_removed"] == "1"
    assert figures["other"] == "4"
    assert figures["other_confirmed"] == "2"
    assert figures["other_changed"] == "1"
    assert figures["new"] == "1"
    assert figures["binding_other_actions"] == "1"
    assert figures["other_other_actions"] == "1"


def test_workbook_summary_counts_evidence_per_branch(tmp_path: Path) -> None:
    """Cross-branch genes, single-role genes and per-branch evidence are counted;
    a "(none)" domain cell is not a domain."""
    path = tmp_path / "pn.xlsx"
    book = Workbook()
    sheet = book.active
    sheet.title = "DENSE"
    sheet.append(
        [
            "Gene Symbol",
            "Branch",
            "Signature domains",
            "Auxiliary Domains",
            "Notes",
            "REF1",
        ]
    )
    sheet.append(
        ["SQSTM1", "Autophagy-Lysosome Pathway", None, None, "receptor", "PMID:1"]
    )
    sheet.append(
        ["SQSTM1", "Ubiquitin Proteasome System", "IPR000270", "(none)", None, "PMID:2"]
    )
    sheet.append(["HSPA8", "Cytonuclear proteostasis", None, None, None, None])
    sheet.append([None, "Cytonuclear proteostasis", None, None, None, None])
    book.save(path)
    result = runner.invoke(counts.app, ["workbook", "--workbook", str(path)])
    assert result.exit_code == 0, result.output
    figures = dict(line.split("\t") for line in result.output.strip().splitlines())
    assert figures["genes"] == "2"
    assert figures["rows"] == "3"
    assert figures["cross_branch_genes"] == "1"
    assert figures["single_role_genes"] == "1"
    assert figures["Autophagy-Lysosome Pathway|notes"] == "1"
    assert figures["Ubiquitin Proteasome System|references"] == "1"
    assert figures["Ubiquitin Proteasome System|signature_domains"] == "1"
    assert figures["Ubiquitin Proteasome System|auxiliary_domains"] == "0"


def test_workbook_summary_fails_on_missing_column(tmp_path: Path) -> None:
    """A renamed or missing evidence column is an error, not zero evidence."""
    path = tmp_path / "pn.xlsx"
    book = Workbook()
    sheet = book.active
    sheet.title = "DENSE"
    sheet.append(
        ["Gene Symbol", "Branch", "Signature domains", "Auxiliary Domains", "REF1"]
    )
    sheet.append(["HSPA8", "Cytonuclear proteostasis", None, None, None])
    book.save(path)
    result = runner.invoke(counts.app, ["workbook", "--workbook", str(path)])
    assert result.exit_code != 0
    assert isinstance(result.exception, KeyError)
