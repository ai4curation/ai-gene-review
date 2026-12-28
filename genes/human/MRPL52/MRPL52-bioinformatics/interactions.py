"""Retrieve the deposited mL38–mL52 cross-link, BioPlex edges and IntAct records."""

import csv
import hashlib
from io import StringIO
from pathlib import PureWindowsPath

import requests

PAIR = {"Q96DV4", "Q86TS9"}
session = requests.Session()


def get(url):
    response = session.get(url, timeout=90)
    response.raise_for_status()
    return response


def table_one(dataset, rows):
    matches = list(rows)
    if len(matches) != 1:
        raise ValueError(f"{dataset} returned {len(matches)} matches")
    return matches[0]


def spectrum():
    name = "Fasci_et_al_U2OS_NucXL_Sol_MS2scans.txt"
    url = "https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/07/PXD007513/" + name
    data = get(url).content
    print("PRIDE file", "PXD007513", name, hashlib.sha256(data).hexdigest(), sep="\t")
    rows = csv.DictReader(StringIO(data.decode("utf-16")), delimiter="\t")
    number, hit = table_one(name, (
        (i, row) for i, row in enumerate(rows, 2)
        if row["Scan number"] == "18087"
        and PureWindowsPath(row["Raw file"]).name == "F1_Agilent5_20160429_DF_Solbis30.raw"
        and row["Decoy"] == "FALSE"
        and "Q96DV4" in row["Gene names A"].split(";")
        and "Q86TS9" in row["Gene names B"].split(";")
    ))
    print("PRIDE spectrum", "PXD007513", name, number, PureWindowsPath(hit["Raw file"]).name,
          hit["Scan number"], hit["Crosslinker"], hit["Sequences"], hit["Score"], sep="\t")
    for side, accession in (("A", "Q96DV4"), ("B", "Q86TS9")):
        peptide = hit["Sequence " + side]
        index = int(hit["Peptide Position " + side])
        assert peptide[index] == "K"
        accessions = hit["Gene names " + side].split(";")
        offsets = hit["Protein Positions " + side].split(";")
        for acc, offset in zip(accessions, offsets, strict=True):
            seq = "".join(get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta").text.splitlines()[1:])
            start = seq.index(peptide)
            assert seq.count(peptide) == 1 and start + index == int(offset), (acc, peptide, offset)
            print("Peptide mapping", side, acc, peptide, start + 1, "K" + str(start + index + 1), sep="\t")
        assert accession in accessions


def bioplex():
    for cell, filename in (("293T", "BioPlex_293T_Network_10K_Dec_2019.tsv"),
                           ("HCT116", "BioPlex_HCT116_Network_5.5K_Dec_2019.tsv")):
        response = get("https://bioplex.hms.harvard.edu/data/" + filename)
        reader = csv.DictReader(StringIO(response.text), delimiter="\t")
        number, hit = table_one(filename, (
            (i, row) for i, row in enumerate(reader, 2) if {row["UniprotA"], row["UniprotB"]} == PAIR
        ))
        print("BioPlex", cell, filename, number, hit["UniprotA"], hit["UniprotB"],
              hit["SymbolA"], hit["SymbolB"], hit["pInt"], sep="\t")


def intact():
    url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
    pmids = {"30021884", "33961781"}
    seen, hits, page = 0, set(), 0
    while True:
        response = session.post(url, params={"query": "Q86TS9", "pageSize": 175, "page": page, "draw": 1}, timeout=60)
        response.raise_for_status()
        result = response.json()
        records = result["data"]
        for record in records:
            pmid = str(record["publicationPubmedIdentifier"])
            pair = record["uniqueIdA"], record["uniqueIdB"]
            if set(pair) == PAIR and pmid in pmids and not record["negative"]:
                hits.add((pmid, *pair, record["detectionMethod"], record["expansionMethod"] or "none",
                          str(record["taxIdA"]), str(record["taxIdB"]), record["ac"]))
        seen += len(records)
        if seen >= result["recordsFiltered"]:
            break
        if not records:
            raise ValueError("Empty IntAct page before the end of the result set")
        page += 1
    if {r[0] for r in hits} != pmids:
        raise ValueError("An expected publication has no IntAct record for this pair")
    for row in sorted(hits):
        print("IntAct", *row, sep="\t")


if __name__ == "__main__":
    spectrum()
    bioplex()
    intact()
