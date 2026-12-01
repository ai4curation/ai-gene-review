#!/usr/bin/env python3
"""Audit experimental small-GTPase BP rows.

``inventory.py`` writes the exact target-term QuickGO cache and local role
inputs. This script asks how the rare direct experimental rows are distributed
across families, evidence codes, sources, and role classes, then joins the
subset already reviewed in this repository to the local same-gene value-loss
triage.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/experimental_rows.py
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

from inventory import (
    EXPERIMENTAL_EVIDENCE_CODES,
    OUT,
    classify_row,
    fetch_exact_rows,
    local_goa_rows,
    read_panther_roles,
    read_role_overrides,
    write_tsv,
)
from review_existing_annotations import (
    FAMILY_ORDER,
    ROLE_ORDER,
    TARGET_FAMILY_BY_TERM,
    term_sign,
)
from value_loss import BUCKET_ORDER, LIKELY_UNIQUE_BUCKETS


GLOBAL_ROW_FIELDS = [
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "gene_product_id",
    "symbol",
    "taxon_id",
    "role",
    "role_source",
    "evidence_code",
    "reference",
    "assigned_by",
    "local_action",
    "local_value_loss_bucket",
    "local_likely_downstream_labels",
    "local_path",
    "date",
]
LOCAL_ROW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "role",
    "role_source",
    "evidence_type",
    "original_reference_id",
    "action",
    "value_loss_bucket",
    "likely_downstream_labels",
    "coarse_context_labels",
    "opposite_sign_downstream_labels",
    "path",
]
COUNT_FIELDS = ["key", "count", "share"]
FAMILY_COUNT_FIELDS = [
    "term_family",
    "count",
    "unique_gene_products",
    "role_counts",
    "assigned_by_counts",
]
ROLE_FAMILY_COUNT_FIELDS = ["term_family", "role", "count", "share"]
REFERENCE_COUNT_FIELDS = [
    "reference",
    "assigned_by",
    "evidence_code",
    "count",
    "unique_gene_products",
    "term_counts",
]

DIRECT_ASSAY_EVIDENCE_CODES = {"EXP", "IDA"}
TOP_REFERENCE_GROUPS = 8


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def pct(count: int, total: int) -> str:
    return f"{100 * count / total:.2f}" if total else "0.00"


def unique_join(values: Iterable[str]) -> str:
    seen: set[str] = set()
    out: list[str] = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            out.append(value)
    return "|".join(out)


def count_string(counter: Counter[str], order: Iterable[str] = ()) -> str:
    seen = set(order)
    keys = [key for key in order if counter[key]]
    keys.extend(
        key
        for key, _ in sorted(
            counter.items(),
            key=lambda item: (-item[1], item[0]),
        )
        if key not in seen
    )
    return ", ".join(f"{key}: {counter[key]}" for key in keys)


def counter_rows(
    counter: Counter[str],
    total: int,
    order: Iterable[str] = (),
) -> list[dict[str, object]]:
    seen = set(order)
    keys = [key for key in order if counter[key]]
    keys.extend(
        key
        for key, _ in sorted(
            counter.items(),
            key=lambda item: (-item[1], item[0]),
        )
        if key not in seen
    )
    return [
        {
            "key": key,
            "count": counter[key],
            "share": pct(counter[key], total),
        }
        for key in keys
    ]


def row_key(row: dict[str, str]) -> tuple[str, str, str, str]:
    return (
        row["gene_product_id"].upper(),
        row["term_id"],
        row["evidence_code"],
        row["reference"],
    )


def local_row_key(row: dict[str, str]) -> tuple[str, str, str, str]:
    return (
        row["accession"].upper(),
        row["term_id"],
        row["evidence_type"],
        row["original_reference_id"],
    )


def read_target_terms() -> dict[str, str]:
    return {
        row["term_id"]: row["term_label"] for row in read_tsv(OUT / "target_terms.tsv")
    }


def read_local_experimental_rows() -> list[dict[str, str]]:
    rows = []
    for row in read_tsv(OUT / "local_value_loss_rows.tsv"):
        if row["evidence_bucket"] == "experimental" and row["action"] != "NEW":
            rows.append({field: row[field] for field in LOCAL_ROW_FIELDS})
    return rows


def local_value_index(
    rows: Iterable[dict[str, str]],
) -> dict[tuple[str, str, str, str], list[dict[str, str]]]:
    out: dict[tuple[str, str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        out[local_row_key(row)].append(row)
    return out


def collect_global_rows(
    target_terms: dict[str, str],
    local_rows: list[dict[str, str]],
) -> list[dict[str, str]]:
    _, local_mf_roles, _ = local_goa_rows(set(target_terms))
    panther_roles = read_panther_roles()
    role_overrides = read_role_overrides()
    local_by_key = local_value_index(local_rows)

    rows: list[dict[str, str]] = []
    for term_id in sorted(target_terms):
        term_family = TARGET_FAMILY_BY_TERM[term_id]
        label = target_terms[term_id]
        for row in fetch_exact_rows(term_id):
            evidence_code = row["GO EVIDENCE CODE"]
            if evidence_code not in EXPERIMENTAL_EVIDENCE_CODES:
                continue
            role = classify_row(row, local_mf_roles, panther_roles, role_overrides)
            out = {
                "term_id": term_id,
                "term_label": label,
                "term_family": term_family,
                "term_sign": term_sign(label),
                "gene_product_id": row["GENE PRODUCT ID"],
                "symbol": row["SYMBOL"],
                "taxon_id": row["TAXON ID"],
                "role": role.role,
                "role_source": role.source,
                "evidence_code": evidence_code,
                "reference": row["REFERENCE"],
                "assigned_by": row["ASSIGNED BY"],
                "date": row["DATE"],
            }
            local_matches = local_by_key.get(row_key(out), [])
            out.update(
                {
                    "local_action": unique_join(
                        match["action"] for match in local_matches
                    ),
                    "local_value_loss_bucket": unique_join(
                        match["value_loss_bucket"] for match in local_matches
                    ),
                    "local_likely_downstream_labels": unique_join(
                        match["likely_downstream_labels"] for match in local_matches
                    ),
                    "local_path": unique_join(match["path"] for match in local_matches),
                }
            )
            rows.append(out)
    return sorted(
        rows,
        key=lambda row: (
            FAMILY_ORDER.index(row["term_family"]),
            row["term_id"],
            row["assigned_by"],
            row["evidence_code"],
            row["reference"],
            row["symbol"],
            row["gene_product_id"],
        ),
    )


def family_count_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    order = {family: index for index, family in enumerate(FAMILY_ORDER)}
    out = []
    for family, family_rows in sorted(
        group_rows(rows, "term_family").items(),
        key=lambda item: order[item[0]],
    ):
        out.append(
            {
                "term_family": family,
                "count": len(family_rows),
                "unique_gene_products": len(
                    {row["gene_product_id"] for row in family_rows}
                ),
                "role_counts": count_string(
                    Counter(row["role"] for row in family_rows), ROLE_ORDER
                ),
                "assigned_by_counts": count_string(
                    Counter(row["assigned_by"] for row in family_rows)
                ),
            }
        )
    return out


def role_family_count_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    counter = Counter((row["term_family"], row["role"]) for row in rows)
    family_order = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_order = {role: index for index, role in enumerate(ROLE_ORDER)}
    return [
        {
            "term_family": family,
            "role": role,
            "count": count,
            "share": pct(count, len(rows)),
        }
        for (family, role), count in sorted(
            counter.items(),
            key=lambda item: (
                family_order[item[0][0]],
                role_order.get(item[0][1], len(role_order)),
            ),
        )
    ]


def reference_count_rows(
    rows: list[dict[str, str]],
    limit: int | None = None,
) -> list[dict[str, object]]:
    groups: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        groups[(row["reference"], row["assigned_by"], row["evidence_code"])].append(row)

    ordered = sorted(
        groups.items(),
        key=lambda item: (-len(item[1]), item[0]),
    )
    return [
        {
            "reference": key[0],
            "assigned_by": key[1],
            "evidence_code": key[2],
            "count": len(group),
            "unique_gene_products": len({row["gene_product_id"] for row in group}),
            "term_counts": count_string(Counter(row["term_label"] for row in group)),
        }
        for key, group in ordered[:limit]
    ]


def ordered_count_dict(counter: Counter[str]) -> dict[str, int]:
    return dict(
        sorted(
            counter.items(),
            key=lambda item: (-item[1], item[0]),
        )
    )


def quickgo_experimental_count() -> int:
    rows = [
        row
        for row in read_tsv(OUT / "quickgo_counts_by_evidence_bucket.tsv")
        if row["key"] == "experimental"
    ]
    if len(rows) != 1:
        raise ValueError(
            "quickgo_counts_by_evidence_bucket.tsv should have one "
            f"experimental row, found {len(rows)}"
        )
    return int(rows[0]["count"])


def group_rows(
    rows: Iterable[dict[str, str]],
    field: str,
) -> dict[str, list[dict[str, str]]]:
    out: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        out[row[field]].append(row)
    return out


def write_markdown(
    path: Path,
    *,
    global_rows: list[dict[str, str]],
    local_rows: list[dict[str, str]],
    summary: dict[str, object],
) -> None:
    family_rows = family_count_rows(global_rows)
    reference_rows = reference_count_rows(global_rows, limit=TOP_REFERENCE_GROUPS)
    local_bucket_counter = Counter(row["value_loss_bucket"] for row in local_rows)
    local_likely_unique = sum(
        count
        for bucket, count in local_bucket_counter.items()
        if bucket in LIKELY_UNIQUE_BUCKETS
    )
    top_family = max(family_rows, key=lambda row: int(row["count"]))
    likely_unique_buckets = ", ".join(
        f"`{bucket}`"
        for bucket in BUCKET_ORDER
        if bucket in LIKELY_UNIQUE_BUCKETS and local_bucket_counter[bucket]
    )

    lines = [
        "# Experimental Exact-Term Audit",
        "",
        "Generated by `experimental_rows.py` from the exact QuickGO target-term "
        "cache and local same-gene value-loss tables.",
        "",
        "## Snapshot",
        "",
        f"- QuickGO snapshot: {summary['quickgo_downloaded_at']}",
        f"- exact experimental QuickGO rows: {summary['global_rows']}",
        f"- unique experimental gene products: {summary['global_gene_products']}",
        f"- distinct references: {summary['distinct_references']}",
        f"- reference/source/evidence groups: {summary['reference_groups']}",
        (
            f"- top {summary['top_reference_groups']} reference groups: "
            f"{summary['top_reference_rows']} rows "
            f"({summary['top_reference_row_share']}%)"
        ),
        f"- locally reviewed experimental target rows: {summary['local_rows']}",
        f"- local likely-unique rows after same-gene triage: {local_likely_unique}",
        "",
        "## Rows By Family",
        "",
        "| Family | Rows | Gene products | Roles | Assigned by |",
        "| --- | ---: | ---: | --- | --- |",
    ]
    for row in family_rows:
        lines.append(
            f"| {row['term_family']} | {row['count']} | "
            f"{row['unique_gene_products']} | {row['role_counts']} | "
            f"{row['assigned_by_counts']} |"
        )

    lines += [
        "",
        f"## Top {TOP_REFERENCE_GROUPS} Reference Groups",
        "",
        (
            "`experimental_counts_by_reference.tsv` lists every "
            "reference/source/evidence group; this display table is capped "
            f"at {TOP_REFERENCE_GROUPS} groups."
        ),
        "",
        "| Reference | Assigned by | Evidence | Rows | Genes | Terms |",
        "| --- | --- | --- | ---: | ---: | --- |",
    ]
    for row in reference_rows:
        lines.append(
            f"| {row['reference']} | {row['assigned_by']} | "
            f"{row['evidence_code']} | {row['count']} | "
            f"{row['unique_gene_products']} | {row['term_counts']} |"
        )

    lines += [
        "",
        "## Local Value-Loss Buckets",
        "",
        "| Bucket | Rows |",
        "| --- | ---: |",
    ]
    for bucket in BUCKET_ORDER:
        count = local_bucket_counter[bucket]
        if count:
            lines.append(f"| {bucket} | {count} |")

    lines += [
        "",
        "## Interpretation",
        "",
        "The global experimental slice is small relative to the branch but "
        f"spread across a long publication tail: {summary['global_rows']} "
        f"rows, or {summary['global_share_of_all']}% of all exact "
        f"target-branch QuickGO rows, form {summary['reference_groups']} "
        "reference/source/evidence groups across "
        f"{summary['distinct_references']} distinct references. "
        f"The displayed top {summary['top_reference_groups']} groups cover "
        f"{summary['top_reference_rows']} rows "
        f"({summary['top_reference_row_share']}%). "
        f"{top_family['term_family']} is the largest family in the experimental "
        f"set with {top_family['count']} rows.",
        "",
        f"Only {summary['direct_assay_rows']} rows "
        f"({summary['direct_assay_row_share']}%) are `EXP`/`IDA` direct-assay "
        "rows; the rest are genetic, interaction, expression-pattern, or "
        "high-throughput genetic evidence codes. "
        f"{summary['other_role_rows']} rows ({summary['other_role_share']}%) "
        "remain role-`other`, the unclassified residual, so role columns "
        "summarize only coarse automated triage.",
        "",
        "The local same-gene join shows that experimental evidence does not "
        "automatically make a target-branch BP row uniquely valuable. Some "
        "locally reviewed experimental rows already have downstream BP coverage "
        "or an explicit outside-branch replacement, while the rows in the "
        f"{likely_unique_buckets} buckets remain the clearest value-loss "
        "examples to inspect by paper.",
    ]

    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    target_terms = read_target_terms()
    local_rows = read_local_experimental_rows()
    global_rows = collect_global_rows(target_terms, local_rows)
    quickgo_summary = json.loads((OUT / "summary.json").read_text())
    expected_global_rows = quickgo_experimental_count()
    if len(global_rows) != expected_global_rows:
        raise ValueError(
            "Recomputed experimental rows disagree with "
            "quickgo_counts_by_evidence_bucket.tsv: "
            f"{len(global_rows)} != {expected_global_rows}"
        )
    reference_rows = reference_count_rows(global_rows)

    write_tsv(OUT / "experimental_rows.tsv", global_rows, GLOBAL_ROW_FIELDS)
    write_tsv(
        OUT / "experimental_local_value_loss.tsv",
        local_rows,
        LOCAL_ROW_FIELDS,
    )
    write_tsv(
        OUT / "experimental_counts_by_family.tsv",
        family_count_rows(global_rows),
        FAMILY_COUNT_FIELDS,
    )
    write_tsv(
        OUT / "experimental_counts_by_family_role.tsv",
        role_family_count_rows(global_rows),
        ROLE_FAMILY_COUNT_FIELDS,
    )
    write_tsv(
        OUT / "experimental_counts_by_assigned_by.tsv",
        counter_rows(
            Counter(row["assigned_by"] for row in global_rows),
            len(global_rows),
        ),
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "experimental_counts_by_evidence.tsv",
        counter_rows(
            Counter(row["evidence_code"] for row in global_rows),
            len(global_rows),
        ),
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "experimental_counts_by_reference.tsv",
        reference_rows,
        REFERENCE_COUNT_FIELDS,
    )

    local_bucket_counter = Counter(row["value_loss_bucket"] for row in local_rows)
    evidence_counter = Counter(row["evidence_code"] for row in global_rows)
    role_counter = Counter(row["role"] for row in global_rows)
    top_reference_rows = reference_count_rows(
        global_rows,
        limit=TOP_REFERENCE_GROUPS,
    )
    top_reference_row_count = sum(int(row["count"]) for row in top_reference_rows)
    direct_assay_rows = sum(
        evidence_counter[code] for code in DIRECT_ASSAY_EVIDENCE_CODES
    )
    other_role_rows = role_counter["other"]
    summary = {
        "source_files": [
            "summary.json",
            "quickgo_counts_by_evidence_bucket.tsv",
            "target_terms.tsv",
            "local_value_loss_rows.tsv",
        ],
        "distinct_references": len({row["reference"] for row in global_rows}),
        "direct_assay_row_share": pct(direct_assay_rows, len(global_rows)),
        "direct_assay_rows": direct_assay_rows,
        "global_rows": len(global_rows),
        "global_rows_expected": expected_global_rows,
        "global_gene_products": len({row["gene_product_id"] for row in global_rows}),
        "global_share_of_all": pct(
            len(global_rows),
            int(quickgo_summary["quickgo_rows"]),
        ),
        "local_rows": len(local_rows),
        "local_likely_unique_rows": sum(
            count
            for bucket, count in local_bucket_counter.items()
            if bucket in LIKELY_UNIQUE_BUCKETS
        ),
        "local_value_loss_buckets": dict(sorted(local_bucket_counter.items())),
        "other_role_share": pct(other_role_rows, len(global_rows)),
        "other_role_rows": other_role_rows,
        "quickgo_downloaded_at": quickgo_summary["downloaded_at"],
        "reference_groups": len(reference_rows),
        "rows_by_assigned_by": ordered_count_dict(
            Counter(row["assigned_by"] for row in global_rows)
        ),
        "rows_by_evidence": ordered_count_dict(evidence_counter),
        "rows_by_family": ordered_count_dict(
            Counter(row["term_family"] for row in global_rows)
        ),
        "rows_by_role": ordered_count_dict(role_counter),
        "top_reference_groups": TOP_REFERENCE_GROUPS,
        "top_reference_row_share": pct(top_reference_row_count, len(global_rows)),
        "top_reference_rows": top_reference_row_count,
    }
    (OUT / "experimental_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    write_markdown(
        OUT / "experimental_summary.md",
        global_rows=global_rows,
        local_rows=local_rows,
        summary=summary,
    )
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
