# RNA contacts of uL15 in the PAO1 initiation complex

KT2440 Q88QL6 and PAO1 Q9HWF4 share 127 identities across 144 aligned positions (lengths 144 and 144).

In 7UNU the closest modeled heavy atoms of PAO1 uL15 and 5S Ribosomal RNA (chain Z) are 34.7 Å apart. Of 0 uL15 positions within 5 Å, 0 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uL15 and 23S Ribosomal RNA (chain Y) are 2.4 Å apart. Of 85 uL15 positions within 5 Å, 79 are identical in KT2440.

Chain KA is PAO1 uL15 (Q9HWF4). “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The script measures minimum modeled heavy-atom distance and compares residues within 5 Å by global BLOSUM62 alignment (gap opening −10, extension −0.5). Run with Biopython, SciPy and the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
