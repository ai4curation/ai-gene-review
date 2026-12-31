"""Counts quoted on the PROTEOSTASIS project page.

Two commands, both run from the repository root:

``actions``
    Tally the review action on every GO annotation of the gene reviews listed
    in ``review_batches.tsv``, keeping generic protein binding (GO:0005515)
    separate (section 4.3)::

        uv run python projects/PROTEOSTASIS/scripts/pn_review_action_counts.py actions

``workbook``
    Summarize the PN workbook: genes, rows, cross-branch genes, and per-branch
    row-level evidence (notes, references, domains) (section 1)::

        uv run python projects/PROTEOSTASIS/scripts/pn_review_action_counts.py workbook
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl
import typer
import yaml

REVIEW_BATCHES = Path("projects/PROTEOSTASIS/review_batches.tsv")
WORKBOOK = Path(
    "projects/PROTEOSTASIS/references/proteostasis_network_annotation_4_3_11_2026_0417.xlsx"
)
WORKBOOK_SHEET = "DENSE"
NO_DOMAIN = {"", "(none)"}
PROTEIN_BINDING = "GO:0005515"
CONFIRMED = ("ACCEPT", "KEEP_AS_NON_CORE")
CHANGED = ("MARK_AS_OVER_ANNOTATED", "MODIFY", "REMOVE")
# Actions printed individually; anything else (a missing action, PENDING, a
# new enum value) lands in the *_other_actions remainder, so each list closes.
LISTED = CONFIRMED + CHANGED + ("UNDECIDED", "TOO_GENERAL")

app = typer.Typer(help=__doc__, no_args_is_help=True)


def review_paths(review_batches: Path) -> list[Path]:
    """Return the distinct review YAML paths listed in the batch sidecar."""
    with review_batches.open(encoding="utf-8") as handle:
        paths = {
            row["review_yaml_path"] for row in csv.DictReader(handle, delimiter="\t")
        }
    return [Path(p) for p in sorted(paths)]


def tally(paths: list[Path]) -> Counter[tuple[str, bool]]:
    """Count (action, is_protein_binding) over every annotation in the reviews."""
    counts: Counter[tuple[str, bool]] = Counter()
    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        for annotation in doc.get("existing_annotations") or []:
            action = (annotation.get("review") or {}).get("action") or "NONE"
            counts[(action, annotation["term"]["id"] == PROTEIN_BINDING)] += 1
    return counts


def summarize(counts: Counter[tuple[str, bool]]) -> dict[str, int]:
    """Derive the section 4.3 figures from a tally.

    NEW rows are proposals, not existing annotations, so they are reported
    separately and left out of the existing-annotation totals.

    >>> c = Counter({("ACCEPT", False): 8, ("MODIFY", False): 1, ("REMOVE", True): 3,
    ...              ("KEEP_AS_NON_CORE", True): 1, ("NEW", False): 2})
    >>> summarize(c)["existing"], summarize(c)["other_changed"], summarize(c)["new"]
    (13, 1, 2)
    """

    def total(binding: bool, actions: tuple[str, ...] | None = None) -> int:
        return sum(
            n
            for (action, is_binding), n in counts.items()
            if is_binding == binding
            and action != "NEW"
            and (actions is None or action in actions)
        )

    return {
        "existing": total(True) + total(False),
        "binding": total(True),
        "binding_removed": counts[("REMOVE", True)],
        "binding_over_annotated": counts[("MARK_AS_OVER_ANNOTATED", True)],
        "binding_kept_non_core": counts[("KEEP_AS_NON_CORE", True)],
        "binding_modified": counts[("MODIFY", True)],
        "binding_undecided": counts[("UNDECIDED", True)],
        "binding_accepted": counts[("ACCEPT", True)],
        "binding_too_general": counts[("TOO_GENERAL", True)],
        "binding_other_actions": total(True) - total(True, LISTED),
        "other": total(False),
        "other_confirmed": total(False, CONFIRMED),
        "other_core": counts[("ACCEPT", False)],
        "other_non_core": counts[("KEEP_AS_NON_CORE", False)],
        "other_changed": total(False, CHANGED),
        "other_over_annotated": counts[("MARK_AS_OVER_ANNOTATED", False)],
        "other_modified": counts[("MODIFY", False)],
        "other_removed": counts[("REMOVE", False)],
        "other_undecided": counts[("UNDECIDED", False)],
        "other_too_general": counts[("TOO_GENERAL", False)],
        "other_other_actions": total(False) - total(False, LISTED),
        "new": counts[("NEW", False)] + counts[("NEW", True)],
    }


def workbook_summary(workbook: Path, sheet: str = WORKBOOK_SHEET) -> dict[str, int]:
    """Summarize genes, rows and per-branch row-level evidence in the workbook.

    Columns are found by header name, and a missing column raises rather than
    counting as no evidence. Rows without a gene symbol are skipped; a gene row without a
    Branch raises, since every count is keyed by branch. A domain
    cell of ``(none)`` counts as no domain. Keys are ``genes``, ``rows``, ``cross_branch_genes``,
    ``single_role_genes`` and, per branch, ``<branch>|rows``, ``|notes``,
    ``|references``, ``|signature_domains`` and ``|auxiliary_domains``.
    """
    rows = openpyxl.load_workbook(workbook, read_only=True)[sheet].iter_rows(
        values_only=True
    )
    header = {str(name).strip(): i for i, name in enumerate(next(rows)) if name}
    ref_columns = [c for c in header if c.startswith("REF") and c[3:].isdigit()]
    if not ref_columns:
        raise KeyError("no REF1..REFn reference columns in the workbook header")

    def cell(row: tuple, column: str) -> str:
        value = row[header[column]]  # KeyError if the workbook renames a column
        return "" if value is None else str(value).strip()

    branches_by_gene: dict[str, set[str]] = defaultdict(set)
    roles: Counter[str] = Counter()
    evidence: Counter[str] = Counter()
    for row in rows:
        gene, branch = cell(row, "Gene Symbol"), cell(row, "Branch")
        if not gene:
            continue
        if not branch:
            raise ValueError(f"workbook row for {gene} has no Branch")
        branches_by_gene[gene].add(branch)
        roles[gene] += 1
        evidence[f"{branch}|rows"] += 1
        evidence[f"{branch}|notes"] += bool(cell(row, "Notes"))
        evidence[f"{branch}|references"] += any(
            cell(row, column) for column in ref_columns
        )
        evidence[f"{branch}|signature_domains"] += (
            cell(row, "Signature domains") not in NO_DOMAIN
        )
        evidence[f"{branch}|auxiliary_domains"] += (
            cell(row, "Auxiliary Domains") not in NO_DOMAIN
        )
    return {
        "genes": len(roles),
        "rows": sum(roles.values()),
        "cross_branch_genes": sum(len(b) > 1 for b in branches_by_gene.values()),
        "single_role_genes": sum(n == 1 for n in roles.values()),
        **dict(sorted(evidence.items())),
    }


@app.command()
def workbook(
    workbook: Path = typer.Option(WORKBOOK, help="PN workbook (xlsx)."),
) -> None:
    """Print the section 1 workbook figures, one per line."""
    for key, value in workbook_summary(workbook).items():
        print(f"{key}\t{value}")


@app.command()
def actions(
    review_batches: Path = typer.Option(REVIEW_BATCHES, help="Batch sidecar TSV."),
) -> None:
    """Print the section 4.3 figures, one per line."""
    paths = review_paths(review_batches)
    print(f"genes\t{len(paths)}")
    for key, value in summarize(tally(paths)).items():
        print(f"{key}\t{value}")


if __name__ == "__main__":
    app()
