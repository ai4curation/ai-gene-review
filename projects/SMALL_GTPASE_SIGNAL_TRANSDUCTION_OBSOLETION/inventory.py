#!/usr/bin/env python3
"""Inventory small-GTPase process annotations for the obsoletion/rework project.

The script downloads direct QuickGO rows for the exact small-GTPase signal
transduction terms under discussion, keeps those large raw snapshots in
``.cache/``, and writes compact committed summaries next to this script.

Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
      projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/inventory.py
"""

from __future__ import annotations

import csv
import json
import re
import time
import urllib.parse
import urllib.request
from collections import Counter
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Iterable

import yaml


REPO = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
CACHE = (
    REPO
    / ".cache"
    / "projects"
    / "SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION"
)

QUICKGO = "https://www.ebi.ac.uk/QuickGO/services"
SIGNAL_ROOT = "GO:0007264"
REGULATION_ROOT = "GO:0051056"

DOWNLOAD_FIELDS = [
    "geneProductId",
    "symbol",
    "qualifier",
    "goId",
    "goName",
    "goAspect",
    "evidenceCode",
    "goEvidence",
    "reference",
    "withFrom",
    "taxonId",
    "assignedBy",
    "date",
]

GOA_FIELDS = [
    "GENE PRODUCT DB",
    "GENE PRODUCT ID",
    "SYMBOL",
    "QUALIFIER",
    "GO TERM",
    "GO NAME",
    "GO ASPECT",
    "ECO ID",
    "GO EVIDENCE CODE",
    "REFERENCE",
    "WITH/FROM",
    "TAXON ID",
    "ASSIGNED BY",
    "DATE",
]

TARGET_TERM_FIELDS = [
    "term_id",
    "term_label",
    "target_set",
    "source_root",
]

COUNT_FIELDS = ["key", "count", "share"]
TERM_COUNT_FIELDS = ["term_id", "term_label", "target_set", "count", "share"]
ASSIGNED_BY_EVIDENCE_FIELDS = [
    "assigned_by",
    "evidence_code",
    "evidence_bucket",
    "count",
    "share",
]
MAPPING_SOURCE_FIELDS = [
    "term_id",
    "term_label",
    "reference",
    "assigned_by",
    "evidence_code",
    "count",
    "share",
]
TERM_TAXON_FIELDS = ["term_id", "term_label", "taxon_id", "count", "share"]
ROLE_EXAMPLE_FIELDS = [
    "role",
    "role_source",
    "gene_product_id",
    "symbol",
    "term_id",
    "term_label",
    "evidence_code",
    "assigned_by",
    "reference",
    "taxon_id",
]
LOCAL_REVIEW_FIELDS = [
    "organism",
    "gene",
    "accession",
    "term_id",
    "term_label",
    "evidence_type",
    "original_reference_id",
    "action",
    "role",
    "role_source",
    "has_non_target_bp",
    "has_role_mf",
    "path",
]


ROLE_PRIORITY = ["gtpase", "gef", "gap", "gdi", "effector", "scaffold", "other"]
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
MF_ROLE_ROOTS = {
    "gtpase": ("GO:0003924", "GO:0003925"),
    "gef": ("GO:0005085",),
    "gap": ("GO:0005096",),
    "gdi": ("GO:0005092", "GO:0005094"),
    "effector": ("GO:0031267",),
}

SCAFFOLD_SYMBOLS = {
    "CNKSR1",
    "CNKSR2",
    "CNKSR3",
    "GRB2",
    "IQGAP1",
    "IQGAP2",
    "IQGAP3",
    "KSR1",
    "KSR2",
    "LAMTOR1",
    "LAMTOR2",
    "LAMTOR3",
    "LAMTOR4",
    "LAMTOR5",
    "RPTOR",
    "SHC1",
    "SHC2",
    "SHC3",
    "SHC4",
    "DEPDC5",
    "NPRL2",
    "NPRL3",
}


@dataclass(frozen=True)
class RoleCall:
    role: str
    source: str


