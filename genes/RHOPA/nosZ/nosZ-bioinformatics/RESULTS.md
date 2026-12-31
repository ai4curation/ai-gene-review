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

## Cofactor-site comparison

The reference protein for the positional features in HAMAP MF_00716 (UniRule UR000098395, version 40) is Q51705. The script aligns its sequence to the tracked CGA009 sequence using BLOSUM62 and an affine gap penalty. Positions below are one-based precursor coordinates. These are predictions of binding sites. Native metal occupancy in CGA009 has not been measured in the cited work.

From the repository root, with Biopython installed:

```sh
target=genes/RHOPA/nosZ
tmpdir=$(mktemp -d)
curl -fsSL https://rest.uniprot.org/unirule/UR000098395 -o "$tmpdir/rule.json"
curl -fsSL https://rest.uniprot.org/uniprotkb/Q51705.txt -o "$tmpdir/template.txt"
python "$target/nosZ-bioinformatics/check_ligands.py" "$tmpdir/rule.json" "$tmpdir/template.txt" "$target/nosZ-uniprot.txt"
```

| Rule group | Aligned CGA009 residues, in sequence order | Matches |
| --- | --- | --- |
| Catalytic CuZ | H142, H143, H191, H332, H387, H438, H499 | 7 of 7 |
| Electron-entry CuA | H588, C623, W625, C627, H631, M634 | 6 of 6 |
| Calcium site 1 | Y268, E271, M279, D285, G330 | 4 of 5 |
| Calcium site 2 | K459, E474 | 2 of 2 |

All seven CuZ histidines and all six CuA positions match the rule. The only mismatch is Gly330 at calcium site 1, where the rule accepts Asn or Ser at Q51705 position 335. The CuA rule accepts Trp at position 625 and specifies Met at position 634 in CGA009 coordinates.

The cached Q6N843 entry (version 120) records copper features at all 13 distinct positions, including 631 and 634. The [UniProt entry, version 123](https://rest.uniprot.org/unisave/Q6N843?format=txt&versions=123), records both copper groups and calcium site 2 (459 and 474), with no calcium site 1 features. This pattern identifies the calcium site 1 group as the likely basis for the general feature-propagation caution. It does not establish actual loss of calcium binding. [UniRule UR000098395](https://www.uniprot.org/unirule/UR000098395)
