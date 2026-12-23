#!/usr/bin/env python3
"""Audit Reactome TAS rows in the small-GTPase BP target branch.

``inventory.py`` downloads exact QuickGO rows for the GO:0007264 branch and
keeps the raw TSV snapshots in ``.cache``. This pass pulls out the small
Reactome-authored TAS subset and asks whether the Reactome event is a named
downstream pathway or a catalogue-level switch cycle.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/reactome_tas.py
"""

from __future__ import annotations

import csv
import json
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

import yaml
from inventory import (
    CACHE,
    OUT,
    classify_row,
    fetch_exact_rows,
    local_goa_rows,
    read_panther_roles,
    read_role_overrides,
    write_tsv,
)
from value_loss import LIKELY_UNIQUE_BUCKETS


REPO = Path(__file__).resolve().parents[2]
REACTOME_CACHE = CACHE / "reactome"

EVENT_NOTES = {
    "Reactome:R-HSA-9012999": {
        "event_kind": "RHO-cycle catalogue",
        "candidate_mapping": (
            "Split regulator rows by Rho/Rac/Cdc42 substrate and, where direct "
            "evidence permits, by actin cytoskeleton, polarity, adhesion, "
            "cytokinesis, or vesicle traffic output. Check whether GTPase "
            "participant rows should project to GO:0007266 Rho protein signal "
            "transduction instead of GO:0051056."
        ),
        "curation_note": (
            "Catalogue-level RHO family cycle that groups GTPases, GEFs, GAPs, "
            "GDIs, and effectors into sets. Its summary says downstream effector "
            "signaling is shown in more detail in Reactome's RHO GTPase Effectors "
            "pathway, so most mapped GO:0051056 rows do not identify one named "
            "downstream process. The GTPase participants need a separate CHECK "
            "because the transducers themselves fit GO:0007266 rather than a "
            "regulation parent."
        ),
    },
    "Reactome:R-HSA-1169092": {
        "event_kind": "RAS activation in B cells",
        "candidate_mapping": (
            "Keep as Ras switch activation or inspect for a B-cell receptor/MAPK "
            "output term."
        ),
        "curation_note": (
            "Named B-cell event that projects two RASGRP-family GEFs to "
            "GO:0007265. The row is already Ras-specific, but the Reactome event "
            "names the upstream B-cell context."
        ),
    },
}

ROW_FIELDS = [
    "reference",
    "reactome_display_name",
    "event_kind",
    "gene_product_id",
    "symbol",
    "taxon_id",
    "term_id",
    "term_label",
    "role",
    "role_source",
    "local_action",
    "local_value_loss_bucket",
    "local_likely_downstream_term_count",
    "local_likely_downstream_labels",
    "local_outside_replacement_labels",
    "local_path",
    "date",
]

COUNT_FIELDS = [
    "reference",
    "reactome_display_name",
    "event_kind",
    "term_id",
    "term_label",
    "rows",
    "role_counts",
    "local_reviewed_rows",
    "local_action_counts",
    "local_value_loss_buckets",
    "candidate_mapping",
    "curation_note",
]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def read_target_terms() -> dict[str, dict[str, str]]:
    return {row["term_id"]: row for row in read_tsv(OUT / "target_terms.tsv")}


def exact_target_rows(target_terms: Iterable[str]) -> list[dict[str, str]]:
    return [
        row for term_id in sorted(target_terms) for row in fetch_exact_rows(term_id)
    ]


def clean_reactome_id(reference: str) -> str:
    reference = reference.strip()
    if ":" in reference:
        return reference.split(":", 1)[1]
    return reference


def parse_reactome_frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text().splitlines()
    if not lines or lines[0] != "---":
        return {}
    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}
    return yaml.safe_load("\n".join(lines[1:end])) or {}


