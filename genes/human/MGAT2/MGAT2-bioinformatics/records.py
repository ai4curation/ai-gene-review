"""Extract the source mappings, HPA observations and Reactome records cited for MGAT2."""

import csv
from pathlib import Path
from xml.etree import ElementTree

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

SESSION = requests.Session()
SESSION.mount(
    "https://",
    HTTPAdapter(
        max_retries=Retry(
            total=3, backoff_factor=1, status_forcelist=(429, 502, 503, 504)
        )
    ),
)
MAPPINGS = {
    "interpro2go": "InterPro:IPR007754",
    "ec2go": "EC:2.4.1.143",
    "rhea2go": "RHEA:12941",
    "uniprotkb_sl2go": "UniProtKB-SubCell:SL-0134",
}
REACTOME = "https://reactome.org/ContentService/data/query/"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/"


def get(url):
    response = SESSION.get(url, timeout=40)
    response.raise_for_status()
    return response


def mapping_records():
    for table, prefix in MAPPINGS.items():
        url = "https://current.geneontology.org/ontology/external2go/" + table
        for line in get(url).text.splitlines():
            if line.startswith(prefix + " "):
                yield table, line, url


def location_records():
    url = "https://www.proteinatlas.org/ENSG00000168282.xml"
    entry = ElementTree.fromstring(get(url).content).find("entry")
    assay = entry.find("cellExpression[@technology='ICC/IF']")
    yield (
        "HPA ICC/IF",
        f"{assay.findtext('summary')} Gene-level reliability: {assay.findtext('verification')}.",
        url,
    )
    for antibody in entry.findall("antibody"):
        for observation in antibody.findall('cellExpression/subAssay[@subtype="human cell lines"]/data'):
            for location in observation.findall(".//location"):
                yield (
                    antibody.get("id"),
                    f"{observation.findtext('cellLine')} | {location.text}",
                    url,
                )


def reactome_records():
    for event in ("R-HSA-975829", "R-HSA-4793955", "R-HSA-9694656"):
        url = REACTOME + event
        record = get(url).json()
        yield event, record["schemaClass"] + " | " + record["displayName"], url
        for catalyst in record.get("catalystActivity", []):
            if "MGAT2" in catalyst["displayName"]:
                yield (
                    event,
                    f"Catalyst {catalyst['dbId']} | {catalyst['displayName']}",
                    url,
                )
    pathway = "R-HSA-9694548"
    url = REACTOME + pathway
    for event in get(url).json().get("hasEvent", []):
        if event.get("stId") == "R-HSA-9694656":
            yield pathway, f"hasEvent {event['stId']} | {event['displayName']}", url


def ontology_records():
    for term in ("GO:0016258", "GO:0006491", "GO:0006487", "GO:0008455"):
        url = QUICKGO + term
        info = get(url).json()["results"][0]
        yield term, info["name"] + " | " + info["definition"]["text"], url
    for term in ("GO:0016258", "GO:0006491"):
        url = QUICKGO + term + "/ancestors?relations=is_a,part_of"
        ancestors = get(url).json()["results"][0]["ancestors"]
        yield term, "is_a/part_of ancestors | " + ", ".join(sorted(ancestors)), url


if __name__ == "__main__":
    destination = Path(__file__).with_name("records.tsv")
    with destination.open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "url"))
        for rows in (
            mapping_records(),
            location_records(),
            reactome_records(),
            ontology_records(),
        ):
            writer.writerows(rows)
