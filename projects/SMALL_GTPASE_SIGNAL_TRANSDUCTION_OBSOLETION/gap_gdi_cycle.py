#!/usr/bin/env python3
"""Audit retained GAP/GDI rows in the small-GTPase BP target branch.

``value_loss.py`` classifies reviewed ``GO:0007264``-branch rows by the
same-gene BP terms that might cover their downstream biology. This script
extracts the GAP/GDI subset relevant to the "GAPs/GDIs become negative
regulation of the pathway" policy option.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/gap_gdi_cycle.py
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
from typing import Iterable

from policy_options import (
    COVERED_BUCKETS,
    RETAINED_BUCKETS,
    TERMINATOR_ROLES,
    count_rows,
    pct,
)
from review_existing_annotations import FAMILY_ORDER, ROLE_ORDER
from value_loss import BUCKET_ORDER, LIKELY_UNIQUE_BUCKETS, STATIC_MAPPING_BY_FAMILY


OUT = Path(__file__).resolve().parent

ROW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "role",
    "role_source",
    "has_role_mf",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "evidence_type",
    "evidence_bucket",
    "original_reference_id",
    "action",
    "value_loss_bucket",
    "outside_replacement_ids",
    "outside_replacement_labels",
    "kept_non_target_bp_count",
    "likely_downstream_bp_count",
    "likely_downstream_evidence_buckets",
    "likely_downstream_categories",
    "likely_downstream_term_ids",
    "likely_downstream_labels",
    "likely_downstream_sources",
    "opposite_sign_downstream_bp_count",
    "opposite_sign_downstream_categories",
    "opposite_sign_downstream_term_ids",
    "opposite_sign_downstream_labels",
    "path",
]

BUCKET_COUNT_FIELDS = [
    "value_loss_bucket",
    "rows",
    "share",
    "genes",
    "current_signs",
]

FAMILY_ROLE_FIELDS = [
    "term_family",
    "role",
    "rows",
    "covered_rows",
    "likely_unique_rows",
    "no_other_bp_rows",
    "genes",
    "current_signs",
    "candidate_replacement_area",
]

SIGN_ORDER = ["negative", "regulation", "base", "positive"]
GAP_GDI_COVERED_BUCKETS = COVERED_BUCKETS | {"opposite_sign_downstream_present"}
GAP_GDI_LIKELY_UNIQUE_BUCKETS = LIKELY_UNIQUE_BUCKETS - {
    "opposite_sign_downstream_present"
}

FAMILY_RANK = {family: index for index, family in enumerate(FAMILY_ORDER)}
ROLE_RANK = {role: index for index, role in enumerate(ROLE_ORDER)}
BUCKET_RANK = {bucket: index for index, bucket in enumerate(BUCKET_ORDER)}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        missing = sorted(set(ROW_FIELDS) - set(reader.fieldnames or []))
        if missing:
            raise ValueError(f"{path} is missing required fields: {missing}")
        return list(reader)


def write_tsv(
    path: Path, rows: Iterable[dict[str, object]], fieldnames: list[str]
) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def ordered_counts(counter: Counter[str], order: Iterable[str]) -> dict[str, int]:
    seen = set(order)
    out = {key: counter[key] for key in order if counter[key]}
    out.update({key: counter[key] for key in sorted(counter) if key not in seen})
    return out


def format_count_map(counter: Counter[str], order: Iterable[str] = ()) -> str:
    return ", ".join(
        f"{key}: {count}" for key, count in ordered_counts(counter, order).items()
    )


def row_sort_key(row: dict[str, str]) -> tuple[object, ...]:
    return (
        FAMILY_RANK.get(row["term_family"], len(FAMILY_RANK)),
        ROLE_RANK.get(row["role"], len(ROLE_RANK)),
        BUCKET_RANK.get(row["value_loss_bucket"], len(BUCKET_RANK)),
        row["organism"],
        row["gene"],
        row["term_id"],
        row["evidence_bucket"],
        row["evidence_type"],
        row["original_reference_id"],
    )


def row_summary(row: dict[str, str]) -> dict[str, str]:
    return {field: row[field] for field in ROW_FIELDS}


def retained_gap_gdi_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return sorted(
        [
            row
            for row in rows
            if row["role"] in TERMINATOR_ROLES
            and row["value_loss_bucket"] in RETAINED_BUCKETS
        ],
        key=row_sort_key,
    )


def bucket_count_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    out: list[dict[str, object]] = []
    for bucket in BUCKET_ORDER:
        bucket_rows = [row for row in rows if row["value_loss_bucket"] == bucket]
        if not bucket_rows:
            continue
        out.append(
            {
                "value_loss_bucket": bucket,
                "rows": len(bucket_rows),
                "share": pct(len(bucket_rows), len(rows)),
                "genes": len({(row["organism"], row["gene"]) for row in bucket_rows}),
                "current_signs": format_count_map(
                    Counter(row["term_sign"] for row in bucket_rows), SIGN_ORDER
                ),
            }
        )
    return out


def family_role_count_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    out: list[dict[str, object]] = []
    for family in FAMILY_ORDER:
        for role in ROLE_ORDER:
            family_role_rows = [
                row
                for row in rows
                if row["term_family"] == family and row["role"] == role
            ]
            if not family_role_rows:
                continue
            out.append(
                {
                    "term_family": family,
                    "role": role,
                    "rows": len(family_role_rows),
                    "covered_rows": count_rows(
                        family_role_rows, buckets=GAP_GDI_COVERED_BUCKETS
                    ),
                    "likely_unique_rows": count_rows(
                        family_role_rows, buckets=GAP_GDI_LIKELY_UNIQUE_BUCKETS
                    ),
                    "no_other_bp_rows": count_rows(
                        family_role_rows, buckets={"no_other_bp"}
                    ),
                    "genes": len(
                        {(row["organism"], row["gene"]) for row in family_role_rows}
                    ),
                    "current_signs": format_count_map(
                        Counter(row["term_sign"] for row in family_role_rows),
                        SIGN_ORDER,
                    ),
                    "candidate_replacement_area": STATIC_MAPPING_BY_FAMILY[family],
                }
            )
    return out


def markdown_table(headers: list[str], rows: Iterable[Iterable[object]]) -> str:
    out = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    out.extend(
        "| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |"
        for row in rows
    )
    return "\n".join(out)


def row_gene(row: dict[str, str]) -> str:
    return f"{row['organism']} {row['gene']}"


def row_genes(rows: list[dict[str, str]]) -> list[str]:
    return sorted({row_gene(row) for row in rows})


def format_list(values: Iterable[str]) -> str:
    items = list(values)
    if not items:
        return "none"
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return " and ".join(items)
    return ", ".join(items[:-1]) + f", and {items[-1]}"


def same_gene_bp_lead(row: dict[str, str]) -> str:
    if row["value_loss_bucket"] == "opposite_sign_downstream_present":
        return f"opposite sign: {row['opposite_sign_downstream_labels']}"
    if row["value_loss_bucket"] == "target_branch_refinement":
        return "in-branch MODIFY; no outside-branch replacement"
    if row["value_loss_bucket"] == "role_mf_but_no_likely_downstream_bp":
        return "role MF present; no likely downstream BP"
    if row["value_loss_bucket"] == "no_other_bp":
        return "no kept or proposed non-target BP"
    return row["value_loss_bucket"]


def make_summary(rows: list[dict[str, str]]) -> dict[str, object]:
    likely_unique_rows = [
        row for row in rows if row["value_loss_bucket"] in GAP_GDI_LIKELY_UNIQUE_BUCKETS
    ]
    gdi_rows = [row for row in rows if row["role"] == "gdi"]
    arf_gap_rows = [
        row for row in rows if row["role"] == "gap" and row["term_family"] == "ARF"
    ]
    positive_rows = [row for row in rows if row["term_sign"] == "positive"]
    return {
        "source_files": ["local_value_loss_rows.tsv"],
        "retained_gap_gdi_rows": len(rows),
        "covered_rows": count_rows(rows, buckets=GAP_GDI_COVERED_BUCKETS),
        "sign_flipped_downstream_rows": count_rows(
            rows, buckets={"opposite_sign_downstream_present"}
        ),
        "likely_unique_rows": len(likely_unique_rows),
        "no_other_bp_rows": count_rows(rows, buckets={"no_other_bp"}),
        "gdi_rows": len(gdi_rows),
        "gdi_genes": row_genes(gdi_rows),
        "gdi_rows_by_family": ordered_counts(
            Counter(row["term_family"] for row in gdi_rows), FAMILY_ORDER
        ),
        "arf_gap_rows": len(arf_gap_rows),
        "arf_gap_genes": row_genes(arf_gap_rows),
        "positive_signed_rows": [row_summary(row) for row in positive_rows],
        "current_signs": ordered_counts(
            Counter(row["term_sign"] for row in rows), SIGN_ORDER
        ),
        "rows_by_bucket": bucket_count_rows(rows),
        "rows_by_family_role": family_role_count_rows(rows),
        "likely_unique_row_summaries": [row_summary(row) for row in likely_unique_rows],
    }


def render_markdown(summary: dict[str, object]) -> str:
    likely_unique_rows = summary["likely_unique_row_summaries"]
    lines = [
        "# GAP/GDI Small-GTPase Cycle Audit",
        "",
        "Generated by `gap_gdi_cycle.py` from `local_value_loss_rows.tsv`.",
        "",
        "## Scope",
        "",
        (
            "This audit extracts the bucket-retained GAP/GDI slice: local "
            "reviewed target-branch rows whose projected role is `gap` or "
            "`gdi` and whose value-loss bucket is not `superseded_too_general`, "
            "`not_retained`, `undecided`, or `new_target_proposal`."
        ),
        "",
        (
            f"The slice contains {summary['retained_gap_gdi_rows']} rows. "
            f"{summary['covered_rows']} already have an explicit "
            "outside-branch replacement, a sign-compatible likely same-gene "
            "downstream BP row, or a sign-flipped likely downstream row in "
            "which GAP/GDI switch inactivation plausibly explains the "
            f"downstream sign. That leaves {summary['likely_unique_rows']} "
            "rows whose small-GTPase cycle annotation currently carries "
            "likely unique process information in the same-gene pass. "
            f"{summary['no_other_bp_rows']} of those have no kept or proposed "
            "non-target BP term on the same gene."
        ),
        "",
        (
            "The role axis is the same provisional role projection used by the "
            "global inventory: it is inferred from unreviewed `*-goa.tsv` MF "
            "rows, PANTHER families, and symbol fallbacks. It therefore names "
            "a triage stratum, not a curator-reviewed mechanistic verdict for "
            "each row."
        ),
        "",
        "## Bucket Counts",
        "",
        markdown_table(
            ["Bucket", "Rows", "Share", "Genes", "Current signs"],
            [
                [
                    row["value_loss_bucket"],
                    row["rows"],
                    f"{row['share']}%",
                    row["genes"],
                    row["current_signs"],
                ]
                for row in summary["rows_by_bucket"]
            ],
        ),
        "",
        "## Family And Role Counts",
        "",
        markdown_table(
            [
                "Family",
                "Role",
                "Rows",
                "Covered",
                "Likely unique",
                "No other BP",
                "Genes",
                "Current signs",
                "Candidate replacement area",
            ],
            [
                [
                    row["term_family"],
                    row["role"],
                    row["rows"],
                    row["covered_rows"],
                    row["likely_unique_rows"],
                    row["no_other_bp_rows"],
                    row["genes"],
                    row["current_signs"],
                    row["candidate_replacement_area"],
                ]
                for row in summary["rows_by_family_role"]
            ],
        ),
        "",
        f"The {summary['gdi_rows']} retained GDI rows are on "
        f"{format_list(summary['gdi_genes'])}. Those rows split by target "
        "family as "
        f"{format_count_map(Counter(summary['gdi_rows_by_family']))}. "
        f"The {summary['arf_gap_rows']} retained ARF GAP rows are on "
        f"{format_list(summary['arf_gap_genes'])}. GDP extraction or GTP "
        "hydrolysis in trafficking can complete or recycle a route rather "
        "than simply oppose it, so negative-regulation rewrites need "
        "row-level target-process checks.",
        "",
        "## Likely Unique GAP Rows",
        "",
        markdown_table(
            ["Gene", "Family", "Sign", "Evidence", "Action", "Bucket", "Lead"],
            [
                [
                    row_gene(row),
                    row["term_family"],
                    row["term_sign"],
                    row["evidence_type"],
                    row["action"],
                    row["value_loss_bucket"],
                    same_gene_bp_lead(row),
                ]
                for row in likely_unique_rows
            ],
        ),
        "",
        (
            "These rows are inspection leads, not proof that the family-level "
            "term is irreducible. The "
            f"{summary['sign_flipped_downstream_rows']} "
            "`opposite_sign_downstream_present` rows from the generic "
            "value-loss classifier are counted as covered here: for GAP/GDI "
            "terminators, inactivating a GTPase can be the mechanism that "
            "drives a downstream process with the flipped sign."
        ),
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    rows = retained_gap_gdi_rows(read_tsv(OUT / "local_value_loss_rows.tsv"))
    summary = make_summary(rows)
    likely_unique_rows = summary["likely_unique_row_summaries"]

    write_tsv(
        OUT / "gap_gdi_cycle_rows.tsv",
        [row_summary(row) for row in rows],
        ROW_FIELDS,
    )
    write_tsv(
        OUT / "gap_gdi_cycle_likely_unique.tsv",
        likely_unique_rows,
        ROW_FIELDS,
    )
    write_tsv(
        OUT / "gap_gdi_cycle_counts_by_bucket.tsv",
        summary["rows_by_bucket"],
        BUCKET_COUNT_FIELDS,
    )
    write_tsv(
        OUT / "gap_gdi_cycle_counts_by_family_role.tsv",
        summary["rows_by_family_role"],
        FAMILY_ROLE_FIELDS,
    )
    (OUT / "gap_gdi_cycle_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    (OUT / "gap_gdi_cycle.md").write_text(render_markdown(summary))

    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
