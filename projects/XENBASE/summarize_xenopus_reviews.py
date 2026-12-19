"""Summarize the Xenopus gene reviews for the XENBASE project.

Reads every ``genes/XENLA/*`` and ``genes/XENTR/*`` review, its GOA file and its
UniProt record, and writes a YAML summary: per-gene Xenbase identifiers, review
status, review actions, and which group assigned each reviewed annotation.

Two optional parts need the Xenbase GAF from the GO release
(https://current.geneontology.org/annotations/xenbase.gaf.gz, passed with ``--gaf``):

* ``--gaf-checks-out``: duplicate lines and IEP used outside biological process
  among Xenbase-assigned rows.
* ``--homeologs-out``: for each reviewed X. laevis gene, the other homeolog's
  Xenbase id (from the GAF), its UniProt entries (UniProt REST) and their GO
  annotation counts (QuickGO REST). This part makes network calls.

Usage::

    uv run python projects/XENBASE/summarize_xenopus_reviews.py \\
        --out projects/XENBASE/review-summary.yaml
    uv run python projects/XENBASE/summarize_xenopus_reviews.py \\
        --out projects/XENBASE/review-summary.yaml --gaf xenbase.gaf.gz \\
        --gaf-checks-out projects/XENBASE/gaf-checks.yaml \\
        --homeologs-out projects/XENBASE/homeologs.yaml
"""

from __future__ import annotations

import argparse
import csv
import datetime
import gzip
import json
import re
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

REPO = Path(__file__).resolve().parents[2]
ORGANISMS = ("XENLA", "XENTR")
EXPERIMENTAL = {
    "IDA",
    "IMP",
    "IPI",
    "IGI",
    "IEP",
    "EXP",
    "HDA",
    "HMP",
    "HTP",
    "HGI",
    "HEP",
}
XENBASE_XREF = re.compile(r"^DR   Xenbase; (XB-GENE-\d+); (\S+)\.$", re.M)
GAF_COLUMNS = 17


def xenbase_xref(uniprot_text: str) -> tuple[str, str] | None:
    """Return (Xenbase gene id, Xenbase symbol) from a UniProt flat file.

    >>> xenbase_xref("DR   Xenbase; XB-GENE-6253910; sox9.S.\\n")
    ('XB-GENE-6253910', 'sox9.S')
    >>> xenbase_xref("DR   Pfam; PF00505; HMG_box; 1.\\n") is None
    True
    """
    m = XENBASE_XREF.search(uniprot_text)
    return (m.group(1), m.group(2)) if m else None


def sister_symbol(symbol: str) -> str | None:
    """Return the other X. laevis homeolog symbol, or None for a diploid symbol.

    >>> sister_symbol("sox9.S")
    'sox9.L'
    >>> sister_symbol("pou5f3.2.L")
    'pou5f3.2.S'
    >>> sister_symbol("aldh1a2") is None
    True
    """
    if symbol.endswith(".L"):
        return symbol[:-1] + "S"
    if symbol.endswith(".S"):
        return symbol[:-1] + "L"
    return None


def goa_assigners(goa_path: Path) -> dict[tuple[str, str, str], list[str]]:
    """Map (GO id, evidence code, reference) to the groups that assigned it."""
    out: dict[tuple[str, str, str], list[str]] = {}
    with goa_path.open() as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            key = (row["GO TERM"], row["GO EVIDENCE CODE"], row["REFERENCE"])
            out.setdefault(key, []).append(row["ASSIGNED BY"])
    return out


