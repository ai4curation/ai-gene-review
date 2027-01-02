"""List every GO:0160233 row and count SE14 repeats in each annotated protein.

PMID:39567688 (retracted) assigned valine binding to the SE14 repeat of human HDAC6.
This asks which proteins that received the term by transfer have that repeat at all.

Reads QuickGO (annotations), UniProt (sequences) and NCBI Taxonomy (primate or not).
Human HDAC6 (Q9UBN7), which UniProt annotates with seven repeats, is the positive control.

Run from the repository root:
    python issues/go-annotation/6749/analysis/valine_sensor_rows.py
"""

import csv
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

import requests

QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
UNIPROT = "https://rest.uniprot.org/uniprotkb/accessions"
TAXONOMY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
OUT = Path(__file__).with_suffix(".tsv")

# UniProt consensus X-L-X-Q-T-X-S-E-X-A-X-G-G-A. A window counts as a repeat when at
# least 7 of its 9 fixed positions match, so that diverged copies are not missed.
CONSENSUS = "xLxQTxSExAxGGA"
MIN_MATCHES = 7


def count_repeats(sequence: str) -> int:
    """Count non-overlapping SE14 windows.

    >>> count_repeats("ALAQTASEAALGGA" * 2)
    2
    >>> count_repeats("M" * 60)
    0
    """
    count = position = 0
    while position + len(CONSENSUS) <= len(sequence):
        window = sequence[position : position + len(CONSENSUS)]
        matches = sum(c == w for c, w in zip(CONSENSUS, window) if c != "x")
        if matches >= MIN_MATCHES:
            count += 1
            position += len(CONSENSUS)
        else:
            position += 1
    return count


def main() -> None:
    response = requests.get(
        QUICKGO,
        params={"goId": "GO:0160233", "goUsage": "exact", "limit": 200},
        headers={"Accept": "application/json"},
        timeout=40,
    )
    response.raise_for_status()
    rows = response.json()["results"]
    assert len(rows) == response.json()["numberOfHits"], "QuickGO result was paged"
    accessions = sorted({r["geneProductId"].split(":")[1].split("-")[0] for r in rows})

    fasta = requests.get(
        UNIPROT,
        params={"accessions": ",".join(accessions), "format": "fasta"},
        timeout=40,
    )
    fasta.raise_for_status()
    sequences = {
        entry.split("|")[1]: "".join(entry.split("\n")[1:])
        for entry in fasta.text.split(">")[1:]
    }

    taxa = sorted({str(r["taxonId"]) for r in rows})
    xml = requests.post(
        TAXONOMY, data={"db": "taxonomy", "id": ",".join(taxa)}, timeout=40
    )
    xml.raise_for_status()
    primates = set()
    names = {}
    for node in ElementTree.fromstring(xml.content).findall("Taxon"):
        taxon = node.findtext("TaxId")
        names[taxon] = node.findtext("ScientificName")
        if "Primates" in node.findtext("Lineage"):
            primates.add(taxon)
    assert set(names) == set(taxa), f"taxa not resolved: {set(taxa) - set(names)}"

    table = []
    for r in rows:
        accession = r["geneProductId"].split(":")[1].split("-")[0]
        taxon = str(r["taxonId"])
        sequence = sequences.get(accession)
        table.append(
            {
                "accession": accession,
                "species": names[taxon],
                "primate": "yes" if taxon in primates else "no",
                "evidence": r["goEvidence"],
                "reference": r["reference"],
                "assigned_by": r["assignedBy"],
                "length": len(sequence) if sequence else "not_found",
                "se14_repeats": count_repeats(sequence) if sequence else "not_found",
            }
        )
    table.sort(
        key=lambda t: (
            t["primate"] != "yes",
            t["species"],
            t["accession"],
            t["evidence"],
        )
    )
    with OUT.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, list(table[0]), delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(table)

    control = [t for t in table if t["accession"] == "Q9UBN7"]
    print("positive control Q9UBN7 repeats:", control[0]["se14_repeats"])
    print(
        "rows:", len(table), "by evidence:", dict(Counter(t["evidence"] for t in table))
    )
    proteins = {t["accession"]: t for t in table}.values()
    print("proteins:", len(proteins))
    for group in ("yes", "no"):
        counts = Counter(t["se14_repeats"] for t in proteins if t["primate"] == group)
        print(f"primate={group}: repeats -> proteins", sorted(counts.items(), key=str))


if __name__ == "__main__":
    main()
