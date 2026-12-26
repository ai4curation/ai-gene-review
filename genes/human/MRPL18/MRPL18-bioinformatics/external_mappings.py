"""Retrieve the source mappings behind the MRPL18 InterPro and UniProt location annotations."""

import requests

sources = {
    "interpro2go": {"InterPro:IPR005484", "InterPro:IPR036967"},
    "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0173"},
}
for filename, accessions in sources.items():
    request = requests.get(
        "https://current.geneontology.org/ontology/external2go/" + filename, timeout=60
    )
    request.raise_for_status()
    for line in request.text.splitlines():
        if line and line.split()[0] in accessions:
            print(line)
