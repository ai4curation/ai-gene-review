# Domain matches on R. palustris CGA009 NosZ

The InterPro query for UniProt Q6N843 returned these matches on 2026-12-27. Coordinates are one-based and inclusive.

```sh
curl -fsSL 'https://www.ebi.ac.uk/interpro/api/entry/interpro/protein/uniprot/Q6N843/?page_size=200' |
  jq -r '.results[] | .metadata as $m | .proteins[].entry_protein_locations[] | [$m.accession, $m.name, ([.fragments[] | "\(.start)–\(.end)"] | join(", "))] | join(" | ")' | sort
```

Accession | Signature | Residues
--- | --- | ---
IPR002429 | Cytochrome c oxidase subunit II-like C-terminal | 546–645
IPR006311 | Twin-arginine translocation pathway, signal sequence | 1–43
IPR008972 | Cupredoxin | 514–642
IPR011045 | Nitrous oxide reductase, N-terminal | 62–512
IPR015943 | WD40/YVTN repeat-like-containing domain superfamily | 60–522
IPR023644 | Nitrous-oxide reductase | 1–642
IPR028096 | EfeO-type cupredoxin-like domain | 546–640
IPR041114 | Nitrous oxide reductase, propeller repeat 1 | 429–499
IPR041142 | Nitrous oxide reductase, propeller repeat 2 | 184–253
IPR051403 | NosZ/Cytochrome c oxidase subunit 2 | 1–644

IPR023644 spans residues 1–642 of Q6N843, including the NosZ N-terminal domain at 62–512. The C-terminal signature shared with cytochrome c oxidase subunit II spans residues 546–645.

The twin-arginine signal signature IPR006311 spans residues 1–43 of Q6N843. This predicts export of the precursor and leaves the association of mature NosZ with a membrane unresolved.
