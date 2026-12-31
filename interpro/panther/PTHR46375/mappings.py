"""Print the subcellular-location and pathway mappings for the two human genes."""
import requests

for url, keys in [
    ("https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go",
     ("UniProtKB-SubCell:SL-0086 ", "UniProtKB-SubCell:SL-0251 ")),
    ("https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/unipathway2go", ("UniPathway:UPA00143 ",))
]:
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    for key in keys:
        row, = [line for line in response.text.splitlines() if line.startswith(key)]
        print(row)
