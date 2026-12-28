"""Extract the GPANK1 evidence tables from IntAct MITAB and Human Protein Atlas XML.

See GPANK1-notes.md for the source URLs and the checksums of the reviewed inputs.
Run with the two downloaded files as arguments, in MITAB then XML order.
"""

import argparse
import csv
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
INTACT = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier%3AO95872?format=tab25"
HPA = "https://www.proteinatlas.org/ENSG00000204438.xml"


def interaction_rows(mitab):
    with (HERE / "GPANK1-goa.tsv").open() as goa:
        queries = {
            ("uniprotkb:" + row["WITH/FROM"].removeprefix("UniProtKB:"), "pubmed:" + row["REFERENCE"].removeprefix("PMID:"))
            for row in csv.DictReader(goa, delimiter="\t")
            if row["GO TERM"] == "GO:0005515"
        }

    observations = {}
    for line in mitab.read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        for target, partner in (fields[:2], fields[1::-1]):
            if target != "uniprotkb:O95872":
                continue
            for reference in fields[8].split("|"):
                key = (partner, reference)
                if key in queries:
                    observations.setdefault(key, []).append(fields)

    selected = set()
    for matches in observations.values():
        best = min(matches, key=lambda row: ("validated two hybrid" not in row[6], row[6], row[13]))
        selected.add("\t".join(best[i] for i in (0, 1, 6, 8, 13)))
    return sorted(selected)


def location_rows(xml):
    rows = []
    for antibody in ET.parse(xml).findall(".//antibody[@id]"):
        for assay in antibody.findall("./cellExpression[@technology='ICC/IF']/subAssay"):
            grade = assay.findtext("verification")
            for data in assay.findall("data"):
                for loc in data.findall("location"):
                    rows.append("\t".join((antibody.attrib["id"], grade, data.findtext("cellLine"),
                                           loc.text, loc.attrib["GOId"])))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mitab", type=Path)
    parser.add_argument("xml", type=Path)
    args = parser.parse_args()
    interactions = interaction_rows(args.mitab)
    locations = location_rows(args.xml)
    if not interactions or not locations:
        parser.error("Both sources must contain GPANK1 observations.")
    (HERE / "GPANK1-IntAct.tsv").write_text("\n".join([
        f"# {INTACT} ; selected observed interactions, MITAB columns 1, 2, 7, 9, 14",
        "interactor_A\tinteractor_B\tassay\tpublication\tinteraction_id", *interactions, "",
    ]))
    (HERE / "GPANK1-HPA.tsv").write_text("\n".join([
        f"# Human Protein Atlas source {HPA}", "antibody\treliability\tcell_line\tlocation\tGO_id",
        *locations, "",
    ]))


if __name__ == "__main__":
    main()
