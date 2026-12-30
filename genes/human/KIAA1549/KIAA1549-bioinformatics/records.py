"""Extract the records used to review KIAA1549 and KIAA1549L annotations."""
import csv
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
REACTOME = "https://reactome.org/ContentService/data/"
EVENTS = ("6802927", "6802932", "6802933", "6802934", "6802935")


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


def localization_records():
    url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
    for line in get(url).text.splitlines():
        if line.startswith(("UniProtKB-SubCell:SL-0066 ", "UniProtKB-SubCell:SL-0162 ")):
            yield "UniProtKB to GO", url, line

    for gene, ensembl in (("KIAA1549", "ENSG00000122778"), ("KIAA1549L", "ENSG00000110427")):
        url = f"https://www.proteinatlas.org/{ensembl}.xml"
        entry = ET.fromstring(get(url).content).find("entry")
        assert entry.findtext("name") == gene
        expression = entry.find("cellExpression")
        if expression is None:
            yield "HPA", url, f"{gene} | no gene-level cellExpression record"
            continue
        summary = expression.findtext("summary")
        reliability = expression.findtext("verification")
        yield "HPA", url, f"{gene} | ICC/IF | gene reliability {reliability} | {summary}"
        for antibody in entry.findall("antibody"):
            for assay in antibody.findall("cellExpression/subAssay"):
                grade = assay.findtext("verification")
                for data in assay.findall("data"):
                    line = data.findtext("cellLine")
                    sites = ", ".join(loc.text for loc in data.findall("location"))
                    yield "HPA", url, f"{gene} | {antibody.get('id')} | {line} | {sites} | antibody validation {grade}"


def complex_records():
    query = "identifier:Q9HCM3%20AND%20identifier:Q13936"
    url = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/" + query + "?format=tab25"
    for line in get(url).text.splitlines():
        fields = line.split("\t")
        if len(fields) >= 15 and {fields[0], fields[1]} == {"uniprotkb:Q9HCM3", "uniprotkb:Q13936"}:
            yield "IntAct", url, " | ".join(fields[col] for col in (0, 1, 6, 8, 9, 10, 11, 13))

    for event in EVENTS:
        ident = "R-HSA-" + event
        url = REACTOME + "participants/" + ident
        for participant in get(url).json():
            if any(ref.get("identifier") == "Q9HCM3" for ref in participant.get("refEntities", [])):
                yield "Reactome participant", url, f"{ident} | {participant['peDbId']} | {participant['displayName']} | Q9HCM3"
    for identifier in ("6802720", "6802698"):
        url = REACTOME + "query/" + identifier
        data = get(url).json()
        for member in data["hasMember"]:
            if "KIAA1549" in member["displayName"]:
                yield "Reactome member", url, f"{data['displayName']} | {member['dbId']} | {member['displayName']}"


if __name__ == "__main__":
    records = [*localization_records(), *complex_records()]
    with (HERE / "records.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "url", "record"))
        writer.writerows(records)
