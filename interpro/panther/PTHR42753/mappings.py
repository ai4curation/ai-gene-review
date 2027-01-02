"""Retrieve current transfer rules and the source records for the three PANTHER seeds."""
import requests

def get(url):
    response=requests.get(url,timeout=60)
    response.raise_for_status()
    return response

base="https://current.geneontology.org/ontology/external2go/"
for name, prefixes in (
    ("interpro2go", ("InterPro:IPR018163 ", "InterPro:IPR002314 ", "InterPro:IPR002316 ")),
    ("ec2go", ("EC:6.1.1.15 ",)),
    ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0170 ", "UniProtKB-SubCell:SL-0173 ")),
    ("rhea2go", ("RHEA:14305 ", "RHEA:14305\t")),
):
    lines=get(base+name).text.splitlines()
    hits=[s for s in lines if s.startswith(prefixes)]
    if not hits:
        print("No current mapping", name, *prefixes, sep="\t")
    for row in hits:
        print(row)

protein=get("https://rest.uniprot.org/uniprotkb/Q7L3T8.json").json()
refs={r["id"] for r in protein["uniProtKBCrossReferences"]}
lineage=get("https://rest.uniprot.org/taxonomy/9606.json").json()["lineage"]
taxa={str(n["taxonId"]) for n in lineage}|{"9606"}
for rule_id in ("ARBA00026908", "ARBA00027121"):
    rule=get(f"https://rest.uniprot.org/arba/{rule_id}").json()
    for i,case in enumerate(rule["mainRule"]["conditionSets"],1):
        hits=[]
        for condition in case["conditions"]:
            vals=condition["conditionValues"]
            if condition["type"]=="taxon":
                matches=[v["value"] for v in vals if v["cvId"] in taxa]
            elif condition["type"] in ("FunFam id","PANTHER id","InterPro id"):
                matches=[v["value"] for v in vals if v["value"] in refs]
            else:
                raise ValueError(condition)
            if bool(matches)==condition["isNegative"]:
                break
            hits.extend(matches)
        else:
            print("ARBA matched input", rule_id, rule["modifiedDate"], i, *hits, sep="\t")
for acc,pmids in (("P16659",{"9062123","6991867","18304323"}),("P39965",{"16823961"}),("Q9VZY9",{"41380592"})):
    rec=get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
    for ref in rec["references"]:
        for xr in ref["citation"].get("citationCrossReferences",[]):
            if xr["database"]=="PubMed" and xr["id"] in pmids:
                print("UniProt study", acc, rec["organism"]["scientificName"], "PMID:"+xr["id"], *ref["referencePositions"], sep="\t")
term=get("https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0006433").json()["results"][0]
print("QuickGO",term["id"],term["name"],term["isObsolete"],term.get("comment"),term.get("history"), sep="\t")
