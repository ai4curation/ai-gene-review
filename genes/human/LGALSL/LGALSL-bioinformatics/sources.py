"""Print the InterPro2GO mapping and IntAct experiments from IMEx behind human LGALSL rows.

Run from any directory with Python 3. The adjacent LGALSL-goa.tsv identifies the
five imported interaction claims; HPA supplies antibody and cell-line evidence. --goa may point to another copy of that file.
"""
import argparse
import csv
import io
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ACCESSION = "Q3ZCW2"
INTERPRO2GO = "https://current.geneontology.org/ontology/external2go/interpro2go"
INTACT = "https://www.ebi.ac.uk/Tools/webservices/psicquic/imex/webservices/current/search/query/identifier:" + ACCESSION


def fetch(url):
    request = Request(url, headers={"User-Agent": "ai-gene-review/LGALSL"})
    with urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8")


def intact_experiments(expected):
    records = {pair: set() for pair in expected}
    for offset in range(0, 10000, 200):
        query = urlencode({"format": "tab27", "firstResult": offset, "maxResults": 200})
        rows = list(csv.reader(io.StringIO(fetch(f"{INTACT}?{query}")), delimiter="\t", quoting=csv.QUOTE_NONE))
        for row in rows:
            ids = row[:2]
            if f"uniprotkb:{ACCESSION}" not in ids or not all("taxid:9606(" in v for v in row[9:11]):
                continue
            partner = ids[1 - ids.index(f"uniprotkb:{ACCESSION}")].removeprefix("uniprotkb:")
            for reference in row[8].split("|"):
                pair = (partner, reference.removeprefix("pubmed:"))
                if not reference.startswith("pubmed:") or pair not in records:
                    continue
                method = re.fullmatch(r'psi-mi:"(MI:\d+)"\((.+)\)', row[6])
                record = next(v for v in row[13].split("|") if v.startswith("intact:"))
                records[pair].add(f"{record} {method[1]} {method[2]}")
        if len(rows) < 200:
            break
    else:
        raise RuntimeError("IntAct pagination limit reached")
    for pair, matches in records.items():
        if not matches:
            raise ValueError(f"Missing human IntAct experiment for {pair}")
    return records


def atlas_observations():
    root = ET.fromstring(fetch("https://www.proteinatlas.org/ENSG00000119862.xml"))
    entry = root.find("entry")
    assay = entry.find("cellExpression")
    yield f"LGALSL | HPA release {entry.get('version')} | {assay.findtext('summary')} | reliability: {assay.findtext('verification')}"
    for antibody in entry.findall("antibody"):
        for assay in antibody.findall("cellExpression"):
            for src in assay.findall("subAssay/data"):
                line = src.findtext("cellLine")
                for loc in src.findall("location"):
                    yield f"{antibody.get('id')} | {line} | {loc.get('GOId')} {loc.text} | {assay.findtext('subAssay/verification')}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--goa", type=Path, default=Path(__file__).resolve().parents[1] / "LGALSL-goa.tsv")
    args = parser.parse_args()
    with args.goa.open() as stream:
        pairs = {(r["WITH/FROM"].removeprefix("UniProtKB:"), r["REFERENCE"].removeprefix("PMID:"))
                 for r in csv.DictReader(stream, delimiter="\t")
                 if r["GENE PRODUCT ID"] == ACCESSION and r["GO TERM"] == "GO:0005515" and r["GO EVIDENCE CODE"] == "IPI"}
    experiments = intact_experiments(pairs)
    mapping, = [s for s in fetch(INTERPRO2GO).splitlines() if s.startswith("InterPro:IPR001079 ") and s.endswith("GO:0030246")]
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["source", "observation"])
    writer.writerow(["InterPro2GO", mapping])
    for observation in atlas_observations():
        writer.writerow(["Human Protein Atlas", observation])
    for (partner, pmid), matches in sorted(experiments.items(), key=lambda item: (item[0][1], item[0][0])):
        obs = f"UniProtKB:{ACCESSION} | UniProtKB:{partner} | PMID:{pmid} | " + " | ".join(sorted(matches))
        writer.writerow(["IntAct", obs])


if __name__ == "__main__":
    main()