def fetch_reactome_metadata(reactome_id: str) -> dict[str, str]:
    cache_path = REACTOME_CACHE / f"{reactome_id}.json"
    if cache_path.exists():
        return json.loads(cache_path.read_text())

    params = urllib.parse.urlencode({"cluster": "true"})
    request = urllib.request.Request(
        f"https://reactome.org/ContentService/data/query/{reactome_id}?{params}",
        headers={
            "Accept": "application/json",
            "User-Agent": "aigr-small-gtpase-reactome-tas/0.1",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.load(response)
    except Exception:
        return {}

    metadata = {
        "stable_id": reactome_id,
        "display_name": data.get("displayName") or "",
        "species": "",
    }
    species = data.get("species") or []
    if species and isinstance(species[0], dict):
        metadata["species"] = species[0].get("displayName") or ""

    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    return metadata


def reactome_metadata(reference: str) -> dict[str, str]:
    reactome_id = clean_reactome_id(reference)
    local_path = REPO / "reactome" / f"{reactome_id}.md"
    if local_path.exists():
        metadata = parse_reactome_frontmatter(local_path)
        if metadata:
            return {
                "stable_id": reactome_id,
                "display_name": metadata.get("display_name") or "",
                "species": metadata.get("species") or "",
            }
    return fetch_reactome_metadata(reactome_id)


def local_value_loss_index() -> dict[tuple[str, str, str], dict[str, str]]:
    rows = {}
    path = OUT / "local_value_loss_rows.tsv"
    if not path.exists():
        return rows

    for row in read_tsv(path):
        rows[
            (
                row["accession"].upper(),
                row["term_id"],
                row["original_reference_id"],
            )
        ] = row
    return rows


def compact_counts(counter: Counter[str]) -> str:
    return ", ".join(f"{key}: {value}" for key, value in counter.most_common())


def plural(count: int, singular: str, plural_word: str | None = None) -> str:
    word = singular if count == 1 else plural_word or f"{singular}s"
    return f"{count} {word}"


def enrich_rows(
    rows: list[dict[str, str]],
    target_terms: dict[str, dict[str, str]],
    metadata_by_reference: dict[str, dict[str, str]],
    value_loss_rows: dict[tuple[str, str, str], dict[str, str]],
) -> list[dict[str, str]]:
    local_rows, local_mf_roles, _ = local_goa_rows({row["GO TERM"] for row in rows})
    if not local_rows:
        raise RuntimeError("local GOA role join produced no rows")
    panther_roles = read_panther_roles()
    overrides = read_role_overrides()

    enriched: list[dict[str, str]] = []
    for row in rows:
        role = classify_row(row, local_mf_roles, panther_roles, overrides)
        reference = row["REFERENCE"]
        metadata = metadata_by_reference.get(reference, {})
        local = value_loss_rows.get(
            (
                row["GENE PRODUCT ID"].upper(),
                row["GO TERM"],
                reference,
            ),
            {},
        )
        enriched.append(
            {
                "reference": reference,
                "reactome_display_name": metadata.get("display_name") or "",
                "event_kind": EVENT_NOTES.get(reference, {}).get("event_kind", ""),
                "gene_product_id": row["GENE PRODUCT ID"],
                "symbol": row["SYMBOL"],
                "taxon_id": row["TAXON ID"],
                "term_id": row["GO TERM"],
                "term_label": target_terms.get(row["GO TERM"], {}).get(
                    "term_label", row["GO NAME"]
                ),
                "role": role.role,
                "role_source": role.source,
                "date": row["DATE"],
                "local_action": local.get("action", ""),
                "local_value_loss_bucket": local.get("value_loss_bucket", ""),
                "local_likely_downstream_term_count": local.get(
                    "likely_downstream_bp_count", ""
                ),
                "local_likely_downstream_labels": local.get(
                    "likely_downstream_labels", ""
                ),
                "local_outside_replacement_labels": local.get(
                    "outside_replacement_labels", ""
                ),
                "local_path": local.get("path", ""),
            }
        )
    return sorted(
        enriched,
        key=lambda row: (row["reference"], row["symbol"], row["term_id"]),
    )


def event_count_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    by_event: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_event[row["reference"]].append(row)

    out: list[dict[str, str]] = []
    for reference, event_rows in sorted(
        by_event.items(), key=lambda item: (-len(item[1]), item[0])
    ):
        first = event_rows[0]
        local_rows = [row for row in event_rows if row["local_action"]]
        term_ids = {row["term_id"] for row in event_rows}
        term_labels = {row["term_label"] for row in event_rows}
        out.append(
            {
                "reference": reference,
                "reactome_display_name": first["reactome_display_name"],
                "event_kind": first["event_kind"],
                "term_id": "|".join(sorted(term_ids)),
                "term_label": "|".join(sorted(term_labels)),
                "rows": str(len(event_rows)),
                "role_counts": compact_counts(
                    Counter(row["role"] for row in event_rows)
                ),
                "local_reviewed_rows": str(len(local_rows)),
                "local_action_counts": compact_counts(
                    Counter(row["local_action"] for row in local_rows)
                ),
                "local_value_loss_buckets": compact_counts(
                    Counter(
                        row["local_value_loss_bucket"]
                        for row in local_rows
                        if row["local_value_loss_bucket"]
                    )
                ),
                "candidate_mapping": EVENT_NOTES.get(reference, {}).get(
                    "candidate_mapping", ""
                ),
                "curation_note": EVENT_NOTES.get(reference, {}).get(
                    "curation_note", ""
                ),
            }
        )
    return out


def write_markdown(
    path: Path,
    summary: dict[str, object],
    events: list[dict[str, str]],
    rows: list[dict[str, str]],
) -> None:
    events_by_reference = {row["reference"]: row for row in events}
    rho_event = events_by_reference.get("Reactome:R-HSA-9012999", {})
    ras_event = events_by_reference.get("Reactome:R-HSA-1169092", {})
    bucket_counts = summary["local_value_loss_buckets"]
    taxa = summary["taxa"]
    not_retained = bucket_counts.get("not_retained", 0)
    taxon_phrase = "human-only" if set(taxa) == {"9606"} else f"{len(taxa)}-taxon"
    rho_gtpases = sorted(
        row["symbol"]
        for row in rows
        if row["reference"] == "Reactome:R-HSA-9012999" and row["role"] == "gtpase"
    )

    lines = [
        "# Reactome TAS Projection Audit",
        "",
        "Generated by `reactome_tas.py` from the exact QuickGO target-term cache.",
        "",
        "## Snapshot",
        "",
        f"- QuickGO snapshot: {summary['quickgo_downloaded_at']}",
        f"- Reactome TAS rows: {summary['reactome_tas_rows']}",
        f"- Reactome source events: {summary['reactome_events']}",
        f"- Locally reviewed Reactome target rows: {summary['local_reviewed_rows']}",
        "",
        "## Events",
        "",
        "| Reactome event | Current GO projection | Rows | Roles | Local rows | Local actions | Value-loss buckets |",
        "| --- | --- | ---: | --- | ---: | --- | --- |",
    ]
    for row in events:
        label = row["reactome_display_name"] or row["reference"]
        lines.append(
            "| "
            f"{row['reference']} `{label}` | "
            f"{row['term_id']} `{row['term_label']}` | "
            f"{row['rows']} | "
            f"{row['role_counts']} | "
            f"{row['local_reviewed_rows']} | "
            f"{row['local_action_counts']} | "
            f"{row['local_value_loss_buckets']} |"
        )

    lines += [
        "",
        "## Interpretation",
        "",
        f"Reactome contributes a small, {taxon_phrase} slice of the branch: "
        f"{summary['reactome_tas_rows']} TAS rows across "
        f"{summary['reactome_events']} events. The main event is "
        "`Reactome:R-HSA-9012999` `RHO GTPase cycle`, which supplies "
        f"{rho_event.get('rows', '0')} rows to `GO:0051056` "
        "`regulation of small GTPase mediated signal transduction`.",
        "",
        "That event is a catalogue-level RHO cycle rather than a specific "
        "downstream pathway. Its cached summary says the event groups human RHO "
        "GTPases, their GEFs, GAPs, GDIs, and effectors into sets to keep "
        "Reactome reaction annotation compact, and that downstream effector "
        "signaling is shown in more detail in `RHO GTPase Effectors`. That makes "
        "the current GO projection a broad cycle-membership assertion rather "
        "than a remapping lead to one named actin, adhesion, polarity, "
        "cytokinesis, or trafficking process.",
    ]
    if rho_gtpases:
        lines += [
            "",
            f"{len(rho_gtpases)} RHO-cycle rows are actual RHO-family GTPases "
            f"({', '.join(f'`{symbol}`' for symbol in rho_gtpases)}). For these "
            "participants, `GO:0051056` names regulation of the switch; "
            "`GO:0007266` `Rho protein signal transduction` is the branch term "
            "that names the transducer itself. None of those GTPase rows is "
            "reviewed locally, so this is a Reactome-side CHECK lead rather than "
            "a settled local review decision.",
        ]

    lines += [
        "",
        "`Reactome:R-HSA-1169092` contributes only "
        f"{ras_event.get('rows', '0')} rows, both RASGRP-family GEFs annotated "
        "to `GO:0007265` `Ras protein signal transduction`. This is already a "
        "Ras-switch projection, though the Reactome event names a more specific "
        "B-cell context that GO may or may not want to expose on those rows.",
        "",
        "Among local reviewed rows, "
        f"{rho_event.get('local_reviewed_rows', '0')} of the "
        f"{rho_event.get('rows', '0')} RHO-cycle projections are present in this "
        "checkout. "
        f"{bucket_counts.get('likely_downstream_present', 0)} already have "
        "likely downstream same-gene coverage, "
        f"{plural(not_retained, 'was', 'were')} already not retained, and "
        f"{summary['local_likely_unique_rows']} still carry likely unique "
        "switch-process information after same-gene triage.",
        "",
        "Role calls reuse the inventory projection from local MF rows, cached "
        "PANTHER labels, and symbol fallback; they are coarse grouping aids, not "
        "Reactome participant-set verdicts.",
        "",
        "## Candidate Handling",
        "",
    ]
    for row in events:
        lines += [
            f"### {row['reference']}",
            "",
            row["curation_note"],
            "",
            f"Candidate handling: {row['candidate_mapping']}",
            "",
        ]

    while lines and not lines[-1]:
        lines.pop()
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    target_terms = read_target_terms()
    quickgo_rows = exact_target_rows(target_terms)
    reactome_rows = [
        row
        for row in quickgo_rows
        if row["ASSIGNED BY"] == "Reactome" and row["GO EVIDENCE CODE"] == "TAS"
    ]
    references = sorted({row["REFERENCE"] for row in reactome_rows})
    metadata_by_reference = {
        reference: reactome_metadata(reference) for reference in references
    }
    rows = enrich_rows(
        reactome_rows,
        target_terms,
        metadata_by_reference,
        local_value_loss_index(),
    )
    events = event_count_rows(rows)

    summary_json = json.loads((OUT / "summary.json").read_text())
    local_reviewed_rows = sum(1 for row in rows if row["local_action"])
    summary = {
        "quickgo_downloaded_at": summary_json.get("downloaded_at", ""),
        "reactome_tas_rows": len(rows),
        "reactome_events": len(events),
        "local_reviewed_rows": local_reviewed_rows,
        "rows_by_reference": {row["reference"]: int(row["rows"]) for row in events},
        "rows_by_role": dict(Counter(row["role"] for row in rows).most_common()),
        "taxa": dict(Counter(row["taxon_id"] for row in rows).most_common()),
        "local_likely_unique_rows": sum(
            1 for row in rows if row["local_value_loss_bucket"] in LIKELY_UNIQUE_BUCKETS
        ),
        "local_actions": dict(
            Counter(row["local_action"] for row in rows if row["local_action"])
        ),
        "local_value_loss_buckets": dict(
            Counter(
                row["local_value_loss_bucket"]
                for row in rows
                if row["local_value_loss_bucket"]
            )
        ),
    }

    write_tsv(OUT / "reactome_tas_rows.tsv", rows, ROW_FIELDS)
    write_tsv(OUT / "reactome_tas_counts_by_event.tsv", events, COUNT_FIELDS)
    (OUT / "reactome_tas_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    write_markdown(OUT / "reactome_tas.md", summary, events, rows)

    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
