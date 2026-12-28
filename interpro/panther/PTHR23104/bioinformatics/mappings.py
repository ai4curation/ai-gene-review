"""Extract the InterPro and UniProt location mapping records used by the two genes."""
import requests

for table, keys in [("interpro2go", ("InterPro:IPR002048 ",)), ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0095 ", "UniProtKB-SubCell:SL-0098 ", "UniProtKB-SubCell:SL-0132 ", "UniProtKB-SubCell:SL-0243 "))]:
    response = requests.get("https://current.geneontology.org/ontology/external2go/" + table, timeout=30)
    response.raise_for_status()
    for line in response.text.splitlines():
        if line.startswith(keys):
            print(line)
