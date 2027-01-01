# uL14 at the interface between the two ribosomal RNAs

KT2440 Q88QM5 and PAO1 Q9HWE5 share 120 identical residues in 122 aligned pairs (lengths 122 and 122).

In 7UNU, PAO1 uL14 (chain JA) is 2.3 Å from 16S Ribosomal RNA (chain A) at the closest modeled heavy atoms. Of the 9 uL14 positions within 5 Å, 9 are identical in KT2440.

In 7UNU, PAO1 uL14 (chain JA) is 2.4 Å from 23S Ribosomal RNA (chain Y) at the closest modeled heavy atoms. Of the 33 uL14 positions within 5 Å, 32 are identical in KT2440.

The coordinates describe a PAO1 initiation particle. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The script aligns Q88QM5 and the deposited PAO1 uL14 polymer using global BLOSUM62 with gap opening and extension penalties of 10 and 0.5. For each ribosomal RNA it counts distinct uL14 positions with a modeled heavy atom within 5 Å. Run from this directory with Biopython and SciPy. [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

```sh
python check_structure.py 7UNU.cif.gz
```
