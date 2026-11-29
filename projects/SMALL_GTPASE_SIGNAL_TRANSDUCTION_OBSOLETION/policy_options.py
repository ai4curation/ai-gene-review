#!/usr/bin/env python3
"""Summarize policy options for the small-GTPase BP rework.

The inventory, local review, and value-loss passes write row-level TSVs. This
script keeps the next layer reproducible: it turns those rows into the counts
needed to discuss the three policy shapes in go-ontology#20864 without choosing
among them.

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

from review_existing_annotations import FAMILY_ORDER, ROLE_ORDER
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
COVERED_BUCKETS = {
    "explicit_downstream_replacement",
    "likely_downstream_present",
}
TERMINATOR_ROLES = {"gap", "gdi"}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def pct(count: int, total: int) -> str:
    return f"{100 * count / total:.2f}" if total else "0.00"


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
    rows: list[dict[str, object]] = []
    for role in ROLE_ORDER:
        role_rows = [row for row in existing_rows if row["role"] == role]
        rows.append(
            {
                "role": role,
                "current_rows": len(role_rows),
                "retained_rows": count_rows(role_rows, buckets=RETAINED_BUCKETS),
                "covered_rows": count_rows(role_rows, buckets=COVERED_BUCKETS),
                "likely_unique_rows": count_rows(
                    role_rows,
                    buckets=LIKELY_UNIQUE_BUCKETS,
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
    return rows[:12]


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


def make_summary() -> dict[str, object]:
    all_rows = read_tsv(OUT / "local_value_loss_rows.tsv")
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

    quickgo_total, global_role_rows = quickgo_role_counts()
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
            "other_retained_rows": count_rows(
                retained_rows,
                roles={"effector", "gtpase", "other", "scaffold"},
            ),
            "gap_gdi_rows_by_current_sign": dict(
                sorted(Counter(row["term_sign"] for row in gap_gdi_rows).items())
            ),
        },
        "B": {
            "retained_existing_rows": len(retained_rows),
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
            "local_value_loss_rows.tsv",
            "local_value_loss_examples.tsv",
            "quickgo_counts_by_role.tsv",
        ],
        "global_exact_rows": quickgo_total,
        "global_rows_by_role": global_role_rows,
        "local_rows": {
            "reviewed_target_rows": len(all_rows),
            "existing_target_rows": len(existing_rows),
            "new_target_proposals": len(new_target_rows),
            "retained_existing_rows": len(retained_rows),
            "high_value_existing_rows": len(high_value_rows),
            "already_covered_or_replaced_rows": len(covered_rows),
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

    comment = f"""\