def quickgo_json(path: str, params: dict[str, str] | None = None) -> dict:
    query = f"?{urllib.parse.urlencode(params)}" if params else ""
    req = urllib.request.Request(
        f"{QUICKGO}/{path}{query}",
        headers={
            "Accept": "application/json",
            "User-Agent": "aigr-small-gtpase-process-inventory/0.1",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def term_descendants(root: str) -> set[str]:
    data = quickgo_json(
        f"ontology/go/terms/{urllib.parse.quote(root, safe='')}/descendants",
        {"relations": "is_a"},
    )
    results = data.get("results") or []
    if not results:
        raise RuntimeError(f"QuickGO returned no ontology results for {root}")
    return set(results[0].get("descendants") or []) | {root}


def term_label(term_id: str) -> str:
    data = quickgo_json(f"ontology/go/terms/{urllib.parse.quote(term_id, safe='')}")
    results = data.get("results") or []
    return (results[0] if results else {}).get("name") or term_id


def discover_target_terms() -> dict[str, dict[str, str]]:
    signal = term_descendants(SIGNAL_ROOT)
    regulation = term_descendants(REGULATION_ROOT)
    terms: dict[str, dict[str, str]] = {}

    for term_id in sorted(signal | regulation):
        in_signal = term_id in signal
        in_regulation = term_id in regulation
        if in_signal and in_regulation:
            target_set = "signal_and_regulation"
        elif in_signal:
            target_set = "signal"
        else:
            target_set = "regulation"
        terms[term_id] = {
            "term_id": term_id,
            "term_label": term_label(term_id),
            "target_set": target_set,
            "source_root": (
                ",".join(
                    root
                    for root, present in [
                        (SIGNAL_ROOT, in_signal),
                        (REGULATION_ROOT, in_regulation),
                    ]
                    if present
                )
            ),
        }
        time.sleep(0.05)
    return terms


def cache_path(term_id: str) -> Path:
    return CACHE / "quickgo" / f"{term_id.replace(':', '_')}.tsv"


def cache_meta_path(term_id: str) -> Path:
    return cache_path(term_id).with_suffix(".json")


def quickgo_hit_count(term_id: str) -> int:
    data = quickgo_json(
        "annotation/search",
        {"goId": term_id, "goUsage": "exact", "limit": "1"},
    )
    if "numberOfHits" not in data:
        raise RuntimeError(f"QuickGO annotation count for {term_id} had no numberOfHits")
    return int(data["numberOfHits"])


def fetch_exact_rows(term_id: str) -> list[dict[str, str]]:
    path = cache_path(term_id)
    meta_path = cache_meta_path(term_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or not meta_path.exists():
        number_of_hits = quickgo_hit_count(term_id)
        params: list[tuple[str, str]] = [
            ("goId", term_id),
            ("goUsage", "exact"),
            ("downloadLimit", "2000000"),
        ]
        params += [("selectedFields", field) for field in DOWNLOAD_FIELDS]
        req = urllib.request.Request(
            f"{QUICKGO}/annotation/downloadSearch?{urllib.parse.urlencode(params)}",
            headers={
                "Accept": "text/tsv",
                "User-Agent": "aigr-small-gtpase-process-inventory/0.1",
            },
        )
        with urllib.request.urlopen(req, timeout=600) as resp:
            path.write_bytes(resp.read())
        meta_path.write_text(
            json.dumps(
                {
                    "fetched_at": datetime.now(UTC).replace(microsecond=0).isoformat(),
                    "number_of_hits": number_of_hits,
                    "term_id": term_id,
                },
                indent=2,
                sort_keys=True,
            )
            + "\n"
        )
        time.sleep(0.25)

    with path.open(newline="") as fh:
        rows = [normalize_goa_row(row) for row in csv.DictReader(fh, delimiter="\t")]

    meta = json.loads(meta_path.read_text())
    if len(rows) != int(meta["number_of_hits"]):
        raise RuntimeError(
            f"QuickGO cache for {term_id} has {len(rows)} rows but "
            f"QuickGO reported {meta['number_of_hits']}; delete {path} and rerun"
        )
    return [row for row in rows if not is_negated(row)]


def evidence_bucket(code: str) -> str:
    if code in {"IBA", "IEA"}:
        return code
    if code in EXPERIMENTAL_EVIDENCE_CODES:
        return "experimental"
    return "other"


def is_negated(row: dict[str, str]) -> bool:
    return "NOT" in {part.strip() for part in row.get("QUALIFIER", "").split("|")}


def canonical_accession(db: str, accession: str) -> str:
    accession = accession.strip()
    db = db.strip()
    if not accession:
        return ""
    if ":" in accession:
        return accession
    if db:
        return f"{db}:{accession}"
    return accession


def normalize_goa_row(row: dict[str, str]) -> dict[str, str]:
    """Normalize QuickGO TSV rows and local GOA rows to the local header set."""
    aliases = {
        "GENE PRODUCT DB": ("GENE PRODUCT DB", "geneProductDb"),
        "GENE PRODUCT ID": ("GENE PRODUCT ID", "geneProductId"),
        "SYMBOL": ("SYMBOL", "symbol"),
        "QUALIFIER": ("QUALIFIER", "qualifier"),
        "GO TERM": ("GO TERM", "goId"),
        "GO NAME": ("GO NAME", "goName"),
        "GO ASPECT": ("GO ASPECT", "goAspect"),
        "ECO ID": ("ECO ID", "evidenceCode"),
        "GO EVIDENCE CODE": ("GO EVIDENCE CODE", "goEvidence"),
        "REFERENCE": ("REFERENCE", "reference"),
        "WITH/FROM": ("WITH/FROM", "withFrom"),
        "TAXON ID": ("TAXON ID", "taxonId"),
        "ASSIGNED BY": ("ASSIGNED BY", "assignedBy"),
        "DATE": ("DATE", "date"),
    }
    out = {field: "" for field in GOA_FIELDS}
    for field, keys in aliases.items():
        for key in keys:
            if key in row:
                out[field] = row.get(key) or ""
                break
    out["GENE PRODUCT ID"] = canonical_accession(
        out["GENE PRODUCT DB"], out["GENE PRODUCT ID"]
    )
    return out


def read_role_overrides() -> dict[str, RoleCall]:
    path = OUT / "role_overrides.yaml"
    overrides: dict[str, RoleCall] = {}
    if not path.exists():
        return overrides
    data = yaml.safe_load(path.read_text()) or {}
    for row in data.get("overrides") or []:
        role = (row.get("role") or "").strip()
        if role not in ROLE_PRIORITY:
            continue
        call = RoleCall(role, "role_overrides.yaml")
        for key in ("gene_product_id", "symbol"):
            value = (row.get(key) or "").strip()
            if value:
                overrides[value.upper()] = call
    return overrides


def read_panther_roles() -> dict[str, RoleCall]:
    roles: dict[str, RoleCall] = {}
    for path in REPO.glob("interpro/panther/*/*-entries.csv"):
        family = path.parent.name
        with path.open(newline="") as fh:
            for row in csv.DictReader(fh):
                accession = (row.get("id") or "").strip()
                if not accession:
                    continue
                text = " ".join(
                    [
                        row.get("name") or "",
                        row.get("gene") or "",
                        row.get("subfamily_name") or "",
                    ]
                ).upper()
                role = role_from_text(text)
                if role != "other":
                    roles[f"UNIPROTKB:{accession.upper()}"] = RoleCall(
                        role, f"panther:{family}"
                    )
    return roles


def role_from_text(text: str) -> str:
    text = text.upper()
    if (
        "GDP-DISSOCIATION" in text
        or re.search(r"\b(RABGDI|GDI)[A-Z0-9_-]*\b", text)
    ):
        return "gdi"
    if (
        "GUANINE NUCLEOTIDE EXCHANGE" in text
        or re.search(r"\bGEF\b", text)
        or re.search(
            r"\b(ARFGEF|ARHGEF|CYTH|DENND|DOCK|ECT2|FGD|PREX|RABGEF|RALGDS|RALGPS|RAPGEF|RASGEF|RASGRF|RASGRP|SEC7|SOS|TIAM|VAV)[A-Z0-9_-]*\b",
            text,
        )
    ):
        return "gef"
    if (
        "GTPASE-ACTIVATING" in text
        or "GTPASE ACTIVATING" in text
        or re.search(
            r"\b(ARFGAP|ARHGAP|GYP|BUD2|RABGAP|RALGAP|RANGAP|RASA|RASAL|RGA|RHOGAP|SRGAP|TBC|TBC1D)[A-Z0-9_-]*\b",
            text,
        )
    ):
        return "gap"
    if (
        any(symbol in text for symbol in SCAFFOLD_SYMBOLS)
        or re.search(r"\b(RASSF|IQGAP|KSR)[A-Z0-9_-]*\b", text)
    ):
        return "scaffold"
    if re.search(r"\b(RALBP|ROCK)[A-Z0-9_-]*\b", text):
        return "effector"
    if re.search(
        r"\b([A-Z]{0,3})?(ARF|ARL|CDC42|RAB|RAC|RAL|RAN|RAP|RAS|RHEB|RHO|ROP|RRAG|SEC4|YPT)[A-Z0-9_-]*\b",
        text,
    ):
        return "gtpase"
    return "other"


def role_from_symbol(symbol: str) -> str:
    return role_from_text(symbol)


def mf_role_terms() -> dict[str, set[str]]:
    roles: dict[str, set[str]] = {}
    for role, roots in MF_ROLE_ROOTS.items():
        terms: set[str] = set()
        for root in roots:
            terms |= term_descendants(root)
            time.sleep(0.05)
        roles[role] = terms
    return roles


def local_goa_rows(target_terms: set[str]) -> tuple[list[dict[str, str]], dict[str, RoleCall], set[str]]:
    role_terms = mf_role_terms()
    accession_roles: dict[str, RoleCall] = {}
    non_target_bp: set[str] = set()
    target_rows: list[dict[str, str]] = []

    for path in sorted(REPO.glob("genes/*/*/*-goa.tsv")):
        with path.open(newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                row = normalize_goa_row(row)
                accession = row["GENE PRODUCT ID"].upper()
                if is_negated(row):
                    continue
                term_id = row["GO TERM"]
                aspect = row["GO ASPECT"]
                if term_id in target_terms:
                    row["_path"] = str(path)
                    row["_organism"] = path.parent.parent.name
                    row["_gene"] = path.parent.name
                    target_rows.append(row)
                if aspect == "biological_process" and term_id not in target_terms:
                    non_target_bp.add(accession)
                for role in ROLE_PRIORITY:
                    if role in {"scaffold", "other"}:
                        continue
                    if term_id in role_terms.get(role, set()):
                        current = accession_roles.get(accession)
                        if current is None or ROLE_PRIORITY.index(role) < ROLE_PRIORITY.index(
                            current.role
                        ):
                            accession_roles[accession] = RoleCall(role, f"local_mf:{term_id}")
    return target_rows, accession_roles, non_target_bp


def classify_row(
    row: dict[str, str],
    local_mf_roles: dict[str, RoleCall],
    panther_roles: dict[str, RoleCall],
    overrides: dict[str, RoleCall],
) -> RoleCall:
    accession = row["GENE PRODUCT ID"].upper()
    symbol = row["SYMBOL"].upper()

    for key in (accession, symbol):
        if key in overrides:
            return overrides[key]
    if accession in local_mf_roles:
        return local_mf_roles[accession]
    if accession in panther_roles:
        return panther_roles[accession]

    role = role_from_symbol(symbol)
    if role != "other":
        return RoleCall(role, "symbol")
    return RoleCall("other", "unclassified")


def possible_review_paths(target_terms: Iterable[str]) -> list[Path]:
    pattern = re.compile("|".join(re.escape(term) for term in sorted(target_terms)))
    out: list[Path] = []
    for path in sorted(REPO.glob("genes/*/*/*-ai-review.yaml")):
        if pattern.search(path.read_text()):
            out.append(path)
    return out


def load_local_review_rows(
    target_terms: set[str],
    local_mf_roles: dict[str, RoleCall],
    panther_roles: dict[str, RoleCall],
    overrides: dict[str, RoleCall],
    non_target_bp: set[str],
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for path in possible_review_paths(target_terms):
        data = yaml.safe_load(path.read_text()) or {}
        accession = canonical_accession("UniProtKB", str(data.get("id", ""))).upper()
        for ann in data.get("existing_annotations") or []:
            term = ann.get("term") or {}
            term_id = term.get("id") or ""
            if term_id not in target_terms:
                continue
            row = {
                "GENE PRODUCT ID": accession,
                "SYMBOL": data.get("gene_symbol") or path.parent.name,
            }
            role = classify_row(row, local_mf_roles, panther_roles, overrides)
            review = ann.get("review") or {}
            rows.append(
                {
                    "organism": path.parent.parent.name,
                    "gene": path.parent.name,
                    "accession": accession,
                    "term_id": term_id,
                    "term_label": term.get("label") or "",
                    "evidence_type": ann.get("evidence_type") or "",
                    "original_reference_id": ann.get("original_reference_id") or "",
                    "action": review.get("action") or "PENDING",
                    "role": role.role,
                    "role_source": role.source,
                    "has_non_target_bp": str(accession in non_target_bp).lower(),
                    "has_role_mf": str(accession in local_mf_roles).lower(),
                    "path": str(path.relative_to(REPO)),
                }
            )
    return rows


def count(rows: Iterable[dict[str, str]], key: str) -> Counter[str]:
    return Counter((row.get(key) or "?") for row in rows)


def write_tsv(path: Path, rows: Iterable[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def counter_rows(counter: Counter[str], total: int) -> list[dict[str, str]]:
    return [
        {
            "key": key,
            "count": str(value),
            "share": f"{100 * value / total:.2f}" if total else "0.00",
        }
        for key, value in counter.most_common()
    ]


def term_counter_rows(
    counter: Counter[str], terms: dict[str, dict[str, str]], total: int
) -> list[dict[str, str]]:
    return [
        {
            "term_id": term_id,
            "term_label": terms.get(term_id, {}).get("term_label", ""),
            "target_set": terms.get(term_id, {}).get("target_set", ""),
            "count": str(value),
            "share": f"{100 * value / total:.2f}" if total else "0.00",
        }
        for term_id, value in counter.most_common()
    ]


def assigned_by_evidence_rows(
    rows: Iterable[dict[str, str]], total: int
) -> list[dict[str, str]]:
    counter = Counter(
        (row.get("ASSIGNED BY", ""), row.get("GO EVIDENCE CODE", "")) for row in rows
    )
    return [
        {
            "assigned_by": assigned_by,
            "evidence_code": evidence,
            "evidence_bucket": evidence_bucket(evidence),
            "count": str(count),
            "share": f"{100 * count / total:.2f}" if total else "0.00",
        }
        for (assigned_by, evidence), count in counter.most_common()
    ]


def mapping_source_rows(
    counter: Counter[tuple[str, str, str, str]],
    terms: dict[str, dict[str, str]],
    total: int,
) -> list[dict[str, str]]:
    return [
        {
            "term_id": term_id,
            "term_label": terms.get(term_id, {}).get("term_label", ""),
            "reference": reference,
            "assigned_by": assigned_by,
            "evidence_code": evidence,
            "count": str(count),
            "share": f"{100 * count / total:.2f}" if total else "0.00",
        }
        for (term_id, reference, assigned_by, evidence), count in counter.most_common()
    ]


def term_taxon_rows(
    counter: Counter[tuple[str, str]], terms: dict[str, dict[str, str]], total: int
) -> list[dict[str, str]]:
    return [
        {
            "term_id": term_id,
            "term_label": terms.get(term_id, {}).get("term_label", ""),
            "taxon_id": taxon_id,
            "count": str(count),
            "share": f"{100 * count / total:.2f}" if total else "0.00",
        }
        for (term_id, taxon_id), count in counter.most_common()
    ]


def role_example_rows(
    rows: Iterable[dict[str, str]], max_per_role: int = 12
) -> list[dict[str, str]]:
    counts: Counter[str] = Counter()
    examples: list[dict[str, str]] = []
    for row in rows:
        role = row["_role"]
        if counts[role] >= max_per_role:
            continue
        counts[role] += 1
        examples.append(
            {
                "role": role,
                "role_source": row["_role_source"],
                "gene_product_id": row["GENE PRODUCT ID"],
                "symbol": row["SYMBOL"],
                "term_id": row["GO TERM"],
                "term_label": row["GO NAME"],
                "evidence_code": row["GO EVIDENCE CODE"],
                "assigned_by": row["ASSIGNED BY"],
                "reference": row["REFERENCE"],
                "taxon_id": row["TAXON ID"],
            }
        )
    return examples


def write_summary_md(
    summary: dict[str, object],
    terms: dict[str, dict[str, str]],
    quickgo_rows: list[dict[str, str]],
    local_rows: list[dict[str, str]],
    review_rows: list[dict[str, str]],
) -> None:
    quick_terms = count(quickgo_rows, "GO TERM")
    quick_roles = count(quickgo_rows, "_role")
    quick_evidence_buckets = Counter(
        evidence_bucket(row["GO EVIDENCE CODE"]) for row in quickgo_rows
    )
    quick_role_sources = count(quickgo_rows, "_role_source")
    review_actions = count(review_rows, "action")

    lines = [
        "# Small-GTPase Process Annotation Inventory",
        "",
        "Generated by `inventory.py`; rerun it rather than hand-editing the TSV outputs.",
        "",
        "## Snapshot",
        "",
        f"- downloaded: {summary['downloaded_at']}",
        f"- target terms: {len(terms)}",
        f"- QuickGO exact rows: {summary['quickgo_rows']}",
        f"- local GOA exact rows: {summary['local_goa_rows']}",
        f"- local review rows and NEW proposals: {summary['local_review_rows']}",
        "",
        "## Top QuickGO Terms",
        "",
        "| Term | Label | Rows |",
        "|---|---|---:|",
    ]
    for term_id, n in quick_terms.most_common(12):
        label = terms.get(term_id, {}).get("term_label", "")
        lines.append(f"| {term_id} | `{label}` | {n} |")

    lines += [
        "",
        "## QuickGO Role Calls",
        "",
        "| Role | Rows |",
        "|---|---:|",
    ]
    for role, n in quick_roles.most_common():
        lines.append(f"| {role} | {n} |")

    lines += [
        "",
        "## QuickGO Evidence Buckets",
        "",
        "| Bucket | Rows |",
        "|---|---:|",
    ]
    for bucket, n in quick_evidence_buckets.most_common():
        lines.append(f"| {bucket} | {n} |")

    lines += [
        "",
        "## QuickGO Role Sources",
        "",
        "| Source | Rows |",
        "|---|---:|",
    ]
    for source, n in quick_role_sources.most_common():
        lines.append(f"| {source} | {n} |")

    lines += [
        "",
        "## Local Review Actions",
        "",
        "| Action | Rows |",
        "|---|---:|",
    ]
    for action, n in review_actions.most_common():
        lines.append(f"| {action} | {n} |")

    local_terms = count(local_rows, "GO TERM")
    lines += [
        "",
        "## Top Local GOA Terms",
        "",
        "| Term | Label | Rows |",
        "|---|---|---:|",
    ]
    for term_id, n in local_terms.most_common(12):
        label = terms.get(term_id, {}).get("term_label", "")
        lines.append(f"| {term_id} | `{label}` | {n} |")

    (OUT / "summary.md").write_text("\n".join(lines) + "\n")


def main() -> None:
    terms = discover_target_terms()
    target_terms = set(terms)
    quickgo_rows = [row for term in sorted(target_terms) for row in fetch_exact_rows(term)]

    local_rows, local_mf_roles, non_target_bp = local_goa_rows(target_terms)
    if not local_mf_roles:
        raise RuntimeError("local MF role join produced no roles")
    if not non_target_bp:
        raise RuntimeError("local non-target BP join produced no accessions")
    panther_roles = read_panther_roles()
    overrides = read_role_overrides()

    for row in quickgo_rows:
        role = classify_row(row, local_mf_roles, panther_roles, overrides)
        row["_role"] = role.role
        row["_role_source"] = role.source

    for row in local_rows:
        role = classify_row(row, local_mf_roles, panther_roles, overrides)
        row["_role"] = role.role
        row["_role_source"] = role.source
        accession = row["GENE PRODUCT ID"].upper()
        row["_has_non_target_bp"] = str(accession in non_target_bp).lower()
        row["_has_role_mf"] = str(accession in local_mf_roles).lower()

    review_rows = load_local_review_rows(
        target_terms, local_mf_roles, panther_roles, overrides, non_target_bp
    )

    downloaded_at = datetime.now(UTC).replace(microsecond=0).isoformat()
    summary: dict[str, object] = {
        "downloaded_at": downloaded_at,
        "target_terms": len(target_terms),
        "quickgo_rows": len(quickgo_rows),
        "local_goa_rows": len(local_rows),
        "local_goa_gene_dirs": len({row.get("_path", "") for row in local_rows}),
        "local_review_rows": len(review_rows),
        "local_review_gene_dirs": len(
            {(row["organism"], row["gene"]) for row in review_rows}
        ),
        "quickgo_rows_by_role": dict(count(quickgo_rows, "_role").most_common()),
        "quickgo_rows_by_role_source": dict(
            count(quickgo_rows, "_role_source").most_common()
        ),
        "quickgo_rows_by_evidence_bucket": dict(
            Counter(
                evidence_bucket(row["GO EVIDENCE CODE"]) for row in quickgo_rows
            ).most_common()
        ),
        "local_review_new_rows": sum(
            1 for row in review_rows if row["action"] == "NEW"
        ),
        "local_review_existing_rows": sum(
            1 for row in review_rows if row["action"] != "NEW"
        ),
        "local_review_rows_by_action": dict(count(review_rows, "action").most_common()),
    }

    write_tsv(OUT / "target_terms.tsv", terms.values(), TARGET_TERM_FIELDS)
    write_tsv(
        OUT / "quickgo_counts_by_term.tsv",
        term_counter_rows(count(quickgo_rows, "GO TERM"), terms, len(quickgo_rows)),
        TERM_COUNT_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_counts_by_evidence.tsv",
        counter_rows(count(quickgo_rows, "GO EVIDENCE CODE"), len(quickgo_rows)),
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_counts_by_evidence_bucket.tsv",
        counter_rows(
            Counter(evidence_bucket(row["GO EVIDENCE CODE"]) for row in quickgo_rows),
            len(quickgo_rows),
        ),
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_counts_by_assigned_by_evidence.tsv",
        assigned_by_evidence_rows(quickgo_rows, len(quickgo_rows)),
        ASSIGNED_BY_EVIDENCE_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_counts_by_assigned_by.tsv",
        counter_rows(count(quickgo_rows, "ASSIGNED BY"), len(quickgo_rows)),
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_counts_by_taxon.tsv",
        counter_rows(count(quickgo_rows, "TAXON ID"), len(quickgo_rows)),
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_counts_by_term_taxon.tsv",
        term_taxon_rows(
            Counter((row["GO TERM"], row["TAXON ID"]) for row in quickgo_rows),
            terms,
            len(quickgo_rows),
        ),
        TERM_TAXON_FIELDS,
    )
    write_tsv(
        OUT / "mapping_sources.tsv",
        mapping_source_rows(
            Counter(
                (
                    row["GO TERM"],
                    row["REFERENCE"],
                    row["ASSIGNED BY"],
                    row["GO EVIDENCE CODE"],
                )
                for row in quickgo_rows
            ),
            terms,
            len(quickgo_rows),
        ),
        MAPPING_SOURCE_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_counts_by_role.tsv",
        counter_rows(count(quickgo_rows, "_role"), len(quickgo_rows)),
        COUNT_FIELDS,
    )
    write_tsv(
        OUT / "local_review_actions.tsv",
        review_rows,
        LOCAL_REVIEW_FIELDS,
    )
    write_tsv(
        OUT / "quickgo_role_examples.tsv",
        role_example_rows(quickgo_rows),
        ROLE_EXAMPLE_FIELDS,
    )
    write_tsv(
        OUT / "local_review_action_summary.tsv",
        [
            {
                "key": "|".join(key),
                "count": str(n),
                "share": f"{100 * n / len(review_rows):.2f}" if review_rows else "0.00",
            }
            for key, n in Counter(
                (row["term_id"], row["action"]) for row in review_rows
            ).most_common()
        ],
        COUNT_FIELDS,
    )
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    write_summary_md(summary, terms, quickgo_rows, local_rows, review_rows)

    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
