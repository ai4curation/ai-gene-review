# PAO1 uL24 and the 23S RNA interface

KT2440 Q88QM4 and PAO1 Q9HWE6 share 94 identical residues in 104 aligned pairs (lengths 104 and 104).

In 7UNU, PAO1 uL24 (chain TA) is 2.2 Å from 23S rRNA (chain Y) at the closest modeled heavy atoms. Of the 38 uL24 positions within 5 Å, 36 are identical in KT2440.

These measurements use the deposited PAO1 initiation particle. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The script compares KT2440 Q88QM4 with PAO1 Q9HWE6 by global BLOSUM62 alignment with gap opening and extension penalties of 10 and 0.5. It counts PAO1 uL24 positions with a modeled heavy atom within 5 Å of 23S rRNA. Run from this directory with Biopython and SciPy. [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

```sh
python check_structure.py 7UNU.cif.gz
```
