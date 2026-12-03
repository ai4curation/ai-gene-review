#!/usr/bin/env python3
"""Compare small-GTPase BP annotation practice across GO source groups.

This follow-up pass uses live QuickGO exact rows to ask which groups still
annotate directly to GO:0007264-family terms and uses the current PomBase GAF
release for a closer look at how PomBase represents fission-yeast GTPases,
GEFs, and GAPs.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/group_practice.py
"""

from __future__ import annotations

import csv
import json
import re
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Iterable

from inventory import (
    DOWNLOAD_FIELDS,
    EXPERIMENTAL_EVIDENCE_CODES,
    ROLE_PRIORITY,
    RoleCall,
    classify_row,
    evidence_bucket,
    is_negated,
    local_goa_rows,
    normalize_goa_row,
    read_panther_roles,
    read_role_overrides,
)
from review_existing_annotations import FAMILY_ORDER, TARGET_FAMILY_BY_TERM


REPO = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
CACHE = (
    REPO
    / ".cache"
    / "projects"
    / "SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION"
    / "group_practice"
)

QUICKGO = "https://www.ebi.ac.uk/QuickGO/services"
POMBASE_RELEASES = "https://www.pombase.org/monthly_releases"
POMBASE_GENE_SUMMARIES = (
    "https://www.pombase.org/api/v2/dataset/latest/data/gene_summaries"
)

GAF_FIELDS = [
    "db",
    "db_object_id",
    "symbol",
    "qualifier",
    "term_id",
    "reference",
    "evidence_code",
    "with_from",
    "aspect",
    "name",
    "synonyms",
    "object_type",
    "taxon",
    "date",
    "assigned_by",
    "annotation_extension",
    "gene_product_form_id",
]

GROUP_BY_ASSIGNED_BY = {
    "InterPro": "InterPro2GO",
    "GO_Central": "GO_Central/PAINT",
    "WB": "WormBase",
}

GROUP_ORDER = [
    "InterPro2GO",
    "TreeGrafter",
    "UniProt",
    "Ensembl",
    "GO_Central/PAINT",
    "EnsemblFungi",
    "EnsemblMetazoa",
    "MGI",
    "RGD",
    "FlyBase",
    "SGD",
    "WormBase",
    "ZFIN",
    "dictyBase",
    "PomBase",
    "Reactome",
    "TAIR",
    "BHF-UCL",
    "ParkinsonsUK-UCL",
    "CGD",
    "ARUK-UCL",
    "ComplexPortal",
    "HGNC-UCL",
    "AgBase",
    "AspGD",
    "CACAO",
    "CAFA",
]

MOD_GROUPS = [
    "PomBase",
    "SGD",
    "MGI",
    "RGD",
    "ZFIN",
    "FlyBase",
    "WormBase",
    "dictyBase",
    "TAIR",
    "CGD",
    "AspGD",
]

HEAVY_EXPERIMENTAL_GROUPS = ["MGI", "FlyBase"]

TAXON_LABELS = {
    "9606": "Homo sapiens",
    "10090": "Mus musculus",
    "10116": "Rattus norvegicus",
    "7955": "Danio rerio",
    "7227": "Drosophila melanogaster",
    "7240": "Drosophila simulans",
    "6239": "Caenorhabditis elegans",
    "44689": "Dictyostelium discoideum",
    "284812": "Schizosaccharomyces pombe 972h-",
    "4896": "Schizosaccharomyces pombe",
    "559292": "Saccharomyces cerevisiae S288C",
    "3702": "Arabidopsis thaliana",
    "227321": "Aspergillus nidulans FGSC A4",
    "237561": "Candida albicans SC5314",
    "498019": "Candidozyma auris",
}

CYCLE_MF_DESCENDANT_ROOTS = (
    "GO:0003924",
    "GO:0003925",
    "GO:0005085",
    "GO:0005096",
    "GO:0005092",
    "GO:0005094",
)
CYCLE_MF_EXACT_TERMS = {"GO:0005525", "GO:0019003"}

POMBASE_CASE_MODULES = {
    "Ras": {
        "ras1": "gtpase",
        "efc25": "gef",
        "ste6": "gef",
        "gap1": "gap",
    },
    "Cdc42": {
        "cdc42": "gtpase",
        "scd1": "gef",
        "rga2": "gap",
        "rga3": "gap",
        "rga4": "gap",
        "rga6": "gap",
        "rga7": "gap",
    },
    "Rho1": {
        "rho1": "gtpase",
        "rgf1": "gef",
        "rgf2": "gef",
        "rgf3": "gef",
        "rga1": "gap",
        "rga5": "gap",
        "rga8": "gap",
    },
    "SIN": {
        "spg1": "gtpase",
        "cdc16": "gap",
        "byr4": "gap",
    },
    "Rab/ARF": {
        "ypt1": "gtpase",
        "ypt2": "gtpase",
        "ypt3": "gtpase",
        "ypt4": "gtpase",
        "ypt5": "gtpase",
        "ypt7": "gtpase",
        "ryh1": "gtpase",
        "arf1": "gtpase",
    },
}