> We have now run a local same-gene value-loss pass for the exact
> `GO:0007264` target set and the `GO:0051056` regulation descendants. The
> global direct QuickGO footprint was {summary["global_exact_rows"]:,} exact
> non-NOT rows across 33 target terms; the repo-side reviewed sample now has
> {local["existing_target_rows"]} existing target rows plus
> {local["new_target_proposals"]} `NEW` target-branch proposals. In that sample,
> {option_c["explicit_downstream_replacements"]} existing rows already propose
> an outside-branch BP replacement and another
> {option_c["likely_downstream_present"]} have a sign-compatible, likely
> downstream BP already present on the same reviewed gene. That leaves
> {option_c["likely_unique_rows"]} retained existing rows where the target
> branch is still carrying information not recovered by a same-gene
> downstream-process row, plus {option_c["undecided_rows"]} rows that are still
> `UNDECIDED`; {option_c["not_retained_rows"]} target rows were already judged
> over-annotated or removable in local review.
>
> A GEF-in-pathway/GAP-as-terminator rule would keep
> {option_a["gef_retained_rows"]} retained GEF rows in family switch terms and
> reinterpret {option_a["gap_gdi_retained_rows"]} retained GAP/GDI rows as
> negative regulation of the relevant output. For GAPs/GDIs,
> {option_a["gap_gdi_covered_rows"]} of those rows already have an explicit or
> likely same-gene downstream BP candidate, while
> {option_a["gap_gdi_likely_unique_rows"]} are in the likely-unique buckets.
> This may fit Ras-family signal termination, but a mechanical
> negative-regulation migration is risky for Rab/ARF transport switches where
> GTP hydrolysis can complete or recycle a route rather than simply oppose it.
> The broad alternative is to retain/document the current branch for all switch
> components; that preserves {option_b["retained_existing_rows"]} retained
> local rows but also keeps {option_b["already_covered_or_replaced_rows"]} rows
> that look redundant with same-gene downstream processes. The third option is
> to obsolete or discourage the family branch and map rows to specific outputs;
> our current replacement areas are Ran -> nucleocytoplasmic transport, Rab/ARF
> -> vesicle/organelle traffic, Rho/Rac/Cdc42/Ral -> cytoskeleton/polarity/
> adhesion/cytokinesis/traffic outputs, Ras/Rap -> MAPK/TOR/cAMP/adhesion/
> immune/traffic outputs, and septation initiation signaling -> cytokinesis/SIN
> output. That option needs manual handling for the {option_c["likely_unique_rows"]}
> likely-unique rows, especially Ras GEF rows that currently say only that a
> factor activates Ras in an upstream receptor pathway.
"""

    lines = [
        "# Small-GTPase Policy Options",
        "",
        "Generated by `policy_options.py` from the local inventory, review-action, "
        "and value-loss tables. Counts are consequences of each policy shape, not "
        "a decision among them.",
        "",
        "## Local Count Basis",
        "",
        (
            f"- Existing reviewed target rows: {local['existing_target_rows']} "
            f"of {local['reviewed_target_rows']} total target-branch rows"
        ),
        f"- `NEW` target-branch proposals: {local['new_target_proposals']}",
        f"- Retained existing rows: {local['retained_existing_rows']}",
        (
            "- Existing rows already covered by an outside-branch replacement or "
            f"a likely same-gene downstream BP: {local['already_covered_or_replaced_rows']}"
        ),
        (
            "- Retained existing rows still carrying likely unique target-branch "
            f"process information: {local['high_value_existing_rows']}"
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
        "## Consequences By Role",
        "",
        md_table(
            [
                "Role",
                "Current",
                "Retained",
                "Covered",
                "Likely unique",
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
                    row["not_retained_rows"],
                    row["undecided_rows"],
                ]
                for row in role_rows
            ),
        ),
        "",
        "## Option A - GEFs Stay, GAPs/GDIs Become Negative Regulation",
        "",
        (
            f"This keeps {option_a['gef_retained_rows']} retained GEF rows in the "
            "family switch pathway while redirecting "
            f"{option_a['gap_gdi_retained_rows']} retained GAP/GDI rows to negative "
            "regulation of the specific output."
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
                [
                    "no kept/proposed non-target BP on the same gene",
                    option_a["gap_gdi_no_other_bp_rows"],
                ],
            ],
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
            f"This option leaves {option_a['other_retained_rows']} retained GTPase, "
            "effector, scaffold, and `other` rows for a second policy rule."
        ),
        "",
        "## Option B - Keep Involved-In For All Switch Components",
        "",
        (
            f"This preserves all {option_b['retained_existing_rows']} retained "
            "existing rows and permits the "
            f"{option_b['new_target_proposals']} current `NEW` target-branch proposals. "
            f"It also preserves {option_b['already_covered_or_replaced_rows']} rows "
            "that already have an outside replacement or likely downstream same-gene "
            "coverage, so a large share of the branch would remain broad BP "
            "shorthand rather than irreducible process content."
        ),
        "",
        "## Option C - Drop The Branch And Annotate Specific Outputs",
        "",
        (
            f"This can map {option_c['explicit_downstream_replacements']} rows "
            "through explicit local replacements and triage another "
            f"{option_c['likely_downstream_present']} through likely same-gene "
            "downstream processes. It still needs manual curation for "
            f"{option_c['likely_unique_rows']} retained rows in the likely-unique "
            "buckets and a decision on "
            f"{option_c['new_target_proposals']} `NEW` target-branch proposals."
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
                "Candidate replacement area",
            ],
            (
                [
                    row["family"],
                    row["current_rows"],
                    row["covered_rows"],
                    row["likely_unique_rows"],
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
