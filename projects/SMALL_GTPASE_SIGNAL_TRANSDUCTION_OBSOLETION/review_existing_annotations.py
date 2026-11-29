#!/usr/bin/env python3
"""Summarize reviewed local GO:0007264-branch annotations.

The first-pass ``inventory.py`` records every local review row whose term is in
the small-GTPase signal-transduction target set. This script makes the next,
purely local pass: it joins those rows back to their structured reviews and
extracts replacement terms, family/sign classifications, and counts that
describe where the branch is currently preserving or hiding information.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/review_existing_annotations.py
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

import yaml


REPO = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent

YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

TARGET_FAMILY_BY_TERM = {
    "GO:0007264": "small_GTPase",
    "GO:0051056": "small_GTPase",
    "GO:0051057": "small_GTPase",
    "GO:0051058": "small_GTPase",
    "GO:0007265": "Ras",
    "GO:0046578": "Ras",
    "GO:0046579": "Ras",
    "GO:0046580": "Ras",
    "GO:0007266": "Rho",
    "GO:0035023": "Rho",
    "GO:0035024": "Rho",
    "GO:0035025": "Rho",
    "GO:0016601": "Rac",
    "GO:0035020": "Rac",
    "GO:0035021": "Rac",
    "GO:0035022": "Rac",
    "GO:0032488": "Cdc42",
    "GO:0032489": "Cdc42",
    "GO:0032011": "ARF",
    "GO:0032012": "ARF",
    "GO:0032013": "ARF",
    "GO:0032014": "ARF",
    "GO:0032482": "Rab",
    "GO:0032483": "Rab",
    "GO:0031291": "Ran",
    "GO:0032484": "Ral",
    "GO:0032485": "Ral",
    "GO:0032486": "Rap",
    "GO:0032487": "Rap",
    "GO:0031028": "septation",
    "GO:0031029": "septation",
    "GO:0031030": "septation",
    "GO:0031031": "septation",
}

FAMILY_ORDER = [
    "small_GTPase",
    "Ras",
    "Rho",
    "Rac",
    "Cdc42",
    "ARF",
    "Rab",
    "Ran",
    "Ral",
    "Rap",
    "septation",
    "outside_target",
]
ROLE_ORDER = ["gtpase", "gef", "gap", "gdi", "effector", "scaffold", "other"]
ACTION_ORDER = [
    "ACCEPT",
    "KEEP_AS_NON_CORE",
    "MODIFY",
    "MARK_AS_OVER_ANNOTATED",
    "REMOVE",
    "UNDECIDED",
    "NEW",
]
EXISTING_ACTION_ORDER = [action for action in ACTION_ORDER if action != "NEW"]
EXPERIMENTAL_EVIDENCE_CODES = {
    "EXP",
    "IDA",
    "IPI",
    "IMP",
    "IGI",
    "IEP",
    "HTP",
    "HDA",
    "HMP",
    "HGI",
    "HEP",
}

REVIEW_ROW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "evidence_type",
    "evidence_bucket",
    "original_reference_id",
    "action",
    "role",
    "role_source",
    "replacement_count",
    "replacement_term_ids",
    "replacement_term_labels",
    "replacement_families",
    "replacement_outside_target_count",
    "path",
]

REPLACEMENT_FIELDS = [
    "organism",
    "gene",
    "accession",
    "role",
    "evidence_type",
    "original_reference_id",
    "current_term_id",
    "current_term_label",
    "current_family",
    "current_sign",
    "replacement_term_id",
    "replacement_term_label",
    "replacement_family",
    "replacement_sign",
    "replacement_in_target_branch",
    "path",
]

FAMILY_ROLE_ACTION_FIELDS = [
    "term_family",
    "role",
    "action",
    "count",
    "share",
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


def unique_join(values: Iterable[str]) -> str:
    seen: set[str] = set()
    out: list[str] = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            out.append(value)
    return "|".join(out)


def term_family(term_id: str) -> str:
    return TARGET_FAMILY_BY_TERM.get(term_id, "outside_target")


def term_sign(label: str) -> str:
    label = label.lower()
    if label.startswith("positive regulation"):
        return "positive"
    if label.startswith("negative regulation"):
        return "negative"
    if label.startswith("regulation"):
        return "regulation"
    return "base"


def evidence_bucket(code: str) -> str:
    if code in {"IBA", "IEA"}:
        return code
    if code in EXPERIMENTAL_EVIDENCE_CODES:
        return "experimental"
    return "other"


def assert_family_map_matches_target_terms(target_terms: dict[str, str]) -> None:
    if set(TARGET_FAMILY_BY_TERM) != set(target_terms):
        missing = sorted(set(target_terms) - set(TARGET_FAMILY_BY_TERM))
        stale = sorted(set(TARGET_FAMILY_BY_TERM) - set(target_terms))
        raise ValueError(
            "TARGET_FAMILY_BY_TERM and target_terms.tsv disagree: "
            f"missing={missing}; stale={stale}"
        )


def target_annotations(path: Path, target_terms: set[str]) -> list[dict[str, object]]:
    data = yaml.load(path.read_text(), Loader=YAML_LOADER) or {}
    return [
        ann
        for ann in data.get("existing_annotations") or []
        if (ann.get("term") or {}).get("id") in target_terms
    ]


def review_action(ann: dict[str, object]) -> str:
    review = ann.get("review") or {}
    return str(review.get("action") or "PENDING")


def assert_same_annotation(
    tsv_row: dict[str, str],
    ann: dict[str, object],
    path: str,
    index: int,
) -> None:
    term = ann.get("term") or {}
    expected = {
        "term_id": term.get("id") or "",
        "evidence_type": ann.get("evidence_type") or "",
        "original_reference_id": ann.get("original_reference_id") or "",
        "action": review_action(ann),
    }
    actual = {key: tsv_row[key] for key in expected}
    if actual != expected:
        raise ValueError(
            f"{path} target annotation {index} does not match "
            f"local_review_actions.tsv: {actual} != {expected}"
        )


def collect_rows(
    target_terms: dict[str, str],
    local_rows: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    target_ids = set(target_terms)
    rows_by_path: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in local_rows:
        rows_by_path[row["path"]].append(row)

    detail_rows: list[dict[str, str]] = []
    replacement_rows: list[dict[str, str]] = []
    for rel_path in sorted(rows_by_path):
        expected_rows = rows_by_path[rel_path]
        annotations = target_annotations(REPO / rel_path, target_ids)
        if len(annotations) != len(expected_rows):
            raise ValueError(
                f"{rel_path} has {len(annotations)} target annotations but "
                f"local_review_actions.tsv has {len(expected_rows)} rows"
            )

        for index, (tsv_row, ann) in enumerate(
            zip(expected_rows, annotations, strict=True), start=1
        ):
            assert_same_annotation(tsv_row, ann, rel_path, index)
            review = ann.get("review") or {}
            replacements = review.get("proposed_replacement_terms") or []
            replacement_ids = [rep.get("id") or "" for rep in replacements]
            replacement_labels = [rep.get("label") or "" for rep in replacements]
            replacement_families = [term_family(term_id) for term_id in replacement_ids]
            outside_target = [
                term_id for term_id in replacement_ids if term_id not in target_ids
            ]

            term_id = tsv_row["term_id"]
            term_label = tsv_row["term_label"]
            detail_rows.append(
                {
                    "organism": tsv_row["organism"],
                    "gene": tsv_row["gene"],
                    "accession": tsv_row["accession"],
                    "term_id": term_id,
                    "term_label": term_label,
                    "term_family": term_family(term_id),
                    "term_sign": term_sign(term_label),
                    "evidence_type": tsv_row["evidence_type"],
                    "evidence_bucket": evidence_bucket(tsv_row["evidence_type"]),
                    "original_reference_id": tsv_row["original_reference_id"],
                    "action": tsv_row["action"],
                    "role": tsv_row["role"],
                    "role_source": tsv_row["role_source"],
                    "replacement_count": str(len(replacements)),
                    "replacement_term_ids": "|".join(replacement_ids),
                    "replacement_term_labels": "|".join(replacement_labels),
                    "replacement_families": unique_join(replacement_families),
                    "replacement_outside_target_count": str(len(outside_target)),
                    "path": rel_path,
                }
            )

            if tsv_row["action"] != "MODIFY":
                continue
            for replacement in replacements:
                replacement_id = replacement.get("id") or ""
                replacement_label = replacement.get("label") or ""
                replacement_rows.append(
                    {
                        "organism": tsv_row["organism"],
                        "gene": tsv_row["gene"],
                        "accession": tsv_row["accession"],
                        "role": tsv_row["role"],
                        "evidence_type": tsv_row["evidence_type"],
                        "original_reference_id": tsv_row["original_reference_id"],
                        "current_term_id": term_id,
                        "current_term_label": term_label,
                        "current_family": term_family(term_id),
                        "current_sign": term_sign(term_label),
                        "replacement_term_id": replacement_id,
                        "replacement_term_label": replacement_label,
                        "replacement_family": term_family(replacement_id),
                        "replacement_sign": term_sign(replacement_label),
                        "replacement_in_target_branch": str(
                            replacement_id in target_ids
                        ).lower(),
                        "path": rel_path,
                    }
                )

    return detail_rows, replacement_rows


def share(count: int, total: int) -> str:
    return f"{100 * count / total:.2f}" if total else "0.00"


def ordered_counter_rows(
    counter: Counter[tuple[str, str, str]], total: int
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    action_index = {action: i for i, action in enumerate(ACTION_ORDER)}
    family_index = {family: i for i, family in enumerate(FAMILY_ORDER)}
    role_index = {role: i for i, role in enumerate(ROLE_ORDER)}
    for family, role, action in sorted(
        counter,
        key=lambda key: (
            family_index.get(key[0], 999),
            role_index.get(key[1], 999),
            action_index.get(key[2], 999),
        ),
    ):
        count = counter[(family, role, action)]
        rows.append(
            {
                "term_family": family,
                "role": role,
                "action": action,
                "count": str(count),
                "share": share(count, total),
            }
        )
    return rows


def md_escape(value: object) -> str:
    return str(value).replace("|", "\\|")


def markdown_table(headers: list[str], rows: Iterable[Iterable[object]]) -> list[str]:
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(md_escape(cell) for cell in row) + " |")
    return lines


def action_matrix(
    rows: list[dict[str, str]],
    field: str,
    order: list[str],
    action_order: list[str] = ACTION_ORDER,
) -> list[list[object]]:
    matrix_rows: list[list[object]] = []
    for value in order:
        subset = [row for row in rows if row[field] == value]
        if not subset:
            continue
        counts = Counter(row["action"] for row in subset)
        matrix_rows.append(
            [
                value,
                len(subset),
                *[counts.get(action, 0) for action in action_order],
            ]
        )
    return matrix_rows


def replacement_summary_rows(
    replacement_rows: list[dict[str, str]]
) -> list[list[object]]:
    counts = Counter(
        (
            row["replacement_term_id"],
            row["replacement_term_label"],
            row["replacement_family"],
            row["replacement_in_target_branch"],
        )
        for row in replacement_rows
    )
    return [
        [term_id, label, family, in_target, count]
        for (term_id, label, family, in_target), count in counts.most_common()
    ]


def outside_replacement_rows(
    replacement_rows: list[dict[str, str]]
) -> list[list[object]]:
    counts = Counter(
        (
            f"{row['organism']}/{row['gene']}",
            row["role"],
            row["current_term_label"],
            row["replacement_term_id"],
            row["replacement_term_label"],
        )
        for row in replacement_rows
        if row["replacement_in_target_branch"] == "false"
    )
    return [
        [gene, role, current, replacement_id, replacement_label, count]
        for (
            gene,
            role,
            current,
            replacement_id,
            replacement_label,
        ), count in counts.most_common()
    ]


def write_summary_md(
    detail_rows: list[dict[str, str]],
    replacement_rows: list[dict[str, str]],
) -> None:
    existing = [row for row in detail_rows if row["action"] != "NEW"]
    new_rows = [row for row in detail_rows if row["action"] == "NEW"]
    changed = [
        row
        for row in existing
        if row["action"] in {"MODIFY", "MARK_AS_OVER_ANNOTATED", "REMOVE"}
    ]
    undecided = [row for row in existing if row["action"] == "UNDECIDED"]
    gap_gdi = [row for row in existing if row["role"] in {"gap", "gdi"}]
    modify = [row for row in existing if row["action"] == "MODIFY"]
    modify_with_outside = [
        row for row in modify if int(row["replacement_outside_target_count"]) > 0
    ]
    gap_gdi_signs = Counter(row["term_sign"] for row in gap_gdi)
    gap_gdi_non_negative_replacements = {
        (
            row["path"],
            row["current_term_id"],
            row["evidence_type"],
            row["original_reference_id"],
        )
        for row in replacement_rows
        if row["role"] in {"gap", "gdi"} and row["replacement_sign"] != "negative"
    }

    lines = [
        "# Existing Local GO:0007264-Branch Annotation Review",
        "",
        "Generated by `review_existing_annotations.py` from the "
        "`inventory.py` outputs; rerun those scripts rather than hand-editing "
        "the TSV outputs.",
        "",
        "The role axis is provisional. It reuses the first-pass single-role "
        "classifier and leaves unclassified products in `other`, so the small "
        "`gap`, `gdi`, `effector`, and `scaffold` buckets are leads for "
        "case review rather than final policy counts.",
        "",
        "## Snapshot",
        "",
        f"- reviewed target rows: {len(detail_rows)}",
        f"- existing target rows: {len(existing)}",
        f"- `NEW` target-row proposals: {len(new_rows)}",
        f"- existing rows kept as-is or as non-core: {len(existing) - len(changed) - len(undecided)}",
        f"- existing rows modified, over-annotated, or removed: {len(changed)}",
        f"- undecided existing rows: {len(undecided)}",
        f"- `MODIFY` rows: {len(modify)}",
        f"- replacement terms on `MODIFY` rows: {len(replacement_rows)}",
        f"- `MODIFY` rows with at least one replacement outside this target branch: {len(modify_with_outside)}",
        "",
        "## Existing Rows By Role",
        "",
    ]
    lines += markdown_table(
        ["Role", "Rows", *EXISTING_ACTION_ORDER],
        action_matrix(
            existing,
            "role",
            ROLE_ORDER,
            EXISTING_ACTION_ORDER,
        ),
    )

    lines += [
        "",
        "## Existing Rows By Term Family",
        "",
    ]
    lines += markdown_table(
        ["Family", "Rows", *EXISTING_ACTION_ORDER],
        action_matrix(
            existing,
            "term_family",
            FAMILY_ORDER,
            EXISTING_ACTION_ORDER,
        ),
    )

    lines += [
        "",
        "## Replacement Terms From MODIFY Rows",
        "",
    ]
    lines += markdown_table(
        ["Replacement", "Label", "Family", "In target branch", "Rows"],
        replacement_summary_rows(replacement_rows),
    )

    lines += [
        "",
        "## Outside-Branch Replacement Examples",
        "",
    ]
    lines += markdown_table(
        [
            "Gene",
            "Role",
            "Current label",
            "Replacement",
            "Replacement label",
            "Rows",
        ],
        outside_replacement_rows(replacement_rows),
    )

    lines += [
        "",
        "## Policy Option Counts",
        "",
    ]
    lines += markdown_table(
        ["Option", "Local rows", "Consequence counted here"],
        [
            [
                "A: GEFs stay; GAPs/GDIs move negative",
                f"{sum(row['role'] == 'gef' for row in existing)} GEF rows; "
                f"{len(gap_gdi)} GAP/GDI rows",
                f"{gap_gdi_signs['negative']} already negative; "
                f"{gap_gdi_signs['base']} base; "
                f"{gap_gdi_signs['regulation']} neutral regulation; "
                f"{gap_gdi_signs['positive']} positive. "
                f"{len(gap_gdi_non_negative_replacements)} GAP rows already "
                "propose a non-negative replacement.",
            ],
            [
                "B: all switch components keep involved_in",
                f"{len(existing)} existing rows",
                f"{len(existing) - len(changed) - len(undecided)} are already "
                f"kept; {len(changed)} are modified, over-annotated, or removed",
            ],
            [
                "C: drop the branch and use downstream processes",
                f"{len(existing)} existing rows",
                f"{len(modify)} currently have replacements; "
                f"{len(modify_with_outside)} already leave the target branch",
            ],
        ],
    )

    (OUT / "local_value_loss_summary.md").write_text("\n".join(lines) + "\n")


def main() -> None:
    target_terms = {
        row["term_id"]: row["term_label"]
        for row in read_tsv(OUT / "target_terms.tsv")
    }
    assert_family_map_matches_target_terms(target_terms)
    local_rows = read_tsv(OUT / "local_review_actions.tsv")
    detail_rows, replacement_rows = collect_rows(target_terms, local_rows)

    write_tsv(
        OUT / "local_reviewed_target_rows.tsv",
        detail_rows,
        REVIEW_ROW_FIELDS,
    )
    write_tsv(
        OUT / "local_modify_replacements.tsv",
        replacement_rows,
        REPLACEMENT_FIELDS,
    )
    write_tsv(
        OUT / "local_review_counts_by_family_role_action.tsv",
        ordered_counter_rows(
            Counter(
                (row["term_family"], row["role"], row["action"])
                for row in detail_rows
            ),
            len(detail_rows),
        ),
        FAMILY_ROLE_ACTION_FIELDS,
    )
    write_summary_md(detail_rows, replacement_rows)

    existing = [row for row in detail_rows if row["action"] != "NEW"]
    modify_with_outside = [
        row
        for row in existing
        if row["action"] == "MODIFY"
        and int(row["replacement_outside_target_count"]) > 0
    ]
    summary = {
        "reviewed_target_rows": len(detail_rows),
        "existing_target_rows": len(existing),
        "new_target_proposals": len(detail_rows) - len(existing),
        "modify_rows": sum(row["action"] == "MODIFY" for row in existing),
        "replacement_rows": len(replacement_rows),
        "modify_rows_with_outside_replacements": len(modify_with_outside),
        "existing_rows_by_action": dict(
            Counter(row["action"] for row in existing).most_common()
        ),
        "existing_rows_by_role": dict(
            Counter(row["role"] for row in existing).most_common()
        ),
        "existing_rows_by_family": dict(
            Counter(row["term_family"] for row in existing).most_common()
        ),
    }
    (OUT / "local_review_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
