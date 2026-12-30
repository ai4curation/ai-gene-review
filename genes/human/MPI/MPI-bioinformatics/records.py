"""Report GO mappings, rule inputs, antibody localization and aligned zinc ligands for human MPI."""
import argparse
import csv
import hashlib
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree

from bs4 import BeautifulSoup
from openpyxl import load_workbook
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


DIRECTORY = Path(__file__).resolve().parent
UNIPROT = "https://rest.uniprot.org"
INTERPRO = {"IPR001250", "IPR016305", "IPR018050", "IPR046457"}
SESSION = requests.Session()
SESSION.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1,
                                                      status_forcelist=(429, 500, 502, 503, 504))))


def get(url):
    response = SESSION.get(url, timeout=45)
    response.raise_for_status()
    return response


def go_mappings():
    identifiers = {
        "interpro2go": {"InterPro:" + entry for entry in INTERPRO},
        "ec2go": {"EC:5.3.1.8"},
        "rhea2go": {"RHEA:12356"},
        "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0086"},
    }
    for name, wanted in identifiers.items():
        url = f"https://current.geneontology.org/ontology/external2go/{name}"
        lines = get(url).text.splitlines()
        matches = [line for line in lines if line.split(" ", 1)[0] in wanted]
        if {line.split(" ", 1)[0] for line in matches} != wanted:
            raise ValueError(f"Source identifiers have changed in {name}")
        for line in matches:
            yield name, url, line


def rule_inputs(human):
    xrefs = human["uniProtKBCrossReferences"]
    inputs = {
        label: {xref["id"] for xref in xrefs if xref["database"] == db}
        for label, db in [("FunFam id", "FunFam"), ("InterPro id", "InterPro")]
    }
    inputs["taxon"] = set(human["organism"]["lineage"] + [human["organism"]["scientificName"]])
    for rule in ["ARBA00028634", "ARBA00091480"]:
        url = f"{UNIPROT}/arba/{rule}.json"
        for index, group in enumerate(get(url).json()["mainRule"]["conditionSets"], 1):
            matched = []
            for criterion in group["conditions"]:
                if criterion["isNegative"]:
                    raise ValueError(f"Inspect the new negative condition in {rule}")
                kind = criterion["type"]
                hits = {v["value"] for v in criterion["conditionValues"]} & inputs[kind]
                if not hits:
                    break
                matched.append(kind + "=" + "|".join(sorted(hits)))
            else:
                yield rule, url, f"P34949 matches group {index}: " + " AND ".join(matched)


def hpa_locations():
    url = "https://www.proteinatlas.org/ENSG00000178802.xml"
    entry = ElementTree.fromstring(get(url).content).find("entry")
    if entry.findtext("name") != "MPI":
        raise ValueError("Unexpected HPA gene")
    icc = 'cellExpression[@technology="ICC/IF"]'
    yield "HPA", url, entry.find(icc).findtext("summary")
    yield "HPA", url, "Reliability (ICC/IF): " + entry.find(icc).findtext("verification")
    for antibody in entry.findall("antibody"):
        for data in antibody.findall(f"{icc}/subAssay/data"):
            locations = [x.text for x in data.findall("location") if x.text]
            if locations:
                yield "HPA", url, " | ".join([antibody.get("id"), data.findtext("cellLine"), *locations])


def obsolete_process():
    term = "GO:0061611"
    url = f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{term}"
    record = get(url).json()["results"][0]
    if not record["isObsolete"] or "GO:0019309" not in record["comment"]:
        raise ValueError("Recheck the replacement for GO:0061611")
    yield "QuickGO", url, record["comment"]


def human_zinc():
    url = "https://brenda.dsmz.de/literature.php?r=2828"
    page = BeautifulSoup(get(url).content, "html.parser")
    for row in page.select("tr"):
        fields = [cell.get_text(" ", strip=True) for cell in row.find_all("td", recursive=False)]
        if len(fields) >= 4 and fields[1] == "Zinc" and fields[3] == "Homo sapiens":
            yield "BRENDA literature 2828", url, " | ".join(fields[:4])
            return
    raise ValueError("Human zinc record missing from BRENDA")


def exosome_identification(workbook_path):
    url = ("http://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/505/S-EPMC3773505/Files/"
           "NIHMS502285-supplement-Supplemental_Table_2.xlsx")
    data = workbook_path.read_bytes() if workbook_path else get(url).content
    if hashlib.sha256(data).hexdigest() != "6c76b1cd34e709839d8353a5c1584118f0a0c99d8edbfaf361bd1f275f896a70":
        raise ValueError("The deposited workbook has changed")
    workbook = load_workbook(BytesIO(data), read_only=True, data_only=True)
    sheet = workbook["SI Table 2"]
    rows = enumerate(sheet.values, 1)
    _, header = next((i, row) for i, row in rows if row[0] == "Protein IDs")
    columns = [i for i, value in enumerate(header)
               if isinstance(value, str) and value.startswith("Unique peptides EPS Exo_")]
    if len(columns) != 4:
        raise ValueError("Recheck the four pooled sample headings")
    i, row = next((i, row) for i, row in rows if row[0] == "P34949")
    fields = [row[0], row[1], row[2], *(f"{header[c]}={row[c]}" for c in columns)]
    yield f"PMID:23533145 SI Table 2 row {i}", url, " | ".join(fields)
    workbook.close()


def zinc_sites(human, fungal):
    release = PantherRelease()
    family = "PTHR10309"
    tree = release.tree(family)
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    site_columns = []
    for record in (fungal, human):
        accession = record["primaryAccession"]
        node = tree.find_leaf("UniProtKB:" + accession)
        sequence = sequences[tree.nodes[node].long_id]
        if record["sequence"]["value"] != sequence:
            raise ValueError(f"Sequence differs from PANTHER for {accession}")
        mapping = embed_row(alignment[node], sequence)
        sites = {}
        for feature in record["features"]:
            if feature.get("ligand", {}).get("name") != "Zn(2+)":
                continue
            pos = feature["location"]["start"]["value"]
            col = column_of_position(mapping, pos)
            if col is None or not mapping[col][1]:
                raise ValueError(f"Ambiguous alignment at {accession} {pos}")
            sites[col] = f"{accession} {sequence[pos-1]}{pos}"
        site_columns.append(sites)
    template, target = site_columns
    if len(template) != 4 or template.keys() != target.keys():
        raise ValueError("Recheck the positions of the annotated zinc ligands")
    for col in sorted(template):
        yield "PANTHER 19.0 MSA", family, f"column {col+1} | {template[col]} | {target[col]}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, help="Previously downloaded supplemental Table 2 (checksum verified)")
    args = parser.parse_args()
    human = get(f"{UNIPROT}/uniprotkb/P34949.json").json()
    fungal = get(f"{UNIPROT}/uniprotkb/P34948.json").json()
    rows = [
        *go_mappings(), *rule_inputs(human), *hpa_locations(), *obsolete_process(),
        *exosome_identification(args.workbook), *human_zinc(), *zinc_sites(human, fungal),
    ]
    with (DIRECTORY / "records.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(["source", "record", "observation"])
        writer.writerows(rows)
