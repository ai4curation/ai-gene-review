"""Export the location mappings and CCDC90B immunofluorescence evidence."""
import requests
from xml.etree import ElementTree


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


for line in get("https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go").text.splitlines():
    if line.startswith(("UniProtKB-SubCell:SL-0168 ", "UniProtKB-SubCell:SL-0171 ")):
        print(line)
entry = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000137500.xml").content).find("entry")
assert entry.findtext("name") == "CCDC90B"
for assay in entry.findall('cellExpression[@technology="ICC/IF"]'):
    print("HPA", "CCDC90B", "gene-level ICC/IF", assay.findtext("verification"), assay.findtext("summary"), sep="\t")
for antibody in entry.findall("antibody"):
    for data in antibody.findall('cellExpression[@technology="ICC/IF"]/subAssay/data'):
        sites = [loc.text for loc in data.findall("location")]
        if sites:
            print("HPA", antibody.get("id"), data.findtext("cellLine"), ", ".join(sites), sep="\t")

pdbe = "https://www.ebi.ac.uk/pdbe/api"
for item in get(pdbe + "/pdb/entry/molecules/6h9m").json()["6h9m"]:
    if item["molecule_type"].startswith("polypeptide"):
        print("PDBe 6H9M", "entity", item["entity_id"], ", ".join(item["molecule_name"]), ", ".join(item["in_chains"]), sep="\t")
for accession, entity in get(pdbe + "/mappings/uniprot/6h9m").json()["6h9m"]["UniProt"].items():
    for m in entity["mappings"]:
        print("PDBe 6H9M", accession, m["chain_id"], m["unp_start"], m["unp_end"], sep="\t")
mouse = get("https://rest.uniprot.org/uniprotkb/Q9CXD6.json").json()
for x in mouse["uniProtKBCrossReferences"]:
    if x["database"] == "MGI":
        print("UniProtKB:Q9CXD6", "Mus musculus", "MGI", x["id"], sep="\t")
    if x["database"] == "Ensembl" and x["id"].startswith("ENSMUST"):
        for prop in x.get("properties", []):
            if prop["key"] == "ProteinId":
                print("UniProtKB:Q9CXD6", "Mus musculus", "Ensembl", x["id"], prop["value"], sep="\t")