def summarize_gene(review_path: Path) -> dict[str, Any]:
    """Summarize one review: identifiers, status, actions and assigning groups."""
    folder = review_path.parent
    stem = folder.name
    review = yaml.safe_load(review_path.read_text())
    uniprot_text = (folder / f"{stem}-uniprot.txt").read_text()
    xref = xenbase_xref(uniprot_text)
    assigners = goa_assigners(folder / f"{stem}-goa.tsv")
    actions: Counter[str] = Counter()
    by_source: dict[str, Counter[str]] = {}
    new_rows = 0
    for ann in review.get("existing_annotations") or []:
        action = (ann.get("review") or {}).get("action", "PENDING")
        if action == "NEW":
            new_rows += 1
            continue
        actions[action] += 1
        key = (
            ann["term"]["id"],
            ann.get("evidence_type", ""),
            ann.get("original_reference_id", ""),
        )
        source = sorted(set(assigners.get(key, ["unmatched"])))[0]
        by_source.setdefault(source, Counter())[action] += 1
    reviewed = bool(re.search(r"^ID\s+\S+\s+Reviewed;", uniprot_text, re.M))
    return {
        "organism": folder.parent.name,
        "folder": stem,
        "gene_symbol": review.get("gene_symbol"),
        "uniprot": review.get("id"),
        "uniprot_status": "Swiss-Prot" if reviewed else "TrEMBL",
        "xenbase_id": xref[0] if xref else None,
        "xenbase_symbol": xref[1] if xref else None,
        "review_status": review.get("status"),
        "existing_annotations": sum(actions.values()),
        "new_annotations": new_rows,
        "actions": dict(sorted(actions.items())),
        "actions_by_assigning_group": {
            k: dict(sorted(v.items())) for k, v in sorted(by_source.items())
        },
    }


def summarize(repo: Path) -> dict[str, Any]:
    """Summarize all Xenopus reviews under ``repo/genes``."""
    genes = [
        summarize_gene(p)
        for org in ORGANISMS
        for p in sorted((repo / "genes" / org).glob("*/*-ai-review.yaml"))
    ]
    totals: Counter[str] = Counter()
    sources: dict[str, Counter[str]] = {}
    for g in genes:
        totals.update(g["actions"])
        for src, acts in g["actions_by_assigning_group"].items():
            sources.setdefault(src, Counter()).update(acts)
    return {
        "generated": datetime.date.today().isoformat(),
        "gene_count": len(genes),
        "existing_annotations": sum(totals.values()),
        "new_annotations": sum(g["new_annotations"] for g in genes),
        "actions": dict(sorted(totals.items())),
        "actions_by_assigning_group": {
            k: dict(sorted(v.items())) for k, v in sorted(sources.items())
        },
        "genes": genes,
    }


def read_gaf(path: Path) -> list[tuple[str, ...]]:
    """Read GAF data lines as tuples, keeping every line (duplicates included)."""
    opener = gzip.open if path.suffix == ".gz" else open
    rows = []
    with opener(path, "rt") as fh:
        for line in fh:
            if line.startswith("!") or not line.strip():
                continue
            rows.append(tuple(line.rstrip("\n").split("\t")[:GAF_COLUMNS]))
    return rows


def gaf_date(path: Path) -> str | None:
    """Return the ``!date:`` header value of a GAF file, if present."""
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as fh:
        for line in fh:
            if not line.startswith("!"):
                return None
            if line.startswith("!date:"):
                return line.split(":", 1)[1].strip()
    return None


def gaf_checks(rows: list[tuple[str, ...]]) -> dict[str, Any]:
    """Count duplicate lines and non-process IEP rows among Xenbase-assigned lines."""
    counts = Counter(rows)
    dup_by_group: Counter[str] = Counter()
    for row, n in counts.items():
        if n > 1:
            dup_by_group[row[14]] += n - 1
    xenbase = [r for r in counts if r[14] == "Xenbase"]
    iep = sorted(
        {
            (r[2], r[3], r[4], r[8], r[5])
            for r in xenbase
            if r[6] == "IEP" and r[8] != "P"
        }
    )
    return {
        "xenbase_assigned_lines": sum(counts[r] for r in xenbase),
        "xenbase_assigned_distinct": len(xenbase),
        "xenbase_genes": len({r[1] for r in xenbase}),
        "extra_duplicate_lines_by_group": dict(dup_by_group.most_common()),
        "iep_outside_process": [
            {"symbol": s, "qualifier": q, "term": t, "aspect": a, "reference": ref}
            for s, q, t, a, ref in iep
        ],
    }


