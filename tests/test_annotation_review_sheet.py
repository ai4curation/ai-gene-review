"""Tests for the GO annotation-review ticket sheet exporter."""

import csv
import os
from pathlib import Path

import click
import pytest
from openpyxl import load_workbook
from openpyxl.worksheet.cell_range import MultiCellRange
from typer.testing import CliRunner

from ai_gene_review.cli import app
from ai_gene_review.export.annotation_review_workbook import (
    COMMENT_CHOICES,
    HEADER_FILLS,
    VALIDATIONS,
    read_validations,
    template_drift,
    write_workbook,
)
from ai_gene_review.export.annotation_review_sheet import (
    COLUMNS,
    DEFAULT_ACTIONS,
    TEMPLATE_COLUMNS,
    collect_rows,
    resolve_reviews,
    write_sheets,
)

FIXTURE = Path(__file__).parent / "input" / "annotation_review_sheet"
GENES = FIXTURE / "genes"
REVIEW = GENES / "human" / "TESTG" / "TESTG-ai-review.yaml"
MOUSE_REVIEW = GENES / "mouse" / "TESTG" / "TESTG-ai-review.yaml"
# Wide enough that rich does not wrap usage-error messages mid-phrase; colour
# codes (FORCE_COLOR in CI) are stripped with click.unstyle where messages are checked.
WIDE = {"COLUMNS": "400", "TERMINAL_WIDTH": "400"}


def _rows(**filters):
    return collect_rows([REVIEW], GENES, **filters)


def test_template_columns_come_first():
    """The first 17 columns are the go-annotation template's, in order."""
    assert len(TEMPLATE_COLUMNS) == 17
    assert COLUMNS[:17] == TEMPLATE_COLUMNS
    assert TEMPLATE_COLUMNS[0] == "Suggested action (by annotation review requester)"
    assert TEMPLATE_COLUMNS[-1] == "taxon"


def test_default_actions_rows():
    """Default actions give one row per matched GOA row, plus unmatched entries."""
    rows = _rows()
    by_term: dict[str, list[dict[str, str]]] = {}
    for row in rows.existing:
        by_term.setdefault(row["annotation_class"], []).append(row)
    assert set(by_term) == {
        "GO:0006287",
        "GO:0005515",
        "GO:0003677",
        "GO:0005576",
        "GO:0005615",
    }
    assert rows.new == []

    (modify,) = by_term["GO:0006287"]
    assert modify["Suggested action (by annotation review requester)"].startswith(
        "Replace by GO:0006284 base-excision repair."
    )
    assert modify["assigned_by"] == "UniProt"
    assert modify["bioentity"] == "UniProtKB:Q00001"
    assert modify["bioentity_isoform"] == "UniProtKB:Q00001"
    assert modify["date"] == "20110318"
    assert modify["taxon"] == "NCBITaxon:9606"
    assert modify["panther_family"] == "PANTHER:PTHR10322"
    assert modify["qualifier"] == "involved_in"
    assert modify["aigr_proposed_replacement_terms"] == "GO:0006284"
    assert modify["aigr_supporting_references"] == "PMID:10559260"
    assert modify["aigr_goa_match"] == "matched"
    assert modify["aigr_review_url"].endswith("/genes/human/TESTG/TESTG-ai-review.html")

    removes = by_term["GO:0005515"]
    assert sorted((r["assigned_by"], r["evidence_with"]) for r in removes) == [
        ("IntAct", "UniProtKB:P11111"),
        ("UniProt", "UniProtKB:P22222"),
    ]
    assert all(
        r["Suggested action (by annotation review requester)"].startswith("Remove.")
        for r in removes
    )

    (unmatched,) = by_term["GO:0003677"]
    assert unmatched["assigned_by"] == ""
    assert unmatched["aigr_goa_match"] == "no matching row in TESTG-goa.tsv"


@pytest.mark.parametrize(
    "filters,expected_terms",
    [
        ({"assigned_by": ["IntAct"]}, ["GO:0005515"]),
        (
            {"assigned_by": ["uniprot"]},
            ["GO:0005515", "GO:0005576", "GO:0005615", "GO:0006287"],
        ),
        ({"term_filter": {"GO:0006287"}.__contains__}, ["GO:0006287"]),
        ({"evidence": ["IEA"]}, ["GO:0003677"]),
        (
            {"exclude_evidence": ["IEA", "IPI"]},
            ["GO:0005576", "GO:0005615", "GO:0006287"],
        ),
        ({"taxa": ["NCBITaxon:10090"]}, []),
        ({"actions": ["ACCEPT"]}, ["GO:0005634"]),
    ],
)
def test_filters(filters, expected_terms):
    """Filters select rows by group, term, evidence, taxon and action."""
    rows = _rows(**filters)
    assert sorted({r["annotation_class"] for r in rows.existing}) == expected_terms


