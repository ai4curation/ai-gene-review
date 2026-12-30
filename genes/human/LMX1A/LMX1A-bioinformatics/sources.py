"""Retrieve gene-specific source records, ontology relationships and comparator annotations."""
import csv
from io import StringIO
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

OUT = Path(__file__).resolve().parent
QGO = "https://www.ebi.ac.uk/QuickGO/services"
UNIPROT = "https://rest.uniprot.org"
SESSION = requests.Session()
SESSION.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1,
                                                         status_forcelist=(429, 502, 503, 504))))


def get(url, **params):
    result = SESSION.get(url, params=params, timeout=45)
    result.raise_for_status()
    return result


def write(name, header, rows):
    with (OUT / name).open("w") as out:
        writer = csv.writer(out, delimiter="\t", quoting=csv.QUOTE_NONE, lineterminator="\n", quotechar=None)
        writer.writerow(header)
        writer.writerows(sorted(rows))


def mapping_records():
    url = "https://current.geneontology.org/ontology/external2go/interpro2go"
    mappings = {("IPR001356", "GO:0003677"), ("IPR017970", "GO:0000981"), ("IPR017970", "GO:0006355")}
    for line in get(url).text.splitlines():
        if any(line.startswith("InterPro:" + ipr + " ") and line.endswith(go) for ipr, go in mappings):
            yield url, line
    url = UNIPROT + "/locations/SL-0191"
    term = get(url).json()
    for go in term["geneOntologies"]:
        yield url, f"{term['id']} {term['name']} > {go['goId']} {go['name']}"


def rule_inputs():
    target = get(UNIPROT + "/uniprotkb/Q8TE12.json").json()
    records = target["uniProtKBCrossReferences"]
    inputs = {db + " id": {r["id"] for r in records if r["database"] == db}
              for db in ("InterPro", "FunFam", "PANTHER")}
    inputs["taxon"] = set(target["organism"]["lineage"] + [target["organism"]["scientificName"]])
    for rule in ("ARBA00092424", "ARBA00028376"):
        data = get(UNIPROT + "/arba/" + rule).json()
        for index, group in enumerate(data["mainRule"]["conditionSets"], 1):
            matches = []
            for c in group["conditions"]:
                values = {v["value"] for v in c["conditionValues"]}
                found = values & inputs[c["type"]]
                if c["isNegative"]:
                    raise ValueError(f"{rule} changed to include a negative condition")
                if not found:
                    break
                matches.append(c["type"] + "=" + "|".join(sorted(found)))
            else:
                yield rule, index, " AND ".join(matches)


def interactions():
    url = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/"
    for protein, partner in [("Q8TE12", "P62993"), ("Q8TE12-2", "Q86V38"), ("Q8TE12-2", "Q92876")]:
        response = get(url + "id:" + protein + " AND id:" + partner, format="tab25")
        for r in csv.reader(response.text.splitlines(), delimiter="\t"):
            if {r[0], r[1]} == {"uniprotkb:" + protein, "uniprotkb:" + partner}:
                yield r[0], r[1], r[6], r[8], r[9], r[10], r[11], r[13]


def selex():
    response = get("https://www.ebi.ac.uk/ena/portal/api/filereport", accession="PRJEB9797",
                   result="read_experiment", fields="study_accession,experiment_accession,sample_alias",
                   format="tsv", limit=0)
    for r in csv.DictReader(StringIO(response.text), delimiter="\t"):
        if r["sample_alias"].startswith("LMX1A_"):
            yield r["study_accession"], r["experiment_accession"], r["sample_alias"]


def structures():
    for pdb in ("8ik5", "8ike", "8ilw"):
        response = get("https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/" + pdb)
        for r in response.json()[pdb]:
            if r["molecule_type"] in ("polypeptide(L)", "polydeoxyribonucleotide"):
                source = r["source"][0]
                yield pdb.upper(), "|".join(r["in_chains"]), r["molecule_type"], r["molecule_name"][0], source["organism_scientific_name"], r["length"]


def comparators():
    groups = {"GO:0048839": {"LMX1A": "Q8TE12", "LMX1B": "O60663", "SIX1": "Q15475",
                              "PAX2": "Q02962", "SOX2": "P48431"},
              "GO:0016239": {"LMX1A": "Q8TE12", "LMX1B": "O60663", "TFEB": "P19484",
                              "TFE3": "P19532", "FOXO3": "O43524"}}
    groups["GO:0010508"] = groups["GO:0016239"].copy()
    groups["GO:0016239"]["TBK1"] = "Q9UHD2"
    for go, genes in groups.items():
        for gene, acc in genes.items():
            for usage in ("exact", "descendants"):
                r = get(QGO + "/annotation/search", geneProductId=acc, goId=go, goUsage=usage, taxonId="9606", limit=200)
                data = r.json()
                evidence = sorted({hit["goId"] + " " + hit["goEvidence"] for hit in data["results"]})
                yield go, gene, acc, usage, data["numberOfHits"], " | ".join(evidence), r.url


def extensions():
    data = get(QGO + "/annotation/search", geneProductId="Q8TE12", limit=200).json()
    for r in data["results"]:
        for n, group in enumerate(r.get("extensions") or [], 1):
            yield r["goId"], r["reference"], r["goEvidence"], n, " AND ".join(
                f"{x['relation']}({x['db']}:{x['id']})" for x in group["connectedXrefs"])


def ortholog():
    url = "https://rest.ensembl.org/homology/symbol/homo_sapiens/LMX1A"
    response = get(url, target_species="mus_musculus", type="orthologues", sequence="none",
                   **{"content-type": "application/json"})
    for hit in response.json()["data"][0]["homologies"]:
        yield hit["source"]["protein_id"], hit["target"]["protein_id"], hit["type"], hit["target"]["perc_id"], response.url


def extension_entities():
    annotations = get(QGO + "/annotation/search", geneProductId="Q8TE12", limit=200).json()
    ids = {x["id"] for hit in annotations["results"] for grp in hit.get("extensions") or []
           for x in grp["connectedXrefs"] if x["db"] == "UniProtKB"}
    response = get(UNIPROT + "/uniprotkb/search", query=" OR ".join("accession:" + acc for acc in sorted(ids)),
                   format="tsv", fields="accession,gene_primary,organism_name")
    yield from list(csv.reader(response.text.splitlines(), delimiter="\t"))[1:]


def main():
    write("ortholog.tsv", ("human_translation", "mouse_translation", "relationship", "mouse_identity_percent", "query"), ortholog())
    write("extension-entities.tsv", ("accession", "gene", "organism"), extension_entities())
    write("mappings.tsv", ("source", "mapping"), mapping_records())
    write("rule-inputs.tsv", ("rule", "matched_group", "conditions_matched_on_Q8TE12"), rule_inputs())
    write("interactions.tsv", ("protein_A", "protein_B", "method", "publication", "species_A", "species_B",
                               "interaction_type", "interaction_id"), interactions())
    write("selex.tsv", ("study", "experiment", "sample_alias"), selex())
    write("structures.tsv", ("PDB", "chains", "polymer", "molecule", "source_organism", "entity_length"), structures())
    write("comparators.tsv", ("GO_term", "symbol", "UniProtKB", "usage", "hits", "term_evidence", "query"), comparators())
    write("extension-groups.tsv", ("go_id", "reference", "evidence", "alternative", "conjunction"), extensions())


if __name__ == "__main__":
    main()
