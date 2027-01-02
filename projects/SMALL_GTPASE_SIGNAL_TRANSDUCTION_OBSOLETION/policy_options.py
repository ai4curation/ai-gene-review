#!/usr/bin/env python3
"""Summarize policy options for the small-GTPase BP rework.

The inventory, local review, and value-loss passes write row-level TSVs. This
script keeps the next layer reproducible: it turns those rows into the counts
for the historical comparison of three options and the draft recommendation
for go-ontology#20864.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/policy_options.py
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
from typing import Iterable

from review_existing_annotations import FAMILY_ORDER, ROLE_ORDER, term_family
from value_loss import (
    BUCKET_ORDER,
    LIKELY_UNIQUE_BUCKETS,
    STATIC_MAPPING_BY_FAMILY,
)


OUT = Path(__file__).resolve().parent

RETAINED_BUCKETS = {
    "explicit_downstream_replacement",
    "likely_downstream_present",
    *LIKELY_UNIQUE_BUCKETS,
}
SUPERSEDED_BUCKETS = {"superseded_too_general"}
TERMINAL_BUCKETS = {"not_retained", "undecided", "new_target_proposal"}
ACCOUNTED_BUCKETS = RETAINED_BUCKETS | SUPERSEDED_BUCKETS | TERMINAL_BUCKETS
COVERED_BUCKETS = {
    "explicit_downstream_replacement",
    "likely_downstream_present",
}
TERMINATOR_ROLES = {"gap", "gdi"}
EXAMPLES_PER_LIKELY_UNIQUE_BUCKET = 3
ROW_SUMMARY_FIELDS = [
    "organism",
    "gene",
    "term_family",
    "term_label",
    "term_sign",
    "evidence_type",
    "value_loss_bucket",
    "role",
    "role_source",
    "path",
]


def value_row_key(row: dict[str, str]) -> tuple[str, str, str, str, str, str]:
    return (
        row["organism"],
        row["gene"],
        row["accession"],
        row["evidence_type"],
        row["original_reference_id"],
        row["term_id"],
    )


def replacement_row_key(row: dict[str, str]) -> tuple[str, str, str, str, str, str]:
    return (
        row["organism"],
        row["gene"],
        row["accession"],
        row["evidence_type"],
        row["original_reference_id"],
        row["current_term_id"],
    )


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def pct(count: int, total: int) -> str:
    return f"{100 * count / total:.2f}" if total else "0.00"


def plural(count: int, singular: str, plural_text: str | None = None) -> str:
    if count == 1:
        return singular
    return plural_text or f"{singular}s"


def count_rows(
    rows: Iterable[dict[str, str]],
    *,
    roles: set[str] | None = None,
    buckets: set[str] | None = None,
) -> int:
    return sum(
        1
        for row in rows
        if (roles is None or row["role"] in roles)
        and (buckets is None or row["value_loss_bucket"] in buckets)
    )


def ordered_counter_rows(
    counter: Counter[str],
    order: Iterable[str],
    *,
    total: int,
    key_name: str,
) -> list[dict[str, object]]:
    seen = set(order)
    ordered_keys = [key for key in order if counter[key]]
    ordered_keys.extend(sorted(key for key in counter if key not in seen))
    return [
        {
            key_name: key,
            "count": counter[key],
            "share": pct(counter[key], total),
        }
        for key in ordered_keys
    ]


def bucket_counter_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    return ordered_counter_rows(
        Counter(row["value_loss_bucket"] for row in rows),
        BUCKET_ORDER,
        total=len(rows),
        key_name="value_loss_bucket",
    )


def rows_by_family(existing_rows: list[dict[str, str]]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for family in FAMILY_ORDER:
        if family == "outside_target":
            continue
        family_rows = [row for row in existing_rows if row["term_family"] == family]
        high_value = count_rows(family_rows, buckets=LIKELY_UNIQUE_BUCKETS)
        rows.append(
            {
                "family": family,
                "current_rows": len(family_rows),
                "covered_rows": count_rows(
                    family_rows,
                    buckets=COVERED_BUCKETS,
                ),
                "likely_unique_rows": high_value,
                "superseded_rows": count_rows(
                    family_rows,
                    buckets=SUPERSEDED_BUCKETS,
                ),
                "not_retained_rows": count_rows(
                    family_rows,
                    buckets={"not_retained"},
                ),
                "undecided_rows": count_rows(family_rows, buckets={"undecided"}),
                "candidate_replacement_area": STATIC_MAPPING_BY_FAMILY[family],
            }
        )
    return rows


def rows_by_role(existing_rows: list[dict[str, str]]) -> list[dict[str, object]]:
    roles = Counter(row["role"] for row in existing_rows)
    ordered_roles = [role for role in ROLE_ORDER if role in roles]
    ordered_roles.extend(sorted(set(roles) - set(ROLE_ORDER)))

    rows: list[dict[str, object]] = []
    for role in ordered_roles:
        role_rows = [row for row in existing_rows if row["role"] == role]
        rows.append(
            {
                "role": role,
                "current_rows": len(role_rows),
                "current_share": pct(len(role_rows), len(existing_rows)),
                "retained_rows": count_rows(role_rows, buckets=RETAINED_BUCKETS),
                "covered_rows": count_rows(role_rows, buckets=COVERED_BUCKETS),
                "likely_unique_rows": count_rows(
                    role_rows,
                    buckets=LIKELY_UNIQUE_BUCKETS,
                ),
                "superseded_rows": count_rows(
                    role_rows,
                    buckets=SUPERSEDED_BUCKETS,
                ),
                "not_retained_rows": count_rows(
                    role_rows,
                    buckets={"not_retained"},
                ),
                "undecided_rows": count_rows(role_rows, buckets={"undecided"}),
            }
        )
    return rows


def high_value_family_role_counts(
    existing_rows: list[dict[str, str]],
) -> list[dict[str, object]]:
    counter: Counter[tuple[str, str, str]] = Counter()
    for row in existing_rows:
        if row["value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS:
            counter[(row["term_family"], row["role"], row["value_loss_bucket"])] += 1

    family_rank = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_rank = {role: index for index, role in enumerate(ROLE_ORDER)}
    bucket_rank = {bucket: index for index, bucket in enumerate(BUCKET_ORDER)}
    return [
        {
            "family": family,
            "role": role,
            "value_loss_bucket": bucket,
            "count": count,
        }
        for (family, role, bucket), count in sorted(
            counter.items(),
            key=lambda item: (
                family_rank.get(item[0][0], len(family_rank)),
                role_rank.get(item[0][1], len(role_rank)),
                bucket_rank.get(item[0][2], len(bucket_rank)),
            ),
        )
    ]


def high_value_examples() -> list[dict[str, str]]:
    rows = [
        row
        for row in read_tsv(OUT / "local_value_loss_examples.tsv")
        if row["value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS
    ]
    bucket_rank = {bucket: index for index, bucket in enumerate(BUCKET_ORDER)}
    rows.sort(
        key=lambda row: (
            bucket_rank.get(row["value_loss_bucket"], len(bucket_rank)),
            row["path"],
            row["term_label"],
        )
    )

    examples_by_bucket: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        examples_by_bucket.setdefault(row["value_loss_bucket"], []).append(row)

    out: list[dict[str, str]] = []
    for bucket in BUCKET_ORDER:
        seen_genes: set[tuple[str, str]] = set()
        for row in examples_by_bucket.get(bucket, []):
            gene_key = (row["organism"], row["gene"])
            if gene_key in seen_genes:
                continue
            out.append(row)
            seen_genes.add(gene_key)
            if len(seen_genes) == EXAMPLES_PER_LIKELY_UNIQUE_BUCKET:
                break
    return out


def quickgo_evidence_counts() -> tuple[int, list[dict[str, object]]]:
    rows = read_tsv(OUT / "quickgo_counts_by_evidence_bucket.tsv")
    counts = [(row["key"], int(row["count"])) for row in rows]
    total = sum(count for _, count in counts)
    return total, [
        {
            "evidence_bucket": bucket,
            "count": count,
            "share": pct(count, total),
        }
        for bucket, count in counts
    ]


def quickgo_role_counts() -> tuple[int, list[dict[str, object]]]:
    rows = read_tsv(OUT / "quickgo_counts_by_role.tsv")
    counts = {row["key"]: int(row["count"]) for row in rows}
    total = sum(counts.values())
    out = [
        {
            "role": role,
            "count": counts.get(role, 0),
            "share": pct(counts.get(role, 0), total),
        }
        for role in ROLE_ORDER
    ]
    out.extend(
        {
            "role": role,
            "count": count,
            "share": pct(count, total),
        }
        for role, count in sorted(counts.items())
        if role not in set(ROLE_ORDER)
    )
    return total, out


def quickgo_term_counts() -> tuple[int, list[dict[str, object]]]:
    out: list[dict[str, object]] = []
    for row in read_tsv(OUT / "quickgo_counts_by_term.tsv"):
        count = int(row["count"])
        out.append(
            {
                "term_id": row["term_id"],
                "term_label": row["term_label"],
                "target_set": row["target_set"],
                "count": count,
                "share": row["share"],
            }
        )
    return sum(int(row["count"]) for row in out), out


def migration_source_counts(term_rows: list[dict[str, object]]) -> dict[str, object]:
    expected = {row["term_id"]: row["count"] for row in term_rows}
    mapping_totals = Counter()
    generic_iea = Counter()
    generic_compara = 0
    paint_iba = Counter()
    for row in read_tsv(OUT / "mapping_sources.tsv"):
        term = row["term_id"]
        count = int(row["count"])
        mapping_totals[term] += count
        family = term_family(term)
        if row["evidence_code"] == "IEA" and family != "septation":
            generic_iea[row["assigned_by"]] += count
            if row["reference"] == "GO_REF:0000107":
                generic_compara += count
        if (row["assigned_by"], row["evidence_code"], row["reference"]) == (
            "GO_Central", "IBA", "GO_REF:0000033"
        ):
            paint_iba["sin" if family == "septation" else "generic"] += count
    if dict(mapping_totals) != expected:
        raise ValueError("Mapping-source counts disagree with the exact QuickGO term counts")
    return {
        "generic_iea_by_assigner": dict(generic_iea),
        "generic_ensembl_compara_iea": generic_compara,
        "paint_iba": dict(paint_iba),
    }


def row_summaries(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [{field: row[field] for field in ROW_SUMMARY_FIELDS} for row in rows]


def rows_by_family_role(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    counter: Counter[tuple[str, str]] = Counter(
        (row["term_family"], row["role"]) for row in rows
    )
    family_rank = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_rank = {role: index for index, role in enumerate(ROLE_ORDER)}

    out: list[dict[str, object]] = []
    for family, role in sorted(
        counter,
        key=lambda key: (
            family_rank.get(key[0], len(family_rank)),
            role_rank.get(key[1], len(role_rank)),
        ),
    ):
        family_role_rows = [
            row for row in rows if row["term_family"] == family and row["role"] == role
        ]
        out.append(
            {
                "family": family,
                "role": role,
                "count": counter[(family, role)],
                "covered_rows": count_rows(
                    family_role_rows,
                    buckets=COVERED_BUCKETS,
                ),
                "likely_unique_rows": count_rows(
                    family_role_rows,
                    buckets=LIKELY_UNIQUE_BUCKETS,
                ),
                "current_signs": dict(
                    sorted(
                        Counter(row["term_sign"] for row in family_role_rows).items()
                    )
                ),
            }
        )
    return out


def make_summary() -> dict[str, object]:
    inventory_summary = json.loads((OUT / "summary.json").read_text())
    local_review_summary = json.loads((OUT / "local_review_summary.json").read_text())
    target_terms = read_tsv(OUT / "target_terms.tsv")
    all_rows = read_tsv(OUT / "local_value_loss_rows.tsv")
    modify_replacements = read_tsv(OUT / "local_modify_replacements.tsv")
    single_term_likely_rows = read_tsv(OUT / "local_value_loss_single_term_likely.tsv")
    existing_rows = [
        row for row in all_rows if row["value_loss_bucket"] != "new_target_proposal"
    ]
    new_target_rows = [
        row for row in all_rows if row["value_loss_bucket"] == "new_target_proposal"
    ]
    retained_rows = [
        row for row in existing_rows if row["value_loss_bucket"] in RETAINED_BUCKETS
    ]
    high_value_rows = [
        row
        for row in existing_rows
        if row["value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS
    ]
    covered_rows = [
        row for row in existing_rows if row["value_loss_bucket"] in COVERED_BUCKETS
    ]
    gap_gdi_rows = [row for row in retained_rows if row["role"] in TERMINATOR_ROLES]
    gdi_rows = [row for row in gap_gdi_rows if row["role"] == "gdi"]
    gef_modify_rows = [
        row
        for row in retained_rows
        if row["role"] == "gef" and row["action"] == "MODIFY"
    ]
    replacement_rows_by_key: dict[
        tuple[str, str, str, str, str, str], list[dict[str, str]]
    ] = {}
    for row in modify_replacements:
        replacement_rows_by_key.setdefault(replacement_row_key(row), []).append(row)
    gef_modify_replacement_rows = [
        replacement
        for row in gef_modify_rows
        for replacement in replacement_rows_by_key.get(value_row_key(row), [])
    ]
    gef_modify_rows_without_replacements = [
        row
        for row in gef_modify_rows
        if value_row_key(row) not in replacement_rows_by_key
    ]
    if gef_modify_rows_without_replacements:
        raise ValueError(
            "GEF MODIFY rows are missing from local_modify_replacements.tsv: "
            f"{[value_row_key(row) for row in gef_modify_rows_without_replacements]}"
        )
    arhgdib_retained_rho_rows = [
        row
        for row in retained_rows
        if row["organism"] == "human"
        and row["gene"] == "ARHGDIB"
        and row["term_family"] == "Rho"
    ]
    arf_gap_rows = [
        row
        for row in gap_gdi_rows
        if row["role"] == "gap" and row["term_family"] == "ARF"
    ]

    unaccounted_buckets = {
        row["value_loss_bucket"] for row in all_rows
    } - ACCOUNTED_BUCKETS
    if unaccounted_buckets:
        raise ValueError(
            "Observed value-loss buckets are missing from policy bucket sets: "
            f"{sorted(unaccounted_buckets)}"
        )

    quickgo_total_by_evidence, global_evidence_rows = quickgo_evidence_counts()
    experimental_audit = json.loads((OUT / "experimental_summary.json").read_text())
    experimental_by_family = experimental_audit["rows_by_family"]
    experimental_total = next(
        row["count"] for row in global_evidence_rows if row["evidence_bucket"] == "experimental"
    )
    if (
        experimental_audit["quickgo_downloaded_at"] != inventory_summary["downloaded_at"]
        or sum(experimental_by_family.values()) != experimental_total
    ):
        raise ValueError("Experimental family counts must match the QuickGO evidence snapshot")
    quickgo_total_by_role, global_role_rows = quickgo_role_counts()
    quickgo_total_by_term, global_term_rows = quickgo_term_counts()
    quickgo_total = int(inventory_summary["quickgo_rows"])
    if quickgo_total_by_evidence != quickgo_total:
        raise ValueError(
            "quickgo_counts_by_evidence_bucket.tsv disagrees with summary.json: "
            f"{quickgo_total_by_evidence} != {quickgo_total}"
        )
    if quickgo_total_by_role != quickgo_total:
        raise ValueError(
            "quickgo_counts_by_role.tsv disagrees with summary.json: "
            f"{quickgo_total_by_role} != {quickgo_total}"
        )
    if quickgo_total_by_term != quickgo_total:
        raise ValueError(
            "quickgo_counts_by_term.tsv disagrees with summary.json: "
            f"{quickgo_total_by_term} != {quickgo_total}"
        )
    if len(target_terms) != int(inventory_summary["target_terms"]):
        raise ValueError(
            "target_terms.tsv disagrees with summary.json: "
            f"{len(target_terms)} != {inventory_summary['target_terms']}"
        )
    if len(existing_rows) != int(local_review_summary["existing_target_rows"]):
        raise ValueError(
            "local_value_loss_rows.tsv disagrees with local_review_summary.json: "
            f"{len(existing_rows)} != {local_review_summary['existing_target_rows']}"
        )

    role_rows = rows_by_role(existing_rows)

    option_counts = {
        "A": {
            "gef_retained_rows": count_rows(
                retained_rows,
                roles={"gef"},
            ),
            "gap_gdi_retained_rows": len(gap_gdi_rows),
            "gap_gdi_covered_rows": count_rows(
                gap_gdi_rows,
                buckets=COVERED_BUCKETS,
            ),
            "gap_gdi_likely_unique_rows": count_rows(
                gap_gdi_rows,
                buckets=LIKELY_UNIQUE_BUCKETS,
            ),
            "gap_gdi_no_other_bp_rows": count_rows(
                gap_gdi_rows,
                buckets={"no_other_bp"},
            ),
            "gef_retained_modify_rows": sum(1 for row in gef_modify_rows),
            "gef_retained_modify_likely_downstream_bucket_rows": sum(
                1
                for row in gef_modify_rows
                if row["value_loss_bucket"] == "likely_downstream_present"
            ),
            "gef_retained_modify_target_refinement_bucket_rows": sum(
                1
                for row in gef_modify_rows
                if row["value_loss_bucket"] == "target_branch_refinement"
            ),
            "gef_retained_modify_in_branch_replacements": sum(
                1
                for row in gef_modify_replacement_rows
                if row["replacement_in_target_branch"] == "true"
            ),
            "gef_retained_modify_outside_branch_replacements": sum(
                1
                for row in gef_modify_replacement_rows
                if row["replacement_in_target_branch"] != "true"
            ),
            "arhgdib_retained_rho_rows": len(arhgdib_retained_rho_rows),
            "arhgdib_retained_rho_row_details": row_summaries(
                arhgdib_retained_rho_rows
            ),
            "gdi_retained_rows": len(gdi_rows),
            "gdi_retained_rows_by_family": dict(
                sorted(Counter(row["term_family"] for row in gdi_rows).items())
            ),
            "arf_gap_retained_rows": len(arf_gap_rows),
            "non_gef_terminator_retained_rows": sum(
                1
                for row in retained_rows
                if row["role"] not in TERMINATOR_ROLES | {"gef"}
            ),
            "positive_gap_gdi_rows": row_summaries(
                [row for row in gap_gdi_rows if row["term_sign"] == "positive"]
            ),
            "retained_gdi_rows": row_summaries(gdi_rows),
            "retained_arf_gap_rows": row_summaries(arf_gap_rows),
            "gap_gdi_rows_by_family_role": rows_by_family_role(gap_gdi_rows),
            "gap_gdi_rows_by_current_sign": dict(
                sorted(Counter(row["term_sign"] for row in gap_gdi_rows).items())
            ),
        },
        "B": {
            "retained_existing_rows": len(retained_rows),
            "retained_modify_rows": sum(
                1 for row in retained_rows if row["action"] == "MODIFY"
            ),
            "retained_explicit_downstream_modify_rows": sum(
                1
                for row in retained_rows
                if row["action"] == "MODIFY"
                and row["value_loss_bucket"] == "explicit_downstream_replacement"
            ),
            "already_covered_or_replaced_rows": len(covered_rows),
            "likely_unique_rows": len(high_value_rows),
            "not_retained_rows": count_rows(
                existing_rows,
                buckets={"not_retained"},
            ),
            "undecided_rows": count_rows(existing_rows, buckets={"undecided"}),
            "new_target_proposals": len(new_target_rows),
        },
        "C": {
            "explicit_downstream_replacements": count_rows(
                existing_rows,
                buckets={"explicit_downstream_replacement"},
            ),
            "likely_downstream_present": count_rows(
                existing_rows,
                buckets={"likely_downstream_present"},
            ),
            "likely_unique_rows": len(high_value_rows),
            "not_retained_rows": count_rows(
                existing_rows,
                buckets={"not_retained"},
            ),
            "undecided_rows": count_rows(existing_rows, buckets={"undecided"}),
            "new_target_proposals": len(new_target_rows),
        },
    }

    return {
        "source_files": [
            "summary.json",
            "local_review_summary.json",
            "experimental_summary.json",
            "target_terms.tsv",
            "quickgo_counts_by_evidence_bucket.tsv",
            "local_modify_replacements.tsv",
            "local_value_loss_rows.tsv",
            "local_value_loss_examples.tsv",
            "local_value_loss_single_term_likely.tsv",
            "quickgo_counts_by_role.tsv",
            "quickgo_counts_by_term.tsv",
            "mapping_sources.tsv",
        ],
        "global_exact_rows": quickgo_total,
        "global_downloaded_at": inventory_summary["downloaded_at"],
        "target_term_count": len(target_terms),
        "global_rows_by_evidence_bucket": global_evidence_rows,
        "global_rows_by_role": global_role_rows,
        "global_rows_by_term": global_term_rows,
        "migration_sources": migration_source_counts(global_term_rows),
        "experimental_rows_by_family": experimental_by_family,
        "local_review_actions": local_review_summary["existing_rows_by_action"],
        "local_rows": {
            "reviewed_target_rows": len(all_rows),
            "new_generic_proposals": sum(row["term_family"] != "septation" for row in new_target_rows),
            "existing_target_rows": len(existing_rows),
            "new_target_proposals": len(new_target_rows),
            "retained_existing_rows": len(retained_rows),
            "high_value_existing_rows": len(high_value_rows),
            "already_covered_or_replaced_rows": len(covered_rows),
            "single_term_likely_downstream_rows": len(single_term_likely_rows),
            "single_term_likely_generic_rows": sum(
                row["term_family"] != "septation" for row in single_term_likely_rows
            ),
        },
        "existing_rows_by_bucket": bucket_counter_rows(existing_rows),
        "existing_rows_by_role": role_rows,
        "existing_rows_by_family": rows_by_family(existing_rows),
        "likely_unique_rows_by_family_role_bucket": (
            high_value_family_role_counts(existing_rows)
        ),
        "new_target_proposals_by_role": ordered_counter_rows(
            Counter(row["role"] for row in new_target_rows),
            ROLE_ORDER,
            total=len(new_target_rows),
            key_name="role",
        ),
        "option_counts": option_counts,
        "high_value_examples": high_value_examples(),
    }


def md_table(headers: list[str], rows: Iterable[Iterable[object]]) -> str:
    out = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    out.extend("| " + " | ".join(str(value) for value in row) + " |" for row in rows)
    return "\n".join(out)


def format_count_map(counts: dict[str, int]) -> str:
    return ", ".join(f"{key}: {count}" for key, count in counts.items()) or "none"


def format_gene_list(rows: list[dict[str, str]]) -> str:
    return ", ".join(
        f"{organism} `{gene}`"
        for organism, gene in sorted({(row["organism"], row["gene"]) for row in rows})
    )


def join_phrases(phrases: list[str]) -> str:
    if not phrases:
        return ""
    if len(phrases) == 1:
        return phrases[0]
    if len(phrases) == 2:
        return " and ".join(phrases)
    return ", ".join(phrases[:-1]) + f", and {phrases[-1]}"


def render_markdown(summary: dict[str, object]) -> str:
    local = summary["local_rows"]
    options = summary["option_counts"]

    bucket_rows = summary["existing_rows_by_bucket"]
    role_rows = summary["existing_rows_by_role"]
    family_rows = summary["existing_rows_by_family"]
    high_value_rows = summary["likely_unique_rows_by_family_role_bucket"]

    option_a = options["A"]
    option_b = options["B"]
    option_c = options["C"]
    gap_gdi_signs = option_a["gap_gdi_rows_by_current_sign"]
    positive_gap_gdi_rows = option_a["positive_gap_gdi_rows"]
    global_evidence_rows = summary["global_rows_by_evidence_bucket"]
    global_role_rows = summary["global_rows_by_role"]
    global_terms_by_id = {row["term_id"]: row for row in summary["global_rows_by_term"]}
    family_rows_by_name = {row["family"]: row for row in family_rows}
    other_role = next(row for row in role_rows if row["role"] == "other")
    global_other_role = next(row for row in global_role_rows if row["role"] == "other")
    evidence_counts = {row["evidence_bucket"]: row["count"] for row in global_evidence_rows}
    arf_regulation_term = global_terms_by_id["GO:0032012"]
    positive_gap_gdi_count = gap_gdi_signs.get("positive", 0)

    traffic_caution_parts = []
    if option_a["gdi_retained_rows"]:
        traffic_caution_parts.append(
            f"{option_a['gdi_retained_rows']} retained GDI rows on Rab-cycle "
            f"genes ({format_gene_list(option_a['retained_gdi_rows'])}; "
            "target-family split "
            f"{format_count_map(option_a['gdi_retained_rows_by_family'])})"
        )
    if option_a["arf_gap_retained_rows"]:
        traffic_caution_parts.append(
            f"{option_a['arf_gap_retained_rows']} retained ARF GAP rows "
            f"({format_gene_list(option_a['retained_arf_gap_rows'])})"
        )
    traffic_caution = join_phrases(traffic_caution_parts)

    if positive_gap_gdi_rows:
        positive_gap_gdi_sentence = " ".join(
            [
                (
                    "The"
                    if len(positive_gap_gdi_rows) == 1
                    else f"The {len(positive_gap_gdi_rows)}"
                ),
                "positive-signed retained GAP/GDI",
                plural(len(positive_gap_gdi_rows), "row"),
                f"({format_gene_list(positive_gap_gdi_rows)})",
                "inherits" if len(positive_gap_gdi_rows) == 1 else "inherit",
                (
                    "a GAP role call from an MF source its own review already "
                    "rejects: its `GO:0005096` row is `MARK_AS_OVER_ANNOTATED` "
                    "because the evidence shows RhoA activation, not GAP "
                    "activity."
                ),
            ]
        )
    else:
        positive_gap_gdi_sentence = (
            "No positive-signed retained GAP/GDI target rows are present."
        )

    sin_terms = [
        row for row in global_terms_by_id.values() if term_family(row["term_id"]) == "septation"
    ]
    sin_rows = sum(row["count"] for row in sin_terms)
    generic_total = summary["global_exact_rows"] - sin_rows
    source_counts = summary["migration_sources"]
    generic_iea = Counter(source_counts["generic_iea_by_assigner"])
    generic_compara = source_counts["generic_ensembl_compara_iea"]
    paint_iba = Counter(source_counts["paint_iba"])
    sin_experimental = summary["experimental_rows_by_family"].get("septation", 0)
    sin_likely_unique = family_rows_by_name["septation"]["likely_unique_rows"]
    project_url = "https://github.com/ai4curation/ai-gene-review/blob/main/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION"

    comment = f"""\