@pytest.mark.parametrize(
    "term_id,isoform",
    [
        ("GO:0005576", "UniProtKB:Q00001-2"),
        ("GO:0005615", "UniProtKB:Q00001-PRO_0000000001"),
    ],
)
def test_isoform_and_chain_rows(term_id, isoform):
    """Isoform and PRO-chain rows match their GOA row and keep the base accession."""
    (row,) = [r for r in _rows().existing if r["annotation_class"] == term_id]
    assert row["aigr_goa_match"] == "matched"
    assert row["bioentity"] == "UniProtKB:Q00001"
    assert row["bioentity_isoform"] == isoform


def test_extension_rendered_gaf_style():
    """Review extensions become GAF column-16 text."""
    (row,) = _rows(actions=["ACCEPT"]).existing
    assert row["annotation_extension_class"] == "occurs_in(CL:0000540)"
    assert row["Suggested action (by annotation review requester)"].startswith("OK.")


def test_new_rows_are_separate():
    """NEW proposals are not GOA rows, so they go to their own list."""
    rows = _rows(actions=[*DEFAULT_ACTIONS, "NEW"])
    (new,) = rows.new
    assert new["annotation_class"] == "GO:0003887"
    assert new["Suggested action (by annotation review requester)"].startswith("Add.")
    assert new["aigr_goa_match"].startswith("not applicable")
    assert all(r["aigr_action"] != "NEW" for r in rows.existing)


def test_write_sheets(tmp_path):
    """TSV, CSV and xlsx files carry the template header; groups and NEW get own files."""
    rows = _rows(actions=[*DEFAULT_ACTIONS, "NEW"])
    written = write_sheets(rows, tmp_path / "sheet", split_by_group=True)
    names = sorted(p.name for p in written)
    assert names == sorted(
        f"sheet{suffix}.{fmt}"
        for fmt in ("tsv", "csv", "xlsx")
        for suffix in ("", "-new", "-IntAct", "-UniProt", "-unassigned")
    )
    wb = load_workbook(tmp_path / "sheet.xlsx")
    assert wb.sheetnames == ["Sheet1", "IntAct", "UniProt", "unassigned", "GetStats"]
    assert wb["IntAct"].max_row == 2
    assert read_validations(wb["UniProt"]) == VALIDATIONS
    assert load_workbook(tmp_path / "sheet-IntAct.xlsx").sheetnames == [
        "Sheet1",
        "GetStats",
    ]
    with (tmp_path / "sheet.csv").open(newline="") as handle:
        reader = csv.reader(handle)
        assert next(reader) == COLUMNS
        assert len(list(reader)) == len(rows.existing)
    with (tmp_path / "sheet-IntAct.tsv").open(newline="") as handle:
        data = list(csv.DictReader(handle, delimiter="\t"))
    assert [r["assigned_by"] for r in data] == ["IntAct"]


def test_resolve_reviews_inputs(tmp_path):
    """Reviews resolve from a folder, an organism/GENE spec, a glob, a project and a list file."""
    assert resolve_reviews([str(GENES / "human")], genes_dir=GENES) == ([REVIEW], [])
    assert resolve_reviews(["human/TESTG"], genes_dir=GENES) == ([REVIEW], [])
    assert resolve_reviews(["human/TEST*"], genes_dir=GENES) == ([REVIEW], [])
    project = FIXTURE / "FIXTURE_PROJECT.md"
    assert resolve_reviews(project=project, genes_dir=GENES) == (
        [REVIEW, MOUSE_REVIEW],
        ["NOTYET"],
    )
    multi = tmp_path / "MULTI.md"
    multi.write_text("---\nspecies: [human, mouse]\ngenes: [TESTG]\n---\n")
    assert resolve_reviews(project=multi, genes_dir=GENES) == (
        [REVIEW, MOUSE_REVIEW],
        [],
    )
    coded = tmp_path / "CODED.md"
    coded.write_text("---\nspecies: [human]\ngenes: [mouse/NOPE]\n---\n")
    assert resolve_reviews(project=coded, genes_dir=GENES) == ([], ["mouse/NOPE"])
    assert resolve_reviews([str(REVIEW.resolve())], genes_dir=GENES) == (
        [REVIEW.resolve()],
        [],
    )
    list_file = tmp_path / "genes.txt"
    list_file.write_text("# fixture\nhuman/TESTG\n")
    assert resolve_reviews(list_file=list_file, genes_dir=GENES) == ([REVIEW], [])
    with pytest.raises(FileNotFoundError):
        resolve_reviews(["human/NOPE"], genes_dir=GENES)


