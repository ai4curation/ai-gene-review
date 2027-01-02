"""Print the source lines used for KPTN InterPro and UniProt location annotations."""
import requests

base = "https://current.geneontology.org/ontology/external2go"
for filename, prefixes in (
    ("interpro2go", ("InterPro:IPR029982 ",)),
    ("uniprotkb_sl2go", tuple(f"UniProtKB-SubCell:{code} " for code in ("SL-0157", "SL-0291", "SL-0302"))),
):
    response = requests.get(f"{base}/{filename}", timeout=45)
    response.raise_for_status()
    for line in response.text.splitlines():
        if line.startswith(prefixes):
            print(line)

entry = requests.get("https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR029982/", timeout=45)
entry.raise_for_status()
for source, citation in sorted(entry.json()["metadata"]["literature"].items()):
    if citation.get("PMID"):
        print("IPR029982", source, f"PMID:{citation['PMID']}", citation["title"], sep="\t")
