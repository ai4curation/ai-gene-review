# PGKI sequence and family assignment

The RH ABE76509.1 translation and ME49 A0A125YVB9 share 415 identical residues across 416 aligned residue pairs. The alignment has one substitution and one additional C-terminal residue in ME49.

Fleige et al. deposited the RH pgk1 coding sequence as DQ457188.1. The comparison uses its annotated CDS translation and the complete target translation from the adjacent UniProt record. Biopython PairwiseAligner used global alignment, match 2, mismatch −1, gap opening −10 and extension −0.5. The published clone has 416 residues and the ME49 model has 417. Niu et al. report a separate RH cDNA expression construct. [ENA record](https://www.ebi.ac.uk/ena/browser/view/DQ457188.1) · [ME49 UniProt record](https://www.uniprot.org/uniprotkb/A0A125YVB9/entry)

The release 20 path from the PTHR11406 root to the PGKI graft is PTN000150497 → PTN000150498 → PTN000150575 → PTN000150499 → PTN007504541 → PTN000892249 → PTN000150573 → PTN002605095. The target UniProt record assigns PTHR11406:SF0. The six imported terms have IBD assertions at the root in the family PAINT snapshot. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11406)

## Reproduce the alignment

Run `just compare` in this directory using the repository environment (Biopython 1.85). The script reads the versioned ENA CDS translation and the adjacent frozen UniProt record. Coordinates are one-based and inclusive.

```text
Clone ABE76509.1: 416 aa
UniProt A0A125YVB9: 417 aa
Aligned residue pairs: 416
Identities: 415
Substitutions: 1
UniProt-only residues: 417..417 (1 aa)
```
