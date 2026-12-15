"""Write annotation-review ticket sheets as .xlsx workbooks that keep the template's controls.

GO's annotation-review template ("Review annotations template Ticket - #####
Review annotations to [GO ID AND TERM]", Google Sheet
``1z496xuif_6RrooHLW4kKl0ob-GiZ_JPc0qd7Vv19RyE``) is more than a header row:

* column B (``COMMENT (FIXED /OK) - by Contributor``) has a dropdown,
  :data:`COMMENT_CHOICES`, that rejects other input;
* the header row is frozen, bold and wrapped, with an auto-filter, and the two
  contributor columns (B, C) are filled yellow;
* a second tab, ``GetStats``, counts the rows and the assigning groups.

A TSV or CSV import keeps none of that, so this module rebuilds it with
openpyxl from the constants below, offline. Uploading the workbook to Google
Drive with conversion (``gog drive upload FILE.xlsx --parent FOLDER --convert``)
gives a native Google Sheet with the same dropdown, frozen row, filter and
colours. The constants mirror the template as exported on 2026-12-14;
:func:`template_drift` compares them with a fresh ``.xlsx`` export of the
template, so a change upstream is noticed instead of silently ignored.
"""

from __future__ import annotations

from pathlib import Path
from typing import Mapping

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.formula import ArrayFormula
from openpyxl.worksheet.worksheet import Worksheet

from ai_gene_review.export.annotation_review_sheet import COLUMNS, TEMPLATE_COLUMNS

TEMPLATE_SHEET_ID = "1z496xuif_6RrooHLW4kKl0ob-GiZ_JPc0qd7Vv19RyE"

# The main tab keeps the template's name: GetStats formulas refer to it.
MAIN_SHEET = "Sheet1"
STATS_SHEET = "GetStats"

COMMENT_COLUMN = "COMMENT (FIXED /OK) - by Contributor"

# Column B dropdown, in the template's order. Written as an xlsx literal list,
# so no value may contain a comma and the joined list must stay under 255
# characters (checked in _add_validations).
COMMENT_CHOICES: tuple[str, ...] = (
    "Changed",
    "Removed",
    "Checked (and unchanged)",
    "Will be automatically fixed (IEA/ISO /P2GO ISS)",
)

# Header -> list of allowed values, for every validated template column.
VALIDATIONS: dict[str, tuple[str, ...]] = {COMMENT_COLUMN: COMMENT_CHOICES}

# The template validates column B down to its last row (976); a longer sheet
# extends the range to its own last row.
TEMPLATE_ROW_COUNT = 976

# Header cells with a fill (RGB hex): the two columns the contributor fills in.
HEADER_FILLS: dict[str, str] = {
    COMMENT_COLUMN: "FFFF00",
    "Git handle of respondent": "FFFF00",
}

# Template column widths (characters), by header.
COLUMN_WIDTHS: dict[str, float] = {
    "Suggested action (by annotation review requester)": 34.88,
    "assigned_by": 30.25,
    "bioentity": 27.88,
    "reference": 13.25,
    "qualifier": 9.38,
    "annotation_class": 18.25,
    "annotation_class_label": 14.63,
    "evidence_type": 7.13,
    "bioentity_isoform": 21.88,
    "date": 29.75,
    "taxon": 47.63,
}

# GetStats tab, cell -> formula, as in the template (column D is assigned_by).
STATS_HEADERS: tuple[str, ...] = (
    "total annotation",
    "assigner",
    "annotation per assigner (copy C2 to other rows to complete)",
)
# The template counts Sheet1!D2:D2000; a longer sheet extends the range to its
# own last row so no row is left out of the totals.
STATS_ROW_COUNT = 2000
# Rows the UNIQUE list of groups may fill. The template's single-cell UNIQUE
# spills in Google Sheets, but an .xlsx array formula has a fixed extent, so
# a one-cell formula converts to a one-cell result; give it room instead.
# At most this many distinct groups are listed.
STATS_GROUP_ROWS = 100


def _style_header(ws: Worksheet) -> None:
    """Bold, wrapped header with the template's fills and widths."""
    for index, name in enumerate(COLUMNS, start=1):
        cell = ws.cell(row=1, column=index)
        cell.font = Font(bold=True)
        cell.alignment = Alignment(wrap_text=True)
        if name in HEADER_FILLS:
            cell.fill = PatternFill("solid", fgColor=HEADER_FILLS[name])
        if name in COLUMN_WIDTHS:
            ws.column_dimensions[get_column_letter(index)].width = COLUMN_WIDTHS[name]


def _add_validations(ws: Worksheet, last_row: int) -> None:
    """Add the template's dropdowns from row 2 to ``last_row``."""
    for name, choices in VALIDATIONS.items():
        listed = ",".join(choices)
        if any("," in choice for choice in choices) or len(listed) > 255:
            raise ValueError(f"{name}: choices do not fit an xlsx literal list")
        letter = get_column_letter(COLUMNS.index(name) + 1)
        validation = DataValidation(
            type="list",
            formula1=f'"{listed}"',
            allow_blank=True,
            showErrorMessage=True,
        )
        validation.add(f"{letter}2:{letter}{last_row}")
        ws.add_data_validation(validation)


