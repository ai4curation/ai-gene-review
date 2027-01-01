#!/usr/bin/env python3
"""Ask whether Pseudomonas putida KT2440 can make tetrahydrobiopterin de novo.

The question this answers is the one the GO:0006729 (tetrahydrobiopterin
biosynthetic process) row on phhB rests on: does this organism encode the
pathway at all? De novo BH4 needs three committed activities downstream of
GTP:

    GTP --folE--> 7,8-dihydroneopterin triphosphate
        --PTPS (EC 4.2.3.12)--> 6-pyruvoyl-tetrahydropterin
        --sepiapterin reductase (EC 1.1.1.153)--> BH4

while the tetrahydromonapterin (MH4) route that Pseudomonas/E. coli
phenylalanine hydroxylase systems are reported to use branches off the same
dihydroneopterin triphosphate through folX (epimerase) and folM
(dihydromonapterin reductase).

The scan queries the UniProt REST API for the KT2440 reference proteome
(UP000000556) by EC number, by gene name and by the Pfam signature of the
PTPS fold, and reports which enzymes are present. No result is hardcoded;
an empty hit list is reported as an empty hit list.

Usage:
    python3 pterin_pathway_scan.py            # writes results.tsv, prints summary
"""

from __future__ import annotations

import csv
import json
import sys
import urllib.parse
import urllib.request
from dataclasses import dataclass, field

PROTEOME = "UP000000556"  # Pseudomonas putida KT2440 reference proteome
API = "https://rest.uniprot.org/uniprotkb/search"
FIELDS = "accession,protein_name,gene_names,ec,reviewed"


@dataclass
class Probe:
    """One query against the proteome, with what its presence/absence means."""

    label: str
    query: str
    role: str
    hits: list[dict] = field(default_factory=list)
    error: str | None = None


PROBES = [
    Probe(
        "GTP cyclohydrolase I (folE, EC 3.5.4.16)",
        "ec:3.5.4.16",
        "shared first step; feeds folate, queuosine, BH4 and MH4 alike",
    ),
    Probe(
        "6-pyruvoyl-tetrahydropterin synthase (PTPS, EC 4.2.3.12)",
        "ec:4.2.3.12",
        "COMMITTED de novo BH4 step",
    ),
    Probe(
        "sepiapterin reductase (EC 1.1.1.153)",
        "ec:1.1.1.153",
        "COMMITTED de novo BH4 step",
    ),
    Probe(
        "PTPS-fold proteins (Pfam PF01242)",
        "xref:pfam-PF01242",
        "the fold PTPS shares with the queuosine enzyme QueD; distinguishes "
        "'has the fold' from 'has the BH4 activity'",
    ),
    Probe(
        "dihydroneopterin triphosphate epimerase (folX, EC 5.1.99.8)",
        'ec:"5.1.99.8"',
        "first step of the MH4 branch",
    ),
    Probe(
        "folX by gene name",
        "gene:folX",
        "first step of the MH4 branch (name-based check)",
    ),
    Probe(
        "dihydromonapterin reductase (folM)",
        "gene:folM",
        "reduces dihydromonapterin to MH4",
    ),
    Probe(
        "sepiapterin reductase by name",
        "sepiapterin",
        "free-text check that the EC query did not miss an unnamed homolog",
    ),
]


def fetch(query: str) -> list[dict]:
    url = (
        f"{API}?query={urllib.parse.quote(f'proteome:{PROTEOME} AND {query}')}"
        f"&fields={FIELDS}&format=json&size=50"
    )
    with urllib.request.urlopen(url, timeout=60) as response:
        payload = json.load(response)
    rows = []
    for entry in payload.get("results", []):
        genes = ";".join(
            g.get("geneName", {}).get("value", "")
            for g in entry.get("genes", [])
            if g.get("geneName")
        )
        ordered = ";".join(
            ol.get("value", "")
            for g in entry.get("genes", [])
            for ol in g.get("orderedLocusNames", [])
        )
        desc = entry.get("proteinDescription", {})
        recommended = desc.get("recommendedName") or (
            desc.get("submissionNames") or [{}]
        )[0]
        rows.append(
            {
                "accession": entry.get("primaryAccession", ""),
                "protein_name": recommended.get("fullName", {}).get("value", ""),
                "gene": genes,
                "locus": ordered,
                "ec": ";".join(
                    e.get("value", "") for e in recommended.get("ecNumbers", [])
                ),
                "reviewed": str(entry.get("entryType", "")),
            }
        )
    return rows


def main() -> int:
    for probe in PROBES:
        try:
            probe.hits = fetch(probe.query)
        except Exception as exc:  # network or API failure must not be silent
            probe.error = f"{type(exc).__name__}: {exc}"

    with open("results.tsv", "w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(
            ["probe", "query", "accession", "protein_name", "gene", "locus", "ec", "reviewed"]
        )
        for probe in PROBES:
            if probe.error:
                writer.writerow([probe.label, probe.query, f"ERROR {probe.error}", "", "", "", "", ""])
            elif not probe.hits:
                writer.writerow([probe.label, probe.query, "NO HITS", "", "", "", "", ""])
            for hit in probe.hits:
                writer.writerow(
                    [
                        probe.label,
                        probe.query,
                        hit["accession"],
                        hit["protein_name"],
                        hit["gene"],
                        hit["locus"],
                        hit["ec"],
                        hit["reviewed"],
                    ]
                )

    print(f"UniProt proteome {PROTEOME} (Pseudomonas putida KT2440)\n")
    failures = 0
    for probe in PROBES:
        if probe.error:
            failures += 1
            print(f"[ERROR] {probe.label}: {probe.error}")
            continue
        verdict = f"{len(probe.hits)} hit(s)" if probe.hits else "ABSENT"
        print(f"[{verdict:>10}] {probe.label}")
        print(f"             role: {probe.role}")
        for hit in probe.hits:
            print(
                f"             - {hit['accession']} {hit['locus']} "
                f"{hit['gene']} :: {hit['protein_name']} [{hit['ec']}]"
            )
    if failures:
        print(f"\n{failures} probe(s) failed; results are incomplete.", file=sys.stderr)
        return 1
    print("\nWrote results.tsv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
