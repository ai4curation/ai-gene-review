# PAO1 uS14 in the 30S head

KT2440 Q88QM2 and PAO1 Q9HWE8 share 87 identities across 101 aligned positions (lengths 101 and 101).

In 7UNU the closest modeled heavy atoms of PAO1 uS14 and 16S Ribosomal RNA (chain A) are 2.5 Å apart. Of 44 uS14 positions within 5 Å, 37 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS14 and 30S ribosomal protein S3 (chain C) are 2.8 Å apart. Of 19 uS14 positions within 5 Å, 19 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS14 and 30S ribosomal protein S10 (chain J) are 2.3 Å apart. Of 16 uS14 positions within 5 Å, 16 are identical in KT2440.

The coordinate donor is PAO1 uS14 Q9HWE8, chain N of 7UNU. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

Distances are minima between modeled heavy atoms. The script counts distinct uS14 positions within 5 Å and compares them using a global BLOSUM62 alignment (gap opening −10 and extension −0.5). Download the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz) and run from this directory with Biopython and SciPy.

```sh
python check_structure.py 7UNU.cif.gz
```
