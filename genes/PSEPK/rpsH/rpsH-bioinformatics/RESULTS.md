# PAO1 uS8 in the small ribosomal subunit

KT2440 Q88QM1 and PAO1 Q9HWE9 share 114 identities across 130 aligned positions (lengths 130 and 130).

In 7UNU the closest modeled heavy atoms of PAO1 uS8 and 16S Ribosomal RNA (chain A) are 2.7 Å apart. Of 43 uS8 positions within 5 Å, 40 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS8 and 30S ribosomal protein S5 (chain E) are 2.4 Å apart. Of 17 uS8 positions within 5 Å, 16 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS8 and 30S ribosomal protein S12 (chain L) are 3.7 Å apart. Of 3 uS8 positions within 5 Å, 3 are identical in KT2440.

Chain H of 7UNU is PAO1 uS8 Q9HWE9. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The distances are minima between modeled heavy atoms. Positions within 5 Å were compared in a global BLOSUM62 alignment with gap opening −10 and extension −0.5. Run the script with Biopython, SciPy and the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