def test_cli(tmp_path):
    """The CLI writes TSV/CSV and reports row counts."""
    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "export-annotation-review-sheet",
            "human/TESTG",
            "--genes-dir",
            str(GENES),
            "-o",
            str(tmp_path / "out"),
            "--action",
            "REMOVE",
            "--action",
            "NEW",
        ],
    )
    assert result.exit_code == 0, result.output
    assert "2 existing-annotation rows, 1 NEW rows" in result.output
    with (tmp_path / "out.tsv").open(newline="") as handle:
        terms = {r["annotation_class"] for r in csv.DictReader(handle, delimiter="\t")}
    assert terms == {"GO:0005576", "GO:0005615"}
    assert (tmp_path / "out-new.csv").exists()
    assert b"\r" not in (tmp_path / "out.tsv").read_bytes()


def test_cli_include_protein_binding(tmp_path):
    """Bare protein binding is left out unless --include-protein-binding is given."""
    args = ["export-annotation-review-sheet", "human/TESTG", "--genes-dir", str(GENES)]
    args += ["-o", str(tmp_path / "out"), "--action", "REMOVE"]
    result = CliRunner().invoke(app, [*args, "--include-protein-binding"])
    assert result.exit_code == 0, result.output
    assert "4 existing-annotation rows" in result.output


def test_cli_absolute_path(tmp_path):
    """An absolute review path works with a relative genes dir."""
    args = ["export-annotation-review-sheet", str(REVIEW.resolve())]
    args += ["--genes-dir", os.path.relpath(GENES), "-o", str(tmp_path / "out")]
    result = CliRunner().invoke(app, args)
    assert result.exit_code == 0, result.output


def test_cli_term_protein_binding(tmp_path):
    """Naming GO:0005515 with --term overrides its default exclusion."""
    args = ["export-annotation-review-sheet", "human/TESTG", "--genes-dir", str(GENES)]
    args += ["-o", str(tmp_path / "out"), "--term", "GO:0005515"]
    result = CliRunner().invoke(app, args)
    assert result.exit_code == 0, result.output
    assert "2 existing-annotation rows" in result.output


def test_cli_review_outside_genes_dir(tmp_path):
    """A review outside --genes-dir is a parameter error, not a traceback."""
    args = ["export-annotation-review-sheet", str(REVIEW), "--genes-dir", str(tmp_path)]
    args += ["-o", str(tmp_path / "out")]
    result = CliRunner().invoke(app, args, env=WIDE)
    assert result.exit_code == 2  # click's usage-error code, not a traceback
    assert "reviews outside --genes-dir" in click.unstyle(result.output)
    assert not (tmp_path / "out.tsv").exists()


def test_cli_unknown_gene(tmp_path):
    """A mistyped gene is a parameter error, not a traceback."""
    args = ["export-annotation-review-sheet", "human/NOPE", "--genes-dir", str(GENES)]
    args += ["-o", str(tmp_path / "out")]
    result = CliRunner().invoke(app, args, env=WIDE)
    assert result.exit_code == 2
    assert "no review found for human/NOPE" in click.unstyle(result.output)


@pytest.mark.integration
def test_descendants_filter():
    """--descendants matches a term's is_a/part_of descendants (needs GO sqlite)."""
    from ai_gene_review.export.annotation_review_sheet import descendant_filter

    within = descendant_filter(["GO:0016020"])  # membrane
    assert within("GO:0016020")
    assert within("GO:0005886")  # plasma membrane
    assert not within("GO:0005634")  # nucleus


def test_cli_rejects_unknown_format(tmp_path):
    """Only tsv, csv and xlsx are written; anything else is refused."""
    args = ["export-annotation-review-sheet", "human/TESTG", "--genes-dir", str(GENES)]
    args += ["-o", str(tmp_path / "out"), "--format", "ods"]
    result = CliRunner().invoke(app, args)
    assert result.exit_code != 0
    assert not list(tmp_path.iterdir())


