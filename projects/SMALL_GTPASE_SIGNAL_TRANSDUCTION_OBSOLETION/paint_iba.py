#!/usr/bin/env python3
"""Audit PAINT IBA rows in the small-GTPase BP target branch.

``inventory.py`` writes exact QuickGO snapshots for the target branch. This
script pulls out the PAINT/``IBA`` rows, groups them by the PANTHER node
recorded in ``WITH/FROM``, and joins local reviewed IBA rows to the same-gene
value-loss triage.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/paint_iba.py
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

from inventory import (
    OUT,
    REPO,
    cache_meta_path,
    classify_row,
    fetch_exact_rows,
    is_negated,
    local_goa_rows,
    normalize_goa_row,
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
    "panther_node",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "gene_product_id",
    "symbol",
    "taxon_id",
    "role",
    "role_source",
    "with_from",
    "with_from_seed_count",
    "local_action",
    "local_value_loss_bucket",
    "local_path",
    "date",
]
LOCAL_ROW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "panther_node",
    "role",
    "role_source",
    "term_id",
    "term_label",
    "term_family",
    "term_sign",
    "action",
    "value_loss_bucket",
    "outside_replacement_labels",
    "likely_downstream_labels",
    "coarse_context_labels",
    "with_from",
    "path",
]
COUNT_FIELDS = ["key", "count", "share"]
FAMILY_ROLE_FIELDS = ["slice", "term_family", "role", "rows", "share"]
NODE_FIELDS = [
    "panther_node",
    "rows",
    "unique_gene_products",
    "unique_taxa",
    "terms",
    "term_families",
    "roles",
    "with_from_sets",
]
BUCKET_FIELDS = ["value_loss_bucket", "rows", "share"]

TOP_NODES = 12
SWITCH_COMPONENT_ROLES = {"gef", "gap", "gdi", "effector", "scaffold"}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_target_terms() -> dict[str, str]:
    return {
        row["term_id"]: row["term_label"] for row in read_tsv(OUT / "target_terms.tsv")
    }


def quickgo_fetch_window(term_ids: Iterable[str]) -> dict[str, str]:
    fetched = [
        json.loads(cache_meta_path(term_id).read_text())["fetched_at"]
        for term_id in term_ids
    ]
    return {
        "quickgo_fetched_at_min": min(fetched),
        "quickgo_fetched_at_max": max(fetched),
    }


def pct(count: int, total: int) -> str:
    return f"{100 * count / total:.2f}" if total else "0.00"


def compact_counts(counter: Counter[str], order: Iterable[str] = ()) -> str:
    seen = set(order)
    keys = [key for key in order if counter[key]]
    keys.extend(
        key
        for key, _ in sorted(counter.items(), key=lambda item: (-item[1], item[0]))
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
        for key, _ in sorted(counter.items(), key=lambda item: (-item[1], item[0]))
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


def unique_join(values: Iterable[str]) -> str:
    seen: set[str] = set()
    out: list[str] = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            out.append(value)
    return "|".join(out)


def panther_nodes(with_from: str) -> list[str]:
    return sorted(
        {part for part in with_from.split("|") if part.startswith("PANTHER:PTN")}
    )


def seed_count(with_from: str) -> int:
    return sum(
        1 for part in with_from.split("|") if part and not part.startswith("PANTHER:")
    )


def local_row_key(row: dict[str, str]) -> tuple[str, str, str, str]:
    return (
        row["accession"].upper(),
        row["term_id"],
        row["evidence_type"],
        row["original_reference_id"],
    )


def global_row_key(row: dict[str, str]) -> tuple[str, str, str, str]:
    return (
        row["gene_product_id"].upper(),
        row["term_id"],
        "IBA",
        "GO_REF:0000033",
    )


def goa_row_key(row: dict[str, str]) -> tuple[str, str, str, str]:
    return (
        row["GENE PRODUCT ID"].upper(),
        row["GO TERM"],
        row["GO EVIDENCE CODE"],
        row["REFERENCE"],
    )


def local_goa_iba_index(
    target_terms: set[str],
) -> dict[tuple[str, str, str, str], list[dict[str, str]]]:
    out: dict[tuple[str, str, str, str], list[dict[str, str]]] = defaultdict(list)
    for path in sorted(REPO.glob("genes/*/*/*-goa.tsv")):
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                row = normalize_goa_row(row)
                if is_negated(row):
                    continue
                if row["GO TERM"] not in target_terms:
                    continue
                if row["GO EVIDENCE CODE"] != "IBA":
                    continue
                out[goa_row_key(row)].append(row)
    return out


def local_value_index() -> dict[tuple[str, str, str, str], list[dict[str, str]]]:
    out: dict[tuple[str, str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in read_tsv(OUT / "local_value_loss_rows.tsv"):
        if row["evidence_bucket"] != "IBA" or row["action"] == "NEW":
            continue
        out[local_row_key(row)].append(row)
    return out


def global_iba_rows(target_terms: dict[str, str]) -> list[dict[str, str]]:
    _, local_mf_roles, _ = local_goa_rows(set(target_terms))
    panther_roles = read_panther_roles()
    role_overrides = read_role_overrides()
    local_index = local_value_index()

    rows: list[dict[str, str]] = []
    for term_id in sorted(target_terms):
        term_label = target_terms[term_id]
        for row in fetch_exact_rows(term_id):
            if row["GO EVIDENCE CODE"] != "IBA":
                continue
            role = classify_row(row, local_mf_roles, panther_roles, role_overrides)
            out = {
                "panther_node": "|".join(panther_nodes(row["WITH/FROM"])),
                "term_id": term_id,
                "term_label": term_label,
                "term_family": TARGET_FAMILY_BY_TERM[term_id],
                "term_sign": term_sign(term_label),
                "gene_product_id": row["GENE PRODUCT ID"],
                "symbol": row["SYMBOL"],
                "taxon_id": row["TAXON ID"],
                "role": role.role,
                "role_source": role.source,
                "with_from": row["WITH/FROM"],
                "with_from_seed_count": seed_count(row["WITH/FROM"]),
                "date": row["DATE"],
            }
            matches = local_index.get(global_row_key(out), [])
            out.update(
                {
                    "local_action": unique_join(match["action"] for match in matches),
                    "local_value_loss_bucket": unique_join(
                        match["value_loss_bucket"] for match in matches
                    ),
                    "local_path": unique_join(match["path"] for match in matches),
                }
            )
            rows.append(out)

    return sorted(
        rows,
        key=lambda row: (
            FAMILY_ORDER.index(row["term_family"]),
            row["term_id"],
            row["panther_node"],
            row["taxon_id"],
            row["symbol"],
            row["gene_product_id"],
        ),
    )


def local_iba_rows(target_terms: dict[str, str]) -> list[dict[str, str]]:
    goa_index = local_goa_iba_index(set(target_terms))
    rows: list[dict[str, str]] = []
    for row in read_tsv(OUT / "local_value_loss_rows.tsv"):
        if row["evidence_bucket"] != "IBA" or row["action"] == "NEW":
            continue

        with_from_values = [
            goa["WITH/FROM"] for goa in goa_index.get(local_row_key(row), [])
        ]
        with_from = unique_join(with_from_values)
        nodes = panther_nodes(with_from)
        rows.append(
            {
                "organism": row["organism"],
                "gene": row["gene"],
                "accession": row["accession"],
                "panther_node": "|".join(nodes),
                "role": row["role"],
                "role_source": row["role_source"],
                "term_id": row["term_id"],
                "term_label": row["term_label"],
                "term_family": row["term_family"],
                "term_sign": row["term_sign"],
                "action": row["action"],
                "value_loss_bucket": row["value_loss_bucket"],
                "outside_replacement_labels": row["outside_replacement_labels"],
                "likely_downstream_labels": row["likely_downstream_labels"],
                "coarse_context_labels": row["coarse_context_labels"],
                "with_from": with_from,
                "path": row["path"],
            }
        )

    family_rank = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_rank = {role: index for index, role in enumerate(ROLE_ORDER)}
    bucket_rank = {bucket: index for index, bucket in enumerate(BUCKET_ORDER)}
    return sorted(
        rows,
        key=lambda row: (
            bucket_rank.get(row["value_loss_bucket"], len(bucket_rank)),
            family_rank.get(row["term_family"], len(family_rank)),
            role_rank.get(row["role"], len(role_rank)),
            row["organism"],
            row["gene"],
            row["term_id"],
        ),
    )


def family_role_counts(
    rows: list[dict[str, str]],
    *,
    slice_name: str,
) -> list[dict[str, object]]:
    counts: Counter[tuple[str, str]] = Counter(
        (row["term_family"], row["role"]) for row in rows
    )
    family_rank = {family: index for index, family in enumerate(FAMILY_ORDER)}
    role_rank = {role: index for index, role in enumerate(ROLE_ORDER)}
    return [
        {
            "slice": slice_name,
            "term_family": family,
            "role": role,
            "rows": count,
            "share": pct(count, len(rows)),
        }
        for (family, role), count in sorted(
            counts.items(),
            key=lambda item: (
                family_rank.get(item[0][0], len(family_rank)),
                role_rank.get(item[0][1], len(role_rank)),
            ),
        )
    ]


def node_count_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    by_node: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        for node in row["panther_node"].split("|"):
            if node:
                by_node[node].append(row)

    out: list[dict[str, object]] = []
    for node, node_rows in by_node.items():
        out.append(
            {
                "panther_node": node,
                "rows": len(node_rows),
                "unique_gene_products": len(
                    {row["gene_product_id"] for row in node_rows}
                ),
                "unique_taxa": len({row["taxon_id"] for row in node_rows}),
                "terms": compact_counts(Counter(row["term_id"] for row in node_rows)),
                "term_families": compact_counts(
                    Counter(row["term_family"] for row in node_rows),
                    FAMILY_ORDER,
                ),
                "roles": compact_counts(
                    Counter(row["role"] for row in node_rows), ROLE_ORDER
                ),
                "with_from_sets": len({row["with_from"] for row in node_rows}),
            }
        )

    return sorted(out, key=lambda row: (-int(row["rows"]), row["panther_node"]))


def bucket_count_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    counter = Counter(row["value_loss_bucket"] for row in rows)
    ordered_buckets = [bucket for bucket in BUCKET_ORDER if counter[bucket]]
    ordered_buckets.extend(sorted(set(counter) - set(BUCKET_ORDER)))
    return [
        {
            "value_loss_bucket": bucket,
            "rows": counter[bucket],
            "share": pct(counter[bucket], len(rows)),
        }
        for bucket in ordered_buckets
    ]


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


def make_summary(
    global_rows: list[dict[str, str]],
    local_rows: list[dict[str, str]],
    node_rows: list[dict[str, object]],
    target_terms: dict[str, str],
) -> dict[str, object]:
    switch_global_rows = [
        row for row in global_rows if row["role"] in SWITCH_COMPONENT_ROLES
    ]
    classified_global_rows = [row for row in global_rows if row["role"] != "other"]
    symbol_global_rows = [row for row in global_rows if row["role_source"] == "symbol"]
    local_likely_unique_rows = [
        row for row in local_rows if row["value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS
    ]
    local_switch_likely_unique_rows = [
        row for row in local_likely_unique_rows if row["role"] in SWITCH_COMPONENT_ROLES
    ]
    return {
        "source_files": [
            "target_terms.tsv",
            "local_value_loss_rows.tsv",
            "genes/*/*/*-goa.tsv",
            ".cache/projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/quickgo/*.tsv",
        ],
        "global_iba_rows": len(global_rows),
        "global_panther_nodes": len(node_rows),
        "global_switch_component_rows": len(switch_global_rows),
        "global_classified_rows": len(classified_global_rows),
        "global_symbol_classified_rows": len(symbol_global_rows),
        "global_rows_by_role": dict(
            sorted(Counter(row["role"] for row in global_rows).items())
        ),
        "global_rows_by_family": dict(
            sorted(Counter(row["term_family"] for row in global_rows).items())
        ),
        "global_missing_panther_nodes": sum(
            1 for row in global_rows if not row["panther_node"]
        ),
        "global_multi_node_rows": sum(
            1 for row in global_rows if "|" in row["panther_node"]
        ),
        "local_iba_rows": len(local_rows),
        "local_iba_likely_downstream_rows": sum(
            1
            for row in local_rows
            if row["value_loss_bucket"] == "likely_downstream_present"
        ),
        "local_iba_likely_unique_rows": len(local_likely_unique_rows),
        "local_iba_likely_unique_switch_component_rows": len(
            local_switch_likely_unique_rows
        ),
        "local_iba_likely_unique_genes": sorted(
            {row_gene(row) for row in local_likely_unique_rows}
        ),
        "local_iba_value_loss_buckets": dict(
            sorted(Counter(row["value_loss_bucket"] for row in local_rows).items())
        ),
        "top_panther_nodes": node_rows[:TOP_NODES],
        **quickgo_fetch_window(target_terms),
    }


def render_markdown(
    summary: dict[str, object],
    node_rows: list[dict[str, object]],
    family_role_rows: list[dict[str, object]],
    bucket_rows: list[dict[str, object]],
    local_rows: list[dict[str, str]],
) -> str:
    likely_unique = [
        row for row in local_rows if row["value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS
    ]
    lines = [
        "# PAINT IBA Small-GTPase Audit",
        "",
        "Generated by `paint_iba.py` from exact QuickGO target-term snapshots "
        "and `local_value_loss_rows.tsv`.",
        (
            f"QuickGO caches were fetched from "
            f"{summary['quickgo_fetched_at_min']} through "
            f"{summary['quickgo_fetched_at_max']}."
        ),
        "",
        "## Scope",
        "",
        (
            f"The exact global target branch has {summary['global_iba_rows']} "
            f"`IBA` rows from {summary['global_panther_nodes']} distinct "
            "PANTHER nodes. "
            f"{summary['global_switch_component_rows']} rows classify as a "
            "GEF, GAP, GDI, effector, or scaffold in the provisional role "
            "projection; the remainder classify as `gtpase` or `other`."
        ),
        "",
        (
            f"The local reviewed set has {summary['local_iba_rows']} existing "
            "`IBA` target rows. "
            f"{summary['local_iba_likely_downstream_rows']} already have a "
            "sign-compatible likely downstream process on the same reviewed "
            f"gene, while {summary['local_iba_likely_unique_rows']} remain in "
            "value-loss buckets where the PAINT row may still carry the only "
            "Ras/Rho/Rab-family switch-process statement."
        ),
        "",
        (
            "The global role axis should not be quoted as a policy count "
            "without a role audit. "
            f"{summary['global_symbol_classified_rows']} of "
            f"{summary['global_classified_rows']} non-`other` calls are "
            "symbol-pattern calls, rows in `other` may hide true switch "
            "components, and rows in `gtpase` still contain known regulator "
            "and effector false positives such as embedded `GAP`, `GEF`, "
            "`GDI`, `EP`, or GTPase names in non-GTPase symbols and PANTHER "
            "labels."
        ),
        "",
        "## Top Global PAINT Nodes",
        "",
        markdown_table(
            [
                "PANTHER node",
                "Rows",
                "Genes",
                "Taxa",
                "Families",
                "Roles",
            ],
            [
                [
                    row["panther_node"],
                    row["rows"],
                    row["unique_gene_products"],
                    row["unique_taxa"],
                    row["term_families"],
                    row["roles"],
                ]
                for row in node_rows[:TOP_NODES]
            ],
        ),
        "",
        (
            "The `with_from_seed_count` column in the row-level TSV is a "
            "per-node count of non-PANTHER seed identifiers in `WITH/FROM`. "
            "It describes IBD seed breadth, not IBA evidence strength."
        ),
        "",
        "## Global Rows By Family And Role",
        "",
        markdown_table(
            ["Family", "Role", "Rows", "Share"],
            [
                [
                    row["term_family"],
                    row["role"],
                    row["rows"],
                    row["share"],
                ]
                for row in family_role_rows
            ],
        ),
        "",
        "## Local IBA Rows By Value-Loss Bucket",
        "",
        markdown_table(
            ["Bucket", "Rows", "Share"],
            [
                [row["value_loss_bucket"], row["rows"], row["share"]]
                for row in bucket_rows
            ],
        ),
        "",
        (
            "Bucket definitions are inherited from "
            "`local_value_loss_analysis.md`. In particular, Ras receptor "
            "pathways and generic proliferation, differentiation, fate, "
            "migration, motility, and axon-guidance rows are recorded as "
            "coarse context rather than likely downstream coverage."
        ),
        "",
        "## Local Rows Where PAINT May Be The Only Switch-Process Statement",
        "",
        markdown_table(
            [
                "Gene",
                "Node",
                "Role",
                "Family",
                "Term",
                "Action",
                "Bucket",
                "Likely downstream",
                "Coarse context",
            ],
            [
                [
                    row_gene(row),
                    row["panther_node"],
                    row["role"],
                    row["term_family"],
                    row["term_label"],
                    row["action"],
                    row["value_loss_bucket"],
                    row["likely_downstream_labels"],
                    row["coarse_context_labels"],
                ]
                for row in likely_unique
            ],
        ),
        "",
        (
            "The role axis is family-agnostic and provisional. It is useful "
            "for finding PAINT nodes that project a generic switch BP to "
            "regulators or effectors, but rows in both `other` and `gtpase` "
            "still need node or family inspection before they are treated as "
            "true GTPases or non-GTPase switch components."
        ),
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    targets = read_target_terms()
    global_rows = global_iba_rows(targets)
    local_rows = local_iba_rows(targets)
    family_role_rows = family_role_counts(global_rows, slice_name="global")
    node_rows = node_count_rows(global_rows)
    bucket_rows = bucket_count_rows(local_rows)
    summary = make_summary(global_rows, local_rows, node_rows, targets)

    write_tsv(OUT / "paint_iba_rows.tsv", global_rows, GLOBAL_ROW_FIELDS)
    write_tsv(OUT / "paint_iba_local_rows.tsv", local_rows, LOCAL_ROW_FIELDS)
    write_tsv(
        OUT / "paint_iba_counts_by_family_role.tsv",
        family_role_rows,
        FAMILY_ROLE_FIELDS,
    )
    write_tsv(OUT / "paint_iba_counts_by_node.tsv", node_rows, NODE_FIELDS)
    write_tsv(OUT / "paint_iba_counts_by_bucket.tsv", bucket_rows, BUCKET_FIELDS)
    (OUT / "paint_iba_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    (OUT / "paint_iba.md").write_text(
        render_markdown(
            summary,
            node_rows,
            family_role_rows,
            bucket_rows,
            local_rows,
        )
    )

    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