def fill_sheet(ws: Worksheet, rows: list[dict[str, str]]) -> None:
    """Write the header and ``rows`` into ``ws`` with the template's controls."""
    ws.append(COLUMNS)
    for row in rows:
        ws.append([row.get(name, "") for name in COLUMNS])
    _style_header(ws)
    last_row = max(TEMPLATE_ROW_COUNT, len(rows) + 1)
    _add_validations(ws, last_row)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}{len(rows) + 1}"


def _add_stats(wb: Workbook, n_rows: int) -> None:
    """Add the template's GetStats tab over ``n_rows`` data rows of Sheet1.

    Column C is filled down, as the template asks.
    """
    ws = wb.create_sheet(STATS_SHEET)
    ws.append(list(STATS_HEADERS))
    data = f"{MAIN_SHEET}!D2:D{max(STATS_ROW_COUNT, n_rows + 1)}"
    ws["A2"] = f'=COUNTIF({data}, "<>")'
    last = STATS_GROUP_ROWS + 1
    ws["B2"] = ArrayFormula(f"B2:B{last}", f"=_xlfn.UNIQUE({data})")
    for row in range(2, last + 1):
        ws[f"C{row}"] = f'=IF(B{row}="", "", COUNTIF({data}, B{row}))'


def _tab_title(name: str, taken: set[str]) -> str:
    """Make a unique worksheet title (31 characters, no ``[]:*?/\\``).

    >>> _tab_title("ARUK-UCL", {"Sheet1"})
    'ARUK-UCL'
    >>> _tab_title("", set())
    'unassigned'
    >>> _tab_title("a/b", {"a_b"})
    'a_b 2'
    """
    base = "".join("_" if c in "[]:*?/\\" else c for c in name)[:28] or "unassigned"
    title, n = base, 1
    while title in taken:
        n += 1
        title = f"{base} {n}"
    return title


def write_workbook(
    rows: list[dict[str, str]],
    path: Path,
    tabs: Mapping[str, list[dict[str, str]]] | None = None,
) -> Path:
    """Write ``rows`` to ``path`` as a template-shaped .xlsx workbook.

    ``rows`` go to the ``Sheet1`` tab; each entry of ``tabs`` (for example one
    per assigned_by group) becomes another tab with the same header, dropdown
    and filter. A ``GetStats`` tab follows, as in the template.
    """
    wb = Workbook()
    main = wb.active
    assert main is not None
    main.title = MAIN_SHEET
    fill_sheet(main, rows)
    taken = {MAIN_SHEET, STATS_SHEET}
    for name, tab_rows in (tabs or {}).items():
        title = _tab_title(name, taken)
        taken.add(title)
        fill_sheet(wb.create_sheet(title), tab_rows)
    _add_stats(wb, len(rows))
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    return path


def read_validations(ws: Worksheet) -> dict[str, tuple[str, ...]]:
    """Map header -> allowed values for every list validation on ``ws``.

    Quoted literal lists (``"a,b,c"``) are split on commas; a range-based list
    is reported as its formula.
    """
    headers = {
        get_column_letter(cell.column): cell.value for cell in ws[1] if cell.value
    }
    found: dict[str, tuple[str, ...]] = {}
    for validation in ws.data_validations.dataValidation:
        if validation.type != "list":
            continue
        formula = validation.formula1 or ""
        choices = (
            tuple(formula[1:-1].split(","))
            if formula.startswith('"') and formula.endswith('"')
            else (formula,)
        )
        for cell_range in validation.sqref.ranges:
            for col in range(cell_range.min_col, cell_range.max_col + 1):
                letter = get_column_letter(col)
                found[str(headers.get(letter, letter))] = choices
    return found


def template_drift(template_xlsx: Path) -> list[str]:
    """Compare an .xlsx export of GO's template with this module's constants.

    Returns one message per difference (empty when they agree): header order,
    dropdown columns and values, header fills and the frozen row. Export the
    template with ``gog sheets export TEMPLATE_SHEET_ID --format xlsx --out FILE``.
    """
    ws = load_workbook(template_xlsx).worksheets[0]
    problems: list[str] = []
    # Our own aigr_* columns are ignored, so a sheet we wrote also checks clean.
    header = [
        cell.value
        for cell in ws[1]
        if cell.value is not None and not str(cell.value).startswith("aigr_")
    ]
    if header != TEMPLATE_COLUMNS:
        problems.append(f"header differs: template {header} vs ours {TEMPLATE_COLUMNS}")
    validations = read_validations(ws)
    if validations != VALIDATIONS:
        problems.append(
            f"dropdowns differ: template {validations} vs ours {VALIDATIONS}"
        )
    fills = {}
    for cell in ws[1]:
        if cell.value is None or cell.fill.fill_type != "solid":
            continue
        color = cell.fill.fgColor
        rgb = color.rgb[-6:] if color.type == "rgb" else f"non-RGB {color.type} colour"
        if rgb != "FFFFFF":
            fills[str(cell.value)] = rgb
    if fills != HEADER_FILLS:
        problems.append(f"header fills differ: template {fills} vs ours {HEADER_FILLS}")
    if ws.freeze_panes != "A2":
        problems.append(f"frozen panes differ: template {ws.freeze_panes} vs ours A2")
    return problems
