# uL22 in the PAO1 70S initiation complex

The 7UNU uL22 entity maps to A0A1T1HVZ5; its full 110-residue sequence matches PAO1 Q9HWE0.

KT2440 uL22 and PAO1 Q9HWE0 (7UNU chain RA) share 110 identities over 110 aligned residue pairs (sequence lengths 110 and 110).

KT2440 uL22 and E. coli K-12 P61175 share 76 identities over 110 aligned residue pairs (sequence lengths 110 and 110).

In 7UNU the closest modeled heavy atoms of uL22 and 23S RNA are LYS49 NZ (label chain RA) and G482 O6 (label chain Y), 2.4 Å apart.

The deposited chain is from a particle isolated from PAO1. “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) The chain identifiers above are mmCIF label asym IDs. The minimum distance reports a modeled contact, not a binding affinity.

The script checks the structure accession and protein identity, aligns each full protein to KT2440 uL22 with global BLOSUM62 scoring (gap open −10 and extension −0.5), and compares nonhydrogen atoms in the protein and 23S RNA. Run it from this directory with Biopython and SciPy installed.

```sh
curl -fsSLO https://files.rcsb.org/download/7UNU.cif.gz
curl -fsSLO https://rest.uniprot.org/uniprotkb/P61175.txt
curl -fsSLO https://rest.uniprot.org/uniprotkb/Q9HWE0.txt
python check_structure.py 7UNU.cif.gz P61175.txt Q9HWE0.txt
```
