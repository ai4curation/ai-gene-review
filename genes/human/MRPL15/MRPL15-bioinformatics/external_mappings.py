"""Read the external GO mapping lines behind human MRPL15's IEA annotations."""
import requests

expected = {
    "InterPro:IPR005749": {"GO:0003735", "GO:0006412", "GO:0015934"},
    "InterPro:IPR030878": {"GO:0003735", "GO:0006412", "GO:0015934"},
    "UniProtKB-SubCell:SL-0173": {"GO:0005739"},
}
found = {k:set() for k in expected}
for filename in ("interpro2go", "uniprotkb_sl2go"):
    response = requests.get("https://current.geneontology.org/ontology/external2go/" + filename, timeout=45)
    response.raise_for_status()
    for line in response.text.splitlines():
        if not line.startswith(("InterPro:IPR005749 ", "InterPro:IPR030878 ", "UniProtKB-SubCell:SL-0173 ")):
            continue
        print(line)
        found[line.split()[0]].add(line.split(";")[-1].strip())
for key, terms in expected.items():
    if not terms <= found[key]:
        raise ValueError((key,terms-found[key]))
