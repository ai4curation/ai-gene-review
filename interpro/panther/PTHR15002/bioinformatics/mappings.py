"""Extract the InterPro and UniProt location mapping records used by LAS1L."""
import requests

for table, keys in [("interpro2go", ("InterPro:IPR007174 ",)), ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0086 ", "UniProtKB-SubCell:SL-0188 ", "UniProtKB-SubCell:SL-0190 "))]:
    response = requests.get("https://current.geneontology.org/ontology/external2go/" + table, timeout=30)
    response.raise_for_status()
    for line in response.text.splitlines():
        if line.startswith(keys):
            print(line)
