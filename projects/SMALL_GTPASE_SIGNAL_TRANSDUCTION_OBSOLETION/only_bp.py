#!/usr/bin/env python3
"""Audit genes whose only BP coverage is in the small-GTPase target branch.

The raw ``*-goa.tsv`` files show whether a downloaded annotation snapshot has
any non-target BP row on the same gene. The reviewed value-loss table asks the
stricter local question: after ``REMOVE``/``MARK_AS_OVER_ANNOTATED`` rows are
discarded and target-branch ``MODIFY`` rows stay in branch, which retained
target rows have no kept or proposed non-target BP source on the same review?

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/only_bp.py
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

from inventory import REPO, OUT, evidence_bucket, is_negated, normalize_goa_row
from policy_options import RETAINED_BUCKETS
from review_existing_annotations import (
    FAMILY_ORDER,
    ROLE_ORDER,
    TARGET_FAMILY_BY_TERM,
    term_sign,
)


GOA_ROW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "evidence_type",
    "evidence_bucket",
    "reference",
    "assigned_by",
    "path",
]

REVIEW_ROW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "role",
    "role_source",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "evidence_type",
    "evidence_bucket",
    "original_reference_id",
    "action",
    "value_loss_bucket",
    "path",
]

COUNT_FIELDS = ["slice", "genes", "rows"]
FAMILY_ROLE_FIELDS = [
    "slice",
    "term_family",
    "role",
    "value_loss_bucket",
    "rows",
    "genes",
]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(
    path: Path, rows: Iterable[dict[str, object]], fieldnames: list[str]
) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def target_terms() -> dict[str, str]:
    return {
        row["term_id"]: row["term_label"] for row in read_tsv(OUT / "target_terms.tsv")
    }


def is_bp(row: dict[str, str]) -> bool:
    return row["GO ASPECT"] in {"P", "biological_process"}


def goa_target_rows_for_only_bp_genes(
    targets: dict[str, str],
) -> tuple[list[dict[str, str]], int]:
    rows_out: list[dict[str, str]] = []
    target_gene_count = 0

    for path in sorted(REPO.glob("genes/*/*/*-goa.tsv")):
        with path.open(newline="") as handle:
            rows = [
                normalize_goa_row(row) for row in csv.DictReader(handle, delimiter="\t")
            ]
        bp_rows = [row for row in rows if is_bp(row) and not is_negated(row)]
        target_bp_rows = [row for row in bp_rows if row["GO TERM"] in targets]
        if not target_bp_rows:
            continue
        target_gene_count += 1
        if len(target_bp_rows) != len(bp_rows):
            continue

        organism = path.parent.parent.name
        gene = path.parent.name
        for row in target_bp_rows:
            term_id = row["GO TERM"]
            term_label = row["GO NAME"] or targets[term_id]
            rows_out.append(
                {
                    "organism": organism,
                    "gene": gene,
                    "accession": row["GENE PRODUCT ID"],
                    "term_id": term_id,
                    "term_label": term_label,
                    "term_family": TARGET_FAMILY_BY_TERM[term_id],
                    "term_sign": term_sign(term_label),
                    "evidence_type": row["GO EVIDENCE CODE"],
                    "evidence_bucket": evidence_bucket(row["GO EVIDENCE CODE"]),
                    "reference": row["REFERENCE"],
                    "assigned_by": row["ASSIGNED BY"],
                    "path": str(path.relative_to(REPO)),
                }
            )

    return rows_out, target_gene_count


def reviewed_only_bp_rows() -> list[dict[str, str]]:
    rows = []
    for row in read_tsv(OUT / "local_value_loss_rows.tsv"):
        if row["action"] == "NEW":
            continue
        if row["value_loss_bucket"] not in RETAINED_BUCKETS:
            continue
        if row["outside_replacement_count"] != "0":
            continue
        if row["kept_non_target_bp_source_count"] != "0":
            continue
        rows.append({field: row[field] for field in REVIEW_ROW_FIELDS})

    return sorted(
        rows,
        key=lambda row: (
            row["organism"],
            row["gene"],
            row["term_family"],
            row["term_id"],
            row["evidence_type"],
            row["original_reference_id"],
        ),
    )


def gene_count(rows: list[dict[str, str]]) -> int:
    return len({(row["organism"], row["gene"]) for row in rows})


def family_role_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    family_rank = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_rank = {role: index for index, role in enumerate(ROLE_ORDER)}
    counts: Counter[tuple[str, str, str]] = Counter(
        (row["term_family"], row["role"], row["value_loss_bucket"]) for row in rows
    )
    genes_by_key: dict[tuple[str, str, str], set[tuple[str, str]]] = defaultdict(set)
    for row in rows:
        key = (row["term_family"], row["role"], row["value_loss_bucket"])
        genes_by_key[key].add((row["organism"], row["gene"]))

    return [
        {
            "slice": "reviewed",
            "term_family": family,
            "role": role,
            "value_loss_bucket": bucket,
            "rows": count,
            "genes": len(genes_by_key[(family, role, bucket)]),
        }
        for (family, role, bucket), count in sorted(
            counts.items(),
            key=lambda item: (
                family_rank.get(item[0][0], len(family_rank)),
                role_rank.get(item[0][1], len(role_rank)),
                item[0][2],
            ),
        )
    ]


def md_table(headers: list[str], rows: Iterable[Iterable[object]]) -> str:
    out = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    out.extend(
        "| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |"
        for row in rows
    )
    return "\n".join(out)


def gene_label(row: dict[str, str]) -> str:
    return f"{row['organism']} {row['gene']}"


def make_summary(
    goa_rows: list[dict[str, str]],
    target_goa_genes: int,
    review_rows: list[dict[str, str]],
) -> dict[str, object]:
    reviewed_bucket_counts = Counter(row["value_loss_bucket"] for row in review_rows)
    return {
        "source_files": [
            "target_terms.tsv",
            "local_value_loss_rows.tsv",
            "genes/*/*/*-goa.tsv",
        ],
        "goa_target_genes": target_goa_genes,
        "goa_only_bp_genes": gene_count(goa_rows),
        "goa_only_bp_rows": len(goa_rows),
        "reviewed_only_bp_genes": gene_count(review_rows),
        "reviewed_only_bp_rows": len(review_rows),
        "reviewed_rows_by_bucket": dict(sorted(reviewed_bucket_counts.items())),
        "reviewed_rows_by_family_role": family_role_rows(review_rows),
        "goa_only_bp_gene_labels": sorted({gene_label(row) for row in goa_rows}),
        "reviewed_only_bp_gene_labels": sorted(
            {gene_label(row) for row in review_rows}
        ),
    }


def render_markdown(
    summary: dict[str, object],
    goa_rows: list[dict[str, str]],
    review_rows: list[dict[str, str]],
) -> str:
    lines = [
        "# Only-BP Small-GTPase Audit",
        "",
        "Generated by `only_bp.py` from local `*-goa.tsv` snapshots and "
        "`local_value_loss_rows.tsv`.",
        "",
        "## Scope",
        "",
        (
            "The raw GOA snapshot asks which downloaded gene snapshots have "
            "target-branch rows but no non-target BP rows. The reviewed "
            "same-gene view asks which retained target rows have neither an "
            "outside-branch replacement nor any kept or proposed non-target "
            "BP source on the same review."
        ),
        "",
        (
            f"In raw GOA, {summary['goa_only_bp_genes']} of "
            f"{summary['goa_target_genes']} local genes with a target-branch "
            f"row have only target-branch BP rows. In the reviewed value-loss "
            f"table, {summary['reviewed_only_bp_rows']} rows on "
            f"{summary['reviewed_only_bp_genes']} genes still lack any "
            "same-gene non-target BP replacement or coverage."
        ),
        "",
        "## Raw GOA Snapshot",
        "",
        md_table(
            [
                "Gene",
                "Family",
                "Term",
                "Evidence",
                "Reference",
                "Assigned by",
            ],
            [
                [
                    gene_label(row),
                    row["term_family"],
                    row["term_label"],
                    row["evidence_type"],
                    row["reference"],
                    row["assigned_by"],
                ]
                for row in goa_rows
            ],
        ),
        "",
        "## Reviewed Same-Gene Value-Loss Rows",
        "",
        md_table(
            [
                "Gene",
                "Role",
                "Family",
                "Term",
                "Evidence",
                "Action",
                "Bucket",
            ],
            [
                [
                    gene_label(row),
                    row["role"],
                    row["term_family"],
                    row["term_label"],
                    row["evidence_type"],
                    row["action"],
                    row["value_loss_bucket"],
                ]
                for row in review_rows
            ],
        ),
        "",
        "## Counts By Reviewed Family, Role, And Bucket",
        "",
        md_table(
            ["Family", "Role", "Bucket", "Rows", "Genes"],
            [
                [
                    row["term_family"],
                    row["role"],
                    row["value_loss_bucket"],
                    row["rows"],
                    row["genes"],
                ]
                for row in summary["reviewed_rows_by_family_role"]
            ],
        ),
        "",
        (
            "The raw and reviewed views intentionally differ: broad non-target "
            "BP annotations such as `signal transduction` can be present in "
            "the downloaded GOA file while the local review modifies or "
            "discards that broad row, leaving no kept non-target BP coverage."
        ),
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    goa_rows, target_goa_genes = goa_target_rows_for_only_bp_genes(target_terms())
    review_rows = reviewed_only_bp_rows()
    summary = make_summary(goa_rows, target_goa_genes, review_rows)
    count_rows = [
        {
            "slice": "goa",
            "genes": summary["goa_only_bp_genes"],
            "rows": summary["goa_only_bp_rows"],
        },
        {
            "slice": "reviewed",
            "genes": summary["reviewed_only_bp_genes"],
            "rows": summary["reviewed_only_bp_rows"],
        },
    ]

    write_tsv(OUT / "only_bp_goa_rows.tsv", goa_rows, GOA_ROW_FIELDS)
    write_tsv(OUT / "only_bp_review_rows.tsv", review_rows, REVIEW_ROW_FIELDS)
    write_tsv(OUT / "only_bp_counts.tsv", count_rows, COUNT_FIELDS)
    write_tsv(
        OUT / "only_bp_counts_by_family_role.tsv",
        summary["reviewed_rows_by_family_role"],
        FAMILY_ROLE_FIELDS,
    )
    (OUT / "only_bp_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    (OUT / "only_bp.md").write_text(render_markdown(summary, goa_rows, review_rows))

    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
