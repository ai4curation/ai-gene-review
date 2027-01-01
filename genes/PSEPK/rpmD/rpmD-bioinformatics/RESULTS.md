# RNA contacts of uL30 in the PAO1 initiation complex

KT2440 Q88QL7 and PAO1 Q9HWF3 share 50 identities across 58 aligned positions (lengths 58 and 58).

In 7UNU the closest modeled heavy atoms of PAO1 uL30 and 5S Ribosomal RNA (chain Z) are 3.5 Å apart. Of 6 uL30 positions within 5 Å, 6 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uL30 and 23S Ribosomal RNA (chain Y) are 2.5 Å apart. Of 28 uL30 positions within 5 Å, 22 are identical in KT2440.

Chain YA is PAO1 uL30 Q9HWF3. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

Distances are minima between modeled heavy atoms. The script compares sites within 5 Å after global BLOSUM62 alignment, with gap opening −10 and extension −0.5. Run with Biopython, SciPy and the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
