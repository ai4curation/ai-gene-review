# uL6 and the 23S RNA interface

KT2440 Q88QM0 and PAO1 Q9HWF0 share 160 identities across 177 aligned positions (lengths 177 and 177).

In 7UNU the closest modeled heavy atoms of PAO1 uL6 and 23S Ribosomal RNA (chain Y) are 2.3 Å apart. Of 37 uL6 positions within 5 Å, 36 are identical in KT2440.

Chain EA is the PAO1 uL6 ortholog Q9HWF0. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

Distances are minima between modeled heavy atoms. Positions within 5 Å were compared using a global BLOSUM62 alignment with gap opening −10 and extension −0.5. Run with Biopython, SciPy and the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz).

```sh
python check_structure.py 7UNU.cif.gz
```
