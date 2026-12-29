# uL18 at the 5S and 23S RNA interfaces

KT2440 Q88QL9 and PAO1 Q9HWF1 share 103 identities across 116 aligned positions (lengths 116 and 116).

In 7UNU the closest modeled heavy atoms of PAO1 uL18 and 5S Ribosomal RNA (chain Z) are 2.3 Å apart. Of 38 uL18 positions within 5 Å, 34 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uL18 and 23S Ribosomal RNA (chain Y) are 2.9 Å apart. Of 19 uL18 positions within 5 Å, 17 are identical in KT2440.

Chain NA of 7UNU is the PAO1 uL18 ortholog Q9HWF1. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

Distances are minima between modeled heavy atoms. The script compares positions within 5 Å using a global BLOSUM62 alignment with gap opening −10 and extension −0.5. Run with Biopython, SciPy and the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