> We recommend obsoleting small GTPase-mediated signal transduction (`GO:0007264`),
> its regulation (`GO:0051056`), positive regulation (`GO:0051057`) and negative
> regulation (`GO:0051058`), and the Ras, Rho, Rac, Cdc42, Rab, Ran, Rap, Ral
> and Arf signaling classes along with their regulation terms where those exist.
> For Ran, the inventory lists only Ran protein signal transduction (`GO:0031291`).
> A family-level annotation identifies the switch involved but leaves its downstream
> process unspecified. The same switch can serve several processes, so we propose
> no automatic `replaced_by` term for any of these generic classes. [Full list of target terms]({project_url}/target_terms.tsv)
>
> Keep named pathways such as TOR signaling when the gene's evidence supports them.
> For septation initiation signaling (`GO:0031028`), we suggest retaining
> intracellular signal transduction (`GO:0035556`), a current ancestor, as a
> candidate parent. Spg1 loss prevents septum formation while mitosis continues.
> Could GO also capture SIN's role in regulating cytokinesis and retain the
> regulation terms linked to SIN itself? [Spg1 study](https://pubmed.ncbi.nlm.nih.gov/9203579/)
>
> Our QuickGO inventory at {summary["global_downloaded_at"]} found
> {summary["global_exact_rows"]:,} exact, non-negated annotation rows across
> {summary["target_term_count"]} terms. Evidence was electronic (IEA) for {evidence_counts["IEA"]:,} rows,
> phylogenetically inferred (IBA) for {evidence_counts["IBA"]:,}, experimental for
> {evidence_counts["experimental"]:,}, and from other evidence codes for {evidence_counts["other"]:,}. Of the total, {sin_rows:,} use the {len(sin_terms)} terms for the
> septation initiation network (SIN) that we would keep, and {generic_total:,} use generic terms.
> Of the {evidence_counts["experimental"]:,} experimental rows, {evidence_counts["experimental"] - sin_experimental:,}
> are on generic terms and {sin_experimental:,} are on SIN terms. The former need
> individual assessment for migration. The global role classification left
> {global_other_role["share"]}% of rows in the residual `other` category. [Inventory]({project_url}/summary.md) ·
> [Experimental audit]({project_url}/experimental_summary.md)
>
> Of the {generic_total:,} generic rows, InterPro2GO assigned {generic_iea["InterPro"]:,}
> ({pct(generic_iea["InterPro"], generic_total)}%), PANTHER TreeGrafter assigned {generic_iea["TreeGrafter"]:,}
> ({pct(generic_iea["TreeGrafter"], generic_total)}%), and UniProt electronic methods assigned {generic_iea["UniProt"]:,}
> ({pct(generic_iea["UniProt"], generic_total)}%). Review the InterPro mappings, TreeGrafter annotations
> and UniProt rules (UniRule and ARBA) at source. For combined UniProt annotations,
> the With/From field identifies the contributing methods. [Mapping sources]({project_url}/mapping_sources.tsv) ·
> [Combined annotation method](https://geneontology.org/GO_REF/0000120.html)
>
> Ensembl Compara transferred {generic_compara:,} rows ({pct(generic_compara, generic_total)}%
> of all generic rows) from source-species annotations to orthologs. Review the
> source-species annotations first, then regenerate the transfers.
> [Ensembl Compara transfer method](https://geneontology.org/GO_REF/0000107.html)
>
> PAINT accounts for {paint_iba["generic"]:,} IBA rows on generic terms and {paint_iba["sin"]:,} on SIN terms.
> Which downstream processes can PAINT curators support at the ancestral node,
> and what should they propagate when the evidence supports only the switch activity?
> [PAINT node audit]({project_url}/paint_iba.md)
>
> In our pre-rework sample of {local["existing_target_rows"]} existing rows,
> {option_c["explicit_downstream_replacements"]} already proposed a process outside the branch and
> {option_c["likely_downstream_present"]} had a plausible same-gene process that still needed
> checking against the row's own evidence. Of these, {local["single_term_likely_downstream_rows"]}
> had just one candidate. Prioritize the {local["single_term_likely_generic_rows"]} on generic terms
> for evidence checks. We flagged {option_c["likely_unique_rows"]} for
> possible loss of information, including {sin_likely_unique} SIN rows. A further
> {option_c["undecided_rows"]} were undecided and {option_c["not_retained_rows"]} had already been
> judged over-annotated or removable. Our reviewers also proposed {local["new_generic_proposals"]}
> new annotations to generic terms. We will withdraw those proposals and retain
> any specific process their evidence supports. [Same-gene analysis]({project_url}/local_value_loss_analysis.md)
>
> In that local sample, the {option_a["gef_retained_modify_rows"]} retained GEF rows
> marked for modification had {option_a["gef_retained_modify_in_branch_replacements"]}
> replacements inside the branch and {option_a["gef_retained_modify_outside_branch_replacements"]}
> outside it. The family-level replacements would themselves be retired.
> Recheck the original evidence for a specific downstream process. The local role
> classification uses unreviewed GOA molecular-function annotations, with PANTHER
> and gene-name fallbacks. It omits subsequent review decisions on those annotations
> and leaves {other_role["current_rows"]} of {local["existing_target_rows"]} existing rows classified as `other`.
>
> For each GEF or GAP, name the GTPase substrate with `has_input` and link the
> activity to the downstream process with `part_of`. Annotate the supported process
> directly. Assign the sign of regulation from the effect of losing the regulator
> on that process. A change in GTP loading alone leaves the downstream sign open.
> A Rab or Arf regulator can help complete a transport step or recycle the switch
> for another round.
>
> Gap1 limits active Ras1 during mating. PomBase links its Ras1 GAP activity to
> **positive regulation of mating projection assembly** (`GO:1902917`) and records
> that process directly from mutant evidence (IMP). The only family-level row for
> Gap1 in the snapshot is a GO_Central IBA for negative regulation of Ras protein
> signal transduction. The two signs describe different outcomes. [Gap1 study](https://pubmed.ncbi.nlm.nih.gov/29453312/) ·
> [PomBase annotations]({project_url}/group_practice_pombase_case_study_terms.tsv)
>
> Rga4 acts as a GAP for both Cdc42 and Rho2. We infer that
> its Cdc42 GAP activity contributes to positive regulation of establishment of
> bipolar cell polarity (`GO:0061173`) from the Cdc42 study and PomBase's
> separate mutant-phenotype annotation citing that study. PomBase explicitly links
> the Rho2 GAP activity to negative regulation of cell integrity MAPK cascade
> (`GO:1903138`). The same GAP thus promotes one process and restrains the other.
> [PomBase annotations]({project_url}/group_practice_pombase_case_study_terms.tsv) ·
> [Cdc42 study](https://pubmed.ncbi.nlm.nih.gov/18328707/) · [Rho2 study](https://pubmed.ncbi.nlm.nih.gov/20164182/)
>
> Review each affected annotation against its source before migration. For Ran,
> look for a nucleocytoplasmic transport step. For Rab or Arf, look for a
> vesicle trafficking route. Rho, Rac, Cdc42 and Ral evidence can identify
> cytoskeletal, polarity or trafficking processes. Ras and Rap evidence can
> identify particular kinase pathways or adhesion processes. Family membership
> alone cannot select a replacement. [Candidate family mappings]({project_url}/policy_options.md#candidate-family-mappings)
>
> Where a paper establishes only a switch or effector interaction, preserve that
> relationship and leave the downstream process undecided. For individual Rab and
> Arf GAPs, which transport step can curators identify from the cargo, route or
> compartment reported in the paper? Which switch–effector relationships need a
> GO-CAM model to preserve the mechanism?
>
> Reactome's *RHO GTPase cycle* groups switches, regulators and effectors into
> sets. Membership alone supplies no single downstream process for its TAS rows.
> Which participants have evidence for a specific effector reaction, and which
> process does the separate *Activation of RAS in B cells* event support?
> [Reactome projection audit]({project_url}/reactome_tas.md)
"""

    lines = [
        "# Small-GTPase Policy Options",
        "",
        "Generated by [policy_options.py](policy_options.py) from the inventory, review-action, "
        "and value-loss tables. To revise the draft comment, edit the generator and rerun it.",
        "",
        "The inventory below compares the three options considered before the decision. "
        "On December 3, 2026, cmungall chose a version of option C that preserves named pathways. "
        "The draft comment at the end gives the recommendation for GO. "
        "[Project decision](../SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md#decision)",
        "",
        "## Local Count Basis",
        "",
        (
            "The value-loss buckets are heuristic triage strata: a same-gene "
            "downstream BP match is evidence that a target row may be redundant, "
            "not proof that it is; absence of a same-gene match is a lead to "
            "inspect, not proof that the target row is unique."
        ),
        "",
        (
            f"- Existing local reviewed target rows: {local['existing_target_rows']} "
            f"of {local['reviewed_target_rows']} local target-branch rows"
        ),
        f"- `NEW` target-branch proposals: {local['new_target_proposals']}",
        (
            f"- Bucket-retained existing rows: {local['retained_existing_rows']} "
            "(rows that are not `superseded_too_general`, `not_retained`, "
            f"`undecided`, or `NEW`; this includes "
            f"{option_b['retained_modify_rows']} `MODIFY` rows, "
            f"{option_b['retained_explicit_downstream_modify_rows']} with "
            "explicit outside-branch replacements)"
        ),
        (
            "- Existing rows already covered by an outside-branch replacement or "
            f"a likely same-gene downstream BP: {local['already_covered_or_replaced_rows']}"
        ),
        (
            "- Retained existing rows still carrying likely unique target-branch "
            f"process information: {local['high_value_existing_rows']}"
        ),
        (
            "- Likely-downstream rows with exactly one distinct same-gene "
            f"candidate term: {local['single_term_likely_downstream_rows']} "
            f"of {option_c['likely_downstream_present']}"
        ),
        "",
        md_table(
            ["Bucket", "Rows", "Share"],
            (
                [
                    row["value_loss_bucket"],
                    row["count"],
                    f"{row['share']}%",
                ]
                for row in bucket_rows
            ),
        ),
        "",
        "## Global Count Composition",
        "",
        (
            f"Global exact QuickGO rows were downloaded at "
            f"{summary['global_downloaded_at']}."
        ),
        "",
        md_table(
            ["Evidence bucket", "Global rows", "Share"],
            (
                [
                    row["evidence_bucket"],
                    f"{row['count']:,}",
                    f"{row['share']}%",
                ]
                for row in global_evidence_rows
            ),
        ),
        "",
        md_table(
            ["Role", "Global rows", "Global share"],
            (
                [
                    row["role"],
                    f"{row['count']:,}",
                    f"{row['share']}%",
                ]
                for row in global_role_rows
            ),
        ),
        "",
        (
            "The global role projection is a coarse footprint that includes "
            "symbol-pattern fallback, so do not compare its percentages directly "
            "to the local MF/PANTHER-reviewed role calls; globally, "
            f"{global_other_role['count']:,} rows ({global_other_role['share']}%) "
            "are still role-`other`. The local family set also has "
            f"{family_rows_by_name['Ran']['current_rows']} Ran rows, "
            f"{family_rows_by_name['Ral']['current_rows']} Ral rows, and "
            f"{family_rows_by_name['ARF']['current_rows']} ARF rows; "
            f"`GO:0032012` alone contributes {arf_regulation_term['count']:,} "
            "exact global rows."
        ),
        "",
        "## Consequences By Role",
        "",
        md_table(
            [
                "Role",
                "Current",
                "Retained",
                "Covered",
                "Likely unique",
                "Superseded",
                "Not retained",
                "Undecided",
            ],
            (
                [
                    row["role"],
                    row["current_rows"],
                    row["retained_rows"],
                    row["covered_rows"],
                    row["likely_unique_rows"],
                    row["superseded_rows"],
                    row["not_retained_rows"],
                    row["undecided_rows"],
                ]
                for row in role_rows
            ),
        ),
        "",
        (
            f"Role calls are provisional. The `other` row is the unclassified "
            f"residual and currently contains {other_role['current_rows']} of "
            f"{local['existing_target_rows']} existing rows. Local roles are "
            "projected from unreviewed `*-goa.tsv` MF rows, with PANTHER/"
            "symbol fallbacks, so they do not honor local MF review actions "
            "and do not by themselves show that the regulator acts on the "
            "target row's Ras/Rac/Rho/Rab/ARF family. For example, human "
            "ARHGDIB/RhoGDI2 has "
            f"{option_a['arhgdib_retained_rho_rows']} retained Rho-family rows "
            "under `gtpase`, not under `gdi`, because a `GO:0003924` MF row "
            "that the review already `MODIFY`s to `GO:0005094` drives the "
            "raw role projection. Audit role-family agreement before using "
            "the role axis for policy rewrites."
        ),
        "",
        "## Options Compared Before the Decision",
        "",
        "### Option A - GEFs Stay, GAPs/GDIs Become Negative Regulation",
        "",
        (
            f"This puts {option_a['gef_retained_rows']} bucket-retained GEF rows "
            "in scope for staying in a family switch pathway and puts "
            f"{option_a['gap_gdi_retained_rows']} retained GAP/GDI rows in scope "
            "for a possible terminator rule. Those GAP/GDI rows are a manual "
            "triage set, not a mechanically safe negative-regulation mapping. "
            f"Of the GEF rows, {option_a['gef_retained_modify_rows']} are "
            "`MODIFY` rows and their proposed replacements are "
            f"{option_a['gef_retained_modify_in_branch_replacements']} "
            "in-branch and "
            f"{option_a['gef_retained_modify_outside_branch_replacements']} "
            "outside-branch replacement rows; "
            f"{option_a['gef_retained_modify_likely_downstream_bucket_rows']} "
            "landed in `likely_downstream_present` before "
            f"{option_a['gef_retained_modify_target_refinement_bucket_rows']} "
            "landed in `target_branch_refinement` because the value-loss "
            "cascade checks likely downstream coverage first."
        ),
        "",
        md_table(
            ["Family", "Role", "Rows", "Covered", "Likely unique", "Current signs"],
            (
                [
                    row["family"],
                    row["role"],
                    row["count"],
                    row["covered_rows"],
                    row["likely_unique_rows"],
                    format_count_map(row["current_signs"]),
                ]
                for row in option_a["gap_gdi_rows_by_family_role"]
            ),
        ),
        "",
        (
            f"Rab/ARF trafficking-cycle rows in this stratum include "
            f"{traffic_caution}. All GDI rows in the stratum today are "
            "therefore Rab-cycle rows. GDP extraction or GTP hydrolysis in "
            "trafficking can complete or recycle a route rather than oppose "
            "the route, so these rows need target-process inspection before "
            "any negative-regulation rewrite. The RhoGDI case, human "
            "ARHGDIB/RhoGDI2, is outside this stratum because a rejected "
            "`GO:0003924` MF row places "
            f"{option_a['arhgdib_retained_rho_rows']} retained Rho-family rows "
            "under `gtpase`; RhoGDI sequestration opposes Rho signaling, "
            "making negative regulation the right sign."
        ),
        "",
        md_table(
            ["GAP/GDI stratum", "Rows"],
            [
                [
                    "explicit or likely downstream BP already present",
                    option_a["gap_gdi_covered_rows"],
                ],
                [
                    "likely unique after same-gene triage",
                    option_a["gap_gdi_likely_unique_rows"],
                ],
            ],
        ),
        "",
        (
            f"Of the {option_a['gap_gdi_likely_unique_rows']} likely-unique "
            f"GAP/GDI rows, {option_a['gap_gdi_no_other_bp_rows']} have no kept "
            "or proposed non-target BP on the same reviewed gene."
        ),
        "",
        "Current signs among the retained GAP/GDI target rows:",
        "",
        md_table(
            ["Current target sign", "Rows"],
            sorted(option_a["gap_gdi_rows_by_current_sign"].items()),
        ),
        "",
        (
            f"The {gap_gdi_signs.get('negative', 0)} already-negative rows would "
            "need output-term substitution after role-family audit, the "
            f"{gap_gdi_signs.get('regulation', 0)} unsigned-regulation rows "
            f"and {gap_gdi_signs.get('base', 0)} base rows would need a sign "
            f"choice, and {positive_gap_gdi_count} positive "
            f"{plural(positive_gap_gdi_count, 'row')} "
            f"{'inherits' if positive_gap_gdi_count == 1 else 'inherit'} a "
            "rejected GAP role-source MF annotation."
        ),
        positive_gap_gdi_sentence,
        *(
            [
                "",
                md_table(
                    [
                        "Organism",
                        "Gene",
                        "Family",
                        "Target term",
                        "Evidence",
                        "Role source",
                    ],
                    (
                        [
                            row["organism"],
                            row["gene"],
                            row["term_family"],
                            row["term_label"],
                            row["evidence_type"],
                            row["role_source"],
                        ]
                        for row in positive_gap_gdi_rows
                    ),
                ),
            ]
            if positive_gap_gdi_rows
            else []
        ),
        "",
        (
            "This option also leaves "
            f"{option_a['non_gef_terminator_retained_rows']} retained rows "
            "outside the GEF/GAP/GDI split for a second policy rule."
        ),
        "",
        "### Option B - Keep Involved-In For All Switch Components",
        "",
        (
            f"This leaves the branch available for all "
            f"{option_b['retained_existing_rows']} bucket-retained existing rows "
            "and permits the "
            f"{option_b['new_target_proposals']} current `NEW` target-branch proposals. "
            f"That bucket-retained set includes {option_b['retained_modify_rows']} "
            f"`MODIFY` rows, {option_b['retained_explicit_downstream_modify_rows']} "
            "of them with explicit outside-branch replacements. It also leaves "
            f"{option_b['already_covered_or_replaced_rows']} rows "
            "that already have an outside replacement or likely downstream "
            "same-gene candidate, so a large share of the branch would need "
            "redundancy review if the current family terms stay available."
        ),
        "",
        "### Option C - Drop The Branch And Annotate Specific Outputs",
        "",
        (
            f"This can use explicit local replacements for "
            f"{option_c['explicit_downstream_replacements']} rows and flags "
            f"{option_c['likely_downstream_present']} rows with likely same-gene "
            "downstream candidates. It still needs manual curation for "
            f"{option_c['likely_unique_rows']} retained rows in the likely-unique "
            "buckets, a decision on "
            f"{option_c['new_target_proposals']} `NEW` target-branch proposals, "
            f"and resolution of {option_c['undecided_rows']} `UNDECIDED` rows; "
            f"{option_c['not_retained_rows']} rows were already locally judged "
            "over-annotated or removable."
        ),
        "",
        "## Candidate Family Mappings",
        "",
        md_table(
            [
                "Family",
                "Current",
                "Covered",
                "Likely unique",
                "Superseded",
                "Not retained",
                "Undecided",
                "Candidate replacement area",
            ],
            (
                [
                    row["family"],
                    row["current_rows"],
                    row["covered_rows"],
                    row["likely_unique_rows"],
                    row["superseded_rows"],
                    row["not_retained_rows"],
                    row["undecided_rows"],
                    row["candidate_replacement_area"],
                ]
                for row in family_rows
            ),
        ),
        "",
        "## Likely-Unique Rows By Family, Role, And Bucket",
        "",
        md_table(
            ["Family", "Role", "Bucket", "Rows"],
            (
                [
                    row["family"],
                    row["role"],
                    row["value_loss_bucket"],
                    row["count"],
                ]
                for row in high_value_rows
            ),
        ),
        "",
        "## Example Rows To Inspect Before Mapping",
        "",
        (
            f"Up to {EXAMPLES_PER_LIKELY_UNIQUE_BUCKET} rows are shown per "
            "likely-unique bucket, deduped by gene inside each bucket, so the "
            "largest bucket does not hide the smaller ones."
        ),
        "",
        md_table(
            [
                "Bucket",
                "Organism",
                "Gene",
                "Family",
                "Role",
                "Target term",
            ],
            (
                [
                    row["value_loss_bucket"],
                    row["organism"],
                    row["gene"],
                    row["term_family"],
                    row["role"],
                    row["term_label"],
                ]
                for row in summary["high_value_examples"]
            ),
        ),
        "",
        "## Draft go-ontology#20864 Comment",
        "",
        comment.rstrip(),
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    summary = make_summary()
    (OUT / "policy_options.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    (OUT / "policy_options.md").write_text(render_markdown(summary))


if __name__ == "__main__":
    main()
