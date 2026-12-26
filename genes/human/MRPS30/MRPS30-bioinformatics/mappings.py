"""Extract GO mapping lines for the two mL65 signatures and the UniProt organelle location."""
import requests

BASE = "https://current.geneontology.org/ontology/external2go/"
INPUTS = {"interpro2go": ("InterPro:IPR010793 ", "InterPro:IPR039982 "),
          "uniprotkb_sl2go": ("UniProtKB-SubCell:SL-0173 ",)}

for name, prefixes in INPUTS.items():
    response = requests.get(BASE + name, timeout=60)
    response.raise_for_status()
    for prefix in prefixes:
        lines = [s for s in response.text.splitlines() if s.startswith(prefix)]
        if not lines:
            raise ValueError(f"No {name} mapping for {prefix}")
        for line in lines:
            print(line)
