"""Retrieve the protein, genomic and annotation-mapping records underlying the uL3 review."""

from io import StringIO

import requests
from Bio import Align, SeqIO


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def emit(*fields):
    print(*fields, sep="\t")


def main():
    accessions = ("P09001", "P31334", "P60438", "Q580R4", "Q9LRN8", "A0A078IC15",
                  "M4DXK8", "A0A2I3RJH0", "H2QND8", "A0A2I2YV34", "G3SD27",
                  "A0T0X2", "B8C6P6", "A8DVQ6", "A7SQV4")
    records = {}
    for acc in accessions:
        data = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
        records[acc] = data
        emit("UniProt", acc, data["organism"]["scientificName"], "length", data["sequence"]["length"])
        for ref in data["uniProtKBCrossReferences"]:
            if ref["database"] in ("FunFam", "InterPro", "SGD", "EMBL", "Ensembl"):
                ids = [p["value"] for p in ref.get("properties", []) if p["key"] in ("ProteinId", "GeneId")]
                emit("UniProt", acc, ref["database"], ref["id"], *ids)
    for accession in ("X06323", "EF067921", "DS478503"):
        flat = get(f"https://www.ebi.ac.uk/ena/browser/api/embl/{accession}").text
        record = SeqIO.read(StringIO(flat), "embl")
        emit("ENA", record.id, record.description, "bases", len(record.seq))
        for f in record.features:
            if f.type != "CDS":
                continue
            ids = f.qualifiers.get("protein_id", [])
            if accession == "EF067921" and "ABK20807.1" not in ids:
                continue
            emit("ENA CDS", record.id, *ids,
                 f"{int(f.location.start)+1}-{int(f.location.end)}",
                 f"strand {f.location.strand}", *f.qualifiers.get("gene", []))
            if accession == "X06323":
                seq = f.qualifiers["translation"][0]
                emit("ENA", record.id, *ids, "identical to complete P09001",
                     seq == records["P09001"]["sequence"]["value"], "length", len(seq))
    aligner = Align.PairwiseAligner(mode="local", match_score=2, mismatch_score=-1,
                                    open_gap_score=-5, extend_gap_score=-1)
    for a, b in (("A0A078IC15", "Q9LRN8"), ("M4DXK8", "Q9LRN8")):
        result = aligner.align(records[a]["sequence"]["value"], records[b]["sequence"]["value"])[0]
        emit("local alignment", a, b, "identities", result.counts().identities)
    signatures = ("IPR000597", "IPR019927")
    for signature in signatures:
        meta = get("https://www.ebi.ac.uk/interpro/api/entry/interpro/" + signature.lower()).json()["metadata"]
        emit("InterPro", signature, "name", meta["name"]["name"])
    for table in ("interpro2go", "uniprotkb_sl2go"):
        txt = get("https://current.geneontology.org/ontology/external2go/" + table).text
        for line in txt.splitlines():
            if line.startswith(tuple("InterPro:" + tag + " " for tag in signatures)
                               + ("UniProtKB-SubCell:SL-0173 ",)):
                print(line)
    # Report only positive condition sets satisfied by this entry.
    source = records["P09001"]
    cross = {ref["id"] for ref in source["uniProtKBCrossReferences"]}
    taxa = set(source["organism"]["lineage"])
    arba = get("https://rest.uniprot.org/arba/ARBA00028608.json").json()
    for condition_set in arba["mainRule"]["conditionSets"]:
        conditions = condition_set["conditions"]
        values = [(c["type"], [v["value"] for v in c["conditionValues"]]) for c in conditions]
        if not any(c["isNegative"] for c in conditions) and all(
            any(v in (taxa if kind == "taxon" else cross) for v in possibilities)
            for kind, possibilities in values
        ):
            emit("ARBA00028608", "P09001 satisfied conditions",
                 *[kind + "=" + "|".join(v) for kind, v in values])


if __name__ == "__main__":
    main()
