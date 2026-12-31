# Domain matches in Ferroglobus placidus Ferp_0128

InterPro protein matches for UniProt D3S180, retrieved 2026-12-27. Coordinates are 1-based and inclusive.

```sh
curl -fsSL 'https://www.ebi.ac.uk/interpro/api/entry/interpro/protein/uniprot/D3S180/?page_size=200' |
  jq -r '.results[] | .metadata as $m | .proteins[].entry_protein_locations[] |
    [$m.accession, $m.name, ([.fragments[] | "\(.start)–\(.end)"] | join(", "))] | join(" | ")' | sort
```

Accession | Signature | Residues
--- | --- | ---
IPR002429 | Cytochrome c oxidase subunit II-like C-terminal | 584–693
IPR006311 | Twin-arginine translocation pathway, signal sequence | 1–57
IPR008972 | Cupredoxin | 574–693
IPR011045 | Nitrous oxide reductase, N-terminal | 80–562
IPR015943 | WD40/YVTN repeat-like-containing domain superfamily | 81–573
IPR026468 | Nitrous-oxide reductase, Sec-dependent | 76–693
IPR034205 | Nitrous-oxide reductase, C-terminal | 599–693
IPR041114 | Nitrous oxide reductase, propeller repeat 1 | 479–550
IPR051403 | NosZ/Cytochrome c oxidase subunit 2 | 318–692

On D3S180 the NosZ N-terminal domain spans residues 80–562 and its C-terminal domain spans 599–693. The signature shared with cytochrome c oxidase subunit II spans only residues 584–693.

InterPro predicts a twin-arginine translocation signal at residues 1–57 of D3S180. This sequence match identifies an N-terminal targeting signal and leaves the location of the mature protein unresolved.