def _get_json(url: str) -> Any:
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def uniprot_entries_for_xenbase(xb_id: str) -> list[dict[str, str]]:
    """UniProt entries cross-referenced to a Xenbase gene id (UniProt REST)."""
    q = urllib.parse.urlencode(
        {
            "query": f"xref:xenbase-{xb_id}",
            "fields": "accession,reviewed",
            "format": "json",
        }
    )
    data = _get_json(f"https://rest.uniprot.org/uniprotkb/search?{q}")
    return [
        {
            "uniprot": r["primaryAccession"],
            "status": "Swiss-Prot" if "Swiss-Prot" in r["entryType"] else "TrEMBL",
        }
        for r in data.get("results", [])
    ]


def go_counts(accession: str) -> dict[str, Any]:
    """Total and experimental GO annotation counts for a UniProt accession (QuickGO REST)."""
    base = f"https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB:{accession}&limit=200"
    first = _get_json(base)
    results = list(first["results"])
    for page in range(2, first["pageInfo"]["total"] + 1):
        results += _get_json(f"{base}&page={page}")["results"]
    exp = [r for r in results if r["goEvidence"] in EXPERIMENTAL]
    return {
        "go_annotations": len(results),
        "experimental": len(exp),
        "experimental_assigned_by": sorted({r["assignedBy"] for r in exp}),
    }


def homeologs(
    summary: dict[str, Any], rows: list[tuple[str, ...]]
) -> list[dict[str, Any]]:
    """For each reviewed X. laevis gene, describe both homeologs' UniProt entries and GO counts."""
    symbol_to_id: dict[str, str] = {}
    for r in rows:
        if r[0] == "Xenbase":
            symbol_to_id.setdefault(r[2], r[1])
    out = []
    for g in summary["genes"]:
        if g["organism"] != "XENLA" or not g["xenbase_symbol"]:
            continue
        sister = sister_symbol(g["xenbase_symbol"])
        sister_id = symbol_to_id.get(sister) if sister else None
        sister_entries = uniprot_entries_for_xenbase(sister_id) if sister_id else []
        for e in sister_entries:
            e.update(go_counts(e["uniprot"]))
        out.append(
            {
                "folder": g["folder"],
                "reviewed": {
                    "xenbase_symbol": g["xenbase_symbol"],
                    "xenbase_id": g["xenbase_id"],
                    "uniprot": g["uniprot"],
                    **go_counts(g["uniprot"]),
                },
                "sister": {
                    "xenbase_symbol": sister,
                    "xenbase_id": sister_id,
                    "note": None
                    if sister_id
                    else "no gene with this symbol in the Xenbase GAF",
                    "uniprot_entries": sister_entries,
                },
            }
        )
    return out


def main() -> None:
    """Command-line entry point."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument(
        "--out", type=Path, required=True, help="YAML summary of the reviews"
    )
    ap.add_argument(
        "--gaf", type=Path, help="Xenbase GAF from the GO release (.gaf or .gaf.gz)"
    )
    ap.add_argument(
        "--gaf-checks-out", type=Path, help="YAML of GAF checks (needs --gaf)"
    )
    ap.add_argument(
        "--homeologs-out",
        type=Path,
        help="YAML of homeolog pairs (needs --gaf; network)",
    )
    args = ap.parse_args()
    summary = summarize(REPO)
    args.out.write_text(yaml.safe_dump(summary, sort_keys=False, width=100))
    if (args.gaf_checks_out or args.homeologs_out) and not args.gaf:
        ap.error("--gaf-checks-out and --homeologs-out need --gaf")
    if args.gaf:
        rows = read_gaf(args.gaf)
        if args.gaf_checks_out:
            checks = {"gaf_date": gaf_date(args.gaf), **gaf_checks(rows)}
            args.gaf_checks_out.write_text(
                yaml.safe_dump(checks, sort_keys=False, width=100)
            )
        if args.homeologs_out:
            args.homeologs_out.write_text(
                yaml.safe_dump(homeologs(summary, rows), sort_keys=False, width=100)
            )


if __name__ == "__main__":
    main()