POMBASE_CASE_GENES = {
    symbol
    for genes_by_module in POMBASE_CASE_MODULES.values()
    for symbol in genes_by_module
}

COUNT_FIELDS = [
    "source_group",
    "total",
    "experimental",
    "IBA",
    "IEA",
    "other",
    "gtpase",
    "gef",
    "gap",
    "gdi",
    "effector",
    "scaffold",
    "other_role",
    "experimental_non_septation",
    "latest_experimental_date",
    "top_families",
]

GROUP_FAMILY_FIELDS = [
    "source_group",
    "term_family",
    "total",
    "experimental",
    "IBA",
    "IEA",
    "other",
    "gtpase",
    "gef",
    "gap",
    "gdi",
    "effector",
    "scaffold",
    "other_role",
]

GROUP_ROLE_FIELDS = [
    "source_group",
    "role",
    "total",
    "experimental",
    "IBA",
    "IEA",
    "other",
]

GROUP_TAXON_FIELDS = [
    "source_group",
    "taxon_id",
    "taxon_label",
    "total",
    "experimental",
    "IBA",
    "IEA",
    "other",
]

POMBASE_CASE_FIELDS = [
    "module",
    "symbol",
    "role",
    "systematic_id",
    "uniprot",
    "target_branch_bp_terms",
    "specific_bp_terms",
    "gdp_gtp_cycle_mf_terms",
    "product",
]

