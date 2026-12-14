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
            {
                "suggested_review_name": "PP_0007",
                "uniprot_accession": "A7",
                "ordered_locus": "PP_0007",
                "protein_name": "Putative exported protein",
                "ec_numbers": "",
            },
            {
                "suggested_review_name": "aroE",
                "uniprot_accession": "A8",
                "ordered_locus": "PP_0008",
                "protein_name": "Protein with existing accession review",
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
            {"Entry": "A7", "Function [CC]": "Catalyzes a trial reaction."},
            {"Entry": "A8", "Function [CC]": ""},
        ],
    )
    write_tsv(
        project_dir / "tf_census" / "data" / "candidates.tsv",
        [{"accession": "A3"}],
    )
    review_dir = genes_dir / "PP_0001"
    review_dir.mkdir(parents=True)
    (review_dir / "PP_0001-ai-review.yaml").write_text("id: A1\n", encoding="utf-8")
    accession_review_dir = genes_dir / "aroE__A8"
    accession_review_dir.mkdir(parents=True)
    (accession_review_dir / "aroE__A8-ai-review.yaml").write_text(
        "id: A8\n", encoding="utf-8"
    )

    report = worklist.build_report(project_dir, genes_dir)
    rows = report.rows

    assert {
        row["suggested_review_name"]: row["group_id"] for row in rows
    } == {
        "cheA": "chemoreceptors_chemotaxis",
        "mfsA": "mfs_transporters",
    }
    assert [row["suggested_review_name"] for row in rows] == ["mfsA", "cheA"]
    assert report.dispositions == {
        "existing_reviews": 2,
        "tf_census": 1,
        "enzyme_filtered": 3,
        "included_worklist": 2,
    }


def test_generic_transport_keywords_do_not_file_redox_proteins_as_transporters(
    tmp_path: Path,
) -> None:
    project_dir = tmp_path / "projects" / "P_PUTIDA"
    genes_dir = tmp_path / "genes" / "PSEPK"

    transport_bucket = {
        "ec_numbers": "",
        "keywords": "Electron transport; Transport",
        "primary_bucket_id": "module:transport_membrane_efflux",
        "primary_bucket_label": "Transport, membrane proteins, and efflux",
        "primary_module_area": "transport_membrane_efflux",
    }
    write_tsv(
        project_dir / "data" / "psepk_pathway_partition.tsv",
        [
            {
                **transport_bucket,
                "suggested_review_name": "cc",
                "uniprot_accession": "Q1",
                "ordered_locus": "PP_0126",
                "protein_name": "Cytochrome c4",
            },
            {
                **transport_bucket,
                "suggested_review_name": "etfA",
                "uniprot_accession": "Q2",
                "ordered_locus": "PP_4201",
                "protein_name": "Electron transfer flavoprotein subunit alpha",
            },
            {
                **transport_bucket,
                "suggested_review_name": "dsbB2",
                "uniprot_accession": "Q3",
                "ordered_locus": "PP_4202",
                "protein_name": "Disulfide bond formation protein B 2",
            },
            {
                **transport_bucket,
                "suggested_review_name": "putP",
                "uniprot_accession": "Q4",
                "ordered_locus": "PP_4203",
                "protein_name": "Sodium/proline symporter PutP",
            },
        ],
    )
    write_tsv(
        project_dir / "data" / "psepk_uniprot_metadata.tsv",
        [
            {"Entry": "Q1", "Function [CC]": ""},
            {"Entry": "Q2", "Function [CC]": ""},
            {"Entry": "Q3", "Function [CC]": ""},
            {"Entry": "Q4", "Function [CC]": ""},
        ],
    )
    write_tsv(project_dir / "tf_census" / "data" / "candidates.tsv", [])

    rows = worklist.build_worklist(project_dir, genes_dir)

    assert {
        row["suggested_review_name"]: row["group_id"] for row in rows
    } == {
        "cc": "other_named",
        "etfA": "other_named",
        "dsbB2": "other_named",
        "putP": "other_transporters",
    }


def test_declaration_order_is_group_precedence(tmp_path: Path) -> None:
    project_dir = tmp_path / "projects" / "P_PUTIDA"
    genes_dir = tmp_path / "genes" / "PSEPK"

    write_tsv(
        project_dir / "data" / "psepk_pathway_partition.tsv",
        [
            {
                "suggested_review_name": "flgA",
                "uniprot_accession": "A1",
                "ordered_locus": "PP_0001",
                "protein_name": "Flagellar ABC transporter-like protein",
                "ec_numbers": "",
            },
            {
                "suggested_review_name": "abcA",
                "uniprot_accession": "A2",
                "ordered_locus": "PP_0002",
                "protein_name": "ABC transporter permease",
                "ec_numbers": "",
            },
        ],
    )
    write_tsv(
        project_dir / "data" / "psepk_uniprot_metadata.tsv",
        [
            {"Entry": "A1", "Function [CC]": ""},
            {"Entry": "A2", "Function [CC]": ""},
        ],
    )
    write_tsv(project_dir / "tf_census" / "data" / "candidates.tsv", [])

    rows = worklist.build_worklist(project_dir, genes_dir)

    assert {row["suggested_review_name"]: row["group_id"] for row in rows} == {
        "flgA": "flagellum",
        "abcA": "abc_transporters",
    }
    assert [row["suggested_review_name"] for row in rows] == ["abcA", "flgA"]
