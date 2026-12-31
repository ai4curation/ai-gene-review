"""Read the source records for MALSU1 and the organelle assignments on its PAINT tree."""
import argparse
import csv
from functools import lru_cache
import io
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import requests


def get(url, **params):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=40)
    response.raise_for_status()
    return response.json()


def subcell(out):
    url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
    response = requests.get(url, timeout=40)
    response.raise_for_status()
    match, = (s for s in response.text.splitlines() if s.startswith("UniProtKB-SubCell:SL-0170 ")
              and s.endswith(" ; GO:0005759"))
    print(match, file=out)


def intact(writer):
    with (Path(__file__).resolve().parents[1] / "MALSU1-goa.tsv").open() as stream:
        targets = {(r["REFERENCE"].removeprefix("PMID:"), r["WITH/FROM"].removeprefix("UniProtKB:"))
                   for r in csv.DictReader(stream, delimiter="\t")
                   if r["GO TERM"] == "GO:0005515" and r["REFERENCE"] in
                   ("PMID:25416956", "PMID:32296183", "PMID:32814053")}
    page = 0
    hits = set()
    while True:
        response = requests.post("https://www.ebi.ac.uk/intact/ws/interaction/list",
                                 params={"query":"Q96EH3","page":page,"pageSize":200,"draw":1}, timeout=45)
        response.raise_for_status()
        result = response.json()
        for record in result["data"]:
            if record["negative"] or any(str(record["taxId"+s]) != "9606" for s in ("A","B")):
                continue
            a, b = record["uniqueIdA"], record["uniqueIdB"]
            partner = b if a == "Q96EH3" else a if b == "Q96EH3" else None
            pair = (str(record["publicationPubmedIdentifier"]), partner)
            if pair in targets:
                hits.add((*pair, a, b, record["detectionMethod"], record["expansionMethod"] or "none", record["ac"]))
        page += 1
        if page * 200 >= result["recordsFiltered"]:
            break
        if not result["data"]:
            raise ValueError("Incomplete IntAct results")
    if {r[:2] for r in hits} != targets:
        raise ValueError("Missing GOA interaction in IntAct")
    writer.writerow(["PMID","GO partner","human participant A","human participant B","assay","complex expansion","IntAct identifier"])
    writer.writerows(sorted(hits))


def mitocop(writer):
    url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    with ZipFile(io.BytesIO(response.content)) as z:
        strings = ["".join(s.itertext()) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        row = ET.fromstring(z.read("xl/worksheets/sheet2.xml")).find(".//{*}row[@r='546']")
        fields = {}
        for cell in row:
            val = cell.findtext("{*}v")
            if val is not None:
                fields[cell.get("r")] = strings[int(val)] if cell.get("t") == "s" else val
    if fields["E546"] != "Q96EH3":
        raise ValueError("Unexpected protein at worksheet 2 row 546")
    writer.writerow(["PMID:34800366","MitoCoP Table S1, mmc2.xlsx, sheet2 row 546","MALSU1 (Q96EH3)",
                     f"protein group {fields['A546']} | group accessions | majority | leading",
                     " | ".join(fields[k] for k in ("C546","D546","E546"))])


@lru_cache(maxsize=None)
def entity(stid):
    return get("https://reactome.org/ContentService/data/query/" + stid)


def participants(writer):
    # Trace one named physical-entity path from each event to the matrix participant.
    paths = {"R-HSA-9937374": ["R-HSA-9937377", "R-HSA-9937409", "R-HSA-9937367"],
             "R-HSA-9937403": ["R-HSA-9937397", "R-HSA-9937367"],
             "R-HSA-9937412": ["R-HSA-9937367"]}
    for event, path in paths.items():
        parent = entity(event)
        for target in [*path, "R-HSA-9937395"]:
            children = [x for key in ("input", "output", "hasComponent", "hasMember") for x in parent.get(key, [])]
            if not any(x.get("stId") == target for x in children):
                raise ValueError(f"Missing {target} in {parent['stId']}")
            parent = entity(target)
        module = entity(path[-1])
        ref = parent["referenceEntity"]
        writer.writerow(["Reactome", event, module["stId"]+" "+module["displayName"],
                         parent["stId"]+" "+parent["displayName"], ref["identifier"]+" "+ref["displayName"]])


def records(writer):
    mitocop(writer)
    atlas = get("https://www.proteinatlas.org/ENSG00000156928.json")
    for key in ("Subcellular main location", "Reliability (IF)"):
        val = atlas[key]
        writer.writerow(["Human Protein Atlas", atlas["Ensembl"], atlas["Gene"], key,
                         ", ".join(val) if isinstance(val,list) else val])
    participants(writer)
    for acc, term, pmid in [("P0AAT6","GO:0005829","18304323"),("Q9LDY9","GO:0009507","18431481"),
                            ("Q9CAF9","GO:0005739","21908688")]:
        result = get("https://www.ebi.ac.uk/QuickGO/services/annotation/search", geneProductId=acc,
                     goId=term, goUsage="exact", limit=200)
        rows = {(r["geneProductId"], r["goId"], r["goEvidence"], r["reference"]) for r in result["results"]
                if r["reference"] == "PMID:"+pmid}
        if len(result["results"]) != result["numberOfHits"] or not rows:
            raise ValueError(f"Missing donor evidence for {acc}")
        for r in sorted(rows):
            writer.writerow(["QuickGO", *r])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", choices=("records","intact","subcell"))
    dataset = parser.parse_args().dataset
    if dataset == "subcell":
        subcell(sys.stdout)
    else:
        (records if dataset == "records" else intact)(csv.writer(sys.stdout, delimiter="\t", lineterminator="\n"))
