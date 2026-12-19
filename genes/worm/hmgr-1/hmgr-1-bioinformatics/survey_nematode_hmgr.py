#!/usr/bin/env python3
"""Survey nematode members of PANTHER PTHR10572 for the HMG-CoA reductase membrane region.

The question this answers: is the short, anchor-less architecture of C. elegans
HMGR-1 (550 aa, no transmembrane segment) a property of the C. elegans gene model
alone, or of a whole nematode clade? If many independently sequenced nematode
genomes give the same architecture, a truncated gene model is not the explanation.

The script asks UniProt's REST API for every nematode (NCBI taxon 6231) protein
cross-referenced to PTHR10572, and prints length and declared transmembrane
segments per entry, grouped by class. It needs network access; everything else in
this folder works offline.

Caveats: UniProt TRANSMEM features on unreviewed entries are predictions (Phobius,
or positions carried by the RuleBase rule), so counts are not experimental
topology. The absence of a feature is weaker evidence than its presence. Entry
sets change between UniProt releases, so re-running will not reproduce the table
in RESULTS.md verbatim.

Usage:  python3 survey_nematode_hmgr.py
"""

from __future__ import annotations

import json
import sys
import urllib.parse
import urllib.request

URL = "https://rest.uniprot.org/uniprotkb/search"
QUERY = "(taxonomy_id:6231) AND (xref:panther-PTHR10572)"
FIELDS = "accession,organism_name,length,ft_transmem,lineage"
# Enoplea (Trichinella and relatives) versus Chromadorea (Caenorhabditis, the
# strongylids, the filarial worms and the plant-parasitic nematodes).
ENOPLEA_MARKERS = ("Trichinella", "Trichuris", "Enoplea", "Dorylaimia")


def fetch(size: int = 200) -> list[dict]:
    params = urllib.parse.urlencode(
        {"query": QUERY, "fields": FIELDS, "format": "json", "size": str(size)}
    )
    req = urllib.request.Request(
        f"{URL}?{params}", headers={"User-Agent": "ai-gene-review-analysis/1.0"}
    )
    with urllib.request.urlopen(req, timeout=120) as fh:
        return json.load(fh).get("results", [])


def transmem_count(entry: dict) -> int:
    return sum(1 for f in entry.get("features", []) if f.get("type") == "Transmembrane")


def clade(entry: dict) -> str:
    lineage = " ".join(entry.get("organism", {}).get("lineage", []) or [])
    name = entry.get("organism", {}).get("scientificName", "")
    blob = f"{lineage} {name}"
    return "Enoplea" if any(m in blob for m in ENOPLEA_MARKERS) else "Chromadorea/other"


def main() -> int:
    try:
        entries = fetch()
    except Exception as exc:  # pragma: no cover - network failure path
        print(f"UniProt query failed: {exc}", file=sys.stderr)
        return 1
    if not entries:
        print("UniProt returned no entries for the query; nothing to report.")
        return 0

    groups: dict[str, list[tuple[str, str, int, int]]] = {}
    for e in entries:
        row = (
            e.get("primaryAccession", ""),
            e.get("organism", {}).get("scientificName", ""),
            int(e.get("sequence", {}).get("length", 0)),
            transmem_count(e),
        )
        groups.setdefault(clade(e), []).append(row)

    print(f"query: {QUERY}")
    print(f"entries returned: {len(entries)}")
    for name in sorted(groups):
        rows = sorted(groups[name], key=lambda r: (r[1], r[0]))
        with_tm = [r for r in rows if r[3] > 0]
        lengths = [r[2] for r in rows]
        print()
        print(f"== {name}: {len(rows)} entries, "
              f"{len(with_tm)} with at least one TRANSMEM feature, "
              f"length {min(lengths)}-{max(lengths)} aa")
        for acc, org, length, tm in rows:
            print(f"   {acc:<12}{length:>6} aa  TRANSMEM x{tm}  {org}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
