# PAO1 uL5 RNA and intersubunit contacts

KT2440 Q88QM3 and PAO1 Q9HWE7 share 168 identities across 179 aligned positions (lengths 179 and 179).

In 7UNU the closest modeled heavy atoms of PAO1 uL5 and 5S Ribosomal RNA (chain Z) are 2.6 Å apart. Of 16 uL5 positions within 5 Å, 15 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uL5 and 23S Ribosomal RNA (chain Y) are 2.3 Å apart. Of 39 uL5 positions within 5 Å, 37 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uL5 and P-site initiator tRNA (chain V) are 3.0 Å apart. Of 4 uL5 positions within 5 Å, 4 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uL5 and 30S ribosomal protein S13 (chain M) are 3.3 Å apart. Of 5 uL5 positions within 5 Å, 5 are identical in KT2440.

The measurements use chain DA of the PAO1 initiation particle. “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/)

The cutoff counts distinct uL5 residue positions with a modeled heavy atom within 5 Å of the partner. The script checks chain and UniProt identifiers and aligns full-length proteins with global BLOSUM62, gap opening −10 and extension −0.5. Distances describe the deposited model. Download the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz) and run from this directory. The local project pins the Biopython, NumPy and SciPy versions used for these measurements.

```sh
uv run --python 3.13.15 python check_structure.py 7UNU.cif.gz
```
