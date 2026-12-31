# PGKII sequence and family assignment

The RH ABE76510.1 translation and ME49 S8FB50 share 547 identical residues across 551 aligned residue pairs. The alignment has four substitutions and 42 additional N-terminal residues in ME49. The boundary of the mature plastid protein is unresolved.

Fleige et al. deposited the RH pgk2 coding sequence as DQ457189.1. The comparison uses its annotated CDS translation and the complete target translation from the adjacent UniProt record. Biopython PairwiseAligner used global alignment, match 2, mismatch −1, gap opening −10 and extension −0.5. The published clone has 551 residues and the ME49 model has 593. Niu et al. report a separate RH cDNA expression construct. [ENA record](https://www.ebi.ac.uk/ena/browser/view/DQ457189.1) · [ME49 UniProt record](https://www.uniprot.org/uniprotkb/S8FB50/entry)

The release 20 path from the PTHR11406 root to the PGKII graft is PTN000150497 → PTN000150605. The target UniProt record assigns PTHR11406:SF23. The six imported terms have IBD assertions at the root in the family PAINT snapshot. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11406)

## Reproduce the alignment

Run `just compare` in this directory using the repository environment (Biopython 1.85). The script reads the versioned ENA CDS translation and the adjacent frozen UniProt record. Coordinates are one-based and inclusive.

```text
Clone ABE76510.1: 551 aa
UniProt S8FB50: 593 aa
Aligned residue pairs: 551
Identities: 547
Substitutions: 4
UniProt-only residues: 1..42 (42 aa)
```