def test_cli_exclude_term(tmp_path):
    """--exclude-term drops annotations to that exact term."""
    result = CliRunner().invoke(
        app,
        [
            "export-annotation-review-sheet",
            "human/TESTG",
            "--genes-dir",
            str(GENES),
            "-o",
            str(tmp_path / "out"),
            "--exclude-term",
            "GO:0003677",
        ],
    )
    assert result.exit_code == 0, result.output
    with (tmp_path / "out.tsv").open(newline="") as handle:
        terms = {r["annotation_class"] for r in csv.DictReader(handle, delimiter="\t")}
    assert terms == {"GO:0006287", "GO:0005576", "GO:0005615"}


def test_cli_requires_input():
    """Without reviews, a project or a list file the CLI refuses to run."""
    result = CliRunner().invoke(app, ["export-annotation-review-sheet"])
    assert result.exit_code != 0


def test_comment_dropdown_matches_template():
    """Column B offers the template's four answers, in its order."""
    assert COMMENT_CHOICES == (
        "Changed",
        "Removed",
        "Checked (and unchanged)",
        "Will be automatically fixed (IEA/ISO /P2GO ISS)",
    )
    assert VALIDATIONS == {"COMMENT (FIXED /OK) - by Contributor": COMMENT_CHOICES}
    assert TEMPLATE_COLUMNS[1] == "COMMENT (FIXED /OK) - by Contributor"


@pytest.mark.parametrize("n_rows", [0, 3, 1200, 2500])
def test_workbook_keeps_template_controls(tmp_path, n_rows):
    """The xlsx has the template's columns, dropdown, frozen header, filter and fills."""
    row = {name: f"v-{name}" for name in COLUMNS}
    path = write_workbook([row] * n_rows, tmp_path / "out.xlsx")
    wb = load_workbook(path)
    assert wb.sheetnames == ["Sheet1", "GetStats"]
    ws = wb["Sheet1"]
    assert [c.value for c in ws[1]] == COLUMNS
    assert [c.value for c in ws[1]][:17] == TEMPLATE_COLUMNS
    assert ws.max_row == n_rows + 1
    assert ws.freeze_panes == "A2"
    assert ws.auto_filter.ref == f"A1:AA{n_rows + 1}"
    assert read_validations(ws) == VALIDATIONS
    (validation,) = ws.data_validations.dataValidation
    assert str(validation.sqref) == f"B2:B{max(976, n_rows + 1)}"
    assert validation.showErrorMessage
    fills = {
        c.value: c.fill.fgColor.rgb[-6:] for c in ws[1] if c.fill.fill_type == "solid"
    }
    assert fills == HEADER_FILLS
    assert all(c.font.b for c in ws[1])
    stats = wb["GetStats"]
    data = f"Sheet1!D2:D{max(2000, n_rows + 1)}"
    assert stats["A2"].value == f'=COUNTIF({data}, "<>")'
    assert stats["B2"].value.ref == "B2:B101"
    assert stats["B2"].value.text == f"=_xlfn.UNIQUE({data})"
    assert stats["C2"].value == f'=IF(B2="", "", COUNTIF({data}, B2))'


def test_template_drift(tmp_path):
    """Our own workbook shows no drift; a reordered header or changed dropdown does."""
    path = write_workbook([], tmp_path / "ok.xlsx")
    assert template_drift(path) == []
    wb = load_workbook(path)
    ws = wb["Sheet1"]
    ws["D1"], ws["E1"] = ws["E1"].value, ws["D1"].value
    ws.data_validations.dataValidation[0].formula1 = '"Changed,Removed"'
    wb.save(tmp_path / "drift.xlsx")
    problems = template_drift(tmp_path / "drift.xlsx")
    assert [p.split(":")[0] for p in problems] == ["header differs", "dropdowns differ"]


def test_read_validations_spans_columns(tmp_path):
    """A dropdown over several columns is reported for each of them."""
    ws = load_workbook(write_workbook([], tmp_path / "ok.xlsx"))["Sheet1"]
    ws.data_validations.dataValidation[0].sqref = MultiCellRange("B2:C976")
    found = read_validations(ws)
    assert found["Git handle of respondent"] == COMMENT_CHOICES


def test_cli_check_template(tmp_path):
    """check-annotation-review-template exits 0 on a match and 1 on drift."""
    path = write_workbook([], tmp_path / "ok.xlsx")
    result = CliRunner().invoke(app, ["check-annotation-review-template", str(path)])
    assert result.exit_code == 0, result.output
    wb = load_workbook(path)
    wb["Sheet1"]["B1"] = "COMMENT"
    wb.save(path)
    result = CliRunner().invoke(app, ["check-annotation-review-template", str(path)])
    assert result.exit_code == 1
    assert "header differs" in result.output
