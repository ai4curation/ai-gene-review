# PAO1 uS17 and its 16S rRNA interface

KT2440 Q88QM6 and PAO1 Q9HWE4 share 77 identical residues in 88 aligned pairs (lengths 88 and 88).

In the PAO1 initiation complex 7UNU, the closest modeled heavy atoms of uS17 (chain Q) and 16S rRNA (chain A) are 2.5 Å apart.

Of the 36 modeled PAO1 uS17 positions within 5 Å of 16S rRNA, 35 align to identical residues in KT2440.

The structure is a PAO1 initiation complex. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The script aligns the KT2440 protein to the deposited PAO1 polymer with global BLOSUM62 scoring and gap opening/extension penalties of 10 and 0.5. It measures distances between modeled heavy atoms. To reproduce the comparison, run the following with Biopython and SciPy. [PDB 7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

```sh
python check_structure.py 7UNU.cif.gz
```