POMBASE_CASE_TERM_FIELDS = [
    "module",
    "symbol",
    "role",
    "aspect",
    "term_id",
    "term_label",
    "assigned_by",
    "evidence_codes",
    "annotation_extensions",
    "references",
]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(
    path: Path, rows: Iterable[dict[str, object]], fieldnames: list[str]
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def pct(count: int, total: int) -> str:
    return f"{100 * count / total:.2f}" if total else "0.00"


def source_group(assigned_by: str) -> str:
    return GROUP_BY_ASSIGNED_BY.get(assigned_by, assigned_by or "unknown")


def group_rank(group: str) -> tuple[int, str]:
    if group in GROUP_ORDER:
        return (GROUP_ORDER.index(group), group)
    return (len(GROUP_ORDER), group)


def fetch_url(
    path: Path, url: str, accept: str = "*/*", *, overwrite: bool = False
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not overwrite:
        return

    req = urllib.request.Request(
        url,
        headers={
            "Accept": accept,
            "User-Agent": "aigr-small-gtpase-group-practice/0.1",
        },
    )
    with urllib.request.urlopen(req, timeout=600) as resp:
        path.write_bytes(resp.read())


def quickgo_exact_cache_path(term_id: str) -> Path:
    return CACHE / "quickgo" / f"{term_id.replace(':', '_')}.tsv"


def quickgo_descendant_cache_path(term_id: str) -> Path:
    return CACHE / "quickgo" / "descendants" / f"{term_id.replace(':', '_')}.json"


def fetch_quickgo_exact_rows(term_id: str) -> tuple[str, list[dict[str, str]]]:
    path = quickgo_exact_cache_path(term_id)
    meta_path = path.with_suffix(".json")
    if not path.exists() or not meta_path.exists():
        params: list[tuple[str, str]] = [
            ("goId", term_id),
            ("goUsage", "exact"),
            ("downloadLimit", "2000000"),
        ]
        params += [("selectedFields", field) for field in DOWNLOAD_FIELDS]
        url = f"{QUICKGO}/annotation/downloadSearch?{urllib.parse.urlencode(params)}"
        fetch_url(path, url, "text/tsv", overwrite=True)
        fetched_at = datetime.now(UTC).replace(microsecond=0).isoformat()
        meta_path.write_text(
            json.dumps(
                {"fetched_at": fetched_at, "term_id": term_id, "url": url},
                indent=2,
                sort_keys=True,
            )
            + "\n"
        )
        time.sleep(0.25)

    with path.open(newline="") as handle:
        rows = [normalize_goa_row(row) for row in csv.DictReader(handle, delimiter="\t")]

    fetched_at = json.loads(meta_path.read_text())["fetched_at"]
    return fetched_at, [row for row in rows if not is_negated(row)]


def fetch_quickgo_descendants(root: str) -> set[str]:
    path = quickgo_descendant_cache_path(root)
    url = (
        f"{QUICKGO}/ontology/go/terms/"
        f"{urllib.parse.quote(root, safe='')}/descendants?"
        f"{urllib.parse.urlencode({'relations': 'is_a'})}"
    )
    fetch_url(path, url, "application/json")
    data = json.loads(path.read_text())
    results = data.get("results") or []
    if not results:
        raise RuntimeError(f"QuickGO returned no ontology results for {root}")
    return set(results[0].get("descendants") or []) | {root}


def fetch_cycle_mf_terms() -> set[str]:
    terms = set(CYCLE_MF_EXACT_TERMS)
    for root in CYCLE_MF_DESCENDANT_ROOTS:
        terms |= fetch_quickgo_descendants(root)
    return terms


def fetch_quickgo_term_labels(term_ids: Iterable[str]) -> dict[str, str]:
    path = CACHE / "quickgo" / "term_labels.json"
    labels: dict[str, str] = {}
    if path.exists():
        labels = json.loads(path.read_text())

    missing = sorted(set(term_ids) - set(labels))
    if missing:
        for term_id in missing:
            url = (
                f"{QUICKGO}/ontology/go/terms/"
                f"{urllib.parse.quote(term_id, safe='')}"
            )
            req = urllib.request.Request(
                url,
                headers={
                    "Accept": "application/json",
                    "User-Agent": "aigr-small-gtpase-group-practice/0.1",
                },
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.load(resp)
            results = data.get("results") or []
            labels[term_id] = (results[0] if results else {}).get("name") or term_id
            time.sleep(0.05)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(labels, indent=2, sort_keys=True) + "\n")

    return {term_id: labels.get(term_id, term_id) for term_id in term_ids}


def latest_pombase_release() -> str:
    with urllib.request.urlopen(POMBASE_RELEASES + "/", timeout=60) as resp:
        root = resp.read().decode("utf-8")
    years = sorted(set(re.findall(r'href="(20\d{2})/"', root)))
    if not years:
        raise RuntimeError("Could not find PomBase release years")

    with urllib.request.urlopen(f"{POMBASE_RELEASES}/{years[-1]}/", timeout=60) as resp:
        year_index = resp.read().decode("utf-8")
    releases = sorted(
        set(re.findall(r'href="(pombase-\d{4}-\d{2}-\d{2})/"', year_index))
    )
    if not releases:
        raise RuntimeError(f"Could not find PomBase releases for {years[-1]}")
    return releases[-1]


def fetch_pombase_gaf() -> tuple[str, Path]:
    release = latest_pombase_release()
    path = CACHE / "pombase" / release / "gene_ontology_annotation.gaf.tsv"
    url = (
        f"{POMBASE_RELEASES}/{release[8:12]}/{release}/gene_ontology/"
        "gene_ontology_annotation.gaf.tsv"
    )
    meta_path = path.with_suffix(".json")
    if not path.exists() or not meta_path.exists():
        fetch_url(path, url, "text/tab-separated-values", overwrite=True)
        meta_path.write_text(
            json.dumps(
                {
                    "downloaded_at": datetime.now(UTC)
                    .replace(microsecond=0)
                    .isoformat(),
                    "release": release,
                    "url": url,
                },
                indent=2,
                sort_keys=True,
            )
            + "\n"
        )
    return release, path


def fetch_pombase_gene_summaries() -> dict[str, dict[str, str]]:
    path = CACHE / "pombase" / "gene_summaries.json"
    fetch_url(path, POMBASE_GENE_SUMMARIES, "application/json")
    summaries = json.loads(path.read_text())
    return {
        row.get("name", ""): {
            "systematic_id": row.get("uniquename") or "",
            "uniprot": row.get("uniprot_identifier") or "",
            "product": row.get("product") or "",
        }
        for row in summaries
        if row.get("name")
    }


def read_pombase_gaf(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with path.open(newline="") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            values = line.rstrip("\n").split("\t")
            if len(values) > len(GAF_FIELDS):
                raise ValueError(
                    f"PomBase GAF row has {len(values)} columns, expected "
                    f"{len(GAF_FIELDS)}: {line[:120]!r}"
                )
            values.extend([""] * (len(GAF_FIELDS) - len(values)))
            rows.append(dict(zip(GAF_FIELDS, values, strict=True)))
    return rows


def ordered_counts(counter: Counter[str], order: Iterable[str]) -> dict[str, int]:
    return {key: counter.get(key, 0) for key in order}


def summarize_group_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    by_group: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_group[row["_source_group"]].append(row)

    out: list[dict[str, object]] = []
    for group, group_rows in sorted(
        by_group.items(), key=lambda item: (group_rank(item[0]), -len(item[1]))
    ):
        evidence = Counter(row["_evidence_bucket"] for row in group_rows)
        roles = Counter(row["_role"] for row in group_rows)
        families = Counter(row["_term_family"] for row in group_rows)
        experimental_rows = [
            row
            for row in group_rows
            if row["_evidence_bucket"] == "experimental"
        ]
        latest = max((row["DATE"] for row in experimental_rows), default="")
        top_families = ", ".join(
            f"{family}:{count}"
            for family, count in families.most_common(4)
        )
        out.append(
            {
                "source_group": group,
                "total": len(group_rows),
                **ordered_counts(evidence, ["experimental", "IBA", "IEA", "other"]),
                **{
                    role if role != "other" else "other_role": roles.get(role, 0)
                    for role in ROLE_PRIORITY
                },
                "experimental_non_septation": sum(
                    1
                    for row in experimental_rows
                    if row["_term_family"] != "septation"
                ),
                "latest_experimental_date": latest,
                "top_families": top_families,
            }
        )
    return out


def summarize_group_family_rows(
    rows: list[dict[str, str]],
) -> list[dict[str, object]]:
    by_key: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_key[(row["_source_group"], row["_term_family"])].append(row)

    family_rank = {family: index for index, family in enumerate(FAMILY_ORDER)}
    out: list[dict[str, object]] = []
    for (group, family), key_rows in sorted(
        by_key.items(),
        key=lambda item: (
            group_rank(item[0][0]),
            family_rank.get(item[0][1], len(family_rank)),
        ),
    ):
        evidence = Counter(row["_evidence_bucket"] for row in key_rows)
        roles = Counter(row["_role"] for row in key_rows)
        out.append(
            {
                "source_group": group,
                "term_family": family,
                "total": len(key_rows),
                **ordered_counts(evidence, ["experimental", "IBA", "IEA", "other"]),
                **{
                    role if role != "other" else "other_role": roles.get(role, 0)
                    for role in ROLE_PRIORITY
                },
            }
        )
    return out


def summarize_group_role_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    by_key: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_key[(row["_source_group"], row["_role"])].append(row)

    role_rank = {role: index for index, role in enumerate(ROLE_PRIORITY)}
    out: list[dict[str, object]] = []
    for (group, role), key_rows in sorted(
        by_key.items(),
        key=lambda item: (
            group_rank(item[0][0]),
            role_rank.get(item[0][1], len(role_rank)),
        ),
    ):
        evidence = Counter(row["_evidence_bucket"] for row in key_rows)
        out.append(
            {
                "source_group": group,
                "role": role,
                "total": len(key_rows),
                **ordered_counts(evidence, ["experimental", "IBA", "IEA", "other"]),
            }
        )
    return out


def summarize_group_taxa(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    by_key: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        if row["_source_group"] not in MOD_GROUPS:
            continue
        by_key[(row["_source_group"], row["TAXON ID"])].append(row)

    out: list[dict[str, object]] = []
    for (group, taxon), key_rows in sorted(
        by_key.items(),
        key=lambda item: (group_rank(item[0][0]), -len(item[1]), item[0][1]),
    ):
        evidence = Counter(row["_evidence_bucket"] for row in key_rows)
        out.append(
            {
                "source_group": group,
                "taxon_id": taxon,
                "taxon_label": TAXON_LABELS.get(taxon, ""),
                "total": len(key_rows),
                **ordered_counts(evidence, ["experimental", "IBA", "IEA", "other"]),
            }
        )
    return out


def term_list(terms: Iterable[str], labels: dict[str, str], limit: int = 8) -> str:
    unique_terms = sorted(set(terms), key=lambda term: labels.get(term, term))
    values = [
        f"{term} {labels.get(term, term)}"
        for term in unique_terms[:limit]
    ]
    if len(unique_terms) > limit:
        values.append(f"... +{len(unique_terms) - limit} more")
    return "; ".join(values)


def summarize_pombase_case_study(
    gaf_rows: list[dict[str, str]],
    gene_summaries: dict[str, dict[str, str]],
    term_labels: dict[str, str],
    cycle_mf_terms: set[str],
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    manual_rows = [
        row
        for row in gaf_rows
        if row["symbol"] in POMBASE_CASE_GENES
        and row["assigned_by"] == "PomBase"
        and "NOT" not in row["qualifier"].split("|")
        and row["aspect"] in {"P", "F"}
    ]

    case_rows: list[dict[str, object]] = []
    case_term_rows: list[dict[str, object]] = []
    rows_by_symbol: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in manual_rows:
        rows_by_symbol[row["symbol"]].append(row)

    for module, genes_by_role in POMBASE_CASE_MODULES.items():
        for symbol, role in genes_by_role.items():
            rows = rows_by_symbol.get(symbol, [])
            bp_rows = [row for row in rows if row["aspect"] == "P"]
            mf_rows = [
                row
                for row in rows
                if row["aspect"] == "F" and row["term_id"] in cycle_mf_terms
            ]
            summary = gene_summaries.get(symbol, {})
            case_rows.append(
                {
                    "module": module,
                    "symbol": symbol,
                    "role": role,
                    "systematic_id": summary.get("systematic_id", ""),
                    "uniprot": summary.get("uniprot", ""),
                    "product": summary.get("product", ""),
                    "target_branch_bp_terms": term_list(
                        (
                            row["term_id"]
                            for row in bp_rows
                            if row["term_id"] in TARGET_FAMILY_BY_TERM
                        ),
                        term_labels,
                    ),
                    "specific_bp_terms": term_list(
                        (
                            row["term_id"]
                            for row in bp_rows
                            if row["term_id"] not in TARGET_FAMILY_BY_TERM
                        ),
                        term_labels,
                    ),
                    "gdp_gtp_cycle_mf_terms": term_list(
                        (row["term_id"] for row in mf_rows),
                        term_labels,
                    ),
                }
            )

            term_rows_by_key: dict[
                tuple[str, str, str], list[dict[str, str]]
            ] = defaultdict(list)
            for row in bp_rows + mf_rows:
                term_rows_by_key[
                    (row["aspect"], row["term_id"], row["assigned_by"])
                ].append(row)

            for (aspect, term_id, assigned_by), term_rows in sorted(
                term_rows_by_key.items()
            ):
                case_term_rows.append(
                    {
                        "module": module,
                        "symbol": symbol,
                        "role": role,
                        "aspect": aspect,
                        "term_id": term_id,
                        "term_label": term_labels.get(term_id, term_id),
                        "assigned_by": assigned_by,
                        "evidence_codes": ";".join(
                            sorted({row["evidence_code"] for row in term_rows})
                        ),
                        "references": ";".join(
                            sorted({row["reference"] for row in term_rows})
                        ),
                        "annotation_extensions": ";".join(
                            sorted(
                                {
                                    row["annotation_extension"]
                                    for row in term_rows
                                    if row["annotation_extension"]
                                }
                            )
                        ),
                    }
                )

    return case_rows, case_term_rows


def csv_row_by_key(
    rows: list[dict[str, object]], key: str
) -> dict[str, dict[str, object]]:
    return {str(row[key]): row for row in rows}


def md_table(headers: list[str], rows: Iterable[Iterable[object]]) -> str:
    out = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    out.extend(
        "| "
        + " | ".join(str(value).replace("|", "\\|") for value in row)
        + " |"
        for row in rows
    )
    return "\n".join(out)


def display_date(value: object) -> str:
    date = str(value)
    if len(date) == 8 and date.isdigit():
        return f"{date[:4]}-{date[4:6]}-{date[6:]}"
    return date or "-"


def role_summary(row: dict[str, object]) -> str:
    parts = [
        f"{role}:{row[role if role != 'other' else 'other_role']}"
        for role in ROLE_PRIORITY
        if int(row[role if role != "other" else "other_role"])
    ]
    return ", ".join(parts)


def render_markdown(summary: dict[str, object]) -> str:
    group_rows = summary["group_counts"]
    mod_rows = summary["mod_species_counts"]
    pombase_rows = summary["pombase_case_study"]
    family_rows = summary["group_family_counts"]

    group_by_name = csv_row_by_key(group_rows, "source_group")
    family_by_group: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in family_rows:
        family_by_group[str(row["source_group"])].append(row)

    pom = group_by_name["PomBase"]
    mgi = group_by_name["MGI"]
    flybase = group_by_name["FlyBase"]
    pombase_exact = summary["pombase_exact_gaf_counts"]
    pombase_families = summary["pombase_exact_gaf_families"]

    pombase_preview_rows = [
        row
        for row in pombase_rows
        if row["symbol"]
        in {
            "ras1",
            "efc25",
            "ste6",
            "gap1",
            "cdc42",
            "scd1",
            "rga4",
            "rga5",
            "rho1",
            "rgf1",
            "spg1",
            "cdc16",
            "byr4",
            "ypt1",
            "ryh1",
            "arf1",
        }
    ]

    lines = [
        "# Small-GTPase Annotation Practice By Group",
        "",
        "Generated by `group_practice.py`; rerun it rather than hand-editing "
        "the TSV outputs.",
        "",
        "## Snapshot",
        "",
        f"- QuickGO exact rows downloaded: {summary['quickgo_downloaded_at_min']} to "
        f"{summary['quickgo_downloaded_at_max']}",
        f"- QuickGO exact rows after `NOT` exclusion: {summary['quickgo_exact_rows']:,}",
        f"- PomBase GAF release: `{summary['pombase_release']}`",
        f"- PomBase case-study genes: {summary['pombase_case_gene_count']}",
        "",
        "Role calls use the same provisional local-MF/PANTHER/symbol cascade as "
        "the main inventory. Ambiguous rows stay in `other`; that residual is "
        "large for source groups that annotate pathway kinases, adaptors, or "
        "scaffolds rather than obvious `RAS*`, `ARHGEF*`, or `ARHGAP*` symbols.",
        "",
        "## Exact Rows By Source Group",
        "",
        md_table(
            [
                "Group",
                "Rows",
                "EXP",
                "Latest EXP",
                "IBA",
                "IEA",
                "Other",
                "EXP non-SIN",
                "Roles",
                "Top families",
            ],
            (
                [
                    row["source_group"],
                    f"{row['total']:,}",
                    f"{row['experimental']:,}",
                    display_date(row["latest_experimental_date"]),
                    f"{row['IBA']:,}",
                    f"{row['IEA']:,}",
                    f"{row['other']:,}",
                    f"{row['experimental_non_septation']:,}",
                    role_summary(row),
                    row["top_families"],
                ]
                for row in group_rows
            ),
        ),
        "",
        "InterPro2GO, TreeGrafter, and UniProt account for most exact rows. "
        "MGI and FlyBase are the largest MOD source groups by current exact "
        f"experimental rows, with {mgi['experimental']} and "
        f"{flybase['experimental']} retained rows, respectively. PomBase is "
        "the sharp contrast: "
        f"{pom['experimental']} experimental exact rows remain, but "
        f"{pom['experimental'] - pom['experimental_non_septation']} are "
        "septation initiation signaling rows and only "
        f"{pom['experimental_non_septation']} is outside the SIN/septation "
        "sub-branch.",
        "",
        "## Exact Rows By MOD Source And Taxon",
        "",
        md_table(
            [
                "Group",
                "Taxon",
                "Rows",
                "EXP",
                "IBA",
                "IEA",
                "Other",
            ],
            (
                [
                    row["source_group"],
                    row["taxon_label"] or row["taxon_id"],
                    row["total"],
                    row["experimental"],
                    row["IBA"],
                    row["IEA"],
                    row["other"],
                ]
                for row in mod_rows
            ),
        ),
        "",
        "Every MOD source in the table above has at least one current exact "
        "experimental row to the target branch in QuickGO. PomBase is the only "
        "one whose remaining experimental rows are effectively confined to "
        "septation initiation signaling; CGD, AspGD, SGD, MGI, RGD, ZFIN, "
        "FlyBase, WormBase, dictyBase, and TAIR retain experimental exact rows "
        "on Ras/Rho/Rac/Rab/ARF/Rap/Ral/small-GTPase family terms.",
        "",
        "## PomBase Case Study",
        "",
        "Val Wood's 2021 go-ontology#20864 comment said PomBase had almost "
        "removed the family branch because in practice they either know the "
        "specific process/pathway or have only an MF statement. The current "
        f"PomBase release matches that rule for the Ras, Cdc42, Rho1, Rab, "
        f"and ARF examples below: the official GAF has "
        f"{pombase_exact.get('PomBase', 0)} PomBase-assigned exact target "
        f"rows, {pombase_families.get('septation', 0)} on septation "
        f"initiation signaling and {pombase_families.get('Ran', 0)} on Ran "
        "protein signal transduction, plus "
        f"{pombase_exact.get('GO_Central', 0)} GO_Central IBA target rows "
        "that PomBase distributes but did not manually assert.",
        "",
        md_table(
            [
                "Module",
                "Gene",
                "Role",
                "Product",
                "Target-branch BP",
                "Non-target BP",
                "Cycle MF",
            ],
            (
                [
                    row["module"],
                    row["symbol"],
                    row["role"],
                    row["product"],
                    row["target_branch_bp_terms"] or "-",
                    row["specific_bp_terms"] or "-",
                    row["gdp_gtp_cycle_mf_terms"] or "-",
                ]
                for row in pombase_preview_rows
            ),
        ),
        "",
        "The `Non-target BP` column is a set difference from the 33 target "
        "small-GTPase branch terms; it can include broad rows such as "
        "`GO:0023052 signaling` when PomBase keeps them beside narrower "
        "descendants.",
        "",
        "The full case-study TSV lists every PomBase-assigned BP and GDP/GTP "
        "cycle MF term for all "
        f"{summary['pombase_case_gene_count']} selected genes. "
        "Ras1, Efc25, Ste6, Gap1, "
        "Rho1, Rgf1/2/3, the Rga GAPs, Cdc42/Scd1, and the Rab/ARF GTPases "
        "carry process terms for conjugation, cell polarity, actin, cell wall "
        "organization, cytokinesis, secretion, endocytosis, or vacuole traffic, "
        "not Ras/Rho/Rab/ARF protein signal transduction. "
        "PomBase still uses the septation branch for SIN components such as "
        "Spg1, Cdc16, and Byr4; their GTPase or GAP MFs are also annotated, "
        "often with `part_of(GO:0031028)` or "
        "`part_of(GO:0031030)` extensions.",
        "",
        "## Heavy-Use MOD Contrast",
        "",
        md_table(
            ["Group", "Total exact", "Experimental", "Top family counts"],
            (
                [
                    group,
                    f"{group_by_name[group]['total']:,}",
                    f"{group_by_name[group]['experimental']:,}",
                    "; ".join(
                        f"{row['term_family']}:{row['total']}"
                        for row in family_by_group[group]
                        if int(row["total"])
                    ),
                ]
                for group in HEAVY_EXPERIMENTAL_GROUPS
            ),
        ),
        "",
        f"MGI keeps {mgi['experimental']} experimental exact rows distributed "
        "across Ras, Rho, Rac, Ral, Rap, Rab, and the root small-GTPase term. "
        f"FlyBase keeps {flybase['experimental']} experimental rows across "
        "Ras, Rab, Rho, Rac, Rap, Cdc42, ARF, Ral, and the root. This is the "
        "main contrast with PomBase: these groups retain experimental evidence "
        "directly to the generic family branch rather than replacing "
        "the rows with only the downstream process plus GTPase/GEF/GAP MF.",
        "",
        "## Implications For Options A-C",
        "",
        md_table(
            ["Option", "What this practice says"],
            [
                [
                    "A",
                    "A GEF-in-pathway/GAP-as-negative-regulator policy would "
                    "preserve a familiar branch for MGI/FlyBase-style rows, "
                    "but it would not describe most PomBase Ras/Rho/Rab/ARF "
                    "manual annotations, which already record the GEF or GAP "
                    "MF and the downstream process instead.",
                ],
                [
                    "B",
                    "Keeping involved_in for every switch component is least "
                    "disruptive for groups that retain direct annotations to "
                    "Ras/Rho/Rac/Rab family terms, but it would formalize the "
                    "generic rows that PomBase has deliberately avoided outside "
                    "the SIN/septation exception.",
                ],
                [
                    "C",
                    "Dropping or discouraging the family branch best matches "
                    "PomBase's Ras, Rho, Cdc42, Rab, and ARF practice. It still "
                    "needs a septation/SIN answer, because PomBase has "
                    f"{pom['experimental'] - pom['experimental_non_septation']} "
                    "experimental septation-branch rows today.",
                ],
            ],
        ),
        "",
        "## Sources",
        "",
        "- QuickGO `annotation/downloadSearch` exact-term rows, one live "
        "download per target term.",
        "- PomBase `gene_ontology_annotation.gaf.tsv` from "
        f"`{POMBASE_RELEASES}/{summary['pombase_release'][8:12]}/"
        f"{summary['pombase_release']}/gene_ontology/`.",
        f"- PomBase current `gene_summaries` API: `{POMBASE_GENE_SUMMARIES}`.",
        "- PomBase FAQ on GO BP direct involvement: "
        "`https://www.pombase.org/faq`.",
        "- Val Wood on PomBase's small-GTPase cleanup: "
        "`https://github.com/geneontology/go-ontology/issues/20864#issuecomment-777788130`.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    target_rows = read_tsv(OUT / "target_terms.tsv")
    target_terms = {row["term_id"]: row["term_label"] for row in target_rows}
    if set(target_terms) != set(TARGET_FAMILY_BY_TERM):
        raise ValueError(
            "target_terms.tsv and TARGET_FAMILY_BY_TERM disagree: "
            f"missing={sorted(set(TARGET_FAMILY_BY_TERM) - set(target_terms))}; "
            f"stale={sorted(set(target_terms) - set(TARGET_FAMILY_BY_TERM))}"
        )

    local_rows, local_mf_roles, _ = local_goa_rows(set(target_terms))
    if not local_rows:
        raise RuntimeError("local GOA join produced no target rows")
    panther_roles = read_panther_roles()
    overrides = read_role_overrides()

    quickgo_rows: list[dict[str, str]] = []
    quickgo_fetched_at: list[str] = []
    for term_id in sorted(target_terms):
        fetched_at, rows = fetch_quickgo_exact_rows(term_id)
        quickgo_fetched_at.append(fetched_at)
        quickgo_rows.extend(rows)

    for row in quickgo_rows:
        role = classify_row(row, local_mf_roles, panther_roles, overrides)
        row["_role"] = role.role
        row["_role_source"] = role.source
        row["_source_group"] = source_group(row["ASSIGNED BY"])
        row["_evidence_bucket"] = evidence_bucket(row["GO EVIDENCE CODE"])
        row["_term_family"] = TARGET_FAMILY_BY_TERM[row["GO TERM"]]

    pombase_release, pombase_gaf_path = fetch_pombase_gaf()
    pombase_gaf_rows = read_pombase_gaf(pombase_gaf_path)
    pombase_genes = fetch_pombase_gene_summaries()
    cycle_mf_terms = fetch_cycle_mf_terms()
    pombase_case_term_ids = {
        row["term_id"]
        for row in pombase_gaf_rows
        if row["symbol"] in POMBASE_CASE_GENES
    }
    term_labels = target_terms | fetch_quickgo_term_labels(pombase_case_term_ids)
    pombase_case, pombase_case_terms = summarize_pombase_case_study(
        pombase_gaf_rows, pombase_genes, term_labels, cycle_mf_terms
    )

    pombase_exact_counts = Counter(
        row["assigned_by"]
        for row in pombase_gaf_rows
        if row["term_id"] in target_terms
        and "NOT" not in row["qualifier"].split("|")
    )
    pombase_exact_families = Counter(
        TARGET_FAMILY_BY_TERM[row["term_id"]]
        for row in pombase_gaf_rows
        if row["term_id"] in target_terms
        and row["assigned_by"] == "PomBase"
        and "NOT" not in row["qualifier"].split("|")
    )

    group_counts = summarize_group_rows(quickgo_rows)
    group_family_counts = summarize_group_family_rows(quickgo_rows)
    group_role_counts = summarize_group_role_rows(quickgo_rows)
    group_taxon_counts = summarize_group_taxa(quickgo_rows)

    summary: dict[str, object] = {
        "generated_at": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "quickgo_downloaded_at_min": min(quickgo_fetched_at),
        "quickgo_downloaded_at_max": max(quickgo_fetched_at),
        "quickgo_exact_rows": len(quickgo_rows),
        "pombase_release": pombase_release,
        "pombase_exact_gaf_counts": dict(sorted(pombase_exact_counts.items())),
        "pombase_exact_gaf_families": dict(sorted(pombase_exact_families.items())),
        "pombase_case_gene_count": len(POMBASE_CASE_GENES),
        "group_counts": group_counts,
        "group_family_counts": group_family_counts,
        "group_role_counts": group_role_counts,
        "mod_species_counts": group_taxon_counts,
        "pombase_case_study": pombase_case,
    }

    write_tsv(
        OUT / "group_practice_counts_by_group.tsv",
        group_counts,
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "group_practice_counts_by_group_family.tsv",
        group_family_counts,
        GROUP_FAMILY_FIELDS,
    )
    write_tsv(
        OUT / "group_practice_counts_by_group_role.tsv",
        group_role_counts,
        GROUP_ROLE_FIELDS,
    )
    write_tsv(
        OUT / "group_practice_counts_by_group_species.tsv",
        group_taxon_counts,
        GROUP_TAXON_FIELDS,
    )
    write_tsv(
        OUT / "group_practice_pombase_case_study.tsv",
        pombase_case,
        POMBASE_CASE_FIELDS,
    )
    write_tsv(
        OUT / "group_practice_pombase_case_study_terms.tsv",
        pombase_case_terms,
        POMBASE_CASE_TERM_FIELDS,
    )
    (OUT / "group_practice_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    (OUT / "group_practice.md").write_text(render_markdown(summary))


if __name__ == "__main__":
    main()
