"""Tests for the PSEPK non-enzyme, non-TF worklist builder."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "projects"
    / "P_PUTIDA"
    / "build_non_enzyme_worklist.py"
)
SPEC = importlib.util.spec_from_file_location("putida_non_enzyme_worklist", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
worklist = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = worklist
SPEC.loader.exec_module(worklist)


def write_tsv(path: Path, rows: list[dict[str, str]]) -> None:
    fields: list[str] = []
    for row in rows:
        for field in row:
            if field not in fields:
                fields.append(field)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        handle.write("\t".join(fields) + "\n")
        for row in rows:
            handle.write("\t".join(row.get(field, "") for field in fields) + "\n")


def test_worklist_excludes_reviews_tfs_and_enzymes(tmp_path: Path) -> None:
    project_dir = tmp_path / "projects" / "P_PUTIDA"
    genes_dir = tmp_path / "genes" / "PSEPK"

    write_tsv(
        project_dir / "data" / "psepk_pathway_partition.tsv",
        [
            {
                "suggested_review_name": "PP_0001",
                "uniprot_accession": "A1",
                "ordered_locus": "PP_0001",
                "protein_name": "ABC transporter permease",
                "ec_numbers": "",
            },
            {
                "suggested_review_name": "mfsA",
                "uniprot_accession": "A2",
                "ordered_locus": "PP_0002",
                "protein_name": "MFS transporter",
                "ec_numbers": "",
            },
            {
                "suggested_review_name": "tfA",
                "uniprot_accession": "A3",
                "ordered_locus": "PP_0003",
                "protein_name": "HTH-type transcriptional regulator",
                "ec_numbers": "",
            },
            {
                "suggested_review_name": "catA",
                "uniprot_accession": "A4",
                "ordered_locus": "PP_0004",
                "protein_name": "Catalase",
                "ec_numbers": "1.11.1.6",
            },
            {
                "suggested_review_name": "trxA",
                "uniprot_accession": "A5",
                "ordered_locus": "PP_0005",
                "protein_name": "Thioredoxin reductase",
                "ec_numbers": "",
            },
            {
                "suggested_review_name": "cheA",
                "uniprot_accession": "A6",
                "ordered_locus": "PP_0006",
                "protein_name": "Methyl-accepting chemotaxis protein",
                "ec_numbers": "",
            },
        ],
    )
    write_tsv(
        project_dir / "data" / "psepk_uniprot_metadata.tsv",
        [
            {"Entry": "A1", "Function [CC]": ""},
            {"Entry": "A2", "Function [CC]": ""},
            {"Entry": "A3", "Function [CC]": ""},
            {"Entry": "A4", "Function [CC]": ""},
            {"Entry": "A5", "Function [CC]": ""},
            {"Entry": "A6", "Function [CC]": ""},
        ],
    )
    write_tsv(
        project_dir / "tf_census" / "data" / "candidates.tsv",
        [{"accession": "A3"}],
    )
    review_dir = genes_dir / "PP_0001"
    review_dir.mkdir(parents=True)
    (review_dir / "PP_0001-ai-review.yaml").write_text("id: A1\n", encoding="utf-8")

    rows = worklist.build_worklist(project_dir, genes_dir)

    assert {
        row["suggested_review_name"]: row["group_id"] for row in rows
    } == {
        "cheA": "chemoreceptors_chemotaxis",
        "mfsA": "mfs_transporters",
    }
    assert [row["suggested_review_name"] for row in rows] == ["mfsA", "cheA"]
